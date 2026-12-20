#!/usr/bin/env python3
"""Đóng gói allowlist ra ban-dang; kiểm tra SHA-256; lỗi không thay bản công khai trước."""
import importlib.util,json,os,shutil,sys,tempfile,subprocess
from pathlib import Path
from common import ROOT,sha,dump,atomic_write
spec=importlib.util.spec_from_file_location('checker',ROOT/'tools/kiem-tra.py');ck=importlib.util.module_from_spec(spec);spec.loader.exec_module(ck)
def build(root=ROOT):
    report=ck.check(root)
    if report['errors']:raise ValueError('\n'.join(report['errors']))
    stage=Path(tempfile.mkdtemp(prefix='.ban-dang-',dir=root));dest=root/'ban-dang';old=root/'.ban-dang-truoc'
    try:
        for f in ck.public_paths(root):
            p=stage/f.relative_to(root);p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,p)
        # Finalize in staging BEFORE hashing. A hardening failure preserves the previous build.
        subprocess.run([sys.executable,str(root/'tools/security-finalize.py'),str(stage)],check=True,cwd=root)
        files={str(p.relative_to(stage)).replace('\\','/'):sha(p.read_bytes()) for p in sorted(stage.rglob('*')) if p.is_file()}
        atomic_write(stage/'BUILD-MANIFEST.json',dump({'schemaVersion':2,'files':files,'release':json.loads((root/'release.json').read_text())}))
        for name,h in files.items():
            if sha((stage/name).read_bytes())!=h:raise ValueError('Sai hash '+name)
        if old.exists():shutil.rmtree(old)
        if dest.exists():os.replace(dest,old)
        try:os.replace(stage,dest)
        except Exception:
            if old.exists():os.replace(old,dest)
            raise
        if old.exists():shutil.rmtree(old)
        print(f'Đã tạo ban-dang/: {len(files)+1} tệp. Chỉ kéo thả thư mục này. Nghiệp vụ thật cần nghiệm thu Google và chính sách.')
        return files
    finally:
        if stage.exists():shutil.rmtree(stage)
if __name__=='__main__':
    try:build()
    except Exception as e:print('LỖI ĐÓNG GÓI:',e,file=sys.stderr);sys.exit(1)
