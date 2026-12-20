#!/usr/bin/env python3
"""Supplemental actual DOM checks on static build. Not a navigation CWV test.
Opaque-origin storage fixture is deliberately labelled; native origin is separate.
No production requests; no change to browser security policy.
"""
from pathlib import Path
import argparse, functools, http.server, threading, json, hashlib, sys, time, importlib.util
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]; S=R/'ban-dang'
spec=importlib.util.spec_from_file_location('inventory',R/'tests/run-release.py'); inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv)
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');self.send_header('Cache-Control','no-store');super().end_headers()
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();E=a.out;E.mkdir(parents=True,exist_ok=True)
 initial=inv.source_files();fp=inv.fingerprint(initial);cases=[];metrics=[];screens=[];errors=[]
 def check(id,ok,detail=None):
  cases.append({'id':id,'status':'PASS' if ok else 'FAIL','details':detail});print(cases[-1]['status'],id,flush=True)
 def save():
  (E/'RESULTS.json').write_text(json.dumps({'sourceFingerprint':fp,'sourceUnchanged':inv.source_files()==initial,'method':'Chromium set_content + localhost asset HTTP; sessionStorage fixture for simulated 0/8 counts; CSS zoom and keyboard; no native navigation claims','cases':cases,'totals':{s:sum(c['status']==s for c in cases) for s in ['PASS','FAIL','SKIP','NOT_RUN']},'resourceObservations':metrics,'screens':screens,'pageErrors':errors},ensure_ascii=False,indent=2)+'\n')
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(S)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
 try:
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
   ids=[p['id'] for p in json.loads((S/'products.json').read_text())['products']][:8]
   def page(f,w,count=0):
    pg=b.new_page(viewport={'width':w,'height':900},device_scale_factor=1,reduced_motion='reduce');pg.set_default_timeout(5000)
    pg.on('pageerror',lambda e:errors.append({'page':f,'error':str(e)}));pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.evaluate('''ids=>{const m=new Map([['ct-iphone-interest-v1',JSON.stringify(ids)]]);Object.defineProperty(window,'sessionStorage',{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)},configurable:true})}''',ids[:count])
    pg.set_content((S/f).read_text().replace('<head>','<head><base href="'+base+('may/' if f.startswith('may/') else '')+'">',1),wait_until='load');pg.evaluate('document.fonts.ready');return pg
   def geometry(pg):
    return pg.evaluate('''()=>{let sels=['.e-header-actions','.header-search-box','.store-search','a.e3-header-cart','a[aria-label="Tra cứu đơn hàng"]','a[href*="zalo.me"]'];let boxes=[];for(const s of sels){for(const e of document.querySelectorAll(s)){const r=e.getBoundingClientRect();if(!r.width||!r.height||getComputedStyle(e).visibility==='hidden')continue;boxes.push({selector:s,left:r.left,right:r.right,width:r.width,height:r.height})}}return {width:innerWidth,body:document.body.scrollWidth,html:document.documentElement.scrollWidth,boxes,counts:Array.from(document.querySelectorAll('[data-cart-count]'),e=>e.textContent)}}''')
   for w in [320,360,375,390,414,430,768,1024,1280,1440,1920]:
    for count in [0,8]:
     pg=page('index.html',w,count);pg.wait_for_function('typeof CTInterest==="object"');d=geometry(pg);check(f'CMP-A21-{w}-{count}',d['body']<=w and d['html']<=w and all(x['left']>=-1 and x['right']<=w+1 for x in d['boxes']) and all(v==str(count) for v in d['counts']),d);pg.close();save()
   for f in ['index.html','iphone.html','may/up_15pm_256.html','gio-hang.html','thu-cu-doi-moi.html','dat-hang.html','tra-cuu.html','faq.html']:
    pg=page(f,390,8 if f=='gio-hang.html' else 0);d=geometry(pg);check('CMP-MOBILE-'+f,d['body']<=390 and d['html']<=390,d)
    # Actual browser DOM CSS zoom. Distinct from browser-level zoom UI.
    pg.evaluate("document.documentElement.style.zoom='2'");zz=geometry(pg);check('CMP-CSS-ZOOM200-'+f,zz['body']<=390 and zz['html']<=390 and all(x['left']>=-1 and x['right']<=391 for x in zz['boxes']),zz)
    pg.close();save()
   for w in [390,1440]:
    pg=page('index.html',w);pg.wait_for_function("document.querySelector('.e-hero-visual img').naturalWidth>0");d=pg.evaluate('''()=>{let im=document.querySelector('.e-hero-visual img'),hero=document.querySelector('.e-hero h1'),cs=getComputedStyle(hero),body=getComputedStyle(document.body),r=performance.getEntriesByType('resource');return {hero:{naturalWidth:im.naturalWidth,naturalHeight:im.naturalHeight,currentSrc:im.currentSrc},computed:{title:cs.fontFamily,body:body.fontFamily},fontFaces:Array.from(document.fonts,f=>({family:f.family,status:f.status})),resourceCount:r.length,localTransferBytes:r.reduce((s,x)=>s+x.transferSize,0),resourceEntries:r.map(x=>({name:x.name,initiatorType:x.initiatorType,duration:x.duration,transferSize:x.transferSize}))}}''');metrics.append({'page':'home','viewport':w,**d,'scope':'set_content resource timing only; no navigation-based LCP/CLS/INP'});check(f'CMP-HERO-{w}',d['hero']['naturalWidth']==(872 if w<768 else 1672) and d['hero']['naturalHeight']==941,d['hero']);pg.screenshot(path=str(E/f'home-{w}.png'),full_page=True);screens.append({'file':f'home-{w}.png','viewport':w,'sha256':hashlib.sha256((E/f'home-{w}.png').read_bytes()).hexdigest()});pg.close();save()
   pg=page('may/up_15pm_256.html',390);pg.locator('#detail-zoom').focus();pg.keyboard.press('Enter');pg.wait_for_timeout(100);op=pg.locator('#detail-zoom-dialog').evaluate('(e)=>e.open');check('CMP-MODAL-KEYBOARD-OPEN',op);inside=pg.evaluate("document.getElementById('detail-zoom-dialog').contains(document.activeElement)");check('CMP-MODAL-FOCUS-INSIDE',inside);pg.keyboard.press('Escape');pg.wait_for_timeout(100);check('CMP-MODAL-ESC-RETURN',pg.evaluate("!document.getElementById('detail-zoom-dialog').open&&document.activeElement.id==='detail-zoom'"));pg.close();save()
   pg=page('faq.html',390);sm=pg.locator('main summary').first;sm.focus();before=sm.evaluate('(e)=>e.parentElement.open');pg.keyboard.press('Enter');after=sm.evaluate('(e)=>e.parentElement.open');check('CMP-FAQ-KEYBOARD',before!=after);pg.close();save()
   pg=b.new_page();pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
   try: pg.goto(base+'index.html',wait_until='load',timeout=5000); detail='Navigation available; native storage requires full separate workflow; not counted here.'
   except Exception as e: detail=str(e)
   cases.append({'id':'CMP-NATIVE-ORIGIN-AVAILABILITY','status':'NOT_RUN','details':detail});pg.close();b.close();check('CMP-NO-PAGE-ERRORS',not errors,errors)
 except Exception as e:
  cases.append({'id':'CMP-HARNESS-ERROR','status':'NOT_RUN','details':str(e)});print(str(e),flush=True)
 finally:server.shutdown();save()
 return int(any(x['status']=='FAIL' for x in cases))
if __name__=='__main__':sys.exit(main())
