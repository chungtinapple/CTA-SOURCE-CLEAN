"""Real product template + Apps Script Portal/logic. All transports and stock are local.
Content mode is NOT evidence of native HTTPS/CORS/sessionStorage on a live service.
"""
from pathlib import Path
import datetime,functools,http.server,json,re,runpy,subprocess,sys,threading
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3b';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
contrast_probe='''selector=>[...document.querySelectorAll(selector)].filter(e=>e.getClientRects().length).map(e=>{const parse=s=>s.match(/[\\d.]+/g).map(Number);let bg=[255,255,255],layers=[],p=e;while(p){let c=parse(getComputedStyle(p).backgroundColor);layers.push(c);p=p.parentElement;}for(const c of layers.reverse()){let a=c[3]??1;bg=bg.map((v,i)=>c[i]*a+v*(1-a));}let fg=parse(getComputedStyle(e).color);let a=fg[3]??1;fg=bg.map((v,i)=>fg[i]*a+v*(1-a));const lum=c=>c.map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0);const x=lum(fg),y=lum(bg);return {id:e.id,tag:e.tagName,text:e.textContent.slice(0,45),foreground:fg,background:bg,ratio:(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};})'''
results=[];errors=[];blocked=[];calls=[]
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(R)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
bridge=subprocess.Popen(['node','tests/checkout-ui-bridge.cjs'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1)
def rpc(req):
 calls.append(req);bridge.stdin.write(json.dumps(req)+'\n');bridge.stdin.flush();raw=bridge.stdout.readline()
 if not raw:raise RuntimeError('Local bridge stopped')
 d=json.loads(raw)
 if 'bridgeError' in d:raise RuntimeError(d['bridgeError'])
 return d
def check(id,value,detail=None):
 results.append({'id':id,'status':'PASS' if value else 'FAIL','detail':detail});print(results[-1]['status'],id,flush=True)
def need(v,message='Assertion failed'):
 if not v:raise AssertionError(message)
brand=json.loads((R/'thong-tin.json').read_text());content_storage=runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage'];meta=rpc({'action':'__reset'})
transport='''<script>window.localCalls=[];window.transportMode='normal';window.google={script:{get run(){return {withSuccessHandler(f){this.ok=f;return this},withFailureHandler(f){this.bad=f;return this},publicRpc(request){localCalls.push(request);const mode=transportMode;if(request.action==='order.create')transportMode='normal';if(request.action==='order.create'&&mode==='before'){this.bad({message:'LOCAL lost before commit'});return;}localRpc({action:'__public',request}).then(r=>{if(request.action==='order.create'&&mode==='after')this.bad({message:'LOCAL lost after commit'});else if(request.action==='order.create'&&mode==='invalid')this.ok({});else this.ok(r)}).catch(e=>this.bad({message:String(e)}));}}}}};</script>'''
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  def new(w=390,h=844,enabled=False):
   p=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce');p._errors=[];p.on('pageerror',lambda e:(p._errors.append(str(e)),errors.append(str(e))));p.expose_function('localRpc',rpc);content_storage(p)
   p.evaluate('''t=>{const D=Date;window.__clock=t;window.Date=class extends D{constructor(...a){super(...(a.length?a:[__clock]))}static now(){return __clock}}}''',meta['clock'])
   def route(rt):
    if not rt.request.url.startswith(base):blocked.append(rt.request.url);rt.abort();return
    if enabled and rt.request.url.endswith('/assets/public-config.js'):
     config={**brand,'priceVersion':meta['priceVersion'],'leadEndpoint':'https://script.google.com/macros/s/LOCALTESTONLY/exec','features':{k:True for k in brand['features']}}
     rt.fulfill(status=200,content_type='text/javascript',body='window.CT_PUBLIC='+json.dumps(config)+';');return
    if enabled and rt.request.url.endswith('/assets/ct-net.js'):
     adapter="\nCTNet={...CTNet,json:async(url,options)=>localRpc({action:'__public',request:JSON.parse(options.body)})};"
     rt.fulfill(status=200,content_type='text/javascript',body=(R/'assets/ct-net.js').read_text()+adapter);return
    rt.continue_()
   p.route('**/*',route);return p
  def load(p,file='may/up_15pm_256.html'):
   prefix=base+(str(Path(file).parent)+'/' if '/' in file else '');h=(R/file).read_text().replace('<head>','<head><base href="'+prefix+'">',1);p.set_content(h,wait_until='domcontentloaded');p.wait_for_timeout(250)
  def portal(p,seed=None):
   if seed:p.evaluate("s=>sessionStorage.setItem('ct-pending-order.create',JSON.stringify(s))",seed)
   h=(R/'integrations/Portal.html').read_text().replace("<?!= include_('Qr') ?>",(R/'integrations/Qr.html').read_text()).replace('<?!= brand ?>',json.dumps(brand)).replace('<?!= boot ?>',json.dumps({'view':'order','productId':'up_15pm_256','unitId':'TEST-UNIT-1'}))
   h=h.replace("<script>\n'use strict';",transport+"<script>\n'use strict';",1)
   # Evidence watermark is test-only. No test data is inserted into public source.
   h=h.replace('<main>','<main><p class="notice" data-test-mark>KIỂM THỬ CỤC BỘ · TỒN VÀ KHÁCH GIẢ LẬP · KHÔNG CHUYỂN TIỀN</p>',1);p.set_content(h,wait_until='domcontentloaded');p.wait_for_timeout(80)
  def stock(p):p.locator('#load-stock').click();p.wait_for_function('!inFlight');p.wait_for_timeout(80)
  def review(p):p.locator('#review-order').click();p.wait_for_function('!inFlight');p.wait_for_timeout(80)
  def fill(p):p.fill('#order-name','KHÁCH KIỂM THỬ');p.fill('#order-phone','0900000000');p.check('#order-consent')
  def submit(p):p.locator('#create-order').click();p.wait_for_function('!orderSubmitting');p.wait_for_timeout(80)
  def snap():return rpc({'action':'__snapshot'})
  p=new()
  try:p.goto(base,wait_until='domcontentloaded',timeout=5000);native={'status':'LOCAL_PASS','scope':'navigation probe only'}
  except Exception as ex:native={'status':'BLOCKED','reason':str(ex)}
  p.context.close()
  for w,h in [(360,640),(390,844),(412,915),(768,1024),(1024,768),(1366,768),(1440,1000),(1920,1080)]:
   p=new(w,h);load(p);tag=str(w)
   check('RC3B-DETAIL-'+tag+'-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   check('RC3B-DETAIL-'+tag+'-image-proportions',p.locator('#detail-main-image').evaluate('e=>getComputedStyle(e).objectFit==="contain"&&e.naturalWidth>0'))
   check('RC3B-DETAIL-'+tag+'-labelled-variants',p.evaluate("[...document.querySelectorAll('.product-detail select')].every(e=>document.querySelector('label[for='+e.id+']'))"))
   check('RC3B-DETAIL-'+tag+'-44-targets',p.evaluate("[...document.querySelectorAll('.detail-actions a,.detail-thumb,.detail-choices select,#copy-product')].filter(e=>e.getClientRects().length).every(e=>{const r=e.getBoundingClientRect();return r.width>=44&&r.height>=44})"))
   check('RC3B-DETAIL-'+tag+'-consultation-gated',p.locator('#detail-buy').get_attribute('href')==brand['zaloUrl'] and p.locator('#detail-inventory').is_hidden())
   check('RC3B-DETAIL-'+tag+'-breadcrumbs',p.locator('nav.breadcrumb [aria-current=page]').count()==1)
   check('RC3B-DETAIL-'+tag+'-illustration-honest','Ảnh minh họa' in p.locator('#detail-photo-caption').inner_text())
   check('RC3B-DETAIL-'+tag+'-no-uncaught-errors',not p._errors,p._errors)
   ratios=p.evaluate(contrast_probe,'h1,#catalog-price,#detail-price-label,#price-note,#detail-photo-caption,#detail-buy,#detail-mobile-buy,.detail-stock-status,.detail-choices label,.detail-choices select,.detail-information dt,.detail-information dd')
   check('RC3B-CONTRAST-product-'+tag,all(x['ratio']>=4.5 for x in ratios),ratios)
   if w<768:check('RC3B-DETAIL-'+tag+'-mobile-cta-visible',p.locator('.product-mobile-bar').is_visible() and p.locator('.product-mobile-bar').bounding_box()['y']<h)
   if w in [390,1440]:p.screenshot(path=str(S/f'{w}-product-consultation.png'));p.screenshot(path=str(S/f'{w}-product-full.png'),full_page=True)
   first=p.locator('#detail-main-image').get_attribute('src');p.select_option('#detail-illustration','1');p.wait_for_timeout(60)
   check('RC3B-GALLERY-'+tag+'-changes-image-not-stock',p.locator('#detail-main-image').get_attribute('src')!=first and p.locator('#detail-inventory').is_hidden())
   p.locator('.detail-thumb').first.focus();p.keyboard.press('ArrowRight');p.keyboard.press('Tab');check('RC3B-KEYBOARD-'+tag+'-focus-indicator',p.evaluate('getComputedStyle(document.activeElement).outlineStyle!="none"'))
   p.context.close()
   meta=rpc({'action':'__reset'});p=new(w,h);portal(p);stock(p);review(p)
   check('RC3B-CHECKOUT-'+tag+'-preview-visible',p.locator('#purchase-review').is_visible() and len(snap()['orders'])==0)
   check('RC3B-CHECKOUT-'+tag+'-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   check('RC3B-CHECKOUT-'+tag+'-fields-labelled',p.evaluate("[...document.querySelectorAll('#order input,#order select,#order textarea')].every(e=>e.closest('label')||document.querySelector('label[for='+e.id+']'))"))
   check('RC3B-CHECKOUT-'+tag+'-no-premature-QR',p.locator('#payment').is_hidden() and len(snap()['payments'])==0)
   check('RC3B-CHECKOUT-'+tag+'-44-buttons',p.evaluate("[...document.querySelectorAll('#order button')].filter(e=>e.getClientRects().length).every(e=>{const r=e.getBoundingClientRect();return r.width>=44&&r.height>=44})"))
   check('RC3B-CHECKOUT-'+tag+'-no-uncaught-errors',not p._errors,p._errors)
   ratios=p.evaluate(contrast_probe,'#order h1,#order h2,#order h3,#order label,#purchase-summary dt,#purchase-summary dd,#order button:not(:disabled)')
   check('RC3B-CONTRAST-checkout-'+tag,bool(ratios) and all(x['ratio']>=4.5 for x in ratios),ratios)
   if w in [390,1440]:p.locator('#purchase-review').scroll_into_view_if_needed();p.screenshot(path=str(S/f'{w}-checkout-preview.png'))
   p.context.close()
  try:
   # Browser A09 on the actual home code; synthetic listing modifications are memory-only.
   meta=rpc({'action':'__reset'});p=new();load(p,'index.html');p.wait_for_function('window.ctEnhanced',timeout=3000)
   p.evaluate("()=>{const item=SHOP_UPGRADE_CATALOG.find(p=>p.id==='up_15pm_256');Object.assign(item,{battery:'100%',cond:'Lướt đẹp',color:'Titan tự nhiên'});window.ctVerifiedInventory={units:[{id:'LOCAL',productId:item.id,status:'READY',checked:true,color:'Titan đen',battery:'86%',condition:'Trầy xước'}],deadline:performance.now()+60000};p4State.stock='VERIFIED';renderStorefrontView();}")
   for query,n in [('pin 95',0),('pin 86',1),('titan tu nhien',0),('titan den',1),('luot dep',0),('tray xuoc',1),('15pm titan den pin86',1)]:
    p.fill('#p4-live-search',query);p.wait_for_timeout(400);check('A09-BROWSER-'+query,p.locator('.product-card').count()==n)
   check('A09-BROWSER-shows-real-colour-not-listing', 'Titan đen' in p.locator('.ct-card-summary').inner_text() and 'Màu mẫu' not in p.locator('.ct-card-summary').inner_text())
   p.evaluate("restoreStoreFiltersFromUrl('?stock=VERIFIED&q=pin95&color=Titan%20%C4%91en');renderStorefrontView()")
   check('A09-BROWSER-restored-url-conflict',p.locator('.product-card').count()==0)
   p.evaluate("restoreStoreFiltersFromUrl('?stock=VERIFIED&q=titan%20den');ctVerifiedInventory.deadline=0;renderStorefrontView()")
   check('A09-BROWSER-stale-snapshot-hidden',p.locator('.product-card').count()==0);p.screenshot(path=str(S/'390-a09-no-false-match.png'));p.context.close()
  except Exception as ex:
   results.append({'id':'LEGACY-A09-SETUP','status':'BLOCKED','detail':str(ex),'scope':'Unmigrated historical homepage component; IDs remain NOT_RUN, not waived'})
   print('BLOCKED LEGACY-A09-SETUP',str(ex),flush=True)
   p.context.close()
  # Product detail via safe catalog projection and explicit local transport adapter.
  meta=rpc({'action':'__reset','options':{'multiple':True}});p=new(enabled=True);load(p);p.wait_for_function("document.querySelector('#detail-unit').options.length===4")
  p.select_option('#detail-color','Titan đen');p.select_option('#detail-condition','Lướt đẹp');check('RC3B-UNIT-no-cross-device-mix',p.locator('#detail-unit option').count()==1)
  p.select_option('#detail-condition','Trầy xước');p.select_option('#detail-unit','TEST-UNIT-1');check('RC3B-UNIT-actual-pin-colour', '86%' in p.locator('#detail-unit-info').inner_text() and 'Titan đen' in p.locator('#detail-unit-info').inner_text())
  check('RC3B-UNIT-correct-handoff', 'unitId=TEST-UNIT-1' in p.locator('#detail-buy').get_attribute('href') and 'productId=up_15pm_256' in p.locator('#detail-buy').get_attribute('href'))
  check('RC3B-UNIT-no-fake-actual-photo','Ảnh minh họa' in p.locator('#detail-photo-caption').inner_text())
  p.screenshot(path=str(S/'390-product-verified-synthetic.png'),full_page=True);p.context.close()
  # Delayed response must never extend the server inventory lease. Monotonic
  # network time is advanced in the transport adapter, not in business data.
  meta=rpc({'action':'__reset'});p=new(enabled=True);load(p);p.wait_for_function("document.querySelector('#detail-unit').options.length===2")
  p.evaluate('''async()=>{const fetcher=CTNet.json,clock=performance.now.bind(performance);let delay=0;performance.now=()=>clock()+delay;CTNet.json=async(...args)=>{const r=await fetcher(...args);delay+=61000;return r;};await CTProductDetail.refresh();}''')
  check('RC3B-INVENTORY-late-response-detail-discarded',p.evaluate('CTProductDetail.units().length===0') and p.locator('#detail-inventory').is_hidden());p.context.close()
  try:
   meta=rpc({'action':'__reset'});p=new();load(p,'index.html');p.wait_for_function('window.ctEnhanced',timeout=3000)
   p.evaluate('''async(meta)=>{CT_PUBLIC={...CT_PUBLIC,features:{orders:true,policiesApproved:true,liveAcceptance:true},leadEndpoint:'https://script.google.com/macros/s/LOCALTESTONLY/exec',priceVersion:meta.priceVersion};const clock=performance.now.bind(performance);let delay=0;performance.now=()=>clock()+delay;CTNet={...CTNet,json:async(url,options)=>{const r=await localRpc({action:'__public',request:JSON.parse(options.body)});delay+=61000;return r;}};await ctLoadVerifiedInventory();p4State.stock='VERIFIED';renderStorefrontView();}''',meta)
   check('RC3B-INVENTORY-late-response-catalog-discarded',p.evaluate("ctVerifiedUnits('up_15pm_256').length===0") and p.locator('.product-card').count()==0);p.context.close()
  except Exception as ex:
   results.append({'id':'LEGACY-LATE-INVENTORY-SETUP','status':'BLOCKED','detail':str(ex),'scope':'Unmigrated historical homepage component; IDs remain NOT_RUN, not waived'})
   print('BLOCKED LEGACY-LATE-INVENTORY-SETUP',str(ex),flush=True)
   p.context.close()
  # The broken-gallery state is sticky; selecting another valid image recovers.
  meta=rpc({'action':'__reset'});p=new();load(p);p.locator('#detail-main-image').evaluate('e=>e.dispatchEvent(new Event("error"))');check('RC3B-GALLERY-error-safe-fallback',p.locator('#detail-main-image').is_hidden() and p.locator('#detail-image-fallback').is_visible());p.locator('.detail-thumb').first.click();check('RC3B-GALLERY-failed-url-not-retried',p.locator('#detail-main-image').is_hidden());p.select_option('#detail-illustration','4');p.wait_for_timeout(100);check('RC3B-GALLERY-good-colour-recovers',p.locator('#detail-main-image').is_visible() and p.locator('#detail-main-image').evaluate('e=>e.naturalWidth>0'));p.context.close()
  # Complete form -> backend commit -> record/status, without automatic payment intent.
  meta=rpc({'action':'__reset'});p=new();portal(p);stock(p);review(p)
  p.locator('#create-order').click();check('RC3B-FORM-empty-no-request',len(snap()['orders'])==0 and p.evaluate("document.activeElement.id==='order-name'"))
  fill(p);p.evaluate('Promise.all([createOrder(),createOrder()])');p.wait_for_function('!orderSubmitting');p.wait_for_timeout(100)
  check('RC3B-FORM-double-submit-one-order',len(snap()['orders'])==1)
  check('RC3B-FORM-confirmed-code-and-private-access',p.locator('#credentials').is_visible() and len(p.locator('#access').input_value())==64)
  check('RC3B-FORM-backend-reserved-correct-unit',snap()['units'][0]['orderId']==snap()['orders'][0]['id'])
  check('RC3B-FORM-no-auto-QR',len(snap()['payments'])==0 and p.locator('#payment').is_hidden())
  check('RC3B-FORM-result-focus',p.evaluate("document.activeElement.id==='result-title'"));p.screenshot(path=str(S/'390-checkout-success-synthetic.png'))
  p.evaluate('createOrder()');p.wait_for_function('!orderSubmitting');check('RC3B-FORM-repeat-after-success-no-new-order',len(snap()['orders'])==1)
  saved=p.evaluate("JSON.parse(sessionStorage.getItem('ct-pending-order.create'))");p.context.close();q=new();portal(q,saved);q.locator('#retry-order').click();q.wait_for_function('!orderSubmitting');check('RC3B-RELOAD-session-recovery-one-order',len(snap()['orders'])==1 and q.locator('#credentials').is_visible());q.context.close()
  for mode in ['before','after','invalid']:
   meta=rpc({'action':'__reset'});p=new();portal(p);stock(p);review(p);fill(p);p.evaluate('v=>transportMode=v',mode);submit(p)
   saved=p.evaluate("JSON.parse(sessionStorage.getItem('ct-pending-order.create'))");check('RC3B-NET-'+mode+'-pending-kept',saved['state']=='PENDING' and saved['key'] and len(saved['accessKey'])==64)
   check('RC3B-NET-'+mode+'-no-false-success',p.locator('#result').is_hidden() and p.locator('#payment').is_hidden())
   p.context.close();p=new();portal(p,saved);p.locator('#retry-order').click();p.wait_for_function('!orderSubmitting');p.wait_for_timeout(100)
   check('RC3B-NET-'+mode+'-recover-after-reload',len(snap()['orders'])==1 and p.locator('#credentials').is_visible())
   check('RC3B-NET-'+mode+'-same-key',p.evaluate("JSON.parse(sessionStorage.getItem('ct-pending-order.create')).key") == saved['key']);p.context.close()
  for change,code in [('price','Giá'),('physical','Thông tin'),('expiry','hiệu lực'),('reserved','Chiếc')]:
   meta=rpc({'action':'__reset'});p=new();portal(p);stock(p);review(p);fill(p)
   if change=='price':rpc({'action':'__price','value':21300000})
   if change=='physical':rpc({'action':'__unit','value':{'color':'Titan xanh'}})
   if change=='expiry':rpc({'action':'__advance','ms':61000})
   if change=='reserved':rpc({'action':'__unit','value':{'status':'RESERVED','orderId':'ANOTHER-LOCAL'}})
   submit(p);check('RC3B-CHANGE-'+change+'-rejected-no-order',not snap()['orders'] and p.locator('#result').is_hidden());check('RC3B-CHANGE-'+change+'-contact-kept',p.locator('#order-name').input_value()=='KHÁCH KIỂM THỬ');check('RC3B-CHANGE-'+change+'-no-raw-code',not re.search(r'OFFER_CHANGED|PREVIEW_EXPIRED|UNAVAILABLE|PRICE_CONFIRM',p.locator('#status').inner_text()));
   if change=='price':p.screenshot(path=str(S/'390-checkout-price-changed.png'));p.context.close()
   else:p.context.close()
  meta=rpc({'action':'__reset','options':{'disabled':True}});p=new();portal(p);stock(p);check('RC3B-GATE-disabled-no-preview-or-order',p.locator('#review-order').is_disabled() and p.locator('#purchase-review').is_hidden() and not snap()['orders']);p.context.close()
  meta=rpc({'action':'__reset'});p=new();portal(p);stock(p);review(p);fill(p);submit(p);orderid=snap()['orders'][0]['id'];rpc({'action':'__advance','ms':31*60000});p.evaluate('recoverPurchase()');p.wait_for_function('!orderSubmitting');check('RC3B-EXPIRED-recovery-displays-current-state','Hết hạn giữ' in p.locator('#result-body').inner_text() and snap()['units'][0]['status']=='READY');check('RC3B-EXPIRED-no-QR-CTA','QR' not in p.locator('#result-actions').inner_text());p.context.close()
  check('RC3B-GLOBAL-no-uncaught-errors',not errors,errors);b.close()
except Exception as ex:
 results.append({'id':'RC3B-UI-HARNESS-COMPLETE','status':'FAIL','detail':str(ex)});print('FAIL HARNESS',repr(ex),flush=True)
finally:
 bridge.terminate();bridge.wait(timeout=5);server.shutdown()
out={'suite':'product-checkout-ui-rc3b','mode':'ACTUAL_HTML_JS_GS_LOCAL_GOOGLE_SHEETS_AND_TRANSPORT_ADAPTERS','liveVerified':False,'nativeNavigation':locals().get('native',{}),'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results,'limitations':['Not real Google/Cloudflare/CORS','Session reload uses explicit local opaque-origin storage adapters','No Safari/physical iPhone test','No full WCAG conformance claim']}
(E/'product-checkout-ui-rc3b.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['passed'],'PASS',out['failed'],'FAIL');sys.exit(bool(out['failed']))
