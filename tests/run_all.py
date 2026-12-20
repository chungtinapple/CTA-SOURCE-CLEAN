#!/usr/bin/env python3
"""Chạy toàn bộ bộ thử hiện hành, kể cả 108 ca lịch sử đã phục hồi.
Node/Playwright chỉ là công cụ phát triển. Không gọi dịch vụ Google/ngân hàng thật.
--native bổ sung kiểm tra HTTP thật: bị chặn thì trả BLOCKED, không vượt chính sách.
"""
from pathlib import Path
import argparse,subprocess,sys
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--native',action='store_true');a=p.parse_args()
rc=subprocess.run([sys.executable,'tests/run-release.py','all'],cwd=R,check=False).returncode
if a.native and rc==0:
    rc=subprocess.run([sys.executable,'tests/browser.py','--native'],cwd=R,check=False).returncode
sys.exit(rc)
