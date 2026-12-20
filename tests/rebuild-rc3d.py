"""RC3-D source integrity and deterministic public rebuild, no live publication."""
from pathlib import Path
import hashlib,importlib.util,json,shutil,subprocess,sys,tempfile,zipfile
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3d';results=[]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hashes(p):return {f.relative_to(p).as_posix():h(f) for f in p.rglob('*') if f.is_file()}
def mark(i,v,d=None):results.append({'id':i,'status':'PASS' if v else 'FAIL','detail':d});print(results[-1]['status'],i)
from _nv04_approved_preservation import approved_preservation
preserved=approved_preservation(R);spec=importlib.util.spec_from_file_location('cp',R/'tools/checkpoint.py');cp=importlib.util.module_from_spec(spec);spec.loader.exec_module(cp)
mark('D-BUILD-protected-187',len(preserved['files'])==187 and all(h(R/k)==v for k,v in preserved['files'].items()))
mark('D-BUILD-original-181-images',sum(k.startswith('images/') for k in preserved['files'])==181)
mark('D-BUILD-formulas-byte-identical',all(h(R/k)==v for k,v in preserved['formulas'].items()))
mark('D-BUILD-new-modules-in-source',all((R/'integrations'/p).exists() for p in ['UnitMedia.gs','Aftercare.gs','TradeIn.gs']))
with tempfile.TemporaryDirectory(prefix='ct-rc3d-build-') as td:
 c=Path(td)/'source';shutil.copytree(R,c,ignore=shutil.ignore_patterns('evidence','ban-dang','__pycache__','.ban-dang-*','.git'))
 def build():
  for tool in ['dung-trang.py','build-rc2.py']:
   q=subprocess.run([sys.executable,str(c/'tools'/tool)],cwd=c,capture_output=True,text=True,timeout=60)
   if q.returncode:raise RuntimeError(q.stdout+'\n'+q.stderr)
 build();first=hashes(c/'ban-dang');m=json.loads((c/'ban-dang/BUILD-MANIFEST.json').read_text())
 mark('D-BUILD-media-display-source-retained','loadActualPhotos' in (c/'assets/product-detail.js').read_text() and 'loadActualPhotos' in (c/'ban-dang/assets/product-detail.js').read_text())
 mark('D-BUILD-htmlservice-forms-source-retained',all(t in (c/'integrations/Admin.html').read_text() for t in ['media-manage','inspect-form','support.reply']) and 'recoverAftercare' in (c/'integrations/Portal.html').read_text())
 mark('D-BUILD-manifest-matches-final-public',set(first)==set(m['files'])|{'BUILD-MANIFEST.json'} and all(first[k]==v for k,v in m['files'].items()))
 build();mark('D-BUILD-identical-second-build',first==hashes(c/'ban-dang'))
 mark('D-BUILD-no-private-original-QR-or-test-images',not any('owner-techcombank' in k or 'rc3d-local' in k or set(Path(k).parts)&{'integrations','evidence','tests','quan-ly','docs'} for k in first))
 mark('D-BUILD-live-flags-off',not any(json.loads((c/'thong-tin.json').read_text())['features'].values()) and not json.loads((c/'release.json').read_text())['commercialActivation'])
 z=Path(td)/'source.zip';cp.pack(c,z);out=Path(td)/'roundtrip';v=cp.verify(z,out);mark('D-BUILD-roundtrip-crc-manifest',v['crc']=='VERIFIED' and v['manifest']=='VERIFIED')
 restored=out/'CHUNG-TIN-APPLE-2.0';q=subprocess.run([sys.executable,str(restored/'tools/build-rc2.py')],cwd=restored,capture_output=True,text=True,timeout=60);mark('D-BUILD-extracted-source-reproduces-public',q.returncode==0 and hashes(restored/'ban-dang')==first)
 testzip=Path(td)/'tests.zip';cp.pack(c,testzip,'tests')
 with zipfile.ZipFile(testzip) as z:mark('D-BUILD-test-zip-retains-new-test-scripts',all(any(n.endswith('/tests/'+k) for n in z.namelist()) for k in ['audit7-rc3d.cjs','media-aftercare-rc3d.cjs','concurrency-rc3d.cjs','rc3d-ui.py','media-product-rc3d.py','qr-rc3d.py']))
mark('D-BUILD-source-protected-after-copy-tests',all(h(R/k)==v for k,v in preserved['files'].items()))
out={'suite':'rebuild-rc3d','mode':'DISPOSABLE_COPY_REBUILD_INDEPENDENT_EXTRACTION','passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results};(E/'rebuild-rc3d.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));sys.exit(bool(out['failed']))
