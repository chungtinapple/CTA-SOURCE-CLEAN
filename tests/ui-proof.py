"""Actual Chromium render, offline local assets. Not native navigation or real iPhone evidence."""
from pathlib import Path
from _bplus_legacy_contract import assert_home_contract, assert_combined_filters, assert_reset_filters, assert_no_fake_inventory
import sys,json,re,threading,http.server,functools,time,hashlib,datetime,argparse
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];a=argparse.ArgumentParser();a.add_argument('--before',type=Path);a.add_argument('--root',type=Path);args=a.parse_args();root=args.root or R
E=R/'evidence/ui';(E/'after').mkdir(parents=True,exist_ok=True);(E/'before').mkdir(exist_ok=True);results=[];perf=[];requests=[];errors=[]
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
servers=[]
def server(r):
 s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(r)));threading.Thread(target=s.serve_forever,daemon=True).start();servers.append(s);return f'http://127.0.0.1:{s.server_port}/'
base=server(root);before=server(args.before) if args.before else None
now=int(datetime.datetime.fromisoformat('2026-12-02T09:00:00+07:00').timestamp()*1000)
def mark(name,value,detail=None):
 try:
  if callable(value):
   result=value()
   if isinstance(result,dict):detail=result
   value=result is not False
  results.append(dict(name=name,status='PASS' if value else 'FAIL',detail=detail))
 except Exception as ex:results.append(dict(name=name,status='FAIL',detail=str(ex)))
 print(results[-1]['status'],name,flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 def page(w,h):
  p=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce');p.on('pageerror',lambda e:errors.append(str(e)))
  p.route('**/*',lambda rt:rt.continue_() if any(rt.request.url.startswith(x) for x in [base,before] if x) else rt.abort());p.on('request',lambda req:requests.append(req.url))
  p.evaluate('''t=>{window.__clock=t;const OriginalDate=Date;window.Date=class extends OriginalDate{constructor(...x){super(...(x.length?x:[__clock]))}static now(){return __clock}}}''',now);return p
 def load(p,file='index.html',r=root,url=base):
  h=(r/file).read_text();actual=url+str(Path(file).parent).replace('\\','/').replace('.','')+'/' if '/' in file else url
  h=h.replace('<head>','<head><base href="'+actual+'">',1)
  start=time.perf_counter();p.set_content(h,wait_until='domcontentloaded');p.wait_for_timeout(300)
  if file in ('index.html','iphone.html'):
   p.wait_for_function("document.documentElement.dataset.previewReady==='true' && document.body.dataset.bplusInitialized===document.body.dataset.page")
  elapsed=(time.perf_counter()-start)*1000
  return elapsed
 # Do not try alternate ports/hosts to circumvent native navigation restrictions.
 native=page(390,844)
 try:native.goto(base,wait_until='domcontentloaded',timeout=8000);nativeState={'status':'PASS','mode':'native navigation only; other tests remain content mode'}
 except Exception as ex:nativeState={'status':'BLOCKED','reason':str(ex)}
 native.context.close()
 for w,h in [(360,640),(390,844),(412,915),(768,1024),(1024,768),(1366,768),(1440,1000),(1920,1080)]:
  p=page(w,h);old=len(errors);elapsed=load(p);body=p.locator('body').inner_text()
  mark(f'home-{w}-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
  mark(f'home-{w}-customer-copy',not re.search(r'\bbackend\b|\bfrontend\b|\bRC\.\d|Google Apps Script|Google Sheets|FEATURE_DISABLED|\bAPI\b|up_[a-z0-9_]+',body,re.I))
  mark(f'home-{w}-10-real-catalog-records',lambda:assert_home_contract(p,root))
  mark(f'home-{w}-no-page-errors',len(errors)==old,errors[old:]);p.screenshot(path=str(E/'after'/f'{w}x{h}_home.png'))
  if w in [390,1440]:
   # The homepage features 4 model references; actual filtering lives on iphone.html.
   load(p,'iphone.html')
   if w<801:p.locator('#open-filters').click()
   p.locator('#filter-condition').select_option('used');p.locator('#filter-capacity').select_option('256');p.locator('#filter-variant').select_option('Pro Max')
   p.screenshot(path=str(E/'after'/f'{w}x{h}_filters.png'))
   mark(f'filters-{w}-combined',lambda:assert_combined_filters(p,root))
   p.locator('#reset-filters').click()
   mark(f'filters-{w}-reset',lambda:assert_reset_filters(p,root))
   # New UI has reference demand filters, not a fabricated verified-stock selector.
   p.locator('#filter-condition').select_option('used')
   mark(f'filters-{w}-no-fake-inventory',lambda:assert_no_fake_inventory(p,root))
   p.locator('#reset-filters').click()
   if w<801:p.locator('#apply-filters').click()
   p.locator('#global-search').fill('15pm');p.locator('#global-search').press('Enter');p.wait_for_timeout(120)
   # Preserve the old abbreviation requirement; missing support is FAIL, not rewritten to a full model name.
   mark(f'search-{w}-abbreviation',p.locator('#catalog-grid .product-card[data-model="iphone-15-pro-max"]').count()==1)
   p.screenshot(path=str(E/'after'/f'{w}x{h}_search.png'))
  perf.append({'viewport':f'{w}x{h}','contentRenderMs':round(elapsed,1),'localResources':p.evaluate('performance.getEntriesByType("resource").length'),'scope':'HTML set_content + local assets; not Internet LCP/INP/Lighthouse'})
  for file,name in [('may/up_15pm_256.html','product'),('chinh-sach.html','policy'),('thanh-toan.html','support')]:
   old=len(errors);load(p,file);mark(f'{name}-{w}-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'));mark(f'{name}-{w}-no-page-errors',len(errors)==old,errors[old:])
   if name=='product' and w==390:mark('product-mobile-price-and-chat-first-fold',p.locator('.product-mobile-bar').is_visible() and p.locator('.product-mobile-bar').bounding_box()['y']<h)
   if name=='support':mark(f'support-{w}-no-qr-or-fake-form',p.locator('canvas').count()==0 and p.locator('input:not([type=search])').count()==0)
   if w in [390,1440]:p.screenshot(path=str(E/'after'/f'{w}x{h}_{name}.png'))
  p.context.close()
 if args.before:
  for w,h in [(390,844),(1440,1000)]:
   p=page(w,h)
   for file,name in [('index.html','home'),('may/up_15pm_256.html','product'),('chinh-sach.html','policy')]:
    load(p,file,args.before,before);p.screenshot(path=str(E/'before'/f'{w}x{h}_{name}.png'))
   p.context.close()
 # Expiry on same open generated product; never change source dates.
 p=page(390,844);load(p,'may/up_15pm_256.html');p.evaluate('__clock+=49*3600000');p.wait_for_timeout(1200);mark('product-open-tab-price-expiry',p.locator('#catalog-price, #mobile-price').count()==2 and all('Liên hệ' in x for x in p.locator('#catalog-price, #mobile-price').all_text_contents()));p.context.close();b.close()
for s in servers:s.shutdown();s.server_close()
out={'suite':'ui-proof','mode':'Chromium content render, real local HTML/JS/assets, external requests blocked','clock':now,'root':str(root),'sourceIndexSha256':hashlib.sha256((root/'index.html').read_bytes()).hexdigest(),'nativeNavigation':nativeState,'liveVerified':False,'passed':sum(t['status']=='PASS' for t in results),'failed':sum(t['status']=='FAIL' for t in results),'tests':results,'performance':perf,'limitations':['No physical iPhone/Safari','No screen reader audit','No WCAG conformance certification','No real hosting/Google/banking','Content rendering is not native HTTPS persistence or WebCrypto evidence']}
(E/'ui-proof.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['passed'],'PASS',out['failed'],'FAIL');sys.exit(bool(out['failed']))
