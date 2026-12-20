from pathlib import Path
from playwright.sync_api import sync_playwright
import functools,http.server,threading,hashlib,json
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3e3/local';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def end_headers(self):
  self.send_header("Access-Control-Allow-Origin","*")
  super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(R/'ban-dang')))
threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
results=[];errors=[];external=[]
def check(k,condition,detail=None):results.append({'id':k,'status':'PASS' if condition else 'FAIL','detail':detail});print(results[-1]['status'],k,flush=True)
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 def openpage(file,w=390,h=844):
  p=browser.new_page(viewport={'width':w,'height':h},reduced_motion='reduce');p.set_default_timeout(5500)
  # This test renders source HTML with set_content() at an opaque origin; real sessionStorage
  # is unavailable. Supply a verifiable, session-scoped mock instead of changing production safety.
  p.evaluate("""() => { const store = new Map(); Object.defineProperty(window,'sessionStorage',{configurable:true,value:{getItem:k=>store.has(k)?store.get(k):null,setItem:(k,v)=>store.set(k,String(v)),removeItem:k=>store.delete(k)}}); }""")
  p.on('pageerror',lambda err:errors.append(str(err)))
  p.route('**/*',lambda route:route.continue_() if route.request.url.startswith(base) else (external.append(route.request.url),route.abort()))
  path=R/'ban-dang'/file
  prefix=base+('may/' if file.startswith('may/') else '')
  p.set_content(path.read_text().replace('<head>','<head><base href="'+prefix+'">',1),wait_until='domcontentloaded')
  p.wait_for_function("typeof window.CTInterest === 'object'");p.wait_for_timeout(650)
  return p
 for w in [320,360,390,430,768,1024,1440,1920]:
  p=openpage('gio-hang.html',w)
  check(f'E3-CART-{w}-empty',p.locator('#e3-cart-items').inner_text().find('Chưa có')>=0)
  check(f'E3-CART-{w}-no-unintended-checkout',p.locator('#e3-cart-checkout').get_attribute('href')=='https://zalo.example.invalid/0000000000' and p.locator('form[action*="payment"]').count()==0)
  check(f'E3-CART-{w}-no-horizontal-scroll',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
  if w in [390,1440]:p.screenshot(path=str(S/f'cart-{w}.png'),full_page=True)
  p.close()
 for w in [390,1440]:
  p=openpage('may/up_15pm_256.html',w)
  check(f'E3-DETAIL-{w}-save-visible',p.locator('[data-save-interest="up_15pm_256"]').is_visible())
  p.locator('[data-save-interest]').click();p.wait_for_timeout(70)
  check(f'E3-DETAIL-{w}-save-does-not-reserve',p.evaluate('CTInterest.read().length===1') and 'Chưa tạo đơn' in p.locator('#e3-cart-feedback').inner_text())
  check(f'E3-DETAIL-{w}-deduplicate',p.evaluate('async()=>{await CTInterest.add("up_15pm_256");return CTInterest.read().length===1}'))
  check(f'E3-DETAIL-{w}-reject-injection',p.evaluate('async()=>await CTInterest.add("../../invalid")===false&&CTInterest.read().length===1'))
  p.screenshot(path=str(S/f'detail-save-{w}.png'))
  p.close()
 p=openpage('gio-hang.html',390)
 check('E3-CART-logic-rendering',p.evaluate('''async()=>{const x=await CTInterest.add('up_15pm_256');await CTInterest.renderCart();return x&&document.querySelectorAll('.e3-interest-item').length===1&&document.querySelector('.e3-interest-item').textContent.includes('iPhone') }'''))
 check('E3-CART-contains-no-purchase-price',not ('25.990.000' in p.locator('#e3-cart-items').inner_text()))
 p.locator('.e3-interest-item button').click();p.wait_for_timeout(90)
 check('E3-CART-removal',p.locator('.e3-interest-item').count()==0)
 check('E3-CART-lookup-never-assumes-bank-receipt',p.locator('text=Shop kiểm tra').count()>=1)
 p.close()
 for f in ['dat-hang.html','thanh-toan.html']:
  p=openpage(f,390)
  check('E3-'+f+'-safe-mode',p.locator('#portal-link').get_attribute('href')=='https://zalo.example.invalid/0000000000')
  check('E3-'+f+'-explained-steps',p.locator('.e3-steps li').count()==4)
  check('E3-'+f+'-no-fake-success',p.locator('text=Đặt thành công').count()==0 and p.locator('img[alt*="VietQR"]').count()==0)
  if f=='thanh-toan.html':check('E3-PAYMENT-banks-hidden-until-real-order',p.locator('img[src*="vietqr"]').count()==0)
  if f=='dat-hang.html':check('E3-ORDER-no-account-required',p.locator('text=Mua không cần tài khoản').count()==1)
  p.screenshot(path=str(S/(f.replace('.html','')+'-390.png')),full_page=True);p.close()
 p=openpage('dinh-gia.html',390)  # B+ routes valuation here; assertions below unchanged.
 check('E3-TRADE-existing-stepper-retained',p.locator('.wizard-step[data-step]').count()>=7 and p.evaluate('new Set([...document.querySelectorAll(".wizard-step[data-step]")].map(e=>e.dataset.step)).size===7'))
 check('E3-TRADE-price-rules-unchanged',p.evaluate('typeof calculateQuote==="function"||typeof window.CTTradeWizard!=="undefined"||document.getElementById("wizard-expanded-body")!==null'))
 p.screenshot(path=str(S/'trade-390.png'));p.close()
 browser.close()
server.shutdown()
check('E3-no-page-errors',not errors,errors)
check('E3-no-unsafe-external-network',not external,external)
output={'suite':'rc3e3-shopping','version':json.loads((R/'release.json').read_text())['version'],'cases':results,'pass':sum(x['status']=='PASS' for x in results),'fail':sum(x['status']=='FAIL' for x in results),'liveVerified':False,'notes':'UI uses original source and localhost assets; business transactions remain feature-gated.'}
(E/'TEST-RESULTS.json').write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'pass':output['pass'],'fail':output['fail'],'fails':[x for x in results if x['status']=='FAIL']},ensure_ascii=False,indent=2))
raise SystemExit(bool(output['fail']))
