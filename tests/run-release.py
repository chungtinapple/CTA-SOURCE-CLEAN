#!/usr/bin/env python3
"""Run current source tests; never convert historical FAIL to PASS/BLOCKED_HARNESS.
All calls are local. Node and Playwright are development tools, not hosting requirements.
A result is accepted only if freshly produced with zero failures and the expected case IDs/count.
"""
from pathlib import Path
import argparse, datetime, hashlib, json, shutil, subprocess, sys
R=Path(__file__).resolve().parents[1]

def source_files():
    files={}
    for folder in ['assets','integrations','tools','tests','quan-ly','images']:
        for f in sorted((R/folder).rglob('*')):
            if not f.is_file() or '__pycache__' in f.parts or f.suffix=='.pyc': continue
            if f.relative_to(R).as_posix()=='tests/fixtures/payment-view.json': continue # backend-created synthetic QR fixture
            files[f.relative_to(R).as_posix()]=hashlib.sha256(f.read_bytes()).hexdigest()
    for f in sorted(R.glob('*.html')):
        files[f.name]=hashlib.sha256(f.read_bytes()).hexdigest()
    for name in ['gia.json','products.json','quy-tac.json','thong-tin.json','release.json','_headers','robots.txt','sitemap.xml']:
        files[name]=hashlib.sha256((R/name).read_bytes()).hexdigest()
    return files

def fingerprint(files): return hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest()

