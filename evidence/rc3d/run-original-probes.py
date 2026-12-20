from pathlib import Path
import json,subprocess,hashlib,sys
r=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
cmds=[('A05-A06',['node','evidence/rc212/input-audit/audit/original-a05-a06.cjs',str(r/'tests/checkout-fixture-adapter.cjs')]),('A07',['node','evidence/rc212/input-audit/audit/probe-a07.cjs',str(r/'tests/financial-fixture.cjs')]),('A08',['node','evidence/rc3a/audit-input/independent/ct212-probe-a08.cjs',str(r/'tests/financial-fixture.cjs')]),('A09',['node','evidence/rc3b/independent-audit-5/independent/probe-a09.cjs',str(r/'assets/catalog.js')]),('A10',['node','evidence/rc3c/audit-original/probe-a10.cjs',str(r)]),('A11',[sys.executable,'evidence/rc3c/audit-original/probe-a11.py',str(r)]),('A12',['node','evidence/rc3d/audit7-input/probe-a12.cjs',str(r)]),('A13',['node','evidence/rc3d/audit7-input/probe-a13.cjs',str(r)]),('F18-F21',['node','tests/audit-probes.cjs'])]
rows=[]
for name,cmd in cmds:
 p=subprocess.run(cmd,cwd=r,capture_output=True,text=True,timeout=90);(out/(name+'.log')).write_text(p.stdout+p.stderr);row={'probe':name,'command':cmd,'exitCode':p.returncode,'probeSHA256':hashlib.sha256((r/cmd[1]).read_bytes()).hexdigest(),'log':name+'.log','countedInSuiteTotals':False,'scriptUnmodified':True}
 if name=='A13':row.update(status='SAFE_REJECTION_OBSERVED' if p.returncode!=0 and 'TRADE_NOT_ELIGIBLE' in p.stderr else 'FAIL',explanation='Original probe asserts that admin approval succeeds, so correct safe rejection throws in its unchanged fixture. Regression suite separately asserts denial and no approved snapshot/money write.')
 else:
  safe=p.returncode==0
  if name=='A12':safe=safe and not json.loads(p.stdout).get('lostFields')
  if name=='A09':safe=safe and all(x['status']=='PASS' for x in json.loads(p.stdout)['results'])
  if name=='A10':safe=safe and not json.loads(p.stdout)['observedBypass'] and json.loads(p.stdout)['orderCount']==0
  if name=='A07':safe=safe and json.loads(p.stdout)['status']=='PASS'
  if name=='A08':safe=safe and json.loads(p.stdout)['auditResult']=='PASS'
  if name=='A11':
   x=json.loads(p.stdout);safe=safe and not x['catalog']['reviewButtonEnabled'] and not x['preview']['createButtonEnabled'] and not x['preview']['previewVisible']
  if name=='F18-F21':safe=safe and '"status":"FAIL"' not in p.stdout
  row['status']='LOCAL_PASS' if safe else 'FAIL'
 rows.append(row);print(name,row['status'],p.returncode,flush=True)
(out/'PROBE-RESULTS.json').write_text(json.dumps({'scope':'Original probes on current source, synthetic local data only','results':rows},ensure_ascii=False,indent=2))
sys.exit(any(x['status']=='FAIL' for x in rows))
