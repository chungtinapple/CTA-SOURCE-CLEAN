"""E2 actual public HTML/JS, local assets only. No purchase authorization in UI tests."""
from pathlib import Path
import functools,http.server,json,threading,hashlib,traceback
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3e/e2/current';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
results=[];errors=[];outbound=[]
def check(id,fn):
 try:
  value=fn();assert value is not False;results.append(dict(id=id,status='PASS',detail=value));print('PASS',id,flush=True)
 except Exception as ex:results.append(dict(id=id,status='FAIL',error=str(ex)));print('FAIL',id,ex,flush=True)
def need(v):assert v;return True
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
  p=b.new_page(viewport=dict(width=w,height=h),reduced_motion='reduce');p.set_default_timeout(5000);p.on('pageerror',lambda e:errors.append(str(e)))
  def route(rt):
   if rt.request.url.startswith(base):rt.continue_()
   else:outbound.append(rt.request.url);rt.abort()
  p.route('**/*',route);prefix=base+(str(Path(file).parent)+'/' if '/' in file else '')
  p.set_content((R/'ban-dang'/file).read_text().replace('<head>','<head><base href="'+prefix+'">',1),wait_until='domcontentloaded')
  p.wait_for_function('window.CTProductDetail' if file.startswith('may/') else 'window.ctEnhanced && document.querySelectorAll(".product-card").length===10');p.wait_for_timeout(100);return p
 try:
  for w,h in [(320,720),(360,800),(390,844),(412,915),(430,932),(768,1024),(1024,800),(1280,900),(1440,1000),(1920,1080)]:
   p=load('iphone.html',w,h)
   check(f'E2-CATALOG-{w}-layout-sidebar-or-sheet',lambda:need(p.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and p.locator('.e-hero').is_hidden() and p.locator('#ct-filter-panel').evaluate('(e)=>e.open')==(w>=768) and p.locator('.product-card').count()==10))
   if w in [390,430,1280,1440]:
    p.screenshot(path=str(S/f'catalog-{w}.png'))
    if w==1440:
     for y in range(0,p.evaluate('document.body.scrollHeight'),600):p.evaluate('y=>scrollTo(0,y)',y);p.wait_for_timeout(50)
     p.evaluate('scrollTo(0,0)');p.screenshot(path=str(S/'catalog-full-1440.png'),full_page=True)
   p.close();p=load('may/up_15pm_256.html',w,h)
   check(f'E2-DETAIL-{w}-layout-benefits-gated',lambda:need(p.evaluate('document.documentElement.scrollWidth<=innerWidth+1') and p.locator('.e-product-benefits a').count()==5 and p.locator('#detail-buy').get_attribute('href').startswith('https://zalo.me/') and p.locator('#detail-inventory').is_hidden() and p.locator('#detail-main-image').evaluate('e=>getComputedStyle(e).objectFit==="contain"&&e.naturalWidth>0')))
   if w in [390,430,1280,1440]:
    p.screenshot(path=str(S/f'product-{w}.png'))
    if w in [390,1440]:
     for y in range(0,p.evaluate('document.body.scrollHeight'),600):p.evaluate('y=>scrollTo(0,y)',y);p.wait_for_timeout(50)
     p.evaluate('scrollTo(0,0)');p.screenshot(path=str(S/f'product-full-{w}.png'),full_page=True)
   p.close()
  p=load('iphone.html');panel=p.locator('#ct-filter-panel');summary=panel.locator('summary');summary.click();p.wait_for_timeout(50)
  check('E2-FILTER-drawer-focus-inert',lambda:need(panel.get_attribute('aria-modal')=='true' and p.evaluate("document.getElementById('ct-filter-panel').contains(document.activeElement)&&document.querySelector('.ct-site-header').inert") and p.locator('.e-filter-backdrop').is_visible()))
  p.screenshot(path=str(S/'filter-open-390.png'))
  p.locator('#ct-close-filters').focus();p.keyboard.press('Tab')
  check('E2-FILTER-keyboard-stays-inside',lambda:need(p.evaluate("document.getElementById('ct-filter-panel').contains(document.activeElement)")))
  p.keyboard.press('Escape');p.wait_for_timeout(50)
  check('E2-FILTER-escape-restores-focus-background',lambda:need(not panel.evaluate('e=>e.open') and p.evaluate("document.activeElement===document.querySelector('#ct-filter-panel>summary')&&!document.querySelector('.ct-site-header').inert&&document.body.style.overflow===''")))
  summary.click();p.wait_for_timeout(50);p.locator('.e-filter-backdrop').click(position=dict(x=5,y=5));p.wait_for_timeout(50)
  check('E2-FILTER-backdrop-close',lambda:need(not panel.evaluate('e=>e.open') and p.locator('.e-filter-backdrop').is_hidden()))
  summary.click();p.select_option('#ct-filter-group','used');p.select_option('#ct-filter-model','PRO_MAX');p.select_option('#p4-filter-storage','256GB')
  check('E2-FILTER-combined-real-listings',lambda:need(p.locator('.product-card').count()==4 and p.locator('#ct-active-filters button').count()>=3))
  p.select_option('#ct-filter-stock','VERIFIED');check('E2-FILTER-no-unverified-stock',lambda:need(p.locator('.product-card').count()==0 and p.locator('.rc3a-empty').count()==1))
  p.locator('#ct-clear-filters').click();p.select_option('#p4-filter-price','UNDER_15')
  check('E2-FILTER-expired-is-not-zero',lambda:need(p.locator('.product-card').count()==0 and 'Giá cần được cập nhật' in p.locator('.rc3a-empty').inner_text()))
  p.locator('#ct-clear-filters').click();p.select_option('#ct-filter-group','used');p.select_option('#ct-filter-model','PRO_MAX');query=p.locator('#p4-url-preview').text_content();p.locator('#ct-close-filters').click();p.wait_for_timeout(50)
  q=load('iphone.html');q.evaluate('s=>{restoreStoreFiltersFromUrl(s);renderStorefrontView()}',query)
  check('E2-FILTER-url-roundtrip',lambda:need(q.locator('#ct-filter-group').input_value()=='used' and q.locator('#ct-filter-model').input_value()=='PRO_MAX' and q.locator('.product-card').count()==4));q.close()
  p.set_viewport_size(dict(width=1440,height=1000));p.wait_for_timeout(80)
  check('E2-FILTER-resize-clears-inert-and-opens-sidebar',lambda:need(panel.evaluate('e=>e.open') and p.locator('.e-filter-backdrop').is_hidden() and p.evaluate("!document.querySelector('.ct-site-header').inert")))
  p.evaluate("document.getElementById('ct-clear-filters').click()");p.locator('#p4-live-search').fill('15pm');p.wait_for_timeout(400)
  check('E2-SEARCH-abbreviation-real-product',lambda:need(p.locator('.product-card').count()==1));p.locator('#p4-live-search').fill('khong co mau may nay');p.wait_for_timeout(400)
  check('E2-SEARCH-empty-no-invention',lambda:need(p.locator('.product-card').count()==0 and p.locator('.rc3a-empty').count()==1));p.screenshot(path=str(S/'catalog-empty-1440.png'))
  p.locator('#p4-live-search').fill('');p.wait_for_timeout(400)
  p.locator('.rc3a-compare').first.click();p.locator('.rc3a-compare').nth(1).click()
  check('E2-COMPARE-existing-behavior',lambda:need(p.locator('#p4-compare-section').is_visible() and p.locator('.rc3a-compare[aria-pressed=true]').count()==2));p.close()
  p=load('may/up_15pm_256.html');img=p.locator('#detail-main-image');original=img.get_attribute('src');p.locator('#detail-next').click();p.wait_for_timeout(40)
  check('E2-GALLERY-next-changes-illustration',lambda:need(img.get_attribute('src')!=original and 'Ảnh minh họa' in p.locator('#detail-photo-caption').inner_text() and p.locator('#detail-inventory').is_hidden()))
  p.locator('.product-image-wrap').focus();p.keyboard.press('ArrowLeft')
  check('E2-GALLERY-keyboard-previous',lambda:need(img.get_attribute('src')==original))
  p.locator('#detail-zoom').click();p.wait_for_timeout(40)
  check('E2-GALLERY-zoom-matches-visible-photo',lambda:need(p.locator('#detail-zoom-dialog').evaluate('e=>e.open') and p.locator('#detail-zoom-image').get_attribute('src')==img.get_attribute('src')))
  p.screenshot(path=str(S/'zoom-390.png'));p.keyboard.press('Escape');p.wait_for_timeout(50)
  check('E2-GALLERY-zoom-close-clears-image-focus',lambda:need(not p.locator('#detail-zoom-dialog').evaluate('e=>e.open') and not p.locator('#detail-zoom-image').get_attribute('src') and p.evaluate("document.activeElement.id==='detail-zoom'")))
  p.locator('#detail-zoom').click();p.evaluate("document.dispatchEvent(new Event('visibilitychange'))");p.wait_for_timeout(40)
  check('E2-GALLERY-context-refresh-closes-zoom',lambda:need(not p.locator('#detail-zoom-dialog').evaluate('e=>e.open') and not p.locator('#detail-zoom-image').get_attribute('src')))
  p.locator('#detail-main-image').evaluate("e=>e.dispatchEvent(new Event('error'))");p.locator('#detail-zoom').click()
  check('E2-GALLERY-failed-photo-no-zoom',lambda:need(not p.locator('#detail-zoom-dialog').evaluate('e=>e.open')))
  p.select_option('#detail-illustration','4');p.wait_for_timeout(100)
  check('E2-GALLERY-valid-illustration-recovers',lambda:need(img.is_visible() and img.evaluate('e=>e.naturalWidth>0')))
  check('E2-DETAIL-real-variants-only',lambda:need(p.evaluate("(()=>{const d=JSON.parse(document.getElementById('product-detail-data').textContent);return [...document.querySelector('#detail-variant').options].every(o=>d.variants.some(v=>v.id===o.value));})()")))
  check('E2-DETAIL-no-policy-fiction',lambda:need('12 tháng' not in p.locator('.e-product-benefits').inner_text() and '24/7' not in p.locator('body').inner_text() and p.locator('#catalog-price').inner_text()=='Liên hệ báo giá'))
  p.close()
 except Exception:check('E2-HARNESS-COMPLETE',lambda:(_ for _ in ()).throw(Exception(traceback.format_exc())))
 check('E2-NO-JAVASCRIPT-ERROR',lambda:need(not errors));check('E2-NO-OUTBOUND-SERVICES',lambda:need(not outbound));b.close()
server.shutdown();out=dict(suite='rc3e-catalog-detail',tests=results,passed=sum(x['status']=='PASS' for x in results),failed=sum(x['status']=='FAIL' for x in results),mode='ACTUAL_PUBLIC_HTML_JS_LOCAL_RESOURCES_CONTENT_MODE',limitations=['No native navigation/reload acceptance','No physical iPhone/Safari or live service','Screens use actual unchanged expired price data'],screenshots={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in S.glob('*.png')});(E/'RESULTS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));raise SystemExit(bool(out['failed']))
