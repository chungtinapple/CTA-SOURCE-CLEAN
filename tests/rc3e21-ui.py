"""Actual E2.1 public HTML/JS; local HTTP assets. No live commerce, no data renewal."""
from pathlib import Path
import functools,http.server,json,threading,hashlib,traceback
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3e21/ui/current';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
results=[];errors=[];outbound=[]
def need(x):assert x;return True
def check(id,fn):
 try:
  val=fn();assert val is not False;results.append({'id':id,'status':'PASS','detail':val});print('PASS',id,flush=True)
 except Exception as ex:results.append({'id':id,'status':'FAIL','error':str(ex)});print('FAIL',id,ex,flush=True)
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):
  # set_content uses an opaque document origin; permit only locked local font assets and public catalog input
  # in this loopback test fixture. No change to actual Public/Cloudflare headers.
  if self.headers.get('Origin')=='null' and self.path.split('?',1)[0] in ('/assets/typefaces/inter.woff2','/assets/typefaces/playfair.woff2','/assets/typefaces/playfair-italic.woff2','/products.json'):
   self.send_header('Access-Control-Allow-Origin','null')
   self.send_header('Vary','Origin')
  self.send_header('Cache-Control','no-store')
  super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(R/'ban-dang')));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 def load(file,w=390,h=844):
  p=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce');p.set_default_timeout(5000);p.on('pageerror',lambda e:errors.append(str(e)))
  def route(rt):
   if rt.request.url.startswith(base):rt.continue_()
   else:outbound.append(rt.request.url);rt.abort()
  p.route('**/*',route);urlbase=base+('may/' if file.startswith('may/') else '')
  p.set_content((R/'ban-dang'/file).read_text().replace('<head>','<head><base href="'+urlbase+'">',1),wait_until='domcontentloaded');p.wait_for_function('window.CTProductDetail' if file.startswith('may/') else 'window.ctEnhanced && document.querySelectorAll(".product-card").length===10');p.wait_for_timeout(100);return p
 try:
  for w,h in [(320,720),(360,800),(390,844),(412,915),(430,932)]:
   p=load('index.html',w,h)
   check(f'E21-{w}-hero-geometry',lambda:need(p.evaluate('''()=>{const r=s=>document.querySelector(s).getBoundingClientRect(),text=r('.e-hero-description'),art=r('.e21-scene'),benefits=r('.e-hero-benefits'),cta=r('.e-hero-actions');return document.documentElement.scrollWidth<=innerWidth+1&&text.bottom<=art.top+1&&art.bottom<=benefits.top+1&&benefits.bottom<=cta.top+1&&art.left>=0&&art.right<=innerWidth}''')))
   check(f'E21-{w}-html-actions-real-and-tappable',lambda:need(p.locator('.e-hero-actions a').count()==2 and p.locator('.e-hero-benefits a').count()==4 and p.locator('.e-hero-actions a').evaluate_all('(es)=>es.every(e=>e.getBoundingClientRect().height>=44&&e.getBoundingClientRect().width>=44)') and p.locator('.e21-scene img').evaluate('''e=>{const mobile=innerWidth<768,asset=mobile?'ct-hero-polished-mobile.webp':'ct-hero-polished-desktop.webp',width=mobile?872:1672;return e.complete&&e.naturalWidth===width&&e.naturalHeight===941&&e.currentSrc.includes(asset)&&e.getAttribute('alt').includes('hình tạo bằng AI')&&getComputedStyle(e).transform==='none'}''')))
   p.screenshot(path=str(S/f'home-{w}.png'));p.close();p=load('iphone.html',w,h)
   p.locator('#ct-filter-panel summary').click();p.wait_for_timeout(80)
   check(f'E21-{w}-drawer-chips-accessible',lambda:need(p.locator('.e21-option').count()>0 and p.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and p.locator('.e21-option').evaluate_all('(es)=>es.every(e=>e.getBoundingClientRect().height>=44)') and p.locator('#ct-filter-panel').get_attribute('aria-modal')=='true'))
   if w==390:p.screenshot(path=str(S/'filter-390.png'))
   p.keyboard.press('Escape');p.close()
  p=load('iphone.html',1440,1000)
  check('E21-chips-existing-options-only',lambda:need(p.evaluate('''()=>[...document.querySelectorAll('.e21-option-grid')].every(g=>[...g.querySelectorAll('button')].every(b=>[...document.getElementById(g.dataset.select).options].some(o=>o.value===b.dataset.value)))''')))
  check('E21-quick-options-unique-without-native-mutation',lambda:need(p.evaluate('''()=>{const select=document.getElementById('ct-filter-color'),options=[...select.options].filter(o=>o.value!=='ALL'),expected=[...new Set(options.map(o=>o.value))],buttons=[...document.querySelectorAll('[data-select="ct-filter-color"] button')].map(b=>b.dataset.value);return expected.length===6&&options.length===12&&buttons.length===expected.length&&new Set(buttons).size===buttons.length&&buttons.every(v=>expected.includes(v))&&select.value==='ALL'}''')))
  check('E21-storage-no-unsupported-quick-choice',lambda:need(p.locator('[data-select="p4-filter-storage"] button[data-value="64GB"]').count()==0))
  p.locator('[data-select="p4-filter-storage"] button[data-value="256GB"]').click();p.wait_for_timeout(80)
  check('E21-storage-updates-engine-and-chip',lambda:need(p.locator('#p4-filter-storage').input_value()=='256GB' and p.locator('[data-select="p4-filter-storage"] button[data-value="256GB"]').get_attribute('aria-pressed')=='true' and p.locator('#ct-active-filters button').count()>0))
  query=p.locator('#p4-url-preview').text_content();count=p.locator('.product-card').count();q=load('iphone.html',1440,1000);q.evaluate('s=>{restoreStoreFiltersFromUrl(s);renderStorefrontView()}',query);q.wait_for_timeout(90)
  check('E21-url-restoration-syncs-chips',lambda:need(q.locator('.product-card').count()==count and q.locator('[data-select="p4-filter-storage"] button[data-value="256GB"]').get_attribute('aria-pressed')=='true'));q.close()
  p.locator('[data-select="p4-filter-storage"] button[data-value="256GB"]').click();p.wait_for_timeout(80)
  check('E21-chip-toggle-clears-only-field',lambda:need(p.locator('#p4-filter-storage').input_value()=='ALL' and p.locator('.product-card').count()==10))
  p.locator('[data-select="ct-filter-color"] button').first.click();p.wait_for_timeout(80)
  check('E21-color-filter-from-source-label',lambda:need(p.locator('#ct-filter-color').input_value()!='ALL' and p.locator('.product-card').count()<10))
  p.locator('#ct-clear-filters').click();p.wait_for_timeout(80)
  check('E21-clear-removes-all-chip-selections',lambda:need(p.locator('.e21-option[aria-pressed="true"]').count()==0 and p.locator('.product-card').count()==10))
  p.locator('[data-select="ct-filter-condition"] button').first.focus();p.keyboard.press('Enter');p.wait_for_timeout(80)
  check('E21-keyboard-condition-chip',lambda:need(p.locator('#ct-filter-condition').input_value()!='ALL'))
  p.locator('#ct-clear-filters').click();p.select_option('#ct-filter-stock','VERIFIED');p.wait_for_timeout(80)
  check('E21-verified-inventory-never-invented',lambda:need(p.locator('.product-card').count()==0))
  p.locator('#ct-clear-filters').click();p.select_option('#p4-filter-price','UNDER_15');p.wait_for_timeout(50)
  check('E21-price-unknown-not-zero',lambda:need(p.locator('.product-card').count()==0))
  p.locator('#ct-clear-filters').click();p.wait_for_timeout(50);p.screenshot(path=str(S/'catalog-1440.png'))
  check('E21-A19-event-handler-still-executes',lambda:need(p.evaluate('''()=>{let n=0;const previous=window.handleCtImageError;window.handleCtImageError=()=>{n++};const control=document.createElement('img');document.body.append(control);control.dispatchEvent(new Event('error'));const delegated=n;n=0;document.getElementById('wizard-live-model-img').dispatchEvent(new Event('error'));control.remove();window.handleCtImageError=previous;return delegated===1&&n===delegated+1}''')));p.close()
  p=load('index.html',1440,1000);p.screenshot(path=str(S/'home-1440.png'));p.locator('.e-hero').screenshot(path=str(S/'hero-1440.png'))
  check('E21-decor-not-used-as-UI',lambda:need(p.locator('.e-hero h1').inner_text().startswith('Bảo hành rõ ràng.') and p.locator('.e21-scene button,.e21-scene a,.e21-scene map').count()==0 and p.locator('.e21-scene img').get_attribute('src').startswith('assets/illustrations/')))
  check('E21-reduced-motion-and-gates',lambda:need(p.evaluate('matchMedia("(prefers-reduced-motion:reduce)").matches && Object.values(CT_PUBLIC.features).every(x=>x===false||typeof x!=="boolean")')))
  # Static reference page uses the actual runtime fonts; no Playfair substitution claim.
  p.close()
 except Exception:results.append({'id':'E21-HARNESS','status':'FAIL','error':traceback.format_exc()});print(traceback.format_exc())
 check('E21-no-console-errors',lambda:need(not errors));check('E21-no-external-font-or-services',lambda:need(not outbound));b.close()
server.shutdown();out={'tests':results,'passed':sum(r['status']=='PASS' for r in results),'failed':sum(r['status']=='FAIL' for r in results),'mode':'ACTUAL_PUBLIC_HTML_JS_LOCAL_RESOURCES_CONTENT_MODE','liveVerified':False,'screenshots':{p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in S.glob('*.png')}};(E/'RESULTS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');raise SystemExit(bool(out['failed']))
