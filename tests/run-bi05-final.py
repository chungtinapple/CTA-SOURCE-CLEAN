#!/usr/bin/env python3
"""Run the final source, preserve fresh suite logs, reconcile exact historical IDs.
No live requests are made by the local GAS mocks. Browser tests keep their existing
network guard. A repeated concurrency iteration is never a separate case.
"""
from pathlib import Path
import argparse, datetime, hashlib, importlib.util, json, re, shutil, subprocess, sys, tempfile, zipfile
R = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('source_inventory', R/'tests/run-release.py')
legacy = importlib.util.module_from_spec(spec); spec.loader.exec_module(legacy)
def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(p,x): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def case_id(x,i): return str(x.get('id',x.get('name',i)))
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--attempt',required=True);parser.add_argument('--timeout',type=int,default=300);parser.add_argument('--only');a=parser.parse_args()
    E=R/'evidence/bi05-final'/a.attempt;E.mkdir(parents=True,exist_ok=False)
    baseline=json.loads((R/'tests/fixtures/rc3d1-baseline-ids.json').read_text())
    tech=json.loads((R/'tests/fixtures/tech-fix-baseline-ids.json').read_text())
    extra=json.loads((R/'tests/fixtures/bi05-case-registry.json').read_text())
    rawmap={m[1]:m[2] for m in re.findall(r"(node|py)\('([^']+)','([^']+)'",(R/'tests/run-release.py').read_text())}
    jobs=[]
    for j in baseline['suites']:
        if j['suite']=='archive-smoke':continue
        cmd=j['command'][:];cmd[0]=sys.executable if 'python' in cmd[0] else cmd[0]
        jobs.append(dict(suite=j['suite'],tier='INHERITED_RC3D1',command=cmd,raw=rawmap[j['suite']],expectedIds=j['ids'],counted=True))
    for j in tech['suites']:
        jobs.append(dict(suite=j['suite'],tier='INHERITED_TECH_FIX',command=['node','tests/'+j['suite']+'.cjs'],raw='evidence/business-integration/'+j['suite']+'.json',expectedIds=j['ids'],counted=True))
    for j in extra['suites']:
        n=j['suite'];cmd=[sys.executable,'tests/'+n+'.py'] if n=='bi05-ui' else ['node','tests/'+n+'.cjs']
        jobs.append(dict(suite=n,tier=j['tier'],command=cmd,raw='evidence/business-integration/current/'+n+'.json',expectedIds=j['ids'],counted=j['counted']))
    archive=next(x for x in baseline['suites'] if x['suite']=='archive-smoke')
    jobs.append(dict(suite='archive-smoke',tier='INHERITED_RC3D1',command=None,raw=None,expectedIds=archive['ids'],counted=True))
    if a.only:jobs=[j for j in jobs if j['suite'] in a.only.split(',')]
    assert jobs, 'Empty run refused'
    initial=legacy.source_files();fp=legacy.fingerprint(initial);version=json.loads((R/'release.json').read_text())['version']
    report=dict(version=version,sourceFingerprint=fp,sourceFiles=initial,liveVerified=False,startedAt=datetime.datetime.now(datetime.timezone.utc).isoformat(),runs=[],plannedSuites=[dict(suite=j['suite'],tier=j['tier'],expectedIds=j['expectedIds'],counted=j['counted']) for j in jobs],status='RUNNING',countingNote='Current cases per suite; repeated iterations excluded. Reconciled historical BI04 execution shown separately, not added to primary total; coverage may overlap.')
    dump(E/'SOURCE-RECORD.json',dict(version=version,sourceFingerprint=fp,files=initial))
    def save(finished=False):
        report['sourceUnchanged']=legacy.source_files()==initial
        totals={k:0 for k in ['PASS','FAIL','SKIP','NOT_RUN']};supp={k:0 for k in totals}
        done={r['suite']:r for r in report['runs']}
        for job in jobs:
            dest=totals if job['counted'] else supp
            if job['suite'] not in done:dest['NOT_RUN']+=len(job['expectedIds']);continue
            for c in done[job['suite']]['cases']:dest[c['status']]+=1
        report.update(totals=totals,supplementalTotals=supp,plannedCount=sum(len(j['expectedIds']) for j in jobs if j['counted']),supplementalPlannedCount=sum(len(j['expectedIds']) for j in jobs if not j['counted']))
        report['status']=('LOCAL_PASS' if report['sourceUnchanged'] and len(done)==len(jobs) and all(r['status']=='LOCAL_PASS' for r in done.values()) else 'PARTIAL_OR_FAILED') if finished else 'RUNNING'
        dump(E/'REGRESSION-TEST-RESULTS.json',report)
        # Exact per-ID baseline status, including those not yet run.
        mapping=[]
        for j in jobs:
            if not j['tier'].startswith('INHERITED'):continue
            r=done.get(j['suite']);byid={x['id']:x for x in r['cases']} if r else {}
            for id in j['expectedIds']:
                mapping.append(dict(suite=j['suite'],id=id,tier=j['tier'],status=byid.get(id,{}).get('status','NOT_RUN'),evidence=r.get('result') if r else None,sourceFingerprint=fp))
        dump(E/'BASELINE-2570-MAPPING.json',dict(expected=2570 if not a.only else len(mapping),mapped=len(mapping),cases=mapping))
    save()
    for j in jobs:
        name=j['suite'];print('RUN',name,flush=True);temporary=None
        if name=='archive-smoke':
            temporary=tempfile.TemporaryDirectory(prefix='bi05-public-extract-')
            t=Path(temporary.name);zp=t/'public.zip'
            with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED) as z:
                for p in sorted((R/'ban-dang').rglob('*')):
                    if p.is_file():z.write(p,'ban-dang/'+p.relative_to(R/'ban-dang').as_posix())
            with zipfile.ZipFile(zp) as z: assert z.testzip() is None;z.extractall(t/'independent')
            raw=E/'archive-smoke-raw.json';cmd=[sys.executable,'tests/archive_smoke.py',str(t/'independent/ban-dang'),'--report',str(raw)]
        else:raw=R/j['raw'];cmd=j['command']
        # Old logs are retained in earlier checkpoints. Never count stale raw output.
        raw.unlink(missing_ok=True);log=E/(name+'.log');start=datetime.datetime.now(datetime.timezone.utc).isoformat();code=None;timeout=False
        with log.open('w',encoding='utf-8') as f:
            try:code=subprocess.run(cmd,cwd=R,stdout=f,stderr=subprocess.STDOUT,timeout=a.timeout).returncode
            except subprocess.TimeoutExpired:timeout=True;f.write('\nNOT_RUN: suite exceeded configured execution limit.\n')
            except Exception as ex:f.write('\nEXECUTION_ERROR: '+repr(ex)+'\n')
        row=dict(suite=name,tier=j['tier'],counted=j['counted'],command=cmd,expectedCount=len(j['expectedIds']),exitCode=code,timeout=timeout,startedAt=start,finishedAt=datetime.datetime.now(datetime.timezone.utc).isoformat(),log=log.relative_to(R).as_posix(),logSha256=digest(log))
        entries=[];doc={};parse_error=None
        if raw.exists():
            try:doc=json.loads(raw.read_text());entries=doc.get('tests',doc.get('results',[]))
            except Exception as ex:parse_error=repr(ex)
        actual={};dupes=[]
        for i,c in enumerate(entries):
            id=case_id(c,i)
            if id in actual:dupes.append(id)
            actual[id]=c
        cases=[]
        for id in j['expectedIds']:
            c=actual.get(id);status=c.get('status','NOT_RUN') if c else 'NOT_RUN'
            if status not in ['PASS','FAIL','SKIP']:status='NOT_RUN'
            cases.append(dict(id=id,status=status,observed=c))
        unknown=sorted(set(actual)-set(j['expectedIds']))
        row.update(cases=cases,missingIds=sorted(set(j['expectedIds'])-set(actual)),unexpectedIds=unknown,duplicateIds=dupes,parseError=parse_error,observedCount=len(entries),sourceUnchanged=legacy.source_files()==initial)
        row['status']='LOCAL_PASS' if code==0 and not timeout and not unknown and not dupes and not parse_error and row['sourceUnchanged'] and all(c['status']=='PASS' for c in cases) else 'FAIL_OR_NOT_RUN'
        if raw.exists() and not parse_error:
            doc.update(testedSourceFingerprint=fp,testedVersion=version,producedThisRun=True)
            dest=E/(name+'.json');dump(dest,doc);row.update(result=dest.relative_to(R).as_posix(),resultSha256=digest(dest))
        report['runs'].append(row);save();print(row['status'],name, {s:sum(c['status']==s for c in cases) for s in ['PASS','FAIL','SKIP','NOT_RUN']},flush=True)
        if temporary:temporary.cleanup()
    report['finishedAt']=datetime.datetime.now(datetime.timezone.utc).isoformat();save(True)
    print(json.dumps({k:report[k] for k in ['status','sourceFingerprint','totals','supplementalTotals','sourceUnchanged']},indent=2),flush=True)
    return 0 if report['status']=='LOCAL_PASS' else 1
if __name__=='__main__':sys.exit(main())
