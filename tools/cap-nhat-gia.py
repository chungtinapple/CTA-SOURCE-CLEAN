#!/usr/bin/env python3
"""Cập nhật CSV: ap-dung --thu | ap-dung | mau | khoi-phuc [--ban FILE] [--yes] | gia-han.
Không gọi Google, không tự triển khai. Thư viện chuẩn Python 3."""
from __future__ import annotations
import argparse,csv,datetime,json,re,sys
from decimal import Decimal,InvalidOperation,ROUND_HALF_UP
from pathlib import Path
from common import ROOT,STORAGES,SP_COLS,load,dump,atomic_write,snapshot,restore,canonical_csv,generate_config,now,validate_17e_trade_data
MIN_PRICE,MAX_PRICE=300_000,100_000_000
DIR=ROOT/'quan-ly';GIA=ROOT/'gia.json';SP=ROOT/'products.json'
def die(msg):raise ValueError(msg)
def parse_price(raw,where,minimum=MIN_PRICE,maximum=MAX_PRICE):
    s='' if raw is None else str(raw).strip().lower().replace('vnd','').replace('đ','').replace(' ','')
    if s in ('','-','null','none','x'):return None
    m=re.fullmatch(r'(\d+)tr(\d{1,3})',s)
    if m:v=int(m[1])*1000000+int(m[2].ljust(3,'0'))*1000
    else:
        m=re.fullmatch(r'(\d+(?:[.,]\d{1,6})?)(?:tr|triệu)',s)
        if m:v=int((Decimal(m[1].replace(',','.'))*1000000).quantize(Decimal('1'),rounding=ROUND_HALF_UP))
        elif re.fullmatch(r'\d+',s):v=int(s)
        elif re.fullmatch(r'\d{1,3}(?:\.\d{3})+',s) or re.fullmatch(r'\d{1,3}(?:,\d{3})+',s):v=int(re.sub('[.,]','',s))
        else:die(f'{where}: giá “{raw}” sai định dạng. Nhập số nguyên VND hoặc 10,1tr; không nhập số âm.')
    if not minimum<=v<=maximum:die(f'{where}: {v:,} VND ngoài giới hạn {minimum:,}–{maximum:,}. Đây là lỗi cứng, không thể bỏ qua.')
    return v

def read_csv(path):
    try:
        text=path.read_text(encoding='utf-8-sig')
        dialect=';' if text.splitlines()[0].count(';')>text.splitlines()[0].count(',') else ','
        rows=[[c.strip() for c in r] for r in csv.reader(text.splitlines(),delimiter=dialect) if any(c.strip() for c in r)]
    except UnicodeError:die(f'{path.name}: sai mã hóa. Lưu lại CSV UTF-8 rồi thử lại.')
    except (FileNotFoundError,IndexError):die(f'{path.name}: không tồn tại hoặc rỗng.')
    return rows

def build_trade(g_old):
    rows=read_csv(DIR/'thu-cu.csv')
    if rows[0]!=['Dòng máy']+STORAGES:die('thu-cu.csv dòng 1: tiêu đề phải là Dòng máy,'+','.join(STORAGES))
    out=json.loads(json.dumps(g_old['tradeIn']));seen=set()
    for n,r in enumerate(rows[1:],2):
        if len(r)!=6:die(f'thu-cu.csv dòng {n}: cần đủ 6 ô, không thêm/bớt cột.')
        name=r[0]
        if name not in out or name in seen:die(f'thu-cu.csv dòng {n}: tên máy không tồn tại hoặc trùng: {name}')
        seen.add(name)
        for storage,raw in zip(STORAGES,r[1:]):out[name]['prices'][storage]=parse_price(raw,f'thu-cu.csv dòng {n}, cột {storage}',minimum=1)
    if set(out)!=seen:die('thu-cu.csv: thiếu dòng máy; để trống giá thay vì xóa dòng.')
    validate_17e_trade_data(out)
    return out

def build_products(old):
    rows=read_csv(DIR/'may-ban.csv')
    if rows[0]!=SP_COLS:die('may-ban.csv dòng 1: tiêu đề phải là '+','.join(SP_COLS))
    existing={p['id']:p for p in old['products']};products=[];catalog={}
    for n,r in enumerate(rows[1:],2):
        if len(r)!=len(SP_COLS):die(f'may-ban.csv dòng {n}: cần đủ {len(SP_COLS)} ô. Không được thiếu ô con_hang.')
        d=dict(zip(SP_COLS,r));pid=d['id'];where=f'may-ban.csv dòng {n}'
        if not re.fullmatch('[a-z0-9_]+',pid) or pid in catalog:die(where+': id không hợp lệ hoặc bị trùng.')
        if not d['ten'] or len(d['ten'])>180:die(where+': tên máy rỗng hoặc quá dài.')
        if d['nhom'] not in ('new','used'):die(where+': nhom chỉ nhận new hoặc used.')
        if d['con_hang'] not in ('co','khong','có','không'):die(where+': con_hang bắt buộc co hoặc khong.')
        price=parse_price(d['gia_ban'],where+', cột gia_ban')
        if price is None:die(where+': chưa có giá bán. Giữ giá đã duyệt và đặt con_hang=khong để ẩn niêm yết.')
        p=dict(existing.get(pid,{}));p.update(id=pid,name=d['ten'],color=d['mau'],battery=d['pin'],cond=d['tinh_trang'],group=d['nhom'],tag=d['nhan'],oldPrice=parse_price(d['gia_cu_gach'],where+', cột gia_cu_gach'))
        products.append(p);catalog[pid]={'price':price,'available':d['con_hang'] in ('co','có')}
    if not products:die('may-ban.csv: cần ít nhất một niêm yết; có thể đặt tất cả con_hang=khong.')
    result=dict(old);result['products']=products
    return result,catalog

