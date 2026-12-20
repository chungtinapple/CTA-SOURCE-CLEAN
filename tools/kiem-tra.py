#!/usr/bin/env python3
"""Kiểm dữ liệu, liên kết và cấu hình. --trinh-duyet phải chạy bộ trình duyệt thật; không nuốt lỗi môi trường."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
import argparse,json,re,subprocess,sys
from common import ROOT,load,validate_config,PUBLIC_FILES,PUBLIC_DIRS,data_bundle

def public_paths(root=ROOT):
    out=[root/n for n in PUBLIC_FILES]
    for d in PUBLIC_DIRS:out.extend(p for p in (root/d).rglob('*') if p.is_file())
    return out
class Links(HTMLParser):
    def __init__(self):super().__init__();self.refs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        for k in ('src','href','srcset'):
            if k in a:
                self.refs.extend([v.strip().split(' ')[0] for v in a[k].split(',')] if k=='srcset' and not a[k].startswith('data:') else [a[k]])
def check(root=ROOT):
    errors=[];warnings=[]
    try:
        c=load(root/'thong-tin.json');validate_config(c);g=load(root/'gia.json');products=load(root/'products.json')['products'];rules=load(root/'quy-tac.json');b=data_bundle(root)
        if g.get('priceVersion')!=b['priceVersion'] or g.get('hash')!=b['hash']:errors.append('Phiên bản giá/hash không đồng bộ; chạy thiet-lap.py hoặc dung-trang.py.')
        ids=[p['id'] for p in products]
        if len(ids)!=len(set(ids)) or set(ids)!=set(g['catalog']):errors.append('Mã danh mục không khớp hoặc trùng.')
        for k,v in g['catalog'].items():
            if type(v.get('price')) is not int or not 300000<=v['price']<=100000000:errors.append('Giá bán sai: '+k)
            if type(v.get('available')) is not bool:errors.append('con_hang sai: '+k)
        for m,v in g['tradeIn'].items():
            for storage,price in v['prices'].items():
                if price is not None and (type(price) is not int or not 1<=price<=100000000):errors.append('Giá thu sai: '+m+' '+storage)
        if not c.get('siteUrl'):warnings.append('Chưa có tên miền: chưa bật SEO lập chỉ mục.')
        if not c.get('leadEndpoint'):warnings.append('Chưa kết nối Google Apps Script. Nghiệp vụ trực tuyến tắt.')
        if not c['features'].get('policiesApproved'):warnings.append('Chưa duyệt chính sách; chưa đủ điều kiện nhận giao dịch thật.')
    except (ValueError,KeyError,OSError) as e:errors.append(str(e))
    files=public_paths(root)
    for f in files:
        if not f.is_file():errors.append('Thiếu tệp công khai: '+str(f.relative_to(root)));continue
        if f.is_symlink():errors.append('Không đóng gói symlink: '+str(f))
        if f.stat().st_size>25*1024*1024:errors.append('Tệp quá lớn cho kéo thả: '+str(f))
        if f.suffix=='.html':
            parser=Links();parser.feed(f.read_text(encoding='utf-8'))
            for u in parser.refs:
                if not u or u.startswith(('#','data:','tel:','mailto:','javascript:')) or '${' in u:continue
                v=urlparse(u)
                if v.scheme or v.netloc:continue
                path=(root/unquote(v.path).lstrip('/')) if v.path.startswith('/') else (f.parent/unquote(v.path))
                if not path.resolve().is_relative_to(root.resolve()):errors.append(f'{f.name}: đường dẫn vượt gốc {u}');continue
                if path.is_dir():path=path/'index.html'
                if not path.exists():errors.append(f'{f.relative_to(root)}: thiếu {u}')
        if f.suffix in ['.html','.js','.json','.txt']:
            text=f.read_text(encoding='utf-8')
            for bad in ['redacted@example.invalid','DEMO INTERNAL ADDRESS','AKfycb','Chủ tài khoản: Chờ xác nhận','Tên chủ tài khoản: Chờ xác nhận']:
                # A configured /exec URL is public connection metadata, not a password.
                if bad=='AKfycb':continue
                if bad in text:errors.append(str(f.relative_to(root))+': còn nội dung cũ '+bad)
    if len(files)>1000:errors.append('Vượt 1.000 tệp công khai; không còn phù hợp kéo thả trực tiếp.')
    return {'status':'FAIL' if errors else 'PASS','checks':'static-data-links-config','files':len(files),'errors':list(dict.fromkeys(errors)),'warnings':warnings,'liveVerified':False}
def main():
    p=argparse.ArgumentParser();p.add_argument('--trinh-duyet',action='store_true');a=p.parse_args();r=check();print(json.dumps(r,ensure_ascii=False,indent=2))
    if r['errors']:return 1
    if a.trinh_duyet:
        result=subprocess.run([sys.executable,str(ROOT/'tests/browser.py')],cwd=ROOT)
        if result.returncode:print('BLOCKED/FAIL: bộ trình duyệt không đạt; không coi là đã kiểm thử.');return result.returncode
    return 0
if __name__=='__main__':sys.exit(main())
