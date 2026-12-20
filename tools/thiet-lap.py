#!/usr/bin/env python3
"""Chỉ cần nhập URL thật sau khi chủ shop triển khai; không hỏi lại hotline/tài khoản đã khóa."""
import argparse,sys
from common import ROOT,load,dump,atomic_write,validate_config,generate_config,snapshot
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--url-web');p.add_argument('--url-apps-script');p.add_argument('--kiem-tra',action='store_true');a=p.parse_args()
try:
    c=load(ROOT/'thong-tin.json')
    if a.url_web is not None:c['siteUrl']=a.url_web.rstrip('/')
    if a.url_apps_script is not None:c['leadEndpoint']=a.url_apps_script
    validate_config(c)
    if a.url_web or a.url_apps_script:snapshot();atomic_write(ROOT/'thong-tin.json',dump(c))
    b=generate_config();print('Thông tin chính thức đúng. Phiên bản giá:',b['priceVersion']);print('Nguồn: thong-tin.json. Chưa tự bật tính năng hoặc nghiệm thu dịch vụ. Chạy dung-trang.py rồi dong-goi.py.')
except (ValueError,OSError) as e:print('LỖI THIẾT LẬP:',e,file=sys.stderr);sys.exit(1)