def diff_report(g_old,trade,catalog,sp_old,sp_new):
    changes=[];warns=[]
    for m,v in trade.items():
        for s in STORAGES:
            a,b=g_old['tradeIn'][m]['prices'].get(s),v['prices'].get(s)
            if a!=b:changes.append(f'THU {m} {s}: {a} → {b}')
            if a and b and abs(b-a)/a>.2:warns.append(f'{m} {s}: thay đổi trên 20%.')
    for pid,c in catalog.items():
        o=g_old['catalog'].get(pid)
        if o!=c:changes.append(f'BÁN {pid}: {o} → {c}')
        if o and isinstance(o.get('price'),(int,float)) and o['price']>0 and abs(c['price']-o['price'])/o['price']>.2:warns.append(pid+': giá bán thay đổi trên 20%.')
    old={p['id']:p for p in sp_old['products']};new={p['id']:p for p in sp_new['products']}
    for pid in old.keys()|new.keys():
        for k in sorted(set(old.get(pid,{}))|set(new.get(pid,{}))):
            a,b=old.get(pid,{}).get(k),new.get(pid,{}).get(k)
            if a!=b:changes.append(f'NỘI DUNG {pid}.{k}: {a!r} → {b!r}')
        if pid not in new:changes.append('XÓA NIÊM YẾT '+pid)
    return changes,warns

def confirm(yes=False):
    if not yes and input('Đã kiểm tra giá và nội dung? Gõ DONG Y để áp dụng: ').strip()!='DONG Y':die('Đã hủy, chưa thay đổi bản dữ liệu.')

def cmd_apdung(dry=False,yes=False):
    g,sp=load(GIA),load(SP);trade=build_trade(g);new,catalog=build_products(sp);changes,warns=diff_report(g,trade,catalog,sp,new)
    print(f'=== {len(changes)} thay đổi ===');print('\n'.join(changes) or 'Không đổi nội dung. Giờ giá không tự gia hạn khi chỉ đóng gói.')
    for w in warns:print('CẢNH BÁO:',w)
    if dry:return
    confirm(yes)
    saved=snapshot();print('Sao lưu:',saved.relative_to(ROOT))
    try:
        updated={'updatedAt':now(),'tradeIn':trade,'catalog':catalog}
        atomic_write(GIA,dump(updated));atomic_write(SP,dump(new));generate_config()
        atomic_write(DIR/'da-ap-dung.json',dump({'appliedAt':now(),'priceVersion':load(GIA)['priceVersion'],'csv':{n:Path(ROOT/n).read_text(encoding='utf-8-sig') for n in canonical_csv()}}))
    except Exception:
        restore(saved,commit=True);raise
    print('Đã cập nhật. Nhập backend-bundle.json vào menu Google Sheet, kích hoạt đúng phiên bản, rồi xuất bản ban-dang. KHÔNG tải toàn bộ mã nguồn.')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['mau','ap-dung','khoi-phuc','gia-han']);p.add_argument('--thu',action='store_true');p.add_argument('--yes',action='store_true');p.add_argument('--ban');a=p.parse_args()
    if a.command=='mau':
        confirm(a.yes)
        for name,text in canonical_csv().items():atomic_write(ROOT/name,text)
        print('Đã xuất CSV từ JSON hiện tại.')
    elif a.command=='ap-dung':cmd_apdung(a.thu,a.yes)
    elif a.command=='khoi-phuc':
        all_=sorted((DIR/'sao-luu').glob('SNAP-*.zip'))
        if not a.ban and not all_:die('Chưa có bản sao lưu.')
        path=Path(a.ban) if a.ban else all_[-1];restore(path);confirm(a.yes);restore(path,commit=True)
    else:
        print('Gia hạn là xác nhận lại toàn bộ bảng giá, không phải cách che giá cũ.');cmd_apdung(False,a.yes)
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,EOFError,json.JSONDecodeError) as e:print('LỖI:',e,file=sys.stderr);sys.exit(1)
