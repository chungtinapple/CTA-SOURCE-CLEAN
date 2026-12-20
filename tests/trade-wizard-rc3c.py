"""Existing trade wizard, exact original pricing, real export and stable handoff."""
from pathlib import Path
from _nv06_trade_content import install_trade_storage_mock
import functools,http.server,json,runpy,sys,threading,datetime
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3c';S=E/'screens';S.mkdir(parents=True,exist_ok=True);results=[];errors=[]
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
install=runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage'];data=json.loads((R/'tests/fixtures/pricing.json').read_text())[0]['input']
def mark(id,v,detail=None):results.append({'id':id,'status':'PASS' if v else 'FAIL','detail':detail});print(results[-1]['status'],id,flush=True)
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  def new(w=390):
   p=b.new_page(viewport={'width':w,'height':844 if w<768 else 1000},accept_downloads=True,reduced_motion='reduce');p.set_default_timeout(8000);p.on('pageerror',lambda e:errors.append(str(e)));install(p);install_trade_storage_mock(p)
   p.route('**/*',lambda rt:rt.continue_() if rt.request.url.startswith(base) else rt.abort())
   p.evaluate('''()=>{const D=Date;window.testClock=Date.parse('2026-12-02T00:00:00+07:00');window.Date=class extends D{constructor(...a){super(...(a.length?a:[testClock]))}static now(){return testClock}}}''')
   h=(R/'dinh-gia.html').read_text().replace('<head>','<head><base href="'+base+'">',1);p.set_content(h,wait_until='domcontentloaded');p.wait_for_function('typeof calculateTradeIn==="function" && window.ctEnhanced && tradeStorage.info().writer');p.add_style_tag(content='html,body,*{scroll-behavior:auto!important;animation:none!important;transition:none!important}')
   p.evaluate('''d=>{Object.assign(state,d,{touched:true,customerName:'',customerPhone:'',note:'',consent:false,channel:'Cửa hàng'});renderAll();openWizard();}''',data);return p
  for w in [360,390,412,768,1024,1366,1440,1920]:
   p=new(w)
   for step in [1,3,7]:
    p.evaluate('goToStep('+str(step)+')');p.wait_for_timeout(60)
    mark(f'RC3C-WIZARD-{w}-step{step}-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
    mark(f'RC3C-WIZARD-{w}-step{step}-accessible-progress',p.locator('.progress-track').get_attribute('role')=='progressbar' and p.locator('.step-pill[aria-current="step"]').count()==1)
    if w in [390,1440]:p.screenshot(path=str(S/f'{w}-wizard-step-{step}.png'))
   vals=p.evaluate('''()=>{const before=JSON.stringify([state.model,state.storage,state.regionId,state.batteryId,state.appearanceId,state.partsId,state.failedChecks,state.upgradeId]);goToStep(4);goToStep(2);goToStep(7);return{before,after:JSON.stringify([state.model,state.storage,state.regionId,state.batteryId,state.appearanceId,state.partsId,state.failedChecks,state.upgradeId]),estimate:calculateTradeIn(state).finalMin,text:buildTicketText()};}''')
   mark(f'RC3C-WIZARD-{w}-back-preserves-choices',vals['before']==vals['after']);mark(f'RC3C-WIZARD-{w}-original-price',vals['estimate']==16800000)
   boxes=p.locator('.step-pill').evaluate_all('es=>es.map(e=>({w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height}))');mark(f'RC3C-WIZARD-{w}-progress-touch-targets',all(x['w']>=44 and x['h']>=44 for x in boxes),boxes)
   mark(f'RC3C-WIZARD-{w}-estimate-not-commitment',p.locator('.ct-trade-disclaimer').count()==1 and 'giá thu dự kiến' in p.locator('#ticket-card').inner_text().lower())
   p.context.close()
  p=new();p.evaluate('goToStep(7)')
  note=p.locator('#price-final-note').inner_text();mark('RC3C-WIZARD-applied-deduction-not-maximum-theoretical', 'đang áp dụng: 0' in note and 'tối đa phần tự kiểm tra' not in note)
  p.evaluate("state.deliveryId='cod';renderAll();goToStep(7)");advice=p.locator('#cod-guide').inner_text()+' '+p.locator('#keep-price-note').inner_text();mark('RC3C-WIZARD-no-unapproved-delivery-payment-promises',not any(s in advice for s in ['5 phút','miễn phí','Viettel Post','TP.HCM']) and 'chưa xác nhận' in advice);p.evaluate("state.deliveryId='local';renderAll();goToStep(7)")

  with p.expect_download() as dl:p.locator('#btn-save-img').click()
  out=dl.value;out.save_as(S/'LOCAL-TEST-trade-ticket.png');from PIL import Image
  im=Image.open(S/'LOCAL-TEST-trade-ticket.png');mark('RC3C-WIZARD-real-PNG-export',im.width>=900 and im.height>=1000 and out.suggested_filename.endswith('.png'),{'width':im.width,'height':im.height})
  p.evaluate('renderPrintContractSheet()');text=p.locator('#print-contract-sheet').text_content();mark('RC3C-WIZARD-print-source-official-brand',all(x in text for x in ['CHUNG TÍN APPLE','0000 000 000']))
  mark('RC3C-WIZARD-offline-no-success-message',p.evaluate('async()=>{const r=await sendLeadIfConfigured();return r.ok===false&&r.configured===false}'))
  # Never navigate to real Apps Script; only inspect the navigation form payload.
  p.evaluate('''()=>{CONFIG.LEAD_ENDPOINT='https://script.google.com/macros/s/LOCAL-TEST-ONLY/exec';CT_PUBLIC.features.leads=true;state.customerName='KHÁCH KIỂM THỬ';state.customerPhone='0900000000';state.consent=true;document.getElementById('privacy-consent').checked=true;initCaptcha();document.getElementById('captcha-answer').value=captchaA+captchaB;}''')
  p.evaluate('sendLeadIfConfigured()');first=p.locator('#ct-handoff-form input').input_value();mark('RC3C-WIZARD-handoff-does-not-claim-saved','mã PH' in p.locator('#lead-send-status').inner_text())
  p.evaluate("state.batteryId='bat_under80';sendLeadIfConfigured()");second=p.locator('#ct-handoff-form input').input_value();mark('RC3C-WIZARD-one-pending-handoff-payload',first==second)
  stored=p.evaluate("sessionStorage.getItem('ct-trade-handoff')");p.context.close();p=new();p.evaluate('s=>sessionStorage.setItem("ct-trade-handoff",s)',stored)
  p.evaluate('''()=>{CONFIG.LEAD_ENDPOINT='https://script.google.com/macros/s/LOCAL-TEST-ONLY/exec';CT_PUBLIC.features.leads=true;state.customerName='KHÁCH KIỂM THỬ';state.customerPhone='0900000000';state.consent=true;initCaptcha();document.getElementById('captcha-answer').value=captchaA+captchaB;}''');p.evaluate('sendLeadIfConfigured()');mark('RC3C-WIZARD-reload-same-operation',p.locator('#ct-handoff-form input').input_value()==first);p.context.close()
  mark('RC3C-WIZARD-no-JS-errors',not errors,errors);b.close()
except Exception as e:mark('RC3C-WIZARD-HARNESS',False,repr(e))
finally:server.shutdown()
out={'suite':'trade-wizard-rc3c','mode':'ACTUAL_DINH_GIA_HTML_JS_CONTENT_WITH_EXPLICIT_LOCALSTORAGE_WEBLOCKS_MOCK_NOT_NATIVE','liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results};(E/'trade-wizard-rc3c.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['passed'],'PASS',out['failed'],'FAIL');sys.exit(bool(out['failed']))
