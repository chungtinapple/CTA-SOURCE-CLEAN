"""Real product template + Apps Script Portal/logic. All transports and stock are local.
Content mode is NOT evidence of native HTTPS/CORS/sessionStorage on a live service.
"""
from pathlib import Path
import datetime,functools,http.server,json,re,runpy,subprocess,sys,threading
from playwright.sync_api import sync_playwright
R=Path(sys.argv[1]).resolve();E=R/'evidence/rc3b';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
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
  p=new();portal(p)
  result=p.evaluate("""async()=>{const original=perform,clock=performance.now.bind(performance);let delta=0;performance.now=()=>clock()+delta;perform=async(...args)=>{const r=await original(...args);if(args[0]==='catalog'){delta+=10000;await localRpc({action:'__advance',ms:10000});}return r;};await loadStock();const ttlAfterResponse=stockDeadline-performance.now();delta+=51000;await localRpc({action:'__advance',ms:51000});syncPurchase();return {ttlAfterResponse,elapsedSinceServerResponse:61000,reviewButtonEnabled:!document.getElementById('review-order').disabled,unitOptionCount:document.getElementById('unit').options.length};}""")
  p.context.close();meta=rpc({'action':'__reset'});p=new();portal(p);stock(p)
  preview=p.evaluate("""async()=>{const original=perform,clock=performance.now.bind(performance);let delta=0;performance.now=()=>clock()+delta;perform=async(...args)=>{const r=await original(...args);if(args[0]==='order.preview'){delta+=10000;await localRpc({action:'__advance',ms:10000});}return r;};await reviewPurchase();const ttlAfterResponse=previewDeadline-performance.now();delta+=51000;await localRpc({action:'__advance',ms:51000});syncPurchase();return {ttlAfterResponse,elapsedSinceServerResponse:61000,createButtonEnabled:!document.getElementById('create-order').disabled,previewVisible:!document.getElementById('purchase-review').classList.contains('hidden')};}""")
  print(json.dumps({'catalog':result,'preview':preview},indent=2));p.context.close();b.close()
finally:
 bridge.terminate();server.shutdown()
