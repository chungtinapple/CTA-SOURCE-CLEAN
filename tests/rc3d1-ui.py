"""Actual Admin/Portal DOM + real source GAS on isolated local Sheet/Drive adapter."""
import json,subprocess,traceback,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from portal_fixture_rc3d import R,Bridge,page,idle
E=R/'evidence/rc3d1';S=E/'screens';S.mkdir(parents=True,exist_ok=True);results=[];errors=[]
class D1Bridge(Bridge):
 def __init__(self):
  self.p=subprocess.Popen(['node','tests/rc3d1-ui-bridge.cjs'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1);self.meta=self.rpc({'action':'__reset'})
b=D1Bridge()
def check(id,v,detail=None):
 results.append({'id':id,'status':'PASS' if v else 'FAIL','detail':detail});print(results[-1]['status'],id,flush=True)
def close(p):errors.extend(p.errors);p.context.close()
def pub(a,d):
 import uuid
 return b.rpc({'action':'__public','request':{'action':a,'requestId':uuid.uuid4().hex,'data':d}})
def owner(a,d):return b.rpc({'action':'__admin','name':a,'data':d})
def select_reply(p,x,note='LOCAL owner closes'):
 p.select_option('#job','support.reply');p.fill('#fields [name=id]',x['id']);p.fill('#fields [name=revision]',str(x['record']['revision']));p.select_option('#fields [name=status]','CLOSED');p.fill('#fields [name=publicNote]',note)
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  for width in [360,390,412,768,1024,1366,1440,1920]:
   b.reset();x=b.rpc({'action':'__seedFullSupport'});p=page(browser,b,'Admin',width=width);select_reply(p,x)
   check(f'D1-{width}-form-status-not-duplicated',p.locator('[id=status]').count()==1 and p.locator('#field-status').count()==1)
   check(f'D1-{width}-form-sends-selected-status',p.evaluate('data()')['status']=='CLOSED')
   p.click('#execute');p.wait_for_function('!busy');p.wait_for_timeout(50)
   check(f'D1-{width}-actual-form-closes-full-history',b.snapshot()['support'][0]['status']=='CLOSED')
   p.click('#support-history-open');p.fill('#owner-support-id',x['id']);p.click('#owner-support-load');p.wait_for_function('!ownerHistoryBusy && !!ownerHistoryId')
   check(f'D1-{width}-owner-history-shows-close','LOCAL owner closes' in p.locator('#owner-support-entries').inner_text())
   p.click('#owner-support-more');p.wait_for_function('!ownerHistoryBusy')
   check(f'D1-{width}-owner-pagination-keeps-all',p.locator('#owner-support-entries .record').count()==32)
   check(f'D1-{width}-owner-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   check(f'D1-{width}-owner-label-focus',p.locator('label[for=owner-support-id]').count()==1 and p.locator('#owner-support-load').evaluate('e=>e.getBoundingClientRect().height>=44'))
   if width==390:p.screenshot(path=str(S/'390-owner-closed-history.png'),full_page=True)
   close(p)
   r=pub('support.get',{'id':x['id'],'accessKey':x['o']['data']['accessKey']})['data'];p=page(browser,b,width=width)
   p.evaluate("x=>showRecord(x.r,'warranty',x.key)",{'r':r,'key':x['o']['data']['accessKey']})
   check(f'D1-{width}-customer-latest-20',p.locator('#thread-history p').count()==20 and 'LOCAL owner closes' in p.locator('#thread-history').inner_text())
   p.focus('#thread-more');p.keyboard.press('Enter');p.wait_for_function('document.querySelectorAll("#thread-history p").length===32');p.wait_for_function('!threadHistoryBusy')
   check(f'D1-{width}-customer-paginates-by-keyboard',p.locator('#thread-history p').count()==32 and p.locator('#thread-more').is_hidden())
   check(f'D1-{width}-closed-thread-send-disabled',p.locator('#thread-send').is_disabled())
   check(f'D1-{width}-customer-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   if width==390:p.screenshot(path=str(S/'390-customer-history.png'),full_page=True)
   close(p)
   b.reset();pending=b.rpc({'action':'__pendingMedia'});p=page(browser,b,'Admin',width=width);p.click('#media-open');p.fill('#media-unit','TEST-UNIT-1');p.click('#media-load');p.wait_for_function('document.querySelector("#media-pending button")')
   check(f'D1-{width}-pending-reservation-visible','đang giữ chỗ 1' in p.locator('#media-capacity').inner_text())
   p.fill('#media-pending input','LOCAL explicit owner cancellation');p.click('#media-pending button');p.wait_for_function('!mediaBusy && document.querySelectorAll("#media-pending button").length===0')
   check(f'D1-{width}-owner-cancels-only-pending',len(b.snapshot()['drive']['files'])==1 and all(f.get('trashed') for f in b.snapshot()['drive']['files'].values()))
   check(f'D1-{width}-slot-released-not-hard-delete','còn 12' in p.locator('#media-capacity').inner_text())
   check(f'D1-{width}-pending-panel-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'));close(p)
  # Lost reply is recovered with the exact original key and payload, not a second close.
  b.reset();x=b.rpc({'action':'__seedFullSupport'});p=page(browser,b,'Admin');select_reply(p,x,'LOCAL EXACT ONCE');p.evaluate("transportMode='after'");p.click('#execute');p.wait_for_function('!busy');p.wait_for_timeout(60)
  check('D1-owner-lost-response-stays-pending',p.evaluate("JSON.parse(sessionStorage.getItem('ct-owner-pending-support.reply')).state==='PENDING'"))
  saved=p.evaluate("sessionStorage.getItem('ct-owner-pending-support.reply')");close(p);p=page(browser,b,'Admin',storage={'ct-owner-pending-support.reply':saved});p.click('#owner-recover');p.wait_for_function("JSON.parse(sessionStorage.getItem('ct-owner-pending-support.reply')).state==='SAVED'")
  check('D1-owner-reload-retries-original-key',p.evaluate("localCalls.filter(x=>x.name==='support.reply')[0].req.data.requestId")==json.loads(saved)['id'])
  w=pub('support.get',{'id':x['id'],'accessKey':x['o']['data']['accessKey']})['data'];check('D1-owner-lost-response-one-close',w['revision']==32 and sum(h['note']=='LOCAL EXACT ONCE' for h in w['history'])==1);close(p)
  # Server-side cancellation intent also survives loss of the browser session.
  b.reset();pend=b.rpc({'action':'__pendingMedia'});b.rpc({'action':'__fail','point':1,'after':True});owner('unitPhoto.upload.cancel',{'unitId':'TEST-UNIT-1','uploadId':pend['state']['id'],'reason':'LOCAL persisted cancellation','requestId':'abcdef1234567890abcdef1234567890'});b.rpc({'action':'__clearFailure'})
  p=page(browser,b,'Admin');p.click('#media-open');p.fill('#media-unit','TEST-UNIT-1');p.click('#media-load');p.wait_for_function('document.querySelector("#media-pending button")')
  check('D1-cancel-reload-shows-original-reason',p.locator('#media-pending input').input_value()=='LOCAL persisted cancellation' and p.locator('#media-pending input').is_disabled())
  p.click('#media-pending button');p.wait_for_function('!mediaBusy && document.querySelectorAll("#media-pending button").length===0');check('D1-cancel-reload-reuses-server-intent',all(v.get('trashed') for v in b.snapshot()['drive']['files'].values()));close(p)
  # Revoked capability on subsequent page must not leak old content.
  b.reset();x=b.rpc({'action':'__seedFullSupport'});r=pub('support.get',{'id':x['id'],'accessKey':x['o']['data']['accessKey']})['data'];p=page(browser,b);p.evaluate("x=>showRecord(x.r,'warranty',x.key)",{'r':r,'key':x['o']['data']['accessKey']});b.rpc({'action':'__patch','table':'Đơn_Hàng','id':x['o']['id'],'data':{'tokenHash':'REVOKED'}});old=p.locator('#thread-history').inner_text();p.click('#thread-more');p.wait_for_function("localCalls.some(x=>x.name==='support.get') && !threadHistoryBusy");check('D1-revoked-history-no-extra-content',p.locator('#thread-history').inner_text()==old);close(p)
  check('D1-no-uncaught-JavaScript-errors',not errors,errors);browser.close()
except Exception:
 check('D1-UI-HARNESS',False,traceback.format_exc())
finally:b.close()
out={'suite':'rc3d1-ui','mode':'CHROMIUM_EXACT_HTML_GAS_LOCAL_ADAPTER','liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results};(E/'rc3d1-ui.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));sys.exit(bool(out['failed']))
