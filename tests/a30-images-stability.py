#!/usr/bin/env python3
"""A30 images: lazy loading policy, decode, naturalWidth/Height, no empty product tiles, fonts ready, layout stable before screenshots.
Optionally (--shots DIR [--root PUBLIC_ROOT]) writes full-page screenshots at 390 and 1440 taken only after images+fonts+layout are stable."""
import sys,json,hashlib;from pathlib import Path;sys.path.insert(0,str(Path(__file__).parent))
from _ct_common import *
from playwright.sync_api import sync_playwright
root=Path(sys.argv[sys.argv.index('--root')+1]) if '--root' in sys.argv else R/'ban-dang'
shots=Path(sys.argv[sys.argv.index('--shots')+1]) if '--shots' in sys.argv else None
PRODUCTS=json.loads((R/'products.json').read_text(encoding='utf8'))['products'];GRP={g:sum(1 for x in PRODUCTS if x['group']==g) for g in {x['group'] for x in PRODUCTS}}
rep=Report('A30-images-stability',outpath('evidence/rc3e_claude2/final/a30-images-stability/RESULTS.json'))
srv,port=serve(root);pages=sorted(str(p.relative_to(root)) for p in root.rglob('*.html'))
if '--only' in sys.argv:pages=[x for x in pages if any(k in x for k in sys.argv[sys.argv.index('--only')+1].split(','))]
SHOT_PAGES=['index.html','iphone.html','may/up_15pm_256.html','gio-hang.html','thu-cu-doi-moi.html','dat-hang.html','tra-cuu.html','bao-hanh.html','chinh-sach.html','faq.html']
SETTLE="""async()=>{const sleep=t=>new Promise(r=>setTimeout(r,t));
 // scroll through page to trigger lazy images, then back
 const H=document.documentElement.scrollHeight;for(let y=0;y<H;y+=Math.max(300,innerHeight*0.8)){scrollTo(0,y);await sleep(120)}scrollTo(0,0);await sleep(200);
 await document.fonts.ready;
 const shown=[...document.images].filter(i=>{const r=i.getBoundingClientRect(),c=getComputedStyle(i);return c.display!='none'&&c.visibility!='hidden'&&r.width>0&&!i.closest('details:not([open])')});await Promise.all(shown.map(i=>i.complete&&i.naturalWidth>0?Promise.resolve():Promise.race([(i.decode?i.decode().catch(()=>{}):Promise.resolve()),sleep(6000)])));
 let last=-1,stable=0;for(let k=0;k<20&&stable<3;k++){const h=document.documentElement.scrollHeight;stable=h===last?stable+1:0;last=h;await sleep(150)}
 return true}"""
INFO="""()=>{const vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return c.visibility!='hidden'&&c.display!='none'&&r.width>0&&r.height>0&&!e.closest('details:not([open]):not(summary)')};
 return [...document.images].map(i=>({src:(i.currentSrc||i.src).split('/').slice(3).join('/'),vis:vis(i),done:i.complete,nw:i.naturalWidth,nh:i.naturalHeight,lazy:i.loading=='lazy',w:i.getAttribute('width'),h:i.getAttribute('height'),alt:i.hasAttribute('alt'),card:!!i.closest('.ct-card'),top:Math.round(i.getBoundingClientRect().top+scrollY),hero:!!i.closest('.e-hero-visual,.ct-v2-hero'),err:!!i.dataset.ctFailed}))}"""
with sync_playwright() as p:
    b=launch(p)
    for vw,(w,h) in {'m390':(390,844),'d1440':(1440,900)}.items():
        for pg in pages:
            c=b.new_context(viewport={'width':w,'height':h});pa=c.new_page();pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='networkidle');pa.wait_for_timeout(400)
            pa.evaluate(SETTLE);inf=pa.evaluate(INFO);vis=[i for i in inf if i['vis']]
            bad=[i['src'] for i in vis if not(i['done'] and i['nw']>0 and i['nh']>0)]
            rep.check(f'IMG-VISIBLE-DECODED-{vw}-{pg}',not bad,bad[:4])
            rep.check(f'IMG-ALT-{vw}-{pg}',all(i['alt'] for i in inf),[i['src'] for i in inf if not i['alt']][:3])
            rep.check(f'IMG-DIMENSIONS-ATTR-{vw}-{pg}',all(i['w'] and i['h'] for i in vis),[i['src'] for i in vis if not(i['w'] and i['h'])][:3])
            if pg in ('index.html','iphone.html'):
                cnt=pa.evaluate("({st:document.documentElement.dataset.catalogState,n:document.querySelectorAll('#p4-new-grid .ct-card').length,s:document.querySelectorAll('#p4-store-grid .ct-card').length})")
                rep.check(f'CARDS-EXPECTED-COUNT-{vw}-{pg}',len(PRODUCTS)>0 and cnt['st']=='loaded' and cnt['n']+cnt['s']==len(PRODUCTS),{'expected':len(PRODUCTS),'groups':GRP,'got':cnt})
            cards=[i for i in vis if i['card']];rep.check(f'IMG-NO-EMPTY-CARD-{vw}-{pg}',all(i['nw']>0 for i in cards),len(cards))
            hero=[i for i in vis if i['hero']];rep.check(f'IMG-HERO-NOT-LAZY-{vw}-{pg}',all(not i['lazy'] for i in hero),[(i['src'],i['lazy']) for i in hero])
            if shots and pg in SHOT_PAGES:
                shots.mkdir(parents=True,exist_ok=True);f=shots/(pg.replace('/','-').replace('.html','')+f'-{w}.png');pa.screenshot(path=str(f),full_page=True)
                rep.check(f'SHOT-TAKEN-AFTER-STABLE-{vw}-{pg}',not bad and f.stat().st_size>5000,f.name)
            c.close()
    # lazy policy: below-fold ordinary images should be lazy somewhere in index (info) - and hidden wizard/detail images lazy
    pa=b.new_page(viewport={'width':390,'height':844});pa.goto(f'http://127.0.0.1:{port}/index.html',wait_until='networkidle')
    rep.check('IMG-HIDDEN-WIZARD-DETAIL-LAZY',pa.evaluate("['wizard-live-model-img','p4-detail-img'].every(i=>document.getElementById(i).loading=='lazy')"),'hidden-area images deferred')
    nc=b.new_context(viewport={'width':390,'height':844});na=nc.new_page();na.route('**/assets/js/generated/inline-*.js',lambda r:r.abort());na.goto(f'http://127.0.0.1:{port}/iphone.html',wait_until='load');na.wait_for_timeout(800)
    got=na.evaluate("document.querySelectorAll('#p4-new-grid .ct-card,#p4-store-grid .ct-card').length")
    rep.check('CARDS-NEGATIVE-BLOCKED-BUNDLE-DETECTED',got!=len(PRODUCTS) and got==0,{'expected':len(PRODUCTS),'got':got});nc.close()
    b.close()
sys.exit(rep.save())
