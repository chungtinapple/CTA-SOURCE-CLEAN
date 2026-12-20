import pathlib,sys,subprocess,json,hashlib,importlib.util,datetime,shutil,collections
R=pathlib.Path('./sample-source/ct_complete_runs_v2/targeted'); E=R.parent/'targeted-new'; E.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('inv',R/'tests/run-release.py'); inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv)
initial=inv.source_files();fp=inv.fingerprint(initial); old=json.loads((R/'evidence/rc3e_polished/regression/TARGETED-519-REPORT.json').read_text());
raw=[('E2.2','rc3e22-contrast.py','evidence/rc3e22/final/RESULTS.json'),('E3','rc3e3-shopping.py','evidence/rc3e3/local/TEST-RESULTS.json'),('A20','rc3e31-a20.py','evidence/rc3e31/A20-TEST-RESULTS.json'),('E4','rc3e4-aftercare.py','evidence/rc3e4/local/TEST-RESULTS.json'),('E5','rc3e5-final.py','evidence/rc3e5/local/E5-TEST-RESULTS.json')]
out={'sourceFingerprint':fp,'sourceFiles':initial,'runs':[],'status':'RUNNING'}
for n,script,rawpath in raw:
 p=R/rawpath;p.unlink(missing_ok=True);log=E/(n+'.log'); print('RUN',n,flush=True)
 with log.open('w') as stream:
  try:code=subprocess.run([sys.executable,'tests/'+script],cwd=R,stdout=stream,stderr=subprocess.STDOUT,timeout=420).returncode
  except subprocess.TimeoutExpired:code=None;stream.write('\nSUITE_TIMEOUT\n')
 data=json.loads(p.read_text()) if p.exists() else {}; cases=data.get('cases',data.get('tests',data.get('results',[])))
 ids=next(x['ids'] for x in old['runs'] if x['suite']==n); by={str(x.get('id',x.get('name'))):x for x in cases}; rows=[{'id':id,'status':by.get(id,{}).get('status','NOT_RUN'),'observed':by.get(id)} for id in ids]
 result=E/(n+'.json');
 if p.exists():shutil.copy2(p,result)
 h=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
 totals={s:sum(c['status']==s for c in rows) for s in ['PASS','FAIL','SKIP','NOT_RUN']}; unchanged=inv.source_files()==initial
 row={'suite':n,'command':[sys.executable,'tests/'+script],'sourceFingerprint':fp,'sourceUnchanged':unchanged,'exitCode':code,'cases':rows,'totals':totals,'missingIds':sorted(set(ids)-set(by)),'unexpectedIds':sorted(set(by)-set(ids)),'duplicateIds':len(cases)!=len(by),'log':log.name,'logSha256':h(log),'result':result.name if result.exists() else None,'resultSha256':h(result) if result.exists() else None}
 row['status']='LOCAL_PASS_WITH_KNOWN_NOT_RUN' if code==0 and unchanged and not row['missingIds'] and not row['unexpectedIds'] and not row['duplicateIds'] and totals['FAIL']==totals['SKIP']==0 else 'PARTIAL_OR_FAILED'
 out['runs'].append(row);(E/'REPORT.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(n,row['status'],totals,flush=True)
out['sourceUnchanged']=inv.source_files()==initial;out['status']='COMPLETE' if all(x['status'].startswith('LOCAL_PASS') for x in out['runs']) and out['sourceUnchanged'] else 'PARTIAL_OR_FAILED';(E/'REPORT.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
