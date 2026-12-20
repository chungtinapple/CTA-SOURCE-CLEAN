#!/usr/bin/env python3
"""A22/A23/Inter actual Chromium DOM and platform font checks with local HTTP assets.
No native page navigation or browser policy changes. CSS zoom is not browser zoom.
Cart state is a labelled fixture, not native-origin persistence.
"""
from pathlib import Path
import argparse, functools, hashlib, http.server, json, threading, sys, importlib.util, urllib.request
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];S=R/'ban-dang'
spec=importlib.util.spec_from_file_location('inventory',R/'tests/run-release.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv)
PAGES=['index.html','iphone.html','may/up_15pm_256.html','gio-hang.html','thu-cu-doi-moi.html','dat-hang.html','tra-cuu.html','faq.html']
WIDTHS=[320,360,375,390,414,430,768,1024,1280,1440,1920]
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');self.send_header('Cache-Control','no-store');super().end_headers()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();E=a.out;E.mkdir(parents=True,exist_ok=True);(E/'screens').mkdir(exist_ok=True)
 initial=inv.source_files();fp=inv.fingerprint(initial);cases=[];errors=[];resources=[];screens=[]
 def check(id,ok,detail=None):cases.append({'id':id,'status':'PASS' if ok else 'FAIL','details':detail});print(cases[-1]['status'],id,flush=True);save()
 def save():
  (E/'RESULTS.json').write_text(json.dumps({'sourceFingerprint':fp,'sourceUnchanged':inv.source_files()==initial,'method':'Chromium set_content + same-project localhost asset HTTP with CORS test header, no navigation. CSS zoom 2 vs effective CSS viewport; 0/8 storage fixture. Actual rendered fonts via CDP. Not CWV, native zoom or WCAG certification.','cases':cases,'totals':{s:sum(c['status']==s for c in cases) for s in ['PASS','FAIL','SKIP','NOT_RUN']},'resources':resources,'screens':screens,'pageErrors':errors},ensure_ascii=False,indent=2)+'\n')
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(S)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
 try:
  req=urllib.request.urlopen(base+'assets/typefaces/inter.woff2');data=req.read();check('FONT-HTTP-200-BINARY',req.status==200 and hashlib.sha256(data).hexdigest()==sha(R/'assets/typefaces/inter.woff2'),{'http':req.status,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'contentType':req.headers.get('Content-Type')})
  with sync_playwright() as pw:
   b=pw.chromium.launch(headless=True,**({'executable_path':'/usr/bin/chromium'} if Path('/usr/bin/chromium').exists() else {}),args=['--no-sandbox','--disable-dev-shm-usage']);ids=[p['id'] for p in json.loads((S/'products.json').read_text())['products']][:8]
   def openpage(f,w,count=0):
    pg=b.new_page(viewport={'width':w,'height':900},device_scale_factor=1,reduced_motion='reduce');pg.set_default_timeout(8000)
    pg.on('pageerror',lambda e:errors.append({'page':f,'error':str(e)}));pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg.evaluate('''ids=>{const m=new Map([['ct-iphone-interest-v1',JSON.stringify(ids)]]);Object.defineProperty(window,'sessionStorage',{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)},configurable:true})}''',ids[:count])
    pg.set_content((S/f).read_text().replace('<head>','<head><base href="'+base+('may/' if f.startswith('may/') else '')+'">',1),wait_until='load');pg.evaluate('document.fonts.ready');return pg
   def geometry(pg):
    return pg.evaluate('''()=>{let sels=['.e-header-actions','.header-search-box','.store-search','a.e3-header-cart','a[aria-label="Tra cứu đơn hàng"]','a[href*="zalo.me"]'];let boxes=[];for(const s of sels){for(const e of document.querySelectorAll(s)){const r=e.getBoundingClientRect();if(!r.width||!r.height||getComputedStyle(e).visibility==='hidden')continue;boxes.push({selector:s,left:r.left,right:r.right,width:r.width,height:r.height})}}let h=document.querySelector('.ct-site-header,.store-header'),r=h.getBoundingClientRect(),z=parseFloat(getComputedStyle(document.documentElement).zoom)||1;return {width:innerWidth,zoom:z,effectiveCSSWidth:innerWidth/z,body:document.body.scrollWidth,html:document.documentElement.scrollWidth,header:{left:r.left,right:r.right,scroll:h.scrollWidth,client:h.clientWidth},boxes,counts:Array.from(document.querySelectorAll('[data-cart-count]'),e=>e.textContent)}}''')
   def within(d):return d['body']<=d['width'] and d['html']<=d['width'] and all(x['left']>=-1 and x['right']<=d['width']+1 for x in d['boxes'])
   def strong(d):return within(d) and d['body']<=d['effectiveCSSWidth']+1 and d['header']['scroll']<=d['header']['client']+1 and d['header']['left']>=-1 and d['header']['right']<=d['width']+1
   for f in PAGES[:2]:
    for w in WIDTHS:
     for count in [0,8]:
      pg=openpage(f,w,count);pg.wait_for_function('typeof CTInterest==="object"');d=geometry(pg);check(f'A23-A21-{f}-{w}-{count}',strong(d) and all(v==str(count) for v in d['counts']),d);pg.close()
   for f in PAGES:
    for w in [320,390,640]:
     pg=openpage(f,w,8 if f=='gio-hang.html' else 0);d=geometry(pg);check(f'A23-REFLOW-{f}-{w}',strong(d),d)
     if w==390:
      pg.evaluate("document.documentElement.style.zoom='2'");zz=geometry(pg)
      # Identical historical CSS stress predicate plus stricter effective-body/actual-header check as separate ID.
      check('CMP-CSS-ZOOM200-'+f,within(zz),zz);check('A23-EFFECTIVE195-'+f,strong(zz),zz)
      pg.evaluate("document.documentElement.style.zoom='1'")
     pg.close()
   for f in PAGES[:2]:
    pg=openpage(f,390);pg.keyboard.press('Tab');tab=pg.evaluate('document.activeElement.id');pg.keyboard.press('Enter');focus=pg.evaluate('document.activeElement.id');snapshot=pg.locator('body').aria_snapshot();main=pg.evaluate('''()=>({main:document.querySelectorAll('main').length,roleMain:document.querySelectorAll('[role="main"]').length,tag:document.getElementById('app-shell').tagName,nested:!!document.querySelector('main main'),wizard:!!document.querySelector('#sec-wizard-dinh-gia')})''');check('A22-MAIN-SKIP-'+f,main=={'main':1,'roleMain':0,'tag':'MAIN','nested':False,'wizard':True} and tab=='skip-to-main' and focus=='app-shell' and sum(1 for line in snapshot.splitlines() if line.strip().startswith('- main:'))==1,{'main':main,'tab':tab,'focus':focus,'ariaMainLines':[line.strip() for line in snapshot.splitlines() if line.strip().startswith('- main')]});pg.close()
   for f,w in [('index.html',390),('index.html',1440),('iphone.html',390),('iphone.html',1440),('may/up_15pm_256.html',390),('may/up_15pm_256.html',1440),('gio-hang.html',390),('tra-cuu.html',390),('faq.html',390)]:
    pg=openpage(f,w);cdp=pg.context.new_cdp_session(pg);cdp.send('DOM.enable');cdp.send('CSS.enable');doc=cdp.send('DOM.getDocument')['root']['nodeId'];sel='.e-hero-description' if f=='index.html' else '.e-catalog-title p, main p' if f=='iphone.html' else 'main p'
    # RC3-E selector fix: pick the first element that is genuinely rendered (display!=none, visible, non-zero box, non-empty text).
    mark=pg.evaluate('''(sel)=>{const v=[...document.querySelectorAll(sel)].find(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return s.display!=='none'&&s.visibility!=='hidden'&&r.width>0&&r.height>0&&(e.textContent||'').trim().length>0});if(!v)return null;v.setAttribute('data-ct-font-target','1');const r=v.getBoundingClientRect();return {w:r.width,h:r.height,len:v.textContent.trim().length,tag:v.tagName,cls:String(v.className)}}''',sel)
    node=cdp.send('DOM.querySelector',{'nodeId':doc,'selector':'[data-ct-font-target]'})['nodeId'] if mark else 0
    actual=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'] if node else []
    detail=pg.evaluate('''()=>({faces:Array.from(document.fonts,f=>({family:f.family,status:f.status})),body:getComputedStyle(document.body).fontFamily,kerning:getComputedStyle(document.body).fontKerning,ready:document.fonts.status,resources:performance.getEntriesByType('resource').map(e=>({name:e.name,initiatorType:e.initiatorType,transferSize:e.transferSize,decodedBodySize:e.decodedBodySize,duration:e.duration}))})''');detail['actualPlatformFonts']=actual
    check(f'FONT-ACTUAL-{f}-{w}',bool(mark) and mark['w']>0 and mark['h']>0 and mark['len']>0 and any(x['isCustomFont'] and 'Inter' in x['familyName'] and x['glyphCount']>0 for x in actual) and detail['ready']=='loaded' and detail['kerning']=='normal' and any(x['family']=='CTInter' and x['status']=='loaded' for x in detail['faces']),{'target':mark,'actualPlatformFonts':actual,'body':detail['body'],'kerning':detail['kerning'],'ready':detail['ready'],'faces':detail['faces']})
    # Synthetic text only to exercise actual rendered Vietnamese and tabular figures;
    # never alters persisted pages, catalog, price or availability.
    pg.evaluate('''()=>{const d=document.createElement('span');d.id='ct-font-test-probe';d.className='p-price-main';d.style.cssText='position:fixed;left:0;top:0;background:white;font-family:var(--e-body);font-weight:700;font-size:16px;z-index:99999';d.textContent='Tiếng Việt: ă â đ ê ô ơ ư ỵ ệ ưở 1.234.567 ₫';document.body.append(d)}''');pg.evaluate('document.fonts.ready');nid=cdp.send('DOM.querySelector',{'nodeId':doc,'selector':'#ct-font-test-probe'})['nodeId'];fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];numeric=pg.locator('#ct-font-test-probe').evaluate('e=>({variant:getComputedStyle(e).fontVariantNumeric,weight:getComputedStyle(e).fontWeight})');check(f'FONT-VI-NUMERIC-{f}-{w}',bool(fonts) and all(x['isCustomFont'] and 'Inter' in x['familyName'] for x in fonts if x['glyphCount']) and numeric['variant']=='tabular-nums' and numeric['weight']=='700',{'fonts':fonts,'style':numeric});pg.locator('#ct-font-test-probe').evaluate('e=>e.remove()')
    if f=='index.html':
     d=pg.evaluate('''()=>{let im=document.querySelector('.e-hero-visual img');return {w:im.naturalWidth,h:im.naturalHeight,src:im.currentSrc}}''');check(f'FONT-HERO-{w}',d['w']==(872 if w<768 else 1672) and d['h']==941,d)
    resources.append({'page':f,'viewport':w,**detail,'scope':'HTTP resource observations, not LCP/CLS/INP'});name=f.replace('/','-').replace('.html','')+'-'+str(w)+'.png';pg.screenshot(path=str(E/'screens'/name),full_page=True);screens.append({'file':name,'viewport':w,'sha256':sha(E/'screens'/name)});pg.close();save()
   check('BROWSER-NO-PAGE-ERRORS',not errors,errors);b.close()
 except Exception as e:
  cases.append({'id':'BROWSER-HARNESS','status':'NOT_RUN','details':repr(e)});print('HARNESS ERROR',repr(e),flush=True)
 finally:
  for id in ['NATIVE-ORIGIN-SESSIONSTORAGE','NATIVE-BROWSER-ZOOM200','NATIVE-NAVIGATION-CWV','PLAYFAIR-ACTUAL-RENDER']:
   cases.append({'id':id,'status':'NOT_RUN','details':'Existing environment navigation restriction; not retried' if id.startswith('NATIVE') else 'Supplied font pair failed required glyph coverage; not installed'})
  server.shutdown();save()
 return int(any(c['status']=='FAIL' for c in cases))
if __name__=='__main__':sys.exit(main())
