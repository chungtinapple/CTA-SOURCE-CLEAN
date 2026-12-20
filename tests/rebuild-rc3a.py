"""RC3-A publication regression. All CSV/product/image edits are isolated test copies.
The delivered prices, timestamps, formulas and source pictures are never changed.
"""
from pathlib import Path
import csv,hashlib,json,re,shutil,subprocess,sys,tempfile
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3a';E.mkdir(parents=True,exist_ok=True);results=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hashes(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
def mark(id,value):
 results.append(dict(id=id,status='PASS' if value else 'FAIL'));print(results[-1]['status'],id,flush=True)
# The fixed 187-file contract remains exact; added owner assets are also tracked.
from _nv04_approved_preservation import approved_preservation
protected_baseline=approved_preservation(R)['files']
protected=sorted(protected_baseline)
assert len(protected)==187 and all(sha(R/n)==h for n,h in protected_baseline.items())
extra_images={p.relative_to(R).as_posix():sha(p) for p in (R/'images').rglob('*') if p.is_file() and p.relative_to(R).as_posix() not in protected_baseline}
def added_images_intact(root):return all((root/n).is_file() and sha(root/n)==h for n,h in extra_images.items())
original={n:sha(R/n) for n in protected};design=['assets/premium.css','assets/premium.js','tools/premium.py','assets/catalog.js','assets/rc3a.css','assets/navigation.js','tools/mau/home-header.mau.html','tools/mau/home-hero.mau.html','tools/mau/home-catalog.mau.html'];design+=['tools/bplus.py','tools/mau/bplus/home.html','tools/mau/bplus/catalog.html','tools/mau/bplus/product.html','assets/bplus.js','assets/bplus-boot.js','assets/bplus.css','assets/model-reference.json']
designHash={n:sha(R/n) for n in design};version=json.loads((R/'release.json').read_text())['version']
mark('RC3A-BUILD01-187-protected-files',len(protected)==187)
with tempfile.TemporaryDirectory(prefix='ct-rc3a-publication-') as tmp:
 c=Path(tmp)/'source';shutil.copytree(R,c,ignore=shutil.ignore_patterns('evidence','ban-dang','__pycache__','.git','*.pyc'))
 def run(file,*args):
  r=subprocess.run([sys.executable,str(c/file),*args],cwd=c,capture_output=True,text=True,timeout=45)
  if r.returncode:raise RuntimeError(file+': '+r.stdout+'\n'+r.stderr)
  return r.stdout
 def load(n):return json.loads((c/n).read_text())
 def intact():
  return (designHash=={n:sha(c/n) for n in design}
   and all(x in (c/'dinh-gia.html').read_text() for x in ['rc3a-brand','ct-catalog','ct-filter-model','CTCatalog.select'])
   and all(x in (c/'index.html').read_text() for x in ['site-header','ct-bplus','data-page="home"','ct-hero-polished-desktop','thu-cu-doi-moi.html'])
   and 'dinh-gia.html#sec-wizard-dinh-gia' in (c/'thu-cu-doi-moi.html').read_text()
   and all(x in (c/'iphone.html').read_text() for x in ['product-grid','data-page="catalog"','assets/bplus.js'])
   and all((c/m['detailPath']).is_file() and ('data-model-id="'+m['id']+'"') in (c/m['detailPath']).read_text()
           for m in load('assets/model-reference.json')['models']))
 # Generated fragment can be recovered from its template; no manual public edit.
 p=c/'index.html';before_page=p.read_text()
 changed_page,count=re.subn(r'<header class="site-header">.*?</header>','<header class="site-header">LOCAL CORRUPTED GENERATED HEADER</header>',before_page,count=1,flags=re.S)
 assert count==1 and changed_page!=before_page, 'corruption fixture must actually alter the delivered header'
 p.write_text(changed_page)
 run('tools/dung-trang.py')
 mark('RC3A-BUILD02-header-recovers-from-template','LOCAL CORRUPTED' not in p.read_text() and intact())
 mark('RC3A-BUILD03-version-preserved',load('release.json')['version']==version and load('release.json')['branch']=='AI-PRO-INDEPENDENT')
 mark('RC3A-BUILD04-no-op-does-not-renew-prices-or-images',original=={n:sha(c/n) for n in protected} and added_images_intact(c))
 cfg=load('thong-tin.json');mark('RC3A-BUILD05-live-gates-off',not any(cfg['features'].values()) and cfg['bank']['account']=='00000000000' and cfg['bank']['holder']=='CTA DEMO ONLY')
 run('tools/dung-trang.py');run('tools/build-rc2.py');m=load('ban-dang/BUILD-MANIFEST.json');first=hashes(c/'ban-dang')
 mark('RC3A-BUILD06-final-public-manifest',all(first.get(n)==h for n,h in m['files'].items()) and set(first)==set(m['files'])|{'BUILD-MANIFEST.json'})
 mark('RC3A-BUILD07-no-private-code-in-public',not any(set(Path(n).parts)&{'integrations','tests','docs','quan-ly','evidence','.git'} or n.endswith(('.gs','.py','.cjs','.csv','.zip')) for n in first))
 run('tools/dung-trang.py');run('tools/build-rc2.py');mark('RC3A-BUILD08-deterministic-public',first==hashes(c/'ban-dang'))
 file=c/'quan-ly/may-ban.csv'
 with file.open(encoding='utf-8-sig',newline='') as f:reader=csv.DictReader(f);cols=reader.fieldnames;rows=list(reader)
 def write():
  with file.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
 pid=rows[0]['id'];old=load('gia.json')['catalog'][pid]['price'];rows[0]['gia_ban']=str(old+100000);write();before=sha(c/'gia.json');run('tools/cap-nhat-gia.py','ap-dung','--thu')
 mark('RC3A-BUILD09-preview-does-not-write-price',sha(c/'gia.json')==before)
 run('tools/cap-nhat-gia.py','ap-dung','--yes');snap=sorted((c/'quan-ly/sao-luu').glob('SNAP-*.zip'))[0];run('tools/dung-trang.py');run('tools/build-rc2.py')
 mark('RC3A-BUILD10-test-price-propagates',load('ban-dang/gia.json')['catalog'][pid]['price']==old+100000)
 mark('RC3A-BUILD11-design-survives-price-update',intact())
 # Synthetic listing and photo only in this temporary source.
 added=dict(rows[0]);added.update(id='local_rc3a_test',ten='iPhone 15 Plus 512GB (LOCAL TEST)',gia_ban='19000000');rows.append(added);write()
 shutil.copy2(next((c/'images/products').glob('*.webp')),c/'images/products/local_rc3a_test.webp');run('tools/cap-nhat-gia.py','ap-dung','--yes');run('tools/dung-trang.py');run('tools/build-rc2.py')
 mark('RC3A-BUILD12-added-listing-photo-and-design',intact() and (c/'ban-dang/may/local_rc3a_test.html').is_file() and (c/'ban-dang/images/products/local_rc3a_test.webp').is_file())
 rows[-1]['con_hang']='khong';write();run('tools/cap-nhat-gia.py','ap-dung','--yes');run('tools/dung-trang.py');run('tools/build-rc2.py')
 mark('RC3A-BUILD13-unavailable-price-not-authorized',load('ban-dang/gia.json')['catalog']['local_rc3a_test']['available'] is False and intact())
 rows.pop();write();run('tools/cap-nhat-gia.py','ap-dung','--yes');run('tools/dung-trang.py');run('tools/build-rc2.py')
 mark('RC3A-BUILD14-removed-listing-no-stale-page',not (c/'ban-dang/may/local_rc3a_test.html').exists() and 'local_rc3a_test' not in load('ban-dang/gia.json')['catalog'] and intact())
 run('tools/cap-nhat-gia.py','khoi-phuc','--ban',str(snap),'--yes');run('tools/dung-trang.py');run('tools/build-rc2.py')
 mark('RC3A-BUILD15-recovery-restores-price-and-design',load('gia.json')['catalog'][pid]['price']==old and intact() and load('release.json')['version']==version)
mark('RC3A-BUILD16-delivered-source-never-modified',original=={n:sha(R/n) for n in protected} and added_images_intact(R) and designHash=={n:sha(R/n) for n in design})
out=dict(suite='rebuild-rc3a',version=version,mode='LOCAL_TEMPORARY_SOURCE_COPIES',liveVerified=False,passed=sum(x['status']=='PASS' for x in results),failed=sum(x['status']=='FAIL' for x in results),results=results,protectedFiles=len(protected))
(E/'rebuild-rc3a.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));sys.exit(bool(out['failed']))
