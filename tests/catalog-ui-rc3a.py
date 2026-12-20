"""RC3-A rendered source checks. Real Chromium + local files, not real hosting or iPhone."""
from pathlib import Path
import datetime,functools,http.server,json,re,threading,time,sys
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3a';S=E/'screens/after';S.mkdir(parents=True,exist_ok=True)
results=[];perf=[];errors=[];outbound=[]
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(R)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
clock=int(datetime.datetime.fromisoformat('2026-12-02T09:00:00+07:00').timestamp()*1000)
def need(v,note='Assertion failed'):
 if not v:raise AssertionError(note)
def mark(id,fn):
 try:detail=fn();results.append(dict(id=id,status='PASS',detail=detail));print('PASS',id,flush=True)
 except Exception as ex:results.append(dict(id=id,status='FAIL',error=str(ex)));print('FAIL',id,str(ex),flush=True)
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 def new(w=390,h=844,failimages=False):
  p=browser.new_page(viewport={'width':w,'height':h},reduced_motion='reduce');p.on('pageerror',lambda e:errors.append(str(e)))
  def route(rt):
   if not rt.request.url.startswith(base):outbound.append(rt.request.url);rt.abort()
   elif failimages and '/images/products/' in rt.request.url:rt.abort()
   else:rt.continue_()
  p.route('**/*',route);p.evaluate('''t=>{window.__clock=t;const D=Date;window.Date=class extends D{constructor(...a){super(...(a.length?a:[__clock]));}static now(){return __clock;}}}''',clock);return p
 def load(p,file='index.html'):
  h=(R/file).read_text();prefix=base+(str(Path(file).parent)+'/' if '/' in file else '');h=h.replace('<head>','<head><base href="'+prefix+'">',1);start=time.perf_counter();p.set_content(h,wait_until='domcontentloaded');p.wait_for_timeout(180)
  if file=='index.html':p.wait_for_function('window.ctEnhanced && document.querySelectorAll(".product-card").length===10')
  return round((time.perf_counter()-start)*1000,1)
 def reset(p):p.evaluate("document.getElementById('ct-clear-filters').click()")
 def count(p):return p.locator('.product-card').count()
 p=new()
 try:p.goto(base,wait_until='domcontentloaded',timeout=5000);native={'status':'LOCAL_PASS','scope':'native navigation probe only'}
 except Exception as ex:native={'status':'BLOCKED','reason':str(ex)}
 p.context.close()
 for w,h in [(360,640),(390,844),(412,915),(768,1024),(1024,768),(1366,768),(1440,1000),(1920,1080)]:
  p=new(w,h);start_errors=len(errors);ms=load(p);tag=str(w)
  mark('RC3A-VIEW-'+tag+'-all-10-source-products',lambda:need(count(p)==10))
  mark('RC3A-VIEW-'+tag+'-no-horizontal-overflow',lambda:need(p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')))
  mark('RC3A-VIEW-'+tag+'-major-elements-within-screen',lambda:need(p.evaluate('''[...document.querySelectorAll('.product-card,.rc3a-hero,#ct-filter-panel,.ct-header-row')].every(e=>{const r=e.getBoundingClientRect();return r.x>=-1&&r.right<=innerWidth+1;})''')))
  mark('RC3A-VIEW-'+tag+'-card-row-alignment',lambda:need(p.evaluate('''()=>{for(const grid of document.querySelectorAll('#p4-new-grid,#p4-store-grid')){const rows={};for(const c of grid.querySelectorAll('.product-card')){const r=c.getBoundingClientRect(),key=Math.round(r.top);(rows[key]||=[]).push(c);}for(const row of Object.values(rows)){for(const sel of ['.ct-price-row','.ct-card-actions']){const a=row.map(c=>c.querySelector(sel).getBoundingClientRect().top);if(Math.max(...a)-Math.min(...a)>1)return false;}}}return true;}''')))
  mark('RC3A-VIEW-'+tag+'-square-images',lambda:need(p.evaluate('''[...document.querySelectorAll('.product-card .ct-thumb-box')].every(e=>{const r=e.getBoundingClientRect();return Math.abs(r.height-r.width)<2})''')))
  mark('RC3A-VIEW-'+tag+'-primary-targets-44',lambda:need(p.evaluate('''[...document.querySelectorAll('.ct-v2-actions a,.p4-btn-view-detail,.rc3a-card-chat,.rc3a-compare,#btn-nav-menu,#ct-filter-panel>summary,#p4-live-search')].filter(e=>e.getClientRects().length).every(e=>{const r=e.getBoundingClientRect();return r.width>=43.9&&r.height>=43.9;})''')))
  mark('RC3A-VIEW-'+tag+'-honest-customer-copy',lambda:need(not re.search(r'FEATURE_DISABLED|Google Apps Script|\bbackend\b|up_[a-z0-9_]+|bán chạy|sẵn hàng|giảm giá|RC\.\d',p.locator('body').inner_text(),re.I)))
  mark('RC3A-VIEW-'+tag+'-photos-labelled',lambda:need(p.locator('.ct-photo-label').count()==10))
  mark('RC3A-VIEW-'+tag+'-real-series-only',lambda:need(p.locator('#p4-series-pills button').count()==6))
  mark('RC3A-VIEW-'+tag+'-drawer-inert-when-closed',lambda:need(p.locator('#ct-mobile-drawer').evaluate('(e)=>e.inert')))
  p.screenshot(path=str(S/f'{w}x{h}-home.png'))
  if w<768:
   mark('RC3A-VIEW-'+tag+'-product-in-first-screen',lambda:need(p.locator('.e-hero h1').bounding_box()['y']<h-40 and p.locator('.e-hero-actions a').count()==2 and p.locator('.e-desktop-nav a[href="iphone.html"]').count()==1))
   p.locator('#btn-nav-menu').click();p.wait_for_timeout(80)
   mark('RC3A-MENU-'+tag+'-open-and-focus',lambda:need(p.locator('#ct-mobile-drawer').get_attribute('aria-hidden')=='false' and p.evaluate("document.activeElement.id==='btn-drawer-close'")))
   p.keyboard.press('Shift+Tab');mark('RC3A-MENU-'+tag+'-keyboard-trapped',lambda:need(p.evaluate("document.getElementById('ct-mobile-drawer').contains(document.activeElement)")))
   p.screenshot(path=str(S/f'{w}x{h}-menu.png'));p.keyboard.press('Escape');mark('RC3A-MENU-'+tag+'-escape-focus-restored',lambda:need(p.locator('#ct-mobile-drawer').evaluate('(e)=>e.inert') and p.evaluate("document.activeElement.id==='btn-nav-menu'")))
  elif w<1100:
   p.locator('#btn-nav-menu').click();mark('RC3A-MENU-'+tag+'-desktop-open',lambda:need(p.locator('#nav-dropdown-wrap').evaluate("e=>e.classList.contains('open')")));p.keyboard.press('Escape');mark('RC3A-MENU-'+tag+'-desktop-escape',lambda:need(p.locator('#btn-nav-menu').get_attribute('aria-expanded')=='false'))
  else:
   nav=p.locator('.e-desktop-nav');mark('RC3A-MENU-'+tag+'-desktop-open',lambda:need(nav.is_visible() and nav.locator('a').count()==7));nav.locator('a').first.focus();p.keyboard.press('Escape');mark('RC3A-MENU-'+tag+'-desktop-escape',lambda:need(p.evaluate("document.activeElement===document.querySelector('.e-desktop-nav a')") and p.locator('#ct-mobile-drawer').evaluate('e=>e.inert')))
  p.locator('#ct-filter-panel').evaluate('(e)=>e.open=true');p.locator('#ct-filter-panel').scroll_into_view_if_needed()
  mark('RC3A-FILTER-'+tag+'-label-and-size',lambda:need(p.evaluate('''[...document.querySelectorAll('#ct-filter-panel select')].every(e=>{const r=e.getBoundingClientRect();return !!e.getAttribute('aria-label')&&r.width>=44&&r.height>=44&&r.right<=innerWidth+1;})''')))
  if w in [390,1440]:p.screenshot(path=str(S/f'{w}x{h}-filters.png'))
  p.select_option('#ct-filter-group','used');p.select_option('#ct-filter-model','PRO_MAX');p.select_option('#p4-filter-storage','256GB');p.select_option('#ct-filter-battery','90')
  mark('RC3A-FILTER-'+tag+'-combined-physical-catalog',lambda:need(count(p)==2))
  p.locator('#ct-active-filters button[aria-label="Xóa bộ lọc Pin"]').click();mark('RC3A-FILTER-'+tag+'-remove-one-preserves-others',lambda:need(count(p)==4 and p.evaluate("p4State.group==='used'&&p4State.model==='PRO_MAX'")))
  reset(p);mark('RC3A-FILTER-'+tag+'-clear-all',lambda:need(count(p)==10 and p.evaluate("CTCatalog.toQuery(p4State)===''")))
  p.select_option('#ct-filter-stock','VERIFIED');mark('RC3A-FILTER-'+tag+'-no-fictional-stock',lambda:need(count(p)==0 and p.locator('.rc3a-empty').count()==1))
  if w in [390,1440]:p.screenshot(path=str(S/f'{w}x{h}-no-verified-stock.png'))
  reset(p);p.locator('#ct-close-filters').click();mark('RC3A-FILTER-'+tag+'-close-focus',lambda:need(not p.locator('#ct-filter-panel').evaluate('e=>e.open') and p.evaluate("document.activeElement===document.querySelector('#ct-filter-panel>summary')")))
  mark('RC3A-VIEW-'+tag+'-no-js-errors',lambda:need(len(errors)==start_errors,str(errors[start_errors:])))
  perf.append({'viewport':f'{w}x{h}','contentRenderMs':ms,'localResourceCount':p.evaluate('performance.getEntriesByType("resource").length'),'scope':'HTML content render + local files; not Internet LCP or Lighthouse'})
  p.context.close()
 p=new();load(p)
 for q in ['17pm','17 promax','16 pro','256gb','iphone cu','luot dep']:
  p.locator('#p4-live-search').fill(q);p.wait_for_timeout(380);mark('RC3A-UI-SEARCH-'+q,lambda:need(count(p)>0 and p.locator('#p4-search-dropdown [data-sku]').count()>0))
 p.locator('#p4-live-search').fill('17pm');p.wait_for_timeout(380);p.screenshot(path=str(S/'390x844-search.png'));p.locator('#p4-live-search').press('ArrowUp');mark('RC3A-UI-SEARCH-up-first-enters-last',lambda:need(p.evaluate("document.activeElement===document.querySelector('#p4-search-dropdown [data-sku]:last-child')")));p.keyboard.press('Escape');mark('RC3A-UI-SEARCH-escape-aria',lambda:need(p.locator('#p4-live-search').get_attribute('aria-expanded')=='false'))
 p.locator('#p4-live-search').fill('15plus');p.wait_for_timeout(380);mark('RC3A-UI-SEARCH-absent-product-not-invented',lambda:need(count(p)==0))
 p.locator('#p4-live-search').fill('<img src=x onerror=alert(1)>');p.wait_for_timeout(380);mark('RC3A-UI-SEARCH-escaped-untrusted-text',lambda:need(p.locator('#p4-search-dropdown img').count()==0 and p.locator('#ct-active-filters img').count()==0))
 reset(p);p.locator('#ct-filter-panel').evaluate('e=>e.open=true');p.select_option('#ct-filter-model','PRO');p.select_option('#ct-filter-group','new');q=p.locator('#p4-url-preview').text_content()
 p2=new();load(p2);p2.evaluate('q=>{restoreStoreFiltersFromUrl(q);renderStorefrontView();}',q);mark('RC3A-UI-SHARE-restores-all-fields-in-new-document',lambda:need(count(p2)==1 and p2.locator('#ct-filter-model').input_value()=='PRO' and p2.locator('#ct-filter-group').input_value()=='new'));p2.context.close()
 reset(p);p.evaluate("window.ctVerifiedInventory={units:[{id:'LOCAL',productId:'up_15pm_256',status:'READY',color:'Titan tự nhiên',battery:'94%',condition:'LOCAL'}],deadline:performance.now()+60000};p4State.stock='VERIFIED';renderStorefrontView()")
 mark('RC3A-UI-VERIFIED-local-fixture-visible',lambda:need(count(p)==1))
 p.select_option('#ct-filter-condition','LOCAL');mark('RC3A-UI-VERIFIED-condition-from-snapshot',lambda:need(count(p)==1))
 p.evaluate("ctVerifiedInventory.units[0].color='LOCAL MÀU CHIẾC';renderStorefrontView()")
 p.select_option('#ct-filter-color','LOCAL MÀU CHIẾC');mark('RC3A-UI-VERIFIED-colour-from-snapshot',lambda:need(count(p)==1))
 p.evaluate('ctVerifiedInventory.deadline=performance.now()-1;renderStorefrontView()');mark('RC3A-UI-VERIFIED-expired-snapshot-not-stock',lambda:need(count(p)==0));reset(p)
 p.evaluate('__clock+=49*3600000');p.wait_for_timeout(1300);mark('RC3A-UI-EXPIRED-open-tab-no-numeric-card-prices',lambda:need(p.locator('.product-card .ct-price-regular').count()==0 and p.locator('.product-card .ct-price-contact').count()==10, str(p.evaluate('({expired:isPriceExpired(),cards:document.querySelectorAll(".product-card").length,prices:[...document.querySelectorAll(".product-card .p-price-main")].map(e=>e.textContent),clock:Date.now()})'))));p.screenshot(path=str(S/'390x844-expired.png'))
 p.select_option('#p4-filter-price','UNDER_15');mark('RC3A-UI-EXPIRED-price-filter-explained',lambda:need(count(p)==0 and 'Giá cần được cập nhật' in p.locator('.rc3a-empty').inner_text()));p.context.close()
 for w in [390,1440]:
  p=new(w,844 if w==390 else 1000);load(p,'may/up_15pm_256.html');mark('RC3A-SHARED-'+str(w)+'-no-overflow',lambda:need(p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')))
  if w==390:
   p.locator('.rc3a-page-menu summary').click();mark('RC3A-SHARED-mobile-links',lambda:need((p.locator('.rc3a-page-menu nav a').count()==8 and p.locator('.rc3a-page-menu nav a[href="../gio-hang.html"]').count()==1)));p.keyboard.press('Escape');mark('RC3A-SHARED-mobile-escape',lambda:need(not p.locator('.rc3a-page-menu').evaluate('e=>e.open')))
  p.screenshot(path=str(S/f'{w}-shared-header.png'));p.context.close()
 p=new(failimages=True);load(p)
 # Force actual loading/failure of ALL lazy images, including cards below the fold.
 # A never-requested lazy image has naturalWidth=0 but is not a broken image.
 for cycle in range(2):
  p.evaluate("document.querySelectorAll('.product-card img[src]').forEach(e=>e.loading='eager')")
  p.wait_for_function("[...document.querySelectorAll('.product-card img[src]')].every(e=>e.complete)")
  p.wait_for_timeout(150)
  p.evaluate('renderStorefrontView()')
 p.evaluate("document.querySelectorAll('.product-card img[src]').forEach(e=>e.loading='eager')")
 p.wait_for_function("[...document.querySelectorAll('.product-card img[src]')].every(e=>e.complete)")
 mark('RC3A-UI-IMAGE-fallback-persists',lambda:need(p.evaluate('[...document.querySelectorAll(".product-card img[src]")].every(e=>e.complete&&e.naturalWidth>0)'),str(p.evaluate('[...document.querySelectorAll(".product-card img[src]")].map(e=>({src:e.getAttribute("src"),width:e.naturalWidth}))'))))
 # A failed picture must not remove the element needed for a later valid colour.
 p.evaluate("""()=>{const c=document.querySelector('.product-card'),img=c.querySelector('img');failedImageUrls.add(new URL(img.getAttribute('src'),document.baseURI).href);renderStorefrontView();}""")
 card=p.locator('.product-card').first;card.locator('summary').click();card.locator('.p4-card-color-dot').last.click()
 p.wait_for_function("(()=>{const e=document.querySelector('.product-card img');return e.complete&&e.naturalWidth>0&&e.style.display!=='none';})()")
 mark('RC3A-UI-IMAGE-valid-colour-after-failed-image',lambda:need(card.locator('img').evaluate("e=>e.complete&&e.naturalWidth>0&&e.style.display!=='none'")))
 p.context.close()
 mark('RC3A-UI-NO-EXTERNAL-SERVICE-CALLS',lambda:need(not outbound,str(outbound)))
 browser.close()
server.shutdown();server.server_close()
out={'suite':'catalog-ui-rc3a','version':json.loads((R/'release.json').read_text())['version'],'mode':'CHROMIUM_CONTENT_LOCAL_ASSETS','clock':clock,'nativeNavigation':native,'liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results,'performance':perf,'limitations':['No actual Google, Cloudflare, Zalo, bank or physical iPhone','Content-mode URL restoration is not native navigation/reload verification','No screen-reader audit or WCAG certification','No Lighthouse or Internet performance claim']}
(E/'catalog-ui-rc3a.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['passed'],'PASS',out['failed'],'FAIL');sys.exit(bool(out['failed']))
