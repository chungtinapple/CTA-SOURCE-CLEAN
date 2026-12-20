"""RC3-E5 SEO/a11y/performance postprocessor for *locally generated* customer HTML.
No indexable URL is synthesized without an approved HTTPS domain; does not touch
business data, Apps Script or the protected photograph catalogue.
"""
from pathlib import Path
from html import escape
import json,re

GATED_META='''<meta property="og:locale" content="vi_VN"><meta name="twitter:card" content="summary_large_image">'''
CSS='<link rel="stylesheet" href="{prefix}assets/e5-accessibility.css">'

def meta_replace(source, name, value, property=False):
    key='property' if property else 'name'
    pat=rf'<meta\s+{key}=["\']{re.escape(name)}["\'][^>]*>'
    tag=f'<meta {key}="{escape(name,quote=True)}" content="{escape(value,quote=True)}">'
    return re.sub(pat,lambda m:tag,source,count=1,flags=re.I) if re.search(pat,source,re.I) else source.replace('</head>',tag+'</head>',1)

def apply(root,config):
    domain=str(config.get('siteUrl') or '').rstrip('/')
    approved=bool(domain.startswith('https://') and config.get('publication',{}).get('searchIndexApproved') and config.get('features',{}).get('policiesApproved'))
    files=[p for p in root.glob('*.html') if p.name not in ['index-template.html']]+list((root/'may').glob('*.html'))
    for path in files:
        rel=path.relative_to(root).as_posix()
        prefix='../' if rel.startswith('may/') else './'
        s=path.read_text(encoding='utf8')
        if '<!doctype html>' not in s[:100].lower():continue
        if rel=='index.html':
            # Keep the marketing hero h1; the lower catalogue section is an h2 on the home page.
            s=s.replace('<h1>iPhone</h1>','<h2>iPhone</h2>',1)
        elif rel=='iphone.html':
            # The marketing hero is hidden on catalogue. A re-generated catalogue
            # previously inherited the homepage's hero preload on its second build;
            # remove all hero-only preload variants here to keep builds idempotent.
            s=re.sub(r'<link rel="preload" as="image"[^>]*ct-hero-[^">]+\.webp[^>]*>','',s)
            # The hero is visually suppressed on catalogue; only the catalogue receives h1.
            s=s.replace('<h2>iPhone</h2>','<h1>iPhone</h1>',1)
            s=s.replace('<h1 id="hero-title">','<h2 id="hero-title">',1).replace('</em></h1>','</em></h2>',1)
            s=meta_replace(s,'description','Khám phá các mẫu iPhone mới và đã qua sử dụng tại Chung Tín Apple. Giá và tình trạng từng chiếc được xác minh trước khi giao dịch.')
            s=meta_replace(s,'og:title','Danh mục iPhone | Chung Tín Apple',True)
            s=meta_replace(s,'og:description','Khám phá các mẫu iPhone mới và đã qua sử dụng, kiểm tra tình trạng từng chiếc trước khi đặt.',True)
        # Reconcile canonical/OG with the current public path only after owner approval.
        if approved:
            absolute=domain+'/'+rel
            if not re.search(r'<link\s+rel=["\']canonical["\']',s,re.I):
                s=s.replace('</head>','<link rel="canonical" href="'+escape(absolute,quote=True)+'"></head>',1)
            s=meta_replace(s,'og:url',absolute,True)
        else:
            s=re.sub(r'<link\s+rel=["\']canonical["\'][^>]*>','',s,flags=re.I)
            s=re.sub(r'<meta\s+property=["\']og:url["\'][^>]*>','',s,flags=re.I)
            s=meta_replace(s,'robots','noindex,nofollow')
        if not re.search(r'<meta\s+property=["\']og:locale["\']',s,re.I):
            s=s.replace('</head>',GATED_META+'</head>',1)
        if 'e5-accessibility.css' not in s:
            s=s.replace('</head>',CSS.format(prefix=prefix)+'</head>',1)
        if rel=='index.html':
            # Preload only the applicable image at a given viewport; keep URLs relative
            # because owner has not approved/purchased a production domain.
            s=re.sub(r'<link rel="preload" as="image"[^>]*ct-hero-scene\.webp[^>]*>','',s)
            for media, asset in [('(max-width:767px)','ct-hero-polished-mobile.webp'),('(min-width:768px)','ct-hero-polished-desktop.webp')]:
                tag='<link rel="preload" as="image" media="'+media+'" href="assets/illustrations/'+asset+'" fetchpriority="high">'
                if tag not in s:s=s.replace('</head>',tag+'</head>',1)
        # Accessible names for the inherited trade-in wizard, which previously
        # relied only on placeholder/sub-label text. Preserve the HTML layout and
        # business logic; make this idempotent across repeated builds.
        if rel in ('index.html', 'iphone.html'):
            # A22: use exactly one native main. Migrate the hidden wizard
            # landmark first, then the matching app-shell start AND end.
            # The boundary marker is maintained by the inherited home source;
            # fail closed if the template changes rather than emit unbalanced HTML.
            if '<main class="main-content">' in s:
                s=s.replace('<main class="main-content">','<div class="main-content">',1).replace('</main>','</div>',1)
            old_shells = ('<div class="app-shell ct-container" id="app-shell" role="main" tabindex="-1">',
                          '<div class="app-shell ct-container" id="app-shell">')
            native_shell = '<main class="app-shell ct-container" id="app-shell" tabindex="-1">'
            for old_shell in old_shells:
                if old_shell in s:
                    boundary = r'</div>(\s*<!-- ════════ CÂU HỎI THƯỜNG GẶP ════════ -->)'
                    s, count = re.subn(boundary, r'</main>\1', s, count=1)
                    if count != 1:
                        raise ValueError('A22: missing app-shell closing boundary')
                    s = s.replace(old_shell, native_shell, 1)
                    break
            if s.count(native_shell) != 1 or len(re.findall(r'<main(?:\s|>)',s,re.I)) != 1 or s.count('</main>') != 1:
                raise ValueError('A22: expected one native app-shell main')
            s=s.replace('<a class="ct-skip" href="#sec-may-cu-hot">Bỏ qua điều hướng</a>',
                        '<a class="ct-skip" href="#app-shell" id="skip-to-main">Bỏ qua điều hướng</a>',1)
            s=s.replace('<a href="#main-content" class="skip-link" id="skip-to-main">Bỏ qua tới nội dung chính</a>','',1)
            control_names={
                'model-search':'Tìm nhanh dòng iPhone',
                'customer-name':'Họ và tên người liên hệ',
                'customer-phone':'Số điện thoại liên hệ',
                'customer-imei':'IMEI hoặc số serial của máy, tùy chọn',
                'customer-note':'Ghi chú tình trạng máy, tùy chọn',
                'captcha-answer':'Kết quả phép tính xác thực',
            }
            for element_id, name in control_names.items():
                token='id="'+element_id+'"'
                if token in s and token+' aria-label=' not in s:
                    s=s.replace(token,token+' aria-label="'+escape(name,quote=True)+'"',1)
            if 'id="hp-trap" aria-hidden=' not in s:
                s=s.replace('id="hp-trap"', 'id="hp-trap" aria-hidden="true"', 1)
        # Lazy-load only footer logo; retain dimensions to minimize CLS.
        s=re.sub(r'(<footer\b[\s\S]*?<img\s+)(?![^>]*\bloading=)',r'\1loading="lazy" decoding="async" ',s,count=1,flags=re.I)
        path.write_text(s,encoding='utf8')
    return len(files)
