"""Công cụ nội bộ CHUNG TÍN APPLE 2.0. Chỉ dùng thư viện chuẩn Python 3."""
from __future__ import annotations
import csv, datetime as dt, hashlib, io, json, os, re, shutil, tempfile, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TZ = dt.timezone(dt.timedelta(hours=7))
PUBLIC_FILES = ['dinh-gia.html','gio-hang.html','iphone.html','index.html','404.html','chinh-sach.html','dat-hang.html','thanh-toan.html','tra-cuu.html','bao-hanh.html','lien-he.html','tra-cuu-bao-hanh.html','doi-tra.html','ho-tro.html','faq.html','giao-nhan.html','thu-cu-doi-moi.html','bao-ve-du-lieu.html','gioi-thieu.html','products.json','gia.json','quy-tac.json','robots.txt','sitemap.xml','manifest.webmanifest','_headers','release.json']
PUBLIC_DIRS = ['images','assets','may']
STORAGES=['64GB','128GB','256GB','512GB','1TB']
SP_COLS=['id','ten','mau','pin','tinh_trang','nhom','nhan','gia_cu_gach','gia_ban','con_hang']
def load(p): return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def dump(o): return json.dumps(o,ensure_ascii=False,indent=2)+'\n'
def canonical(o): return json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def sha(data): return hashlib.sha256(data).hexdigest()
def now(): return dt.datetime.now(TZ).replace(microsecond=0).isoformat()
def atomic_write(p, text):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_name(p.name+'.tmp')
    tmp.write_text(text,encoding='utf-8');os.replace(tmp,p)
def validate_config(c):
    expected={'brand':'CHUNG TÍN APPLE','hotline':'0000000000','zalo':'0000000000','zaloUrl':'https://zalo.example.invalid/0000000000','currency':'VND'}
    for k,v in expected.items():
        if c.get(k)!=v: raise ValueError(f'Thông tin chính thức không khớp: {k}. Không tự thay tài khoản hoặc liên hệ.')
    for k,v in {'name':'DEMO BANK','code':'TST','bin':'000000','account':'00000000000','holder':'CTA DEMO ONLY'}.items():
        if c.get('bank',{}).get(k)!=v: raise ValueError(f'Thông tin ngân hàng không khớp: {k}.')
    if c.get('siteUrl') and not re.fullmatch(r'https://[A-Za-z0-9.-]+(?::\d+)?',c['siteUrl'].rstrip('/')): raise ValueError('siteUrl phải là gốc tên miền HTTPS, không kèm đường dẫn.')
    if c.get('leadEndpoint') and not re.fullmatch(r'https://script\.google\.com/macros/s/[A-Za-z0-9_-]+/exec',c['leadEndpoint']): raise ValueError('leadEndpoint phải là địa chỉ Apps Script /exec.')
    if any(c.get('features',{}).values()) and not c.get('leadEndpoint'): raise ValueError('Chưa cấu hình Apps Script; không được bật nghiệp vụ.')
def validate_17e_trade_data(trade):
    """RC3E-PD-03-R2 candidate: validate configuration, never supply a price."""
    if not isinstance(trade, dict):
        raise ValueError('Dữ liệu thu cũ phải là đối tượng.')
    row = trade.get('iPhone 17e')
    if row is None and 'iPhone 17e' not in trade:
        return
    allowed = {'256GB', '512GB'}
    if not isinstance(row, dict) or not isinstance(row.get('prices'), dict):
        raise ValueError('iPhone 17e: cấu trúc dữ liệu không hợp lệ.')
    if row.get('pop') not in allowed:
        raise ValueError('iPhone 17e: mặc định phải là 256GB hoặc 512GB.')
    if not allowed.issubset(row['prices']):
        raise ValueError('iPhone 17e: thiếu khóa 256GB/512GB; dùng null khi chưa có giá.')
    for capacity, price in row['prices'].items():
        if capacity not in allowed and price is not None:
            raise ValueError('iPhone 17e: dung lượng không tồn tại: ' + capacity)
        if capacity in allowed and price is not None and (
                type(price) is not int or not 1 <= price <= 100000000):
            raise ValueError('iPhone 17e: giá phải là số nguyên dương hoặc null.')

