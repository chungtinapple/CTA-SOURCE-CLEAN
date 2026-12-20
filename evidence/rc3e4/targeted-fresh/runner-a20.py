#!/usr/bin/env python3
"""A20 hardening regression. Playwright renders the actual built pages through localhost
assets, while mocking sessionStorage because Chromium forbids localhost top-level
navigation in this sandbox. This is a browser simulation, NOT physical/live acceptance.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import functools,http.server,threading,json,hashlib
R=Path('./sample-source/ct_work/CHUNG-TIN-APPLE-2.0');E=R/'evidence/rc3e4/targeted-fresh/A20';E.mkdir(exist_ok=True)
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(R/'ban-dang')))
threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
records=[];page_errors=[]
def check(k,ok,details=None):
 records.append({'id':k,'status':'PASS' if ok else 'FAIL','details':details});print(records[-1]['status'],k,flush=True)
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 def openpage(filename='may/up_15pm_256.html',stored=None,mode='good',fail_catalog=False):
  p=browser.new_page(viewport={'width':390,'height':844});p.set_default_timeout(6000)
  p.on('pageerror',lambda err:page_errors.append(str(err)))
  def route(req):
   if fail_catalog and req.request.url.endswith('products.json'):req.fulfill(status=503,body='unavailable',headers={'Access-Control-Allow-Origin':'*'});return
   if req.request.url.startswith(base):req.continue_();return
   req.abort()
  p.route('**/*',route)
  # Opaque-origin about:blank cannot use native sessionStorage; accurately simulate its
  # success/failure semantics without softening production code.
  p.evaluate('''(x)=>{ const memory=new Map();if(x.stored!==null)memory.set('ct-iphone-interest-v1',x.stored);
   Object.defineProperty(window,'sessionStorage',{configurable:true,value:{
   getItem:k=>x.mode==='blocked'?(()=>{throw Error('SecurityError')})():x.mode==='read-failure'?(()=>{throw Error('SecurityError')})():memory.has(k)?memory.get(k):null,
   setItem:(k,v)=>{if(x.mode==='blocked'||x.mode==='throw'||x.mode==='read-failure')throw Error('QuotaExceededError');if(x.mode!=='silent')memory.set(k,String(v));},
   removeItem:k=>memory.delete(k)
   }});
  }''',{'stored':stored,'mode':mode})
  path=R/'ban-dang'/filename
  prefix=base+('may/' if filename.startswith('may/') else '')
  p.set_content(path.read_text().replace('<head>','<head><base href="'+prefix+'">',1),wait_until='domcontentloaded')
  p.wait_for_function('typeof CTInterest === "object"')
  return p
 ids=['up_13pm_256','up_14pro_128','up_14pm_256','up_15pm_256','up_16pro_128','up_16pm_256','up_16pm_256_new','up_17_256','up_17pro_256']
 p=openpage()
 result=p.evaluate('''async ids=>{const a=[];for(const id of ids)a.push(await CTInterest.add(id));return {results:a,read:CTInterest.read(),note:document.getElementById('e3-cart-feedback').textContent,pressed:document.querySelector('[data-save-interest]').getAttribute('aria-pressed'),count:document.querySelector('[data-cart-count]')?.textContent};}''',ids)
 check('A20-01-first-eight-save',result['results'][:8]==[True]*8 and result['read']==ids[:8],result['read'])
 check('A20-02-ninth-refused',result['results'][8] is False and ids[8] not in result['read'])
 check('A20-03-full-notification', 'đủ 8 mẫu' in result['note'] and 'Chưa lưu' in result['note'])
 check('A20-04-ui-count',result['count'] in ('8',None))
 check('A20-05-invalid-format',p.evaluate('async()=>await CTInterest.add("../bad")') is False)
 check('A20-06-id-not-in-catalog',p.evaluate('async()=>await CTInterest.add("up_99_unknown")') is False)
 check('A20-07-existing-duplicate',p.evaluate('''async()=>{let a=await CTInterest.add('up_15pm_256');return a&&CTInterest.read().length===8}'''))
 check('A20-08-remove-then-add',p.evaluate('''async()=>{let d=await CTInterest.remove('up_13pm_256');let a=await CTInterest.add('up_17pro_256');return d&&a&&CTInterest.read().length===8&&CTInterest.read().includes('up_17pro_256')&&!CTInterest.read().includes('up_13pm_256');}'''))
 stored=p.evaluate("sessionStorage.getItem('ct-iphone-interest-v1')")
 check('A20-09-safe-storage-contains-only-ids',json.loads(stored)==ids[1:8] + [ids[8]] and all(isinstance(v,str) for v in json.loads(stored)),stored)
 p.close()
 p=openpage(stored=stored)
 p.wait_for_timeout(400)
 check('A20-10-reload-session-restore',p.evaluate('CTInterest.read().length===8'))
 check('A20-11-button-aria-follows-storage',p.locator('[data-save-interest]').get_attribute('aria-pressed')=='true')
 p.close()
 p=openpage('gio-hang.html',stored=stored)
 p.wait_for_function("document.querySelectorAll('.e3-interest-item').length===8")
 check('A20-12-detail-to-cart-simulated-session',p.locator('.e3-interest-item').count()==8)
 check('A20-13-single-order-disabled-for-eight',p.locator('#e3-cart-checkout').get_attribute('href')=='https://zalo.example.invalid/0000000000')
 check('A20-14-no-private-data-in-cart',all(s not in p.locator('#e3-cart-items').inner_text() for s in ['tokenHash','accessKey','IMEI:','Thanh toán thành công']))
 p.close()
 for mode in ['blocked','throw','silent','read-failure']:
  p=openpage(mode=mode)
  attempt=p.evaluate('''async()=>({ok:await CTInterest.add('up_15pm_256'),items:CTInterest.read(),message:document.getElementById('e3-cart-feedback').textContent,pressed:document.querySelector('[data-save-interest]').getAttribute('aria-pressed')})''')
  check('A20-15-storage-'+mode,attempt['ok'] is False and not attempt['items'] and attempt['pressed']=='false' and 'Chưa thêm' in attempt['message'],attempt)
  p.close()
 p=openpage(fail_catalog=True)
 bad=p.evaluate('''async()=>({ok:await CTInterest.add('up_15pm_256'),items:CTInterest.read(),msg:document.getElementById('e3-cart-feedback').textContent})''')
 check('A20-16-products-fetch-failure',bad['ok'] is False and bad['items']==[] and 'Chưa xác minh' in bad['msg'],bad)
 p.close()
 p=openpage('gio-hang.html',stored=stored,fail_catalog=True)
 p.wait_for_timeout(300)
 check('A20-17-cart-fetch-failure-honest', 'Chưa tải được danh mục' in p.locator('#e3-cart-items').inner_text() and p.locator('.e3-interest-item').count()==0)
 check('A20-18-cart-fetch-failure-no-order',p.locator('#e3-cart-checkout').get_attribute('href')=='https://zalo.example.invalid/0000000000')
 p.close()
 check('A20-19-no-JS-errors',not page_errors,page_errors)
 browser.close()
server.shutdown()
output={'suite':'rc3e31-a20','testedVersion':json.loads((R/'release.json').read_text())['version'],'cases':records,'totals':{s:sum(x['status']==s for x in records) for s in ['PASS','FAIL','SKIP','NOT_RUN']},'sourceSha256':hashlib.sha256((R/'assets/shopping-e3.js').read_bytes()).hexdigest(),'browserTest':'chromium-set-content-with-localhost-resources-and-storage-mock','liveVerified':False}
(E/'A20-TEST-RESULTS.json').write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
print('TOTALS',output['totals']);raise SystemExit(output['totals']['FAIL']!=0)
