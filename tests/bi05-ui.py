"""Integrated cash Admin and authenticated financial-only Portal, exact source DOM."""
import json,subprocess,traceback
from playwright.sync_api import sync_playwright
from portal_fixture_rc3d import R,Bridge,page,idle
E=R/'evidence/business-integration/current';E.mkdir(parents=True,exist_ok=True)
S=R/'evidence/business-integration/screens';S.mkdir(parents=True,exist_ok=True)
results=[]
class Local(Bridge):
 def __init__(self):
  self.p=subprocess.Popen(['node','tests/bi05-ui-bridge.cjs'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1);self.meta=self.rpc({'action':'__reset'})
b=Local()
def check(id,v,detail=None):
 results.append({'id':id,'status':'PASS' if v else 'FAIL','detail':detail});print(results[-1]['status'],id,flush=True)
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  for width in [390,1440]:
   meta=b.reset();p=page(browser,b,'Admin',width)
   p.select_option('#job','business.cash.receive')
   for name,value in {'id':meta['id'],'amount':'200000','reference':'LOCAL-DOM-CASH','evidence':'LOCAL counted cash with owner and customer witness'}.items():p.fill('#fields [name='+name+']',value)
   p.select_option('#fields [name=purpose]','ADVANCE');p.check('#fields [name=counted]');p.check('#fields [name=receivedFromCustomer]')
   p.click('#execute');p.wait_for_function('!busy');snap=b.snapshot()
   check(f'BI05-DOM-{width}-cash-receipt-persists',len(snap['receipts'])==1 and snap['o']['received']==200000)
   check(f'BI05-DOM-{width}-review-not-allocation',snap['o']['eligibleReceived']==0 and snap['receipts'][0]['reconciliation']=='REVIEW')
   check(f'BI05-DOM-{width}-not-paid-not-sold',snap['o']['paymentStatus']!='PAID' and snap['u']['status']=='RESERVED')
   p.click('#execute');p.wait_for_function('!busy');check(f'BI05-DOM-{width}-form-retry-no-duplicate',len(b.snapshot()['receipts'])==1)
   before_lookup=b.snapshot();p.select_option('#job','business.payment.lookup');p.fill('#fields [name=id]',before_lookup['receipts'][0]['id']);p.click('#execute');p.wait_for_function('!busy')
   check(f'BI05-DOM-{width}-admin-lookup-real-route',p.evaluate('localCalls.some(x=>x.name==="business.payment.lookup")'))
   check(f'BI05-DOM-{width}-admin-lookup-receipt-visible',before_lookup['receipts'][0]['id'] in p.locator('#summary-content').inner_text())
   check(f'BI05-DOM-{width}-admin-lookup-read-only',b.snapshot()==before_lookup)
   check(f'BI05-DOM-{width}-owner-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   check(f'BI05-DOM-{width}-owner-no-js-error',not p.errors,p.errors)
   p.screenshot(path=str(S/f'{width}-cash-review-admin.png'),full_page=True);p.context.close()
   p=page(browser,b,'Portal',width);p.select_option('#kind','order');p.fill('#record-id',meta['id']);p.fill('#access',meta['key']);p.click('#lookup-button');idle(p)
   check(f'BI05-DOM-{width}-financial-fallback-called',p.evaluate('localCalls.some(x=>x.name==="payment.history.get")'))
   check(f'BI05-DOM-{width}-receipt-visible',p.locator('#result').is_visible() and p.evaluate('currentOrder.received===200000 && currentOrder.terms.status==="POLICY_REVIEW_REQUIRED"'))
   check(f'BI05-DOM-{width}-no-contract-or-payment-cta',p.locator('#result-actions button').count()==0 and p.locator('#payment').is_hidden())
   check(f'BI05-DOM-{width}-unknown-contract-not-zero',p.evaluate('money(currentOrder.total)==="Chưa xác minh" && money(currentOrder.price)==="Chưa xác minh" && money(currentOrder.fee)==="Chưa xác minh"'))
   check(f'BI05-DOM-{width}-real-zero-still-zero',p.evaluate('money(0).includes("0") && money(null)==="Chưa xác minh" && money(undefined)==="Chưa xác minh"'))
   check(f'BI05-DOM-{width}-no-owner-evidence', 'LOCAL counted cash' not in p.locator('body').inner_text())
   check(f'BI05-DOM-{width}-customer-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   p.screenshot(path=str(S/f'{width}-financial-only-portal.png'),full_page=True)
   p.fill('#access','0'*64);p.focus('#lookup-button');p.keyboard.press('Enter');idle(p)
   check(f'BI05-DOM-{width}-wrong-key-clears-data',p.locator('#result').is_hidden() and p.evaluate('currentOrder===null'))
   check(f'BI05-DOM-{width}-customer-no-js-error',not p.errors,p.errors);p.context.close()
  browser.close()
except Exception:
 results.append({'id':'BI05-DOM-HARNESS','status':'FAIL','error':traceback.format_exc()});print(results[-1]['error'])
finally:b.close()
out={'suite':'bi05-ui','mode':'EXACT_ADMIN_PORTAL_AND_GAS_LOCAL_MOCK_NO_LEGACY_ADAPTER','liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'skip':0,'notRun':0,'results':results};(E/'bi05-ui.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(out['passed'],'PASS',out['failed'],'FAIL');raise SystemExit(bool(out['failed']))
