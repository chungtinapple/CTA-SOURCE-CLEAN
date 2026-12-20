"""RC3-B product template rebuilds from official source, not a hand-edited public page.
CSV/photo edits below occur only in a disposable copy, never the delivered business data.
"""
from pathlib import Path
import csv,hashlib,json,re,shutil,subprocess,sys,tempfile
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3b';E.mkdir(parents=True,exist_ok=True);results=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def mark(i,v,detail=None):
 results.append({'id':i,'status':'PASS' if v else 'FAIL','detail':detail});print(results[-1]['status'],i,flush=True)
def hashes(p):return {f.relative_to(p).as_posix():sha(f) for f in p.rglob('*') if f.is_file()}
# The fixed 187-file contract remains exact; added owner assets are also tracked.
from _nv04_approved_preservation import approved_preservation
protected_baseline=approved_preservation(R)['files']
protected=sorted(protected_baseline)
assert len(protected)==187 and all(sha(R/n)==h for n,h in protected_baseline.items())
extra_images={p.relative_to(R).as_posix():sha(p) for p in (R/'images').rglob('*') if p.is_file() and p.relative_to(R).as_posix() not in protected_baseline}
def added_images_intact(root):return all((root/n).is_file() and sha(root/n)==h for n,h in extra_images.items())
original={n:sha(R/n) for n in protected};design=['assets/premium.css','assets/premium.js','tools/premium.py','tools/product_detail.py','assets/product-detail.css','assets/product-detail.js','assets/catalog.js'];design_hash={n:sha(R/n) for n in design};version=json.loads((R/'release.json').read_text())['version']
with tempfile.TemporaryDirectory(prefix='ct-rc3b-template-') as tmp:
 c=Path(tmp)/'source';shutil.copytree(R,c,ignore=shutil.ignore_patterns('evidence','ban-dang','__pycache__','.git','*.pyc'))
 def run(file,*args):
  t=subprocess.run([sys.executable,str(c/file),*args],cwd=c,capture_output=True,text=True,timeout=45)
  if t.returncode:raise RuntimeError(file+': '+t.stdout+'\n'+t.stderr)
 def load(n):return json.loads((c/n).read_text())
 def data(pid):return json.loads(re.search(r'<script id="product-detail-data" type="application/json">(.*?)</script>',(c/'may'/f'{pid}.html').read_text(),re.S)[1])
 def intact():return all(sha(c/n)==h for n,h in design_hash.items())
 page=c/'may/up_15pm_256.html';page.write_text('LOCAL INTENTIONALLY CORRUPTED GENERATED PAGE')
 run('tools/dung-trang.py');mark('RC3B-BUILD01-generated-page-restored',all(t in page.read_text() for t in ['detail-unit','detail-variant','detail-main-image','detail-buy','product-detail.js','product-detail.css']))
 mark('RC3B-BUILD02-187-original-data-unchanged',original=={n:sha(c/n) for n in protected} and added_images_intact(c) and len(protected)==187)
 listings=load('products.json')['products'];mark('RC3B-BUILD03-every-listing-uses-shared-template',all(data(p['id'])['product']['id']==p['id'] for p in listings))
 mark('RC3B-BUILD04-only-existing-variants-and-images',all(all(v['id'] in {x['id'] for x in listings} for v in data(p['id'])['variants']) and all((c/x['src']).is_file() for x in data(p['id'])['gallery']) for p in listings))
 run('tools/build-rc2.py');first=hashes(c/'ban-dang');m=load('ban-dang/BUILD-MANIFEST.json');mark('RC3B-BUILD05-manifest-after-final-resources',all(first[n]==h for n,h in m['files'].items()) and set(first)==set(m['files'])|{'BUILD-MANIFEST.json'})
 run('tools/dung-trang.py');run('tools/build-rc2.py');mark('RC3B-BUILD06-reproducible-public',first==hashes(c/'ban-dang'))
 mark('RC3B-BUILD07-no-private-files',not any(set(Path(n).parts)&{'integrations','tests','docs','quan-ly','evidence','.git'} or n.endswith(('.gs','.py','.cjs','.csv','.zip')) for n in first))
 file=c/'quan-ly/may-ban.csv'
 with file.open(encoding='utf-8-sig',newline='') as f:reader=csv.DictReader(f);cols=reader.fieldnames;rows=list(reader)
 def write():
  with file.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
 pid=rows[0]['id'];old=load('gia.json')['catalog'][pid]['price'];rows[0]['gia_ban']=str(old+100000);write();run('tools/cap-nhat-gia.py','ap-dung','--yes');snap=sorted((c/'quan-ly/sao-luu').glob('SNAP-*.zip'))[0];run('tools/dung-trang.py');run('tools/build-rc2.py')
 mark('RC3B-BUILD08-updated-price-in-template-not-hardcoded',data(pid)['price']==old+100000 and intact())
 add=dict(rows[0]);add.update(id='local_rc3b_test',ten='iPhone 15 Pro Max 512GB (LOCAL TEST)',gia_ban='19000000');rows.append(add);write();shutil.copy2(next((c/'images/products').glob('*.webp')),c/'images/products/local_rc3b_test.webp');run('tools/cap-nhat-gia.py','ap-dung','--yes');run('tools/dung-trang.py');run('tools/build-rc2.py')
 mark('RC3B-BUILD09-added-variant-and-photo-appear',any(v['id']=='local_rc3b_test' and v['storage']=='512GB' for v in data('up_15pm_256')['variants']) and data('local_rc3b_test')['gallery'][0]['src']=='images/products/local_rc3b_test.webp' and intact())
 rows[-1]['con_hang']='khong';write();run('tools/cap-nhat-gia.py','ap-dung','--yes');run('tools/dung-trang.py');mark('RC3B-BUILD10-unavailable-not-sold-as-ready',data('local_rc3b_test')['available'] is False and 'Chưa xác minh chiếc sẵn bán' in (c/'may/local_rc3b_test.html').read_text())
 rows.pop();write();run('tools/cap-nhat-gia.py','ap-dung','--yes');run('tools/dung-trang.py');run('tools/build-rc2.py');mark('RC3B-BUILD11-removal-cleans-page-and-variant',not (c/'ban-dang/may/local_rc3b_test.html').exists() and not any(v['id']=='local_rc3b_test' for v in data('up_15pm_256')['variants']))
 run('tools/cap-nhat-gia.py','khoi-phuc','--ban',str(snap),'--yes');run('tools/dung-trang.py');run('tools/build-rc2.py');mark('RC3B-BUILD12-recovery-restores-price-and-preserves-template',data(pid)['price']==old and intact() and load('release.json')['version']==version)
mark('RC3B-BUILD13-delivered-source-unchanged',original=={n:sha(R/n) for n in protected} and added_images_intact(R) and design_hash=={n:sha(R/n) for n in design})
out={'suite':'rebuild-rc3b','version':version,'mode':'LOCAL_DISPOSABLE_SOURCE_COPIES','liveVerified':False,'results':results,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results)}
(E/'rebuild-rc3b.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));sys.exit(bool(out['failed']))
