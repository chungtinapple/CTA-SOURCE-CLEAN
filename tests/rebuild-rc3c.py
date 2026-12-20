"""Source/build/backup/checkpoint invariants. All edits are disposable test copies."""
from pathlib import Path
import csv,hashlib,importlib.util,json,shutil,subprocess,sys,tempfile,zipfile
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3c';E.mkdir(exist_ok=True,parents=True);results=[]
def mark(i,v,d=None):results.append({'id':i,'status':'PASS' if v else 'FAIL','detail':d});print(results[-1]['status'],i,flush=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hashes(p):return{f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
from _nv04_approved_preservation import approved_preservation
preserved=approved_preservation(R);spec=importlib.util.spec_from_file_location('checkpoint',R/'tools/checkpoint.py');cp=importlib.util.module_from_spec(spec);spec.loader.exec_module(cp)
mark('RC3C-BUILD-protected-187-and-181-images',len(preserved['files'])==187 and sum(n.startswith('images/') for n in preserved['files'])==181 and all(sha(R/n)==h for n,h in preserved['files'].items()))
mark('RC3C-BUILD-pure-formulas-byte-identical',all(sha(R/n)==h for n,h in preserved['formulas'].items()))
with tempfile.TemporaryDirectory(prefix='ct-rc3c-build-')as td:
 c=Path(td)/'source';shutil.copytree(R,c,ignore=shutil.ignore_patterns('evidence','ban-dang','__pycache__','.ban-dang-*','.git'))
 def run(name,*args):
  r=subprocess.run([sys.executable,str(c/name),*args],cwd=c,capture_output=True,text=True,timeout=60)
  if r.returncode:raise RuntimeError(name+': '+r.stdout+'\n'+r.stderr)
  return r.stdout
 def design():return all(x in (c/'dinh-gia.html').read_text() for x in ['tradein.css','ct-trade-disclaimer','aria-current','ct-trade-handoff']) and 'thu-cu-doi-moi.html' in (c/'index.html').read_text() and 'dinh-gia.html#sec-wizard-dinh-gia' in (c/'thu-cu-doi-moi.html').read_text() and (c/'integrations/TradeIn.gs').is_file()
 run('tools/dung-trang.py');run('tools/build-rc2.py');first=hashes(c/'ban-dang');m=json.loads((c/'ban-dang/BUILD-MANIFEST.json').read_text())
 mark('RC3C-BUILD-shared-wizard-and-portal-sources-survive',design() and 'recoverTrade' in (c/'integrations/Portal.html').read_text())
 mark('RC3C-BUILD-new-css-in-public',any(n.endswith('tradein.css') for n in first))
 mark('RC3C-BUILD-manifest-after-finalization',set(first)==set(m['files'])|{'BUILD-MANIFEST.json'} and all(first[n]==h for n,h in m['files'].items()))
 run('tools/dung-trang.py');run('tools/build-rc2.py');mark('RC3C-BUILD-reproducible',first==hashes(c/'ban-dang'))
 mark('RC3C-BUILD-only-official-public-no-private',not any(set(Path(n).parts)&{'integrations','tests','quan-ly','evidence','docs','.git'} or n.endswith(('.csv','.gs','.py','.zip','.cjs')) for n in first))
 cfg=json.loads((c/'thong-tin.json').read_text());mark('RC3C-BUILD-all-live-flags-off',not any(cfg['features'].values()) and not json.loads((c/'release.json').read_text())['commercialActivation'])
 for d in ['.ban-dang-failed-test','nested/.ban-dang-leftover','__pycache__','tests/__pycache__']:(c/d).mkdir(parents=True,exist_ok=True);(c/d/'PRIVATE-TEST.tmp').write_text('LOCAL STAGING SENTINEL')
 full=Path(td)/'full.zip';x=cp.pack(c,full);out=Path(td)/'extracted';v=cp.verify(full,out)
 mark('RC3C-BUILD-checkpoint-roundtrip-crc-hash',x['crc']=='VERIFIED' and v['manifest']=='VERIFIED')
 with zipfile.ZipFile(full)as z:mark('RC3C-BUILD-no-staging-or-cache-members',not any('.ban-dang-' in n or '__pycache__' in n or 'PRIVATE-TEST' in n for n in z.namelist()))
 restored=out/'CHUNG-TIN-APPLE-2.0';r=subprocess.run([sys.executable,str(restored/'tools/build-rc2.py')],cwd=restored,capture_output=True,text=True);mark('RC3C-BUILD-extracted-source-rebuild-identical',r.returncode==0 and first==hashes(restored/'ban-dang'))
 t=cp.pack(c,Path(td)/'tests.zip','tests');mark('RC3C-BUILD-tests-package-manifest',t['manifest']=='VERIFIED')
 file=c/'quan-ly/may-ban.csv'
 with file.open(encoding='utf-8-sig',newline='')as f:r=csv.DictReader(f);cols=r.fieldnames;rows=list(r)
 old=json.loads((c/'gia.json').read_text())['catalog'][rows[0]['id']]['price'];rows[0]['gia_ban']=str(old+100000)
 with file.open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
 run('tools/cap-nhat-gia.py','ap-dung','--yes');snap=sorted((c/'quan-ly/sao-luu').glob('SNAP-*.zip'))[0];run('tools/dung-trang.py');run('tools/build-rc2.py');mark('RC3C-BUILD-price-update-retains-trade-interface',design() and json.loads((c/'gia.json').read_text())['catalog'][rows[0]['id']]['price']==old+100000)
 run('tools/cap-nhat-gia.py','khoi-phuc','--ban',str(snap),'--yes');run('tools/dung-trang.py');run('tools/build-rc2.py');mark('RC3C-BUILD-restore-price-retains-trade-interface',design() and json.loads((c/'gia.json').read_text())['catalog'][rows[0]['id']]['price']==old)
mark('RC3C-BUILD-original-source-data-unmodified',all(sha(R/n)==h for n,h in preserved['files'].items()))
out={'suite':'rebuild-rc3c','mode':'DISPOSABLE_COPIES_AND_INDEPENDENT_EXTRACTION','liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results};(E/'rebuild-rc3c.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['passed'],'PASS',out['failed'],'FAIL');sys.exit(bool(out['failed']))
