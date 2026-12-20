#!/usr/bin/env python3
"""Execute full inherited and new BI regression on the fingerprinted source.
Never counts repetitions, documentation checks or historical results as new cases.
All external services are mocked locally by the existing test harness.
"""
from pathlib import Path
import argparse,datetime,hashlib,importlib.util,json,subprocess,sys,tempfile,shutil
R=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('legacy_runner',R/'tests/run-release.py');legacy=importlib.util.module_from_spec(spec);spec.loader.exec_module(legacy)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--attempt',default='final-1');p.add_argument('--timeout',type=int,default=180);a=p.parse_args();E=R/'evidence/business-integration/final'/a.attempt;E.mkdir(parents=True,exist_ok=False)
 initial=legacy.source_files();fp=legacy.fingerprint(initial);version=json.loads((R/'release.json').read_text())['version'];runs=[]
 out={'version':version,'sourceFingerprint':fp,'sourceFiles':initial,'mode':'LOCAL_SOURCE_MOCKS_AND_CHROMIUM','liveVerified':False,'runs':runs,'startedAt':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 def save():
  out['sourceUnchanged']=legacy.source_files()==initial;out['totals']={k:sum(x.get(k,0) for x in runs) for k in ['passed','failed','skip','notRun','caseCount']};out['status']='LOCAL_PASS' if runs and out['sourceUnchanged'] and all(x['status']=='LOCAL_PASS' for x in runs) else 'PARTIAL_OR_FAILED';(E/'REGRESSION-TEST-RESULTS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 def execute(cmd,name):
  print('EXECUTE',name,flush=True)
  try:
   proc=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=a.timeout*65 if name=='inherited-all' else a.timeout);code=proc.returncode;text=proc.stdout+'\n'+proc.stderr
  except subprocess.TimeoutExpired as ex:code=None;text=str(ex)
  log=E/(name+'.log');log.write_text(text,encoding='utf-8');return code,log
 code,log=execute([sys.executable,'tests/run-release.py','all','--timeout',str(a.timeout)],'inherited-all');validation=R/'evidence/rc3d1/acceptance/validation-all.json'
 if not validation.exists():runs.append({'suite':'inherited-all','status':'BLOCKED','passed':0,'failed':0,'notRun':2505,'skip':0,'caseCount':2505,'log':str(log.relative_to(R))});save();return 2
 data=json.loads(validation.read_text());assert data['sourceFingerprint']==fp,'Inherited source mismatch'
 for row in data['runs']:
  r=dict(row);r['tier']='INHERITED_RC3D1';r['skip']=0;r['notRun']=row.get('other',0)+max(0,(row.get('expectedPreservedCaseCount') or row.get('caseCount',0))-row.get('caseCount',0));r['logSha256']=h(R/row['log'])
  if row.get('result'):
   src=R/row['result'];dest=E/(row['suite']+'.json');shutil.copy2(src,dest);r['result']=dest.relative_to(R).as_posix();r['resultSha256']=h(dest)
  ldest=E/(row['suite']+'.log');shutil.copy2(R/row['log'],ldest);r['log']=ldest.relative_to(R).as_posix();runs.append(r)
 save();jobs=[('a16','evidence/business-integration/a16.json',50,'INHERITED_TECH_FIX'),('a07-deterministic','evidence/business-integration/a07-deterministic.json',7,'INHERITED_TECH_FIX')]
 for name,n in [('bi01',28),('bi02',32),('bi-concurrency',3),('bi03',30),('a17',48),('a17-concurrency',8),('bi04',28),('bi04-concurrency',5),('bi05-regressions',21),('bi05-safety',16),('bi05-ui',26)]:jobs.append((name,'evidence/business-integration/current/'+name+'.json',n,'BI_INHERITED' if name in ['bi01','bi02','bi-concurrency','bi03'] else 'NEW_THIS_RECOVERY'))
 for name,output,n,tier in jobs:
  raw=R/output;raw.unlink(missing_ok=True);code,log=execute(([sys.executable,'tests/'+name+'.py'] if name=='bi05-ui' else ['node','tests/'+name+'.cjs']),name);row={'suite':name,'tier':tier,'expectedCaseCount':n,'exitCode':code,'log':log.relative_to(R).as_posix(),'logSha256':h(log),'passed':0,'failed':0,'skip':0,'notRun':n,'caseCount':n,'status':'BLOCKED' if code is None else 'FAIL'}
  if raw.exists():
   d=json.loads(raw.read_text());cases=d.get('results',d.get('tests',[]));ids=[x.get('id',x.get('name')) for x in cases];row.update(passed=sum(x['status']=='PASS' for x in cases),failed=sum(x['status']=='FAIL' for x in cases),notRun=sum(x['status'] not in ['PASS','FAIL','SKIP'] for x in cases),skip=sum(x['status']=='SKIP' for x in cases),caseCount=len(cases));row['status']='LOCAL_PASS' if code==0 and len(cases)==n and len(set(ids))==n and not row['failed'] and not row['skip'] and not row['notRun'] else 'FAIL';d.update(testedSourceFingerprint=fp,testedVersion=version,producedThisRun=True);dest=E/(name+'.json');dest.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');row.update(result=dest.relative_to(R).as_posix(),resultSha256=h(dest))
  runs.append(row);save();print(row['status'],name,row['passed'],row['failed'],flush=True)
 with tempfile.TemporaryDirectory(prefix='ct-bi-archive-') as td:
  public=Path(td)/'ban-dang';shutil.copytree(R/'ban-dang',public);code,log=execute([sys.executable,'tests/archive_smoke.py',str(public),'--report',str(E/'archive-smoke-raw.json')],'archive-smoke');raw=E/'archive-smoke-raw.json';row={'suite':'archive-smoke','tier':'INHERITED_RC3D1','exitCode':code,'expectedCaseCount':8,'log':log.relative_to(R).as_posix(),'logSha256':h(log),'status':'BLOCKED','passed':0,'failed':0,'skip':0,'notRun':8,'caseCount':8}
  if raw.exists():
   d=json.loads(raw.read_text());cases=d.get('tests',d.get('results',[]));row.update(passed=sum(x['status']=='PASS' for x in cases),failed=sum(x['status']=='FAIL' for x in cases),notRun=sum(x['status'] not in ['PASS','FAIL'] for x in cases),caseCount=len(cases));row['status']='LOCAL_PASS' if code==0 and row['passed']==8 and row['failed']==0 else 'FAIL';d.update(testedSourceFingerprint=fp,testedVersion=version,producedThisRun=True);raw.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');row.update(result=raw.relative_to(R).as_posix(),resultSha256=h(raw))
  runs.append(row)
 out['expectedCaseCount']=2815;out['finishedAt']=datetime.datetime.now(datetime.timezone.utc).isoformat();out['countingNote']='No repeated workers, document/package checks or prior reports added. Suites can overlap.';save();print(json.dumps({'status':out['status'],'totals':out['totals'],'sourceFingerprint':fp},indent=2),flush=True);return 0 if out['status']=='LOCAL_PASS' else 1
if __name__=='__main__':sys.exit(main())
