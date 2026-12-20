#!/usr/bin/env python3
"""Chỉ chỉnh cờ frontend sau nghiệm thu; không bật backend thay chủ shop."""
import argparse,sys
from common import ROOT,load,dump,atomic_write,snapshot,validate_config,generate_config
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--nhan-phieu',action='store_true');p.add_argument('--dat-hang',action='store_true');p.add_argument('--thanh-toan',action='store_true');p.add_argument('--tat-tat-ca',action='store_true');a=p.parse_args()
try:
 c=load(ROOT/'thong-tin.json')
 if a.tat_tat_ca:flags=dict.fromkeys(c['features'],False)
 else:
  if not c['leadEndpoint']:raise ValueError('Thiết lập URL Apps Script /exec trước.')
  if a.thanh_toan and not a.dat_hang:raise ValueError('Thanh toán cần đồng thời --dat-hang.')
  print('Chỉ thực hiện sau khi đã duyệt chính sách, kho và kiểm thử dịch vụ thật. Backend phải được duyệt độc lập trong Sheet.')
  if input('Gõ DA NGHIEM THU để xác nhận trách nhiệm mở tính năng: ').strip()!='DA NGHIEM THU':raise ValueError('Đã hủy.')
  flags=dict(leads=a.nhan_phieu,orders=a.dat_hang,payments=a.thanh_toan,policiesApproved=True,liveAcceptance=True)
 c['features']=flags;validate_config(c);backup=snapshot();atomic_write(ROOT/'thong-tin.json',dump(c));generate_config();print('Đã cập nhật cờ nguồn; chưa đăng Internet, chưa thay backend.');print('Chạy python tools/xuat-ban.py --khong-doi-gia. Sao lưu:',backup.name)
except (ValueError,OSError,EOFError) as e:print('LỖI:',e,file=sys.stderr);sys.exit(1)
