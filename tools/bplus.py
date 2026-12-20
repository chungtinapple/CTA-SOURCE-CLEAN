"""B+ model reference build; preserves CP5 pricing, actual-product eligibility and legacy calculator."""
from pathlib import Path
import json,re,html,hashlib
from common import atomic_write,load

def build(root,config):
    data=load(root/'assets/model-reference.json');models=data['models'];assert len(models)==29 and len({m['id'] for m in models})==29
    display_map=load(root/'assets/model-display-map.json')['images'] if (root/'assets/model-display-map.json').is_file() else {}
    def display_asset(record, path_key='image', width_key='imageWidth', height_key='imageHeight'):
        original=record.get(path_key)
        if not original or original not in display_map:
            return
        entry=display_map[original]
        for rel,expected in [(original,entry['sourceSha256']),(entry['display'],entry['sha256'])]:
            candidate=(root/rel).resolve()
            if not candidate.is_relative_to(root.resolve()) or not candidate.is_file():
                raise ValueError('Invalid display asset path: '+rel)
            if hashlib.sha256(candidate.read_bytes()).hexdigest()!=expected:
                raise ValueError('Display asset changed without verified regeneration: '+rel)
        record['originalImage']=original
        record['originalWidth']=entry['sourceWidth'];record['originalHeight']=entry['sourceHeight']
        record[path_key]=entry['display'];record[width_key]=entry['width'];record[height_key]=entry['height']
    for model in models:
        display_asset(model)
        for color in model['colors']:
            display_asset(color,width_key='width',height_key='height')

    # Prior generator's editable legacy application retains its exact calculation logic.
    legacy=(root/'index.html').read_text()
    legacy=legacy.replace('ct-premium e-home','ct-premium e-catalog-page legacy-valuation',1)
    legacy=legacy.replace('<title>Chung Tín Apple', '<title>Định giá dự kiến · Chung Tín Apple',1)
    legacy=legacy.replace('</head>','<link rel="stylesheet" href="assets/legacy-bridge.css"></head>')
    atomic_write(root/'dinh-gia.html',legacy)
    templates=root/'tools/mau/bplus'
    def render(template,mid=None,prefix=''):
        s=(templates/template).read_text()
        # Recovered from surviving CP07 public heads; generated per model, not copied output.
        s=s.replace('<link href="assets/bplus.css"', '<link rel="stylesheet" href="assets/e5-accessibility.css"><link href="assets/bplus.css"',1)
        if template == 'home.html':
            desc='CHUNG TÍN APPLE — Rõ từng chiếc. Tín từng lời. Khám phá iPhone, tư vấn chọn máy và thu cũ theo tình trạng được kiểm tra.'
            title='CHUNG TÍN APPLE | iPhone và tư vấn chọn máy'
        elif template == 'catalog.html':
            desc='Khám phá 29 model iPhone từ iPhone 11 đến iPhone 17 và iPhone Air. Lọc dung lượng, màu sắc; liên hệ xác nhận giá và khả năng cung cấp.'
            title='Danh mục iPhone | CHUNG TÍN APPLE'
        else:
            desc='Tìm hiểu '+mid['name']+', dung lượng và màu sắc. Liên hệ shop xác nhận giá và tình trạng từng chiếc trước giao dịch.'
            title=mid['name']+' — thông tin và tư vấn | CHUNG TÍN APPLE'
        head='<meta name="description" content="'+html.escape(desc,quote=True)+'"><meta property="og:locale" content="vi_VN"><meta property="og:type" content="website"><meta property="og:title" content="'+html.escape(title,quote=True)+'"><meta property="og:description" content="'+html.escape(desc,quote=True)+'">'
        if template == 'home.html':
            head+='<link rel="preload" as="image" href="assets/illustrations/ct-hero-polished-desktop.webp" media="(min-width: 768px)"><link rel="preload" as="image" href="assets/illustrations/ct-hero-polished-mobile.webp" media="(max-width: 767px)">'
        s=s.replace('</head>',head+'</head>',1)
        s=s.replace('data-design="BPLUS"','data-design="BPLUS" data-prefix="'+prefix+'"')
        if mid:
            s=s.replace('{{MODEL_ID}}',mid['id']).replace('{{MODEL_NAME}}',html.escape(mid['name']))
            # A useful non-JavaScript per-model view, not generic loading-only HTML.
            static='<section class="notice"><h1>'+html.escape(mid['name'])+'</h1><p>Liên hệ báo giá. '+html.escape(' · '.join(str(x)+' GB' for x in mid['capacities']))+'</p><img src="'+mid['image']+'" width="'+str(mid['imageWidth'])+'" height="'+str(mid['imageHeight'])+'" alt="Ảnh minh họa '+html.escape(mid['name'])+'"><p>Ảnh model không phải ảnh máy đang bán.</p></section>'
            s=s.replace('<noscript>','<noscript>'+static,1)
        # Reference listing also works without JS, with no price, quantity or offer schema.
        static='<div class="product-grid">'+''.join('<article class="product-card"><a href="'+m['detailPath']+'"><img src="'+m['image']+'" loading="lazy" width="'+str(m['imageWidth'])+'" height="'+str(m['imageHeight'])+'" alt="Ảnh minh họa '+html.escape(m['name'])+'"><h2>'+html.escape(m['name'])+'</h2></a><p>Liên hệ báo giá</p></article>' for m in models)+'</div>'
        if template=='catalog.html':s=s.replace('</noscript>',static+'</noscript>',1)
        if template=='home.html':s=s.replace('<noscript>', '<noscript><p><a href="iphone.html">Xem danh mục model tham khảo</a></p>',1)
        for tag,name in [('products-data','products.json'),('gia-hom-nay','gia.json'),('quy-tac-data','quy-tac.json')]:
            s=s.replace('{{'+tag+'}}',json.dumps(load(root/name),ensure_ascii=False).replace('</',r'<\/'))
        if prefix:
            s=re.sub(r'(href|src|action)="(?![a-zA-Z][a-zA-Z0-9+.-]*:|//|#|\{)([^"\n]+)"',lambda m:m[1]+'="'+prefix+m[2]+'"',s)
        return s
    atomic_write(root/'index.html',render('home.html'))
    atomic_write(root/'iphone.html',render('catalog.html'))
    for m in models:atomic_write(root/m['detailPath'],render('product.html',m,'../'))
    encoded=json.dumps(models,ensure_ascii=False,separators=(',',':')).replace('</',r'<\/')
    atomic_write(root/'assets/bplus-models.js','/* Generated from assets/model-reference.json; no commercial stock. */\nwindow.CT_MODELS='+encoded+';\n(function(){const p=document.body?.dataset.prefix||"";for(const m of window.CT_MODELS){m.image=p+m.image;if(m.originalImage)m.originalImage=p+m.originalImage;for(const c of m.colors){if(c.image)c.image=p+c.image;if(c.originalImage)c.originalImage=p+c.originalImage;}}})();\n')
    # Auxiliary pages retain original forms and financial scripts; only shared navigation/cosmetics update.
    for f in [*root.glob('*.html'),*(root/'may').glob('*.html')]:
        if f.name in ['index.html','iphone.html'] or f.name.startswith('ref-'):continue
        s=f.read_text();prefix='../' if f.parent.name=='may' else './'
        s=s.replace('index.html#sec-wizard-dinh-gia','dinh-gia.html#sec-wizard-dinh-gia')
        # Normalize inherited links at their common generator, not Public output.
        s=s.replace('iphone.html?group=new','iphone.html?condition=new').replace('iphone.html?group=used','iphone.html?condition=used')
        s=s.replace('index.html#ct-catalog','iphone.html')
        if 'shopping-e3.js' in s and 'bplus-models.js' not in s:
            s=re.sub(r'(<script\b[^>]*src="[^"]*shopping-e3.js"[^>]*>)',lambda m:'<script src="'+prefix+'assets/bplus-models.js"></script>'+m[1],s,count=1)
        if 'auxiliary-bplus.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="'+prefix+'assets/auxiliary-bplus.css"></head>')
        atomic_write(f,s)
    return [m['detailPath'] for m in models]+['dinh-gia.html']