def data_bundle(root=ROOT):
    g,products,rules=load(root/'gia.json'),load(root/'products.json'),load(root/'quy-tac.json')
    validate_17e_trade_data(g['tradeIn'])
    prices={k:g[k] for k in ['updatedAt','tradeIn','catalog']}
    payload={'schemaVersion':2,'prices':prices,'products':products,'rules':rules}
    digest=sha(canonical(payload).encode())
    return dict(payload,hash=digest,priceVersion='P-'+digest[:16],ruleVersion='R-'+sha(canonical(rules).encode())[:16])
def sync_embedded(root=ROOT):
    """Synchronize current JSON without replacing B+ markup or financial formulas.

    Accept either attribute order. Validate all existing pages before writing;
    malformed or duplicate JSON blocks fail closed. Legacy valuation markup
    stays in its own template and is never copied over the B+ storefront.
    """
    targets = [root/'index.html']
    if (root/'tools/mau/bplus').is_dir():
        targets += [root/'iphone.html', root/'dinh-gia.html',
                    root/'tools/mau/legacy-application.mau.html']
    payloads = [('gia-hom-nay','gia.json'), ('products-data','products.json'),
                ('quy-tac-data','quy-tac.json')]
    prepared = {}
    for path in targets:
        if not path.is_file():
            if path == root/'index.html':
                raise ValueError('Thiếu trang chủ để đồng bộ dữ liệu.')
            continue
        text = path.read_text(encoding='utf-8')
        for tid, filename in payloads:
            pattern = re.compile(
                r"(<script\b(?=[^>]*\s+type\s*=\s*[\"']application/json[\"'])"
                r"(?=[^>]*\s+id\s*=\s*[\"']" + re.escape(tid) +
                r"[\"'])[^>]*>)(.*?)(</script\s*>)", re.S | re.I)
            if len(pattern.findall(text)) != 1:
                raise ValueError('Thiếu hoặc trùng dữ liệu dự phòng ' + tid +
                                 ' trong ' + path.relative_to(root).as_posix())
            data = dump(load(root/filename)).rstrip('\n').replace('</', '<\\/')
            text = pattern.sub(lambda m: m[1] + data + m[3], text, count=1)
        prepared[path] = text
    for path, text in prepared.items():
        atomic_write(path, text)
def generate_config(root=ROOT):
    c=load(root/'thong-tin.json');validate_config(c);b=data_bundle(root)
    g=load(root/'gia.json');g.update({k:b[k] for k in ['schemaVersion','priceVersion','ruleVersion','hash']});atomic_write(root/'gia.json',dump(g))
    public={k:c[k] for k in ['brand','hotline','hotlineDisplay','phoneInternational','zalo','zaloUrl','currency','siteUrl','leadEndpoint','features']}
    public['priceVersion']=b['priceVersion'];public['ruleVersion']=b['ruleVersion']
    public['identity']={k:c.get('identity',{}).get(k) for k in ['slogan','font','palette','logoPath']}
    public['social']={'tiktok':c.get('tiktok','')}
    public['commercialActivation']=False
    public['COD']=False
    public['business']={k:c.get(k,'') for k in ['tenPhapLy','diaChi','email','maSoThue','mapUrl','openingHours']}
    atomic_write(root/'assets/public-config.js','/* Generated from thong-tin.json. */\nwindow.CT_PUBLIC = Object.freeze('+dump(public).strip()+');\n')
    brand={k:c[k] for k in ['brand','hotline','hotlineDisplay','phoneInternational','zalo','zaloUrl','currency','timeZone','bank']}
    atomic_write(root/'integrations/Brand.gs','// Generated from thong-tin.json. Bank changes require a new live QR acceptance.\nconst CT_BRAND_ = Object.freeze('+dump(brand).strip()+');\n')
    atomic_write(root/'integrations/Core.gs',(root/'assets/ct-core.js').read_text())
    atomic_write(root/'quan-ly/phat-hanh/backend-bundle.json',dump(b))
    # Preserve the technical release identity during price/page regeneration (RC3-A).
    previous=load(root/'release.json') if (root/'release.json').is_file() else {}
    atomic_write(root/'release.json',dump({'schemaVersion':2,'version':previous.get('version','2.0.0-rc.3.a'),'priceVersion':b['priceVersion'],'ruleVersion':b['ruleVersion'],'dataHash':b['hash'],'publishedPriceAt':g['updatedAt'],'mode':'CONSULTATION_SAFE_DEFAULT','liveVerified':False,'branch':previous.get('branch','AI-PRO-INDEPENDENT'),'stage':previous.get('stage','RC3_A_CHECKPOINT'),'checkpoint':previous.get('checkpoint',''),'baseCheckpoint':previous.get('baseCheckpoint',''),'commercialActivation':False}))
    sync_embedded(root)
    return b

