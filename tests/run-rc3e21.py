#!/usr/bin/env python3
"""Fresh E2.1 regression, exact IDs, immutable-source check and per-suite logs."""
from pathlib import Path
import argparse,datetime,hashlib,importlib.util,json,subprocess,sys
R=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('inv',R/'tests/run-release.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv)
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def main():
 p=argparse.ArgumentParser();p.add_argument('--attempt',required=True);a=p.parse_args();E=R/'evidence/rc3e21'/a.attempt;E.mkdir(parents=True,exist_ok=False)
 initial=inv.source_files();fp=inv.fingerprint(initial);version=json.loads((R/'release.json').read_text())['version'];registry=json.loads((R/'tests/fixtures/e21-suite-registry.json').read_text())
 out={'version':version,'sourceFingerprint':fp,'sourceFiles':initial,'runs':[],'status':'RUNNING','startedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'liveVerified':False};dump(E/'SOURCE-RECORD.json',out)
 def save():out['sourceUnchanged']=inv.source_files()==initial;dump(E/'REGRESSION-TEST-RESULTS.json',out)
 def run(cmd,log,timeout):
  with log.open('w') as stream:
   try:return subprocess.run(cmd,cwd=R,stdout=stream,stderr=subprocess.STDOUT,timeout=timeout).returncode
   except subprocess.TimeoutExpired:stream.write('\nSUITE_TIMEOUT\n');return None
 print('RUN BASELINE 2866 + SUPPLEMENTAL 118',flush=True)
 code=run([sys.executable,'tests/run-bi05-final.py','--attempt',a.attempt,'--timeout','300'],E/'business-baseline.log',7200)
 source=R/'evidence/bi05-final'/a.attempt/'REGRESSION-TEST-RESULTS.json'
 if not source.exists():raise RuntimeError('No fresh baseline output')
 baseline=json.loads(source.read_text());assert baseline['sourceFingerprint']==fp
 out.update(businessBaselineReport=source.relative_to(R).as_posix(),businessBaselineReportSha256=h(source),runs=baseline['runs'],businessBaselineTotals=baseline['totals'],supplementalTotals=baseline['supplementalTotals'],businessExitCode=code);save()
 for item in registry['suites']:
  name=item['suite'];raw=R/item['raw'];raw.unlink(missing_ok=True);print('RUN',name,flush=True);log=E/(name+'.log');code=run([sys.executable,'tests/'+name+'.py'],log,300)
  d=json.loads(raw.read_text()) if raw.exists() else {};actual=d.get('tests',d.get('results',[]));by={str(c.get('id',c.get('name'))):c for c in actual};cases=[{'id':id,'status':by.get(id,{}).get('status','NOT_RUN'),'observed':by.get(id)} for id in item['ids']]
  row={'suite':name,'tier':item['tier'],'counted':True,'expectedCount':len(item['ids']),'cases':cases,'missingIds':sorted(set(item['ids'])-set(by)),'unexpectedIds':sorted(set(by)-set(item['ids'])),'duplicateIds':len(actual)!=len(by),'exitCode':code,'log':log.relative_to(R).as_posix(),'logSha256':h(log),'sourceUnchanged':inv.source_files()==initial}
  row['status']='LOCAL_PASS' if code==0 and not row['missingIds'] and not row['unexpectedIds'] and not row['duplicateIds'] and row['sourceUnchanged'] and all(c['status']=='PASS' for c in cases) else 'FAIL_OR_NOT_RUN'
  if raw.exists():
   d.update(testedSourceFingerprint=fp,testedVersion=version,producedThisRun=True);target=E/(name+'.json');dump(target,d);row.update(result=target.relative_to(R).as_posix(),resultSha256=h(target))
  out['runs'].append(row);save();print(row['status'],name,{s:sum(c['status']==s for c in cases) for s in ['PASS','FAIL','SKIP','NOT_RUN']},flush=True)
 counts=lambda rows:{s:sum(c['status']==s for r in rows for c in r['cases']) for s in ['PASS','FAIL','SKIP','NOT_RUN']}
 out['totals']=counts([r for r in out['runs'] if r.get('counted',True)]);out['supplementalTotals']=counts([r for r in out['runs'] if not r.get('counted',True)]);out['newTotals']=counts([r for r in out['runs'] if r['tier']=='NEW_E21']);out['inheritedTotals']=counts([r for r in out['runs'] if r.get('counted',True) and r['tier']!='NEW_E21']);out['sourceUnchanged']=inv.source_files()==initial;out['status']='LOCAL_PASS_OWNER_REVIEW_PENDING' if out['sourceUnchanged'] and all(r['status']=='LOCAL_PASS' for r in out['runs']) else 'PARTIAL_OR_FAILED';out['finishedAt']=datetime.datetime.now(datetime.timezone.utc).isoformat();out['countingNote']='Suite case IDs; coverage overlap possible. No repetitions, documentation or historical runs counted.'
 expected=json.loads((R/'tests/fixtures/e2-baseline-ids.json').read_text());by={(r['suite'],c['id']):c['status'] for r in out['runs'] for c in r['cases']};mapped=[{**c,'status':by.get((c['suite'],c['id']),'NOT_RUN')} for c in expected['cases']];dump(E/'BASELINE-2941-MAPPING.json',{'expected':2941,'mapped':len(mapped),'cases':mapped,'sourceFingerprint':fp});save();print(json.dumps({k:out[k] for k in ['status','totals','inheritedTotals','newTotals','supplementalTotals','sourceUnchanged','sourceFingerprint']},indent=2),flush=True);return 0 if out['status'].startswith('LOCAL_PASS') else 1
if __name__=='__main__':sys.exit(main())
