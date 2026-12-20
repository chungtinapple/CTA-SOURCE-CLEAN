"""E1 real static site + local Chromium; no live commerce or fake prices."""
from pathlib import Path
import argparse,datetime,functools,http.server,json,threading,urllib.request,hashlib
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3e/e1/current';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
results=[];errors=[]
def mark(id,fn):
 try:
  v=fn();assert v is not False;results.append({'id':id,'status':'PASS','detail':v});print('PASS',id,flush=True)
 except Exception as ex:results.append({'id':id,'status':'FAIL','error':str(ex)});print('FAIL',id,str(ex),flush=True)
def need(v):
 assert v;return True
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):
  # set_content uses an opaque document origin; permit only locked local font assets and public catalog input
  # in this loopback test fixture. No change to actual Public/Cloudflare headers.
  if self.headers.get('Origin')=='null' and self.path.split('?',1)[0] in ('/assets/typefaces/inter.woff2','/assets/typefaces/playfair.woff2','/assets/typefaces/playfair-italic.woff2','/products.json'):
   self.send_header('Access-Control-Allow-Origin','null')
   self.send_header('Vary','Origin')
  self.send_header('Cache-Control','no-store')
  super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R/'ban-dang')));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
mark('E1-HTTP-local-read',lambda:need(urllib.request.urlopen(base).status==200))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 probe=b.new_page();native={'status':'NOT_RUN'}
 try:probe.goto(base,wait_until='domcontentloaded',timeout=4000);native={'status':'PASS'}
 except Exception as ex:native={'status':'BLOCKED','reason':str(ex)}
 probe.close()
 for w,h in [(320,720),(360,800),(390,844),(412,915),(430,932),(768,1024),(1024,800),(1280,900),(1440,1000),(1920,1080)]:
  p=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce');page_errors=[];p.on('pageerror',lambda e:page_errors.append(str(e)))
  p.route('**/*',lambda rt: rt.continue_() if rt.request.url.startswith(base) else rt.abort())
  p.set_content((R/'ban-dang/index.html').read_text().replace('<head>','<head><base href="'+base+'">',1),wait_until='domcontentloaded');p.wait_for_function('window.ctEnhanced && document.querySelectorAll(".product-card").length===10')
  p.wait_for_timeout(80)
  mark(f'E1-{w}-layout',lambda:need(p.evaluate('''()=>{const a=['.ct-header-row','.e-hero','.e-featured-grid','.store-footer-inner'];return document.documentElement.scrollWidth<=innerWidth+1&&a.every(s=>{const r=document.querySelector(s).getBoundingClientRect();return r.x>=-1&&r.right<=innerWidth+1})}''')))
  mark(f'E1-{w}-honest-functional-home',lambda:need(p.locator('.e-hero-benefits a').count()==4 and p.locator('.e-hero-actions a').count()==2 and '12 tháng' not in p.locator('.e-hero').inner_text() and not page_errors))
  if w in [390,430,1280,1440]:
   p.screenshot(path=str(S/f'home-{w}.png'))
   if w in [390,1440]:
    for y in range(0,p.evaluate('document.body.scrollHeight'),600):p.evaluate('(y)=>window.scrollTo(0,y)',y);p.wait_for_timeout(40)
    p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(60);p.screenshot(path=str(S/f'home-full-{w}.png'),full_page=True)
    p.locator('.e-hero').screenshot(path=str(S/f'hero-{w}.png'))
  if w==390:
   p.locator('#btn-nav-menu').click();p.wait_for_timeout(60)
   mark('E1-menu-open-focus',lambda:need(p.locator('#ct-mobile-drawer').get_attribute('aria-hidden')=='false' and p.evaluate("document.getElementById('ct-mobile-drawer').contains(document.activeElement)")))
   p.screenshot(path=str(S/'menu-390.png'));p.keyboard.press('Escape')
   mark('E1-menu-escape-restores',lambda:need(p.locator('#ct-mobile-drawer').get_attribute('aria-hidden')=='true' and p.evaluate("document.activeElement.id==='btn-nav-menu'")))
   p.locator('#p4-live-search').fill('15 pro max');p.wait_for_timeout(400)
   mark('E1-search-real-data',lambda:need(p.locator('.product-card').count()==1));p.locator('#p4-live-search').fill('');p.wait_for_timeout(400)
   p.locator('.e-faq summary').first.click();mark('E1-faq-disclosure',lambda:need(p.locator('.e-faq details').first.evaluate('(e)=>e.open')))
   mark('E1-disabled-commerce',lambda:need(p.evaluate('Object.values(CT_PUBLIC.features).every(v=>v===false||typeof v!=="boolean")')))
  p.close()
 b.close()
server.shutdown();doc={'tests':results,'passed':sum(r['status']=='PASS' for r in results),'failed':sum(r['status']=='FAIL' for r in results),'nativeNavigation':native,'mode':'Actual public HTML/JS with localhost resources, set_content after documented navigation probe','liveVerified':False,'screenshots':{str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in S.glob('*.png')}}
(E/'RESULTS.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2));raise SystemExit(bool(doc['failed']))
