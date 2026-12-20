#!/usr/bin/env python3
"""Create and independently verify a continuation checkpoint (Python stdlib).
Never include temporary builds/caches. Does not deploy, renew prices or enable gates.
Usage: python tools/checkpoint.py --output ../CT-RC3-D1.zip [--mode tests]
       python tools/checkpoint.py --verify ../CT-RC3-D1.zip
"""
from pathlib import Path,PurePosixPath
import argparse,hashlib,json,os,stat,tempfile,zipfile
ROOT=Path(__file__).resolve().parents[1]
MANIFEST='SOURCE-MANIFEST.json'
def sha(data):return hashlib.sha256(data).hexdigest()
def excluded(parts):
 return any(p.startswith('.ban-dang-') or p in {'__pycache__','.pytest_cache','.cache','.git','node_modules'} or p.endswith(('.pyc','.pyo')) for p in parts)
def pack(source,output,mode='full'):
 source=Path(source).resolve();output=Path(output).resolve();release=json.loads((source/'release.json').read_text())
 files={};rootname='CHUNG-TIN-APPLE-2.0' if mode=='full' else 'CHUNG-TIN-APPLE-2.0-TESTS'
 for f in sorted(source.rglob('*')):
  if not f.is_file():continue
  n=f.relative_to(source).as_posix()
  if n==MANIFEST or excluded(f.relative_to(source).parts) or f.resolve()==output:continue
  if f.is_symlink():raise ValueError('Không đóng gói liên kết tượng trưng: '+n)
  if mode=='tests' and not (n.startswith('tests/') or n.startswith('evidence/rc3d/') or n.startswith('evidence/rc3d1/') or n in ['release.json','RECOVERY-STATE.md','RELEASE-NOTES-RC3-D.md','RELEASE-NOTES-RC3-D1.md','TASK-STATUS.json','TEST-RESULTS.json','REQUIREMENTS-TRACEABILITY.json']):continue
  files[n]=f.read_bytes()
 if not files:raise ValueError('Từ chối tạo ZIP rỗng')
 manifest={'schemaVersion':2,'version':release['version'],'branch':release.get('branch'),'kind':mode,'files':{n:sha(v) for n,v in files.items()},'excluded':['.ban-dang-*','__pycache__','.pyc','.cache','.git','node_modules']}
 output.parent.mkdir(parents=True,exist_ok=True)
 fd,tmp=tempfile.mkstemp(prefix=output.name+'.',suffix='.tmp',dir=output.parent);os.close(fd)
 try:
  with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
   for n,data in list(files.items())+[(MANIFEST,json.dumps(manifest,ensure_ascii=False,indent=2).encode()+b'\n')]:
    info=zipfile.ZipInfo(rootname+'/'+n,date_time=(2026,12,3,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,data)
  info=verify(Path(tmp));os.replace(tmp,output);info['path']=str(output);return info
 finally:
  if os.path.exists(tmp):os.unlink(tmp)
def verify(archive,destination=None):
 archive=Path(archive).resolve()
 with zipfile.ZipFile(archive) as z:
  if z.testzip() is not None:raise ValueError('CRC không hợp lệ')
  members=[i for i in z.infolist() if not i.is_dir()];names=[i.filename for i in members]
  if not names or len(names)!=len(set(names)):raise ValueError('ZIP rỗng hoặc trùng đường dẫn')
  for i in members:
   p=PurePosixPath(i.filename)
   if p.is_absolute() or '..' in p.parts or '\\' in i.filename or stat.S_ISLNK(i.external_attr>>16) or excluded(p.parts):raise ValueError('Đường dẫn không được phép: '+i.filename)
  roots={PurePosixPath(n).parts[0] for n in names}
  if len(roots)!=1:raise ValueError('ZIP cần một thư mục gốc')
  prefix=next(iter(roots))+'/';m=json.loads(z.read(prefix+MANIFEST));expected={prefix+n for n in m['files']}|{prefix+MANIFEST}
  if set(names)!=expected:raise ValueError('Manifest thiếu/thừa tệp')
  if destination:
   dest=Path(destination).resolve()
   if dest.exists() and any(dest.iterdir()):raise ValueError('Chỉ giải nén vào thư mục trống mới')
   dest.mkdir(parents=True,exist_ok=True);z.extractall(dest);temporary=None
  else:temporary=tempfile.TemporaryDirectory(prefix='ct-checkpoint-verify-');dest=Path(temporary.name);z.extractall(dest)
  try:
   extracted={f.relative_to(dest/prefix).as_posix():sha(f.read_bytes()) for f in (dest/prefix).rglob('*') if f.is_file() and f.relative_to(dest/prefix).as_posix()!=MANIFEST}
   if extracted!=m['files']:raise ValueError('SHA-256 bản giải nén không khớp manifest')
   return {'path':str(archive),'bytes':archive.stat().st_size,'sha256':sha(archive.read_bytes()),'fileCount':len(names),'manifestEntries':len(m['files']),'crc':'VERIFIED','independentExtraction':'VERIFIED','manifest':'VERIFIED','noExtraFiles':True,'version':m['version'],'branch':m.get('branch'),'destination':str(dest) if destination else 'temporary-independent-directory'}
  finally:
   if temporary:temporary.cleanup()
def main():
 p=argparse.ArgumentParser(description='Tạo và kiểm tra checkpoint, không triển khai website');p.add_argument('--source',type=Path,default=ROOT);p.add_argument('--output',type=Path);p.add_argument('--mode',choices=['full','tests'],default='full');p.add_argument('--verify',type=Path);p.add_argument('--extract',type=Path);a=p.parse_args()
 if a.verify:result=verify(a.verify,a.extract)
 elif a.output:result=pack(a.source,a.output,a.mode)
 else:p.error('Cần --output hoặc --verify')
 print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
 try:main()
 except Exception as e:raise SystemExit('LỖI CHECKPOINT: '+str(e))
