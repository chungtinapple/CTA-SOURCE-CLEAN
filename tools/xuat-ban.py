#!/usr/bin/env python3
"""Xuất bản cục bộ hai bước. Tạo bản ứng viên; chỉ chủ shop mới đăng Cloudflare sau khi đồng bộ backend."""
import argparse,subprocess,sys,shutil,tempfile,os
from pathlib import Path
from common import ROOT,load,snapshot,PUBLIC_FILES
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--khong-doi-gia',action='store_true');p.add_argument('--yes',action='store_true');a=p.parse_args()
def run(stage,*args):
    done=subprocess.run([sys.executable,*args],cwd=stage)
    if done.returncode:raise ValueError('Dừng ở '+args[0]+'. Bản nguồn và ban-dang trước chưa bị thay.')
try:
    if not a.yes and input('Tạo bản ứng viên, chưa đăng Internet. Gõ DONG Y: ').strip()!='DONG Y':raise ValueError('Đã hủy.')
    with tempfile.TemporaryDirectory(prefix='ct-publish-') as temp:
        stage=Path(temp)/'source';shutil.copytree(ROOT,stage,ignore=shutil.ignore_patterns('ban-dang','sao-luu','__pycache__','.ban-dang-*'))
        run(stage,'tools/cap-nhat-gia.py','ap-dung','--thu')
        if not a.khong_doi_gia:run(stage,'tools/cap-nhat-gia.py','ap-dung','--yes')
        run(stage,'tools/dung-trang.py');run(stage,'tools/kiem-tra.py');run(stage,'tools/dong-goi.py')
        backup=snapshot();print('Sao lưu nguồn trước khi nhận bản ứng viên:',backup)
        # Promote every generated public root file, not just the old homepage.
        # This prevents source catalog/valuation pages retaining stale JSON after
        # a successful B+ local publish. Prices and backend values are not edited here.
        promote = list(dict.fromkeys(PUBLIC_FILES + [
            'assets/public-config.js','integrations/Brand.gs','integrations/Core.gs',
            'quan-ly/phat-hanh/backend-bundle.json','quan-ly/da-ap-dung.json']))
        promote += [name for name in [
            'assets/bplus-models.js','tools/mau/legacy-application.mau.html'
        ] if (stage/name).is_file()]
        for name in promote:
            dest=ROOT/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(stage/name,dest)
        for name in ['may','ban-dang']:
            dest=ROOT/name;new=ROOT/('.'+name+'-new');old=ROOT/('.'+name+'-old')
            if new.exists():shutil.rmtree(new)
            if old.exists():shutil.rmtree(old)
            shutil.copytree(stage/name,new)
            if dest.exists():os.replace(dest,old)
            os.replace(new,dest)
            if old.exists():shutil.rmtree(old)
    b=load(ROOT/'quan-ly/phat-hanh/backend-bundle.json');print('\nBẢN ỨNG VIÊN:',b['priceVersion']);print('1. Trong Sheet riêng: nạp backend-bundle.json, kiểm hash, kích hoạt đúng phiên bản.');print('2. Kéo thả ban-dang/ lên Cloudflare Pages.');print('3. Thử hồ sơ giả trên website thật, kiểm Sheet rồi xóa hồ sơ thử theo quy trình.');print('Chưa xác minh đồng bộ Google. Không gọi đây là sẵn sàng nhận tiền khi chưa nghiệm thu.')
except (ValueError,OSError) as e:print('LỖI XUẤT BẢN:',e,file=sys.stderr);sys.exit(1)