def main():
    p=argparse.ArgumentParser();p.add_argument('group',choices=['all','core','browser','historical','finance','hardening','rc3a','rc3b','rc3c','rc3d','rc3d1','static','archive']);p.add_argument('--before',type=Path);p.add_argument('--only');p.add_argument('--public-root',type=Path);p.add_argument('--timeout',type=int,default=180);a=p.parse_args()
    E=R/'evidence/rc3d1/acceptance';L=E/'logs';L.mkdir(parents=True,exist_ok=True)
    # name, command, output JSON, expected preserved case count (None = expanded suite)
    def node(name,file,expected=None):return(name,['node','tests/'+name+'.cjs'],file,expected)
    def py(name,file,expected=None,extra=None):return(name,[sys.executable,'tests/'+name+'.py']+(extra or []),file,expected)
    groups={
      'core':[node('backend','evidence/backend-tests.json',51),node('concurrency','evidence/concurrency-tests.json',2),py('pricing','evidence/pricing-tests.json',35),node('network','evidence/network-tests.json',13),py('tools','evidence/tools-tests.json',20),py('qr','evidence/qr-tests.json',4),node('payments-final','evidence/rc2-final/payments-final.json',18),node('business-integrated','evidence/current/business-integrated.json',26),node('financial-extra','evidence/current/financial-extra.json',17),node('refund-concurrency','evidence/current/refund-concurrency.json',3)],
      'browser':[py('browser','evidence/browser-tests.json',46),py('admin-ui.cjs','evidence/current/admin-ui.json',18),py('ui-proof','evidence/ui/ui-proof.json',98,['--before',str(a.before)] if a.before else [])],
      'historical':[node('payments-rc2','evidence/payments-rc2.json',63),node('business-rc2','evidence/business-rc2.json',40),node('payment-concurrency-rc2','evidence/payment-concurrency-rc2.json',5)],
      'finance':[node('financial-rc21','evidence/rc21/financial-rc21.json'),node('financial-concurrency-rc21','evidence/rc21/financial-concurrency-rc21.json',10),node('accounting-rc21','evidence/rc21/accounting-rc21.json'),py('admin-finance-rc21','evidence/rc21/admin-finance-rc21.json',22)],
      'hardening':[node('financial-rc212','evidence/rc212/financial-rc212.json',102),node('concurrency-rc212','evidence/rc212/concurrency-rc212.json',10),py('a07-ui','evidence/rc212/a07-ui.json',18),py('release-rc212','evidence/rc212/release-rc212.json',6)],
      'rc3a':[node('a08','evidence/rc3a/a08.json',91),node('a08-concurrency','evidence/rc3a/a08-concurrency.json',10),node('catalog-rc3a','evidence/rc3a/catalog-rc3a.json',45),py('catalog-ui-rc3a','evidence/rc3a/catalog-ui-rc3a.json',182),py('rebuild-rc3a','evidence/rc3a/rebuild-rc3a.json',16)],
      'rc3b':[node('a09','evidence/rc3b/a09.json',64),node('checkout-rc3b','evidence/rc3b/checkout-rc3b.json',56),node('checkout-concurrency-rc3b','evidence/rc3b/checkout-concurrency-rc3b.json',5),py('product-checkout-ui-rc3b','evidence/rc3b/product-checkout-ui-rc3b.json',202),py('rebuild-rc3b','evidence/rc3b/rebuild-rc3b.json',13)],
      'rc3c':[node('a10','evidence/rc3c/a10.json',54),py('a11','evidence/rc3c/a11.json',37),node('tradein-rc3c','evidence/rc3c/tradein-rc3c.json',63),node('trade-concurrency-rc3c','evidence/rc3c/trade-concurrency-rc3c.json',9),py('tradein-ui-rc3c','evidence/rc3c/tradein-ui-rc3c.json',125),py('trade-wizard-rc3c','evidence/rc3c/trade-wizard-rc3c.json',89),py('rebuild-rc3c','evidence/rc3c/rebuild-rc3c.json',15)],
      'rc3d':[node('audit7-rc3d','evidence/rc3d/audit7-rc3d.json',57),node('media-aftercare-rc3d','evidence/rc3d/media-aftercare-rc3d.json',73),node('concurrency-rc3d','evidence/rc3d/concurrency-rc3d.json',9),py('rc3d-ui','evidence/rc3d/rc3d-ui.json',206),py('media-product-rc3d','evidence/rc3d/media-product-rc3d.json',52),py('qr-rc3d','evidence/rc3d/qr-rc3d.json',18),py('rebuild-rc3d','evidence/rc3d/rebuild-rc3d.json',14)],
      'rc3d1':[node('a14','evidence/rc3d1/a14.json',45),node('a15','evidence/rc3d1/a15.json',57),node('concurrency-rc3d1','evidence/rc3d1/concurrency-rc3d1.json',15),py('rc3d1-ui','evidence/rc3d1/rc3d1-ui.json',127)],
      'static':[('static',[sys.executable,'tools/kiem-tra.py'],None,None)],
    }
    if a.group=='archive':
        if not a.public_root:p.error('--public-root is required for archive; use an independently extracted build')
        groups['archive']=[py('archive_smoke','evidence/rc3d1/archive-smoke.json',8,[str(a.public_root),'--report',str(R/'evidence/rc3d1/archive-smoke.json')])]
    selected=['static','core','historical','finance','browser','hardening','rc3a','rc3b','rc3c','rc3d','rc3d1'] if a.group=='all' else [a.group]
    jobs=[(g,*job) for g in selected for job in groups[g]]
    if a.only:jobs=[j for j in jobs if a.only in [j[1],Path(j[2][1]).name]]
    if not jobs:p.error('No selected suite; refusing an empty PASS')
    version=json.loads((R/'release.json').read_text())['version'];initial=source_files();runs=[];start=datetime.datetime.now(datetime.timezone.utc).isoformat()
    out={'version':version,'branch':'AI-PRO-INDEPENDENT','group':a.group,'startedAt':start,'sourceFingerprint':fingerprint(initial),'sourceFiles':initial,'excludedGeneratedTestFixture':'tests/fixtures/payment-view.json','liveVerified':False,'runs':runs}
    target=E/('validation-'+a.group+'.json')
    for group,name,cmd,output,expected in jobs:
        raw=R/output if output else None
        if raw and raw.exists():raw.unlink() # stale results never count toward this execution
        row={'suite':name,'group':group,'command':cmd,'startedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'expectedPreservedCaseCount':expected}
        print('RUN',name,flush=True)
        try:
            result=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=a.timeout)
            log=result.stdout+'\n'+result.stderr;row['exitCode']=result.returncode
            row['status']='LOCAL_PASS' if result.returncode==0 else 'BLOCKED' if result.returncode==2 else 'FAIL'
        except (FileNotFoundError,subprocess.TimeoutExpired) as ex:
            log=str(ex);row.update(exitCode=None,status='BLOCKED')
        (L/(name+'.log')).write_text(log,encoding='utf-8');row['log']=(L/(name+'.log')).relative_to(R).as_posix()
        if raw and raw.is_file():
            try:
                d=json.loads(raw.read_text());cases=d.get('tests',d.get('results',[]));row['passed']=sum(x.get('status')=='PASS' for x in cases);row['failed']=sum(x.get('status')=='FAIL' for x in cases);row['other']=len(cases)-row['passed']-row['failed'];row['caseCount']=len(cases)
                ids=[str(x.get('id',x.get('name',str(i)))) for i,x in enumerate(cases)]
                if not cases or len(set(ids))!=len(ids) or row['failed'] or row['other'] or expected is not None and len(cases)!=expected:row['status']='FAIL'
                if d.get('failed',0)!=row['failed'] or 'passed' in d and d['passed']!=row['passed']:row['status']='FAIL'
                d['testedVersion']=version;d['testedSourceFingerprint']=out['sourceFingerprint'];d['producedThisRun']=True
                copy=E/(name+'.json');copy.write_text(json.dumps(d,ensure_ascii=False,indent=2));row['result']=copy.relative_to(R).as_posix();row['resultSha256']=hashlib.sha256(copy.read_bytes()).hexdigest()
                if 'nativeNavigation' in d:row['nativeNavigation']=d['nativeNavigation']
            except (ValueError,TypeError) as ex:row.update(status='FAIL',resultError=str(ex))
        elif raw:row['status']='BLOCKED' if row['status']=='BLOCKED' else 'FAIL';row['resultError']='No fresh JSON result'
        current=source_files();row['sourceUnchanged']=current==initial
        if not row['sourceUnchanged']:row['status']='FAIL';row['changedSourceFiles']=[k for k in set(current)|set(initial) if current.get(k)!=initial.get(k)]
        row['finishedAt']=datetime.datetime.now(datetime.timezone.utc).isoformat();runs.append(row)
        target.write_text(json.dumps(out,ensure_ascii=False,indent=2));print(row['status'],name,row.get('passed',''),row.get('failed',''),flush=True)
    out['finishedAt']=datetime.datetime.now(datetime.timezone.utc).isoformat();out['status']='LOCAL_PASS' if all(x['status']=='LOCAL_PASS' for x in runs) else 'FAIL' if any(x['status']=='FAIL' for x in runs) else 'BLOCKED'
    out['totals']={k:sum(x.get(k,0) for x in runs) for k in ['passed','failed','other','caseCount']}
    out['countingNote']='One case per suite result record. Suites overlap in coverage; not a count of independent end-to-end journeys. Static verification is not added as a test case.'
    target.write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['status'],out['totals'],flush=True)
    return 0 if out['status']=='LOCAL_PASS' else 2 if out['status']=='BLOCKED' else 1
if __name__=='__main__':sys.exit(main())
