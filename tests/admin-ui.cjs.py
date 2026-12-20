"""Real Admin HTML interactions with explicit google.script.run/storage doubles; not live Google."""
from pathlib import Path
import json,re,runpy,sys
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/current';E.mkdir(exist_ok=True);S=R/'evidence/ui/after';S.mkdir(parents=True,exist_ok=True)
install=runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage'];tests=[]
def check(name,v):
 tests.append({'name':name,'status':'PASS' if v else 'FAIL'});print(tests[-1]['status'],name,flush=True)
brand=json.loads((R/'thong-tin.json').read_text());qr=(R/'integrations/Qr.html').read_text()
h=(R/'integrations/Admin.html').read_text().replace("<?!= include_('Qr') ?>",qr).replace('<?!= nonce ?>','"LOCAL-TEST"').replace('<?!= brand ?>',json.dumps(brand))
mock='''<script>window.calls=[];window.failNext=false;window.demoConfig={policyVersion:'LOCAL-ONLY',holdMinutes:30,depositVnd:2000000,deliveryFeeVnd:null,storePickup:true,leads:false,orders:false,payments:false,policiesApproved:false,liveAcceptance:false,customPreserve:'KEEP'};window.google={script:{get run(){const r={ok:null,bad:null,withSuccessHandler(fn){this.ok=fn;return this},withFailureHandler(fn){this.bad=fn;return this},adminRpc(action,data,nonce){calls.push({action,data,nonce});if(failNext){failNext=false;this.bad({message:'test lost reply'});return;}let result={id:'LOCAL-RECORD'};if(action==='dashboard')result={config:demoConfig,newLeads:1};if(action==='metrics.get')result=Array.from({length:10},(_,i)=>({id:'M'+(i+1),label:'Chỉ số '+(i+1),value:null,unit:'count',basis:'Dữ liệu kiểm thử, chưa có mẫu'}));if(action==='list')result=[{id:'PH-LOCAL-TEST',customerName:'KHÁCH KIỂM THỬ',phone:'0900000000',model:'iPhone 15 Pro Max',storage:'256GB',status:'NEW',revision:1}];this.ok({ok:true,status:'SAVED',data:result});}};return r;}}};</script>'''
h=h.replace('<script>\n\'use strict\';',mock+'<script>\n\'use strict\';',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce');install(p);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.route('**/*',lambda r:r.abort());p.set_content(h);p.select_option('#job','payment.confirm')
 fields={'paymentId':'TT-LOCAL-TEST','amount':'2000000','bankRef':'LOCAL-BANK-REFERENCE','receivedAt':'2026-12-02T09:00','note':'Kiểm thử cục bộ, không gửi tiền'}
 for id,v in fields.items():p.locator('#'+id).fill(v)
 p.locator('#checkedInBank').check();p.locator('#referenceMatches').uncheck();p.locator('#execute').click();p.wait_for_function('calls.some(x=>x.action==="payment.confirm")')
 d=p.evaluate('calls.find(x=>x.action==="payment.confirm").data');check('AU01 Correct payment payload and mismatch boolean',d['amount']==2000000 and d['checkedInBank'] is True and d['referenceMatches'] is False and d['paymentId']=='TT-LOCAL-TEST')
 check('AU02 Real checkedInBank HTML validation',p.locator('#checkedInBank').get_attribute('required') is not None)
 p.evaluate('failNext=true');p.locator('#execute').click();p.wait_for_timeout(150);p.locator('#execute').click();p.wait_for_timeout(150);ids=p.evaluate('calls.filter(x=>x.action==="payment.confirm").map(x=>x.data.requestId)');check('AU03 Lost reply retries same operation key',len(ids)==3 and len(set(ids))==1)
 p.locator('#amount').fill('1000000');p.locator('#execute').click();p.wait_for_timeout(150);check('AU04 Changed contents generate new operation key',p.evaluate('calls.filter(x=>x.action==="payment.confirm").at(-1).data.requestId')!=ids[0])
 p.select_option('#job','config.save');p.wait_for_function('document.getElementById("holdMinutes").value==="30"');check('AU05 Load existing settings before edit',p.locator('#depositVnd').input_value()=='2000000' and p.locator('#storePickup').is_checked())
 p.locator('#execute').click();p.wait_for_timeout(150);check('AU06 Preserve unrendered existing settings',p.evaluate('calls.filter(x=>x.action==="config.save").at(-1).data.value.customPreserve')=='KEEP')
 p.select_option('#job','crm.update');p.locator('#load-list').click();p.wait_for_timeout(100);p.locator('#records button').first.click();check('AU07 Choose CRM record without JSON',p.locator('#id').input_value()=='PH-LOCAL-TEST');p.locator('#records').scroll_into_view_if_needed();p.screenshot(path=str(S/'390x844_admin-crm.png'))
 p.locator('#metrics').click();p.wait_for_timeout(100);check('AU08 Ten metrics do not fabricate missing values',p.locator('#summary-content .value').count()==10 and all(t=='Chưa đủ dữ liệu' for t in p.locator('#summary-content .value').all_text_contents()))
 for w in [360,390,412,768,1024,1366,1440,1920]:
  p.set_viewport_size({'width':w,'height':844});check('AU-responsive-'+str(w),p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
 p.set_viewport_size({'width':390,'height':844});p.select_option('#job','payment.confirm');p.locator('#operation').scroll_into_view_if_needed();p.screenshot(path=str(S/'390x844_admin-payment.png'));check('AU09 No JavaScript runtime errors',not errors);check('AU10 All main buttons >=44px',p.locator('#operation button').evaluate_all('els=>els.every(x=>{const r=x.getBoundingClientRect();return r.width>=44&&r.height>=44})'))
 b.close()
out={'mode':'Actual Admin HTML in Chromium; explicit local RPC, storage, SHA bridge mocks; no Google', 'passed':sum(t['status']=='PASS' for t in tests),'failed':sum(t['status']=='FAIL' for t in tests),'tests':tests,'errors':errors};(E/'admin-ui.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['passed'],'PASS',out['failed'],'FAIL');sys.exit(bool(out['failed']))
