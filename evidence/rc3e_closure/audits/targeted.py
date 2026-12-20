from pathlib import Path
import subprocess,sys,hashlib,json,importlib.util
R=Path('./sample-source/ct_closure_target/CHUNG-TIN-APPLE-2.0'); E=Path('./sample-source/ct_closure_runs/targeted'); E.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('inv',R/'tests/run-release.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv);initial=inv.source_files();fp=inv.fingerprint(initial)
rows=[];jobs=[('E2.2','rc3e22-contrast','evidence/rc3e22/final/RESULTS.json'),('E3','rc3e3-shopping','evidence/rc3e3/local/TEST-RESULTS.json'),('A20','rc3e31-a20','evidence/rc3e31/A20-TEST-RESULTS.json'),('E4','rc3e4-aftercare','evidence/rc3e4/local/TEST-RESULTS.json'),('E5','rc3e5-final','evidence/rc3e5/local/E5-TEST-RESULTS.json')]
for name,script,raw in jobs:
 p=R/raw;p.unlink(missing_ok=True);log=E/(name+'.log');print('RUN',name,flush=True)
 with log.open('w') as f:
  try:code=subprocess.run([sys.executable,'tests/'+script+'.py'],cwd=R,stdout=f,stderr=subprocess.STDOUT,timeout=300).returncode
  except subprocess.TimeoutExpired:code=None;f.write('\nTIMEOUT\n')
 d=json.loads(p.read_text()) if p.exists() else {};cases=d.get('cases',d.get('tests',d.get('results',[])));out=E/(name+'.json');out.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
 row={'suite':name,'script':script,'exitCode':code,'cases':cases,'totals':{s:sum(c.get('status')==s for c in cases) for s in ['PASS','FAIL','SKIP','NOT_RUN']},'sourceFingerprint':fp,'sourceUnchanged':inv.source_files()==initial,'resultSha256':hashlib.sha256(out.read_bytes()).hexdigest(),'logSha256':hashlib.sha256(log.read_bytes()).hexdigest()};rows.append(row);print(name,row['totals'],code,flush=True);(E/'REPORT.json').write_text(json.dumps({'sourceFingerprint':fp,'sourceFiles':initial,'runs':rows},ensure_ascii=False,indent=2)+'\n')
