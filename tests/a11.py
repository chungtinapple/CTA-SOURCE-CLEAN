from pathlib import Path
import json,sys
from playwright.sync_api import sync_playwright
from portal_fixture_rc3c import R,Bridge,page
E=R/'evidence/rc3c';E.mkdir(parents=True,exist_ok=True);results=[];bridge=Bridge();errors=[]
def check(id,value,detail=None):results.append({'id':id,'status':'PASS' if value else 'FAIL','detail':detail});print(results[-1]['status'],id,flush=True)
def close(p):errors.extend(p.errors);p.context.close()
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  for action in ['catalog','order.preview']:
   for delay in [0,1000,5000,10000,59900,60000,61000]:
    bridge.reset();p=page(b,bridge)
    if action=='order.preview':p.evaluate('loadStock()')
    p.evaluate('(x)=>delayFor[x.action]=x.delay',{'action':action,'delay':delay})
    r=p.evaluate('''async action=>{await(action==='catalog'?loadStock():reviewPurchase());return{ttl:(action==='catalog'?stockDeadline:previewDeadline)-performance.now(),enabled:!document.getElementById(action==='catalog'?'review-order':'create-order').disabled,visible:!document.getElementById('purchase-review').classList.contains('hidden')};}''',action)
    check('A11-'+action+'-delay-'+str(delay),r['ttl']<=max(0,60000-delay)+30 and (delay<60000 or not r['enabled']),r)
    p.evaluate('''ms=>{__monoDelta+=ms;__wallDelta+=ms;syncPurchase();}''',max(0,61000-delay))
    check('A11-'+action+'-expires-at-61s-'+str(delay),p.locator('#review-order' if action=='catalog' else '#create-order').is_disabled() and (action=='catalog' or p.locator('#purchase-review').is_hidden()));close(p)
  for direction in [-3600000,3600000]:
   bridge.reset();p=page(b,bridge);p.evaluate('loadStock()');p.evaluate('reviewPurchase()');p.evaluate('d=>{__wallDelta+=d;__monoDelta+=61000;syncPurchase();}',direction)
   check('A11-wall-clock-change-'+str(direction),p.locator('#create-order').is_disabled() and p.locator('#purchase-review').is_hidden());close(p)
  bridge.reset();p=page(b,bridge);p.evaluate('loadStock()');p.evaluate('reviewPurchase()');p.evaluate('''()=>{Object.defineProperty(document,'hidden',{configurable:true,value:false});document.dispatchEvent(new Event('visibilitychange'));}''');check('A11-return-from-background-invalidates-snapshots',p.locator('#review-order').is_disabled() and p.locator('#create-order').is_disabled() and p.locator('#purchase-review').is_hidden());close(p)
  for field in ['unit','delivery']:
   bridge.reset();p=page(b,bridge);p.evaluate('loadStock()');p.evaluate("()=>{holdAction='order.preview';window.promise=reviewPurchase();}");p.wait_for_function('held.length===1')
   p.evaluate('''field=>{document.getElementById(field).value=field==='unit'?'':'DELIVERY';document.getElementById(field).dispatchEvent(new Event('change'));holdAction='';held.splice(0).forEach(fn=>fn());}''',field);p.wait_for_function('!inFlight')
   check('A11-selection-changed-during-response-'+field,p.locator('#create-order').is_disabled() and p.locator('#purchase-review').is_hidden());close(p)
  bridge.reset();p=page(b,bridge);p.evaluate('loadStock()');p.evaluate('reviewPurchase()');p.fill('#order-name','KHÁCH THỬ');p.fill('#order-phone','0900000000');p.check('#order-consent');p.evaluate('__monoDelta+=61000;__wallDelta+=61000');p.wait_for_timeout(1100)
  check('A11-lifecycle-timer-disables-during-contact-entry',p.locator('#create-order').is_disabled() and p.locator('#purchase-review').is_hidden());check('A11-no-new-order-on-expiry',not bridge.snapshot()['orders']);close(p)
  bridge.reset();p=page(b,bridge);p.evaluate('loadStock()');p.evaluate('reviewPurchase()');close(p);p=page(b,bridge);check('A11-reload-does-not-reuse-preview',p.locator('#create-order').is_disabled() and p.locator('#purchase-review').is_hidden());close(p)
  # Request timeout resolves uncertain, never a new order. Receipt recovery is already covered by RC3-B.
  check('A11-no-JS-errors',not errors,errors);b.close()
except Exception as e:check('A11-HARNESS',False,repr(e))
finally:bridge.close()
out={'suite':'a11','mode':'ACTUAL_PORTAL_LOCAL_TRANSPORT_SIMULATED_NETWORK_TIME','liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results};(E/'a11.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['passed'],'PASS',out['failed'],'FAIL');sys.exit(bool(out['failed']))