def canonical_csv(root=ROOT):
    g,sp=load(root/'gia.json'),load(root/'products.json')
    def encode(rows):
        out=io.StringIO(newline='');csv.writer(out).writerows(rows);return '\ufeff'+out.getvalue()
    sell=[SP_COLS]
    for p in sp['products']:
        c=g['catalog'][p['id']];sell.append([p['id'],p['name'],p.get('color',''),p.get('battery',''),p.get('cond',''),p.get('group','used'),p.get('tag',''),p.get('oldPrice') or '',c['price'],'co' if c.get('available') else 'khong'])
    buy=[['Dòng máy']+STORAGES]+[[m]+[v['prices'].get(s) if v['prices'].get(s) is not None else '' for s in STORAGES] for m,v in g['tradeIn'].items()]
    return {'quan-ly/may-ban.csv':encode(sell),'quan-ly/thu-cu.csv':encode(buy)}

def snapshot(root=ROOT, applied_csv=True):
    folder=root/'quan-ly/sao-luu';folder.mkdir(parents=True,exist_ok=True)
    target=folder/('SNAP-'+dt.datetime.now(TZ).strftime('%Y%m%d-%H%M%S-%f')+'.zip')
    csvs=canonical_csv(root) if applied_csv else {}
    files={}
    for f in root.rglob('*'):
        rel=f.relative_to(root)
        if not f.is_file() or f.is_symlink() or any(x in rel.parts for x in ['sao-luu','__pycache__','ban-dang','evidence','.git']):continue
        if f.suffix in ['.zip','.pyc'] or f.name.endswith('.tmp'):continue
        data=csvs[str(rel)].encode() if str(rel) in csvs else f.read_bytes();files[str(rel).replace('\\','/')]=data
    with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
        for name,data in files.items():z.writestr(name,data)
        z.writestr('SNAPSHOT-MANIFEST.json',dump({'schemaVersion':2,'createdAt':now(),'files':{k:sha(v) for k,v in files.items()}}))
    return target

def restore(path,root=ROOT,commit=False):
    path=Path(path).resolve()
    with zipfile.ZipFile(path) as z:
        if z.testzip():raise ValueError('Bản sao lưu bị hỏng CRC.')
        m=json.loads(z.read('SNAPSHOT-MANIFEST.json'))
        if set(z.namelist()) != set(m['files']) | {'SNAPSHOT-MANIFEST.json'}:raise ValueError('Bản sao lưu có tệp ngoài manifest.')
        for name,expected in m['files'].items():
            p=(root/name).resolve()
            if not p.is_relative_to(root.resolve()) or name.startswith(('/', '\\')):raise ValueError('Đường dẫn sao lưu không an toàn.')
            if sha(z.read(name))!=expected:raise ValueError('Sai SHA-256: '+name)
        print('Bản phục hồi:',path.name,'|',len(m['files']),'tệp |',m.get('createdAt'))
        if not commit:return m
        snapshot(root,applied_csv=False)
        # Restore source only; never replace live Google business records.
        for name in m['files']:
            p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(name))
        for d in ['may']:
            if (root/d).exists():
                for p in (root/d).rglob('*'):
                    if p.is_file() and str(p.relative_to(root)).replace('\\','/') not in m['files']:p.unlink()
    print('Đã phục hồi nguồn. Chưa đổi Google Sheets hoặc bản ban-dang. Phải đồng bộ phiên bản rồi xuất bản lại.')
    return m
