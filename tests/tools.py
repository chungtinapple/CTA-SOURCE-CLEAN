#!/usr/bin/env python3
"""Run modifications on a temporary source copy. Never touches uploaded original or Google."""
from pathlib import Path
import sys,importlib.util,tempfile,shutil,csv,io,json,subprocess,hashlib
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'tools'))
spec=importlib.util.spec_from_file_location('prices',R/'tools/cap-nhat-gia.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
results=[]
def test(n,f):
 try:f();results.append(dict(name=n,status='PASS'));print('PASS',n,flush=True)
 except Exception as e:results.append(dict(name=n,status='FAIL',error=str(e)));print('FAIL',n,e,flush=True)
def reject(x):
 try:m.parse_price(x,'TEST dòng 2 giá_ban');raise AssertionError('accepted invalid '+x)
 except ValueError:pass
for v in ['0','0tr','101tr','-1','foo','299999','100000001','1,2,3']:test('Giá không hợp lệ '+v,lambda v=v:reject(v))
for v,num in [('10,1tr',10100000),('10tr1',10100000),('21.200.000',21200000),('300000',300000),('100tr',100000000)]:test('Giá hợp lệ '+v,lambda v=v,num=num:exec('assert m.parse_price(v,"TEST")==num',globals(),locals()))
with tempfile.TemporaryDirectory(prefix='ct-tools-test-') as temp:
 r=Path(temp)/'source';shutil.copytree(R,r,ignore=shutil.ignore_patterns('ban-dang','sao-luu','evidence','__pycache__'))
 def run(*args):return subprocess.run([sys.executable,*args],cwd=r,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=30)
 path=r/'quan-ly/may-ban.csv';orig=path.read_bytes();rows=list(csv.reader(orig.decode('utf-8-sig').splitlines()))
 def write(rows):
  out=io.StringIO(newline='');csv.writer(out).writerows(rows);path.write_text('\ufeff'+out.getvalue())
 def badrows(kind):
  v=[x[:] for x in rows]
  if kind=='short':v[1]=v[1][:-1]
  elif kind=='duplicate':v.append(v[1][:])
  elif kind=='zero':v[1][8]='0tr'
  write(v);old=(r/'gia.json').read_bytes();p=run('tools/cap-nhat-gia.py','ap-dung','--yes');assert p.returncode==1,p.stdout;assert old==(r/'gia.json').read_bytes();path.write_bytes(orig)
 for kind in ['short','duplicate','zero']:test('CSV '+kind+' không ghi khi lỗi',lambda kind=kind:badrows(kind))
 def invalid_utf8():
  path.write_bytes(b'\xff\xfe\x80');p=run('tools/cap-nhat-gia.py','ap-dung','--thu');assert p.returncode and 'UTF-8' in p.stdout;path.write_bytes(orig)
 test('CSV sai mã hóa báo lỗi tiếng Việt',invalid_utf8)
 def preview_restore():
  files=['gia.json','products.json','index.html','quan-ly/may-ban.csv','quan-ly/thu-cu.csv'];before={n:(r/n).read_bytes() for n in files}
  x=[v[:] for v in rows];x[1][2]='MÀU KIỂM THỬ';x[1][3]='90%';x[1][9]='khong';write(x)
  d=run('tools/cap-nhat-gia.py','ap-dung','--thu');assert d.returncode==0 and '.color' in d.stdout and '.battery' in d.stdout,d.stdout
  a=run('tools/cap-nhat-gia.py','ap-dung','--yes');assert a.returncode==0,a.stdout
  b=run('tools/dung-trang.py');assert b.returncode==0,b.stdout
  z=run('tools/dong-goi.py');assert z.returncode==0,z.stdout
  snap=sorted((r/'quan-ly/sao-luu').glob('*.zip'))[0];back=run('tools/cap-nhat-gia.py','khoi-phuc','--ban',str(snap),'--yes');assert back.returncode==0,back.stdout
  for n,v in before.items():
   if n.endswith('.csv'):
    # CSV canonicalization may normalize quoting/line endings, not cell values.
    assert list(csv.reader((r/n).read_text(encoding='utf-8-sig').splitlines()))==list(csv.reader(v.decode('utf-8-sig').splitlines())),n
   else:assert (r/n).read_bytes()==v,n
 test('Xem trước mọi trường; áp dụng, đóng gói và phục hồi toàn phiên bản',preview_restore)
 def old_zero():
  g=json.loads((r/'gia.json').read_text());pid=rows[1][0];g['catalog'][pid]['price']=0;(r/'gia.json').write_text(json.dumps(g));p=run('tools/cap-nhat-gia.py','ap-dung','--thu');assert p.returncode==0,p.stdout
 test('Giá cũ 0 không gây chia cho 0',old_zero)
 def stage_fails():
  manifest=(r/'ban-dang/BUILD-MANIFEST.json').read_bytes();x=[v[:] for v in rows];x[1][8]='101tr';write(x);p=run('tools/xuat-ban.py','--yes');assert p.returncode==1,p.stdout;assert manifest==(r/'ban-dang/BUILD-MANIFEST.json').read_bytes()
 test('Xuất bản gặp CSV sai giữ nguyên ban-dang trước',stage_fails)
(R/'evidence/tools-tests.json').write_text(json.dumps({'writes':'temporary source copy only','tests':results},ensure_ascii=False,indent=2));print(json.dumps(results,ensure_ascii=False,indent=2));raise SystemExit(any(x['status']=='FAIL' for x in results))
