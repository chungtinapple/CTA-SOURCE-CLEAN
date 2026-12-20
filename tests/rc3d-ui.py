"""RC3-D actual HTML/JS + exact GAS through local transport, eight viewport checks."""
import json,sys,traceback,runpy
from playwright.sync_api import sync_playwright
from portal_fixture_rc3d import R,Bridge,page,idle,storage
E=R/'evidence/rc3d';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
results=[];errors=[];bridge=Bridge()
def check(id,ok,detail=None):results.append({'id':id,'status':'PASS' if ok else 'FAIL','detail':detail});print(results[-1]['status'],id,flush=True)
def close(p):errors.extend(p.errors);p.context.close()
def order():return bridge.rpc({'action':'__seedOrder','payment':True})
def show(p,o):p.evaluate("x=>showRecord(x.current,'order',x.data.accessKey)",o)
def pub(action,data):return bridge.rpc({'action':'__public','request':{'action':action,'requestId':'1234567890abcdef1234567890abcdef','data':data}})
def support(o,kind='RETURN'):return pub('support.create',{'orderId':o['id'],'accessKey':o['data']['accessKey'],'kind':kind,'issue':'Yêu cầu kiểm thử, không phải trả máy thực tế'})['data']
def snap(p,name):
 # Mask the payable bank QR in screenshots; its payload is independently decoded in QR tests.
 p.add_style_tag(content='#qr{visibility:hidden!important}#payment:before{content:"QR KIỂM THỬ ĐÃ CHE — KHÔNG CHUYỂN TIỀN";display:block;color:#712337;font-weight:700}')
 p.screenshot(path=str(S/name),full_page=True)
contrast=r'''sel=>[...document.querySelectorAll(sel)].filter(e=>e.getClientRects().length&&!e.disabled).map(e=>{let layers=[],p=e,bg=[255,255,255];const rgb=s=>s.match(/[\d.]+/g).map(Number);while(p){layers.push(rgb(getComputedStyle(p).backgroundColor));p=p.parentElement;}for(let c of layers.reverse()){const a=c[3]??1;bg=bg.map((v,i)=>c[i]*a+v*(1-a));}let fg=rgb(getComputedStyle(e).color),a=fg[3]??1;fg=bg.map((v,i)=>fg[i]*a+v*(1-a));let lum=c=>c.map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0),x=lum(fg),y=lum(bg);return{id:e.id,ratio:(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};})'''
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  # Genuine lookup form and financial projection from the actual backend.
  bridge.reset();o=order();p=page(browser,bridge);p.fill('#record-id',o['id']);p.fill('#access',o['data']['accessKey']);p.click('#lookup-button');idle(p)
  check('D-LOOKUP-authorized-form-reads-order',p.locator('#result-title').inner_text().endswith(o['id']))
  check('D-LOOKUP-all-financial-labels',all(t in p.locator('#result-body').inner_text() for t in ['Tiền thực nhận','Tiền hợp lệ sau đối soát','Tiền sai lệch','Tiền đã hoàn','Tổng nghĩa vụ hoàn','Khoản trả trước còn thiếu']))
  p.evaluate('id=>fetchPayment(id)',o['paymentId']);idle(p)
  check('D-QR-rendered-only-after-valid-backend-intent',p.locator('#payment').is_visible() and p.locator('#qr').evaluate('e=>e.width>0'))
  check('D-QR-official-recipient-fields',all(x in p.locator('#pay-detail').inner_text() for x in ['DEMO BANK','00000000000','CTA DEMO ONLY']))
  p.click('#reported');idle(p);check('D-REPORT-not-a-receipt',not any(x['kind']=='RECEIPT' for x in bridge.snapshot()['payments']) and 'Chưa xác nhận tiền' in p.locator('#status').inner_text())
  p.fill('#access','f'*64);p.click('#lookup-button');idle(p);check('D-LOOKUP-wrong-capability-clears-private-output',p.locator('#payment').is_hidden() and p.locator('#result').is_hidden() and p.locator('#support-thread').is_hidden());close(p)
  for width in [360,390,412,768,1024,1366,1440,1920]:
   bridge.reset();o=order();p=page(browser,bridge,width=width);show(p,o);p.evaluate('id=>fetchPayment(id)',o['paymentId']);idle(p)
   check(f'D-{width}-payment-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   check(f'D-{width}-payment-money-reference',p.locator('#pay-amount').inner_text()=='21.200.000 ₫' and 'Nội dung chuyển khoản' in p.locator('#pay-detail').inner_text())
   boxes=p.locator('#copy-account,#copy-amount,#copy-reference,#reported,#refresh-payment').evaluate_all('es=>es.map(e=>({w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height}))')
   check(f'D-{width}-payment-touch-targets',all(e['w']>=44 and e['h']>=44 for e in boxes),boxes)
   p.focus('#copy-account');p.keyboard.press('Tab');check(f'D-{width}-payment-keyboard',p.evaluate("document.activeElement.id==='copy-amount'"))
   check(f'D-{width}-visible-focus',p.locator('#copy-amount').evaluate("e=>getComputedStyle(e).outlineStyle!=='none'"))
   ratios=p.evaluate(contrast,'#pay-amount,#pay-detail span,#reported,#payment-lease');check(f'D-{width}-payment-contrast-sample',all(r['ratio']>=4.5 for r in ratios),ratios)
   if width in [390,1440]:snap(p,f'{width}-payment.png')
   w=support(o);p.evaluate("x=>showRecord(x.w,'warranty',x.key)",{'w':w,'key':o['data']['accessKey']})
   check(f'D-{width}-thread-no-overflow',p.locator('#support-thread').is_visible() and p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   check(f'D-{width}-thread-label-and-touch',p.locator('label[for=thread-message]').count()==1 and p.locator('#thread-send').evaluate('e=>e.getBoundingClientRect().height>=44'))
   check(f'D-{width}-support-not-physical-approval','chưa đồng nghĩa' in p.locator('#thread-next').inner_text())
   p.fill('#thread-message','Bổ sung mô tả kiểm thử');p.click('#thread-send');idle(p);check(f'D-{width}-message-saved-and-visible','Bổ sung mô tả kiểm thử' in p.locator('#thread-history').inner_text())
   check(f'D-{width}-support-never-changes-stock',bridge.snapshot()['units'][0]['status']=='RESERVED')
   if width in [390,1440]:snap(p,f'{width}-support-thread.png')
   close(p)
   # Owner image management with actual private byte round-trip, not a mockup.
   bridge.reset();p=page(browser,bridge,'Admin',width=width);p.click('#media-open');p.fill('#media-unit','TEST-UNIT-1');p.click('#media-load');p.wait_for_function('document.querySelector("#media-list").textContent.includes("Chưa có")')
   p.set_input_files('#media-file',str(R/'tests/fixtures/rc3d-local-photo.png'));p.wait_for_function('!!localMedia');p.fill('#media-description','Mặt trước — ảnh kiểm thử');p.click('#media-upload');p.wait_for_function('!mediaBusy && !!mediaSelection')
   check(f'D-{width}-media-real-upload-draft',len(bridge.snapshot()['units'][0]['photoAssets'])==1 and bridge.snapshot()['units'][0]['photoAssets'][0]['status']=='DRAFT')
   check(f'D-{width}-media-preview-image-loaded',p.locator('#media-review-image').evaluate('e=>e.complete&&e.naturalWidth>0'))
   check(f'D-{width}-media-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   p.fill('#media-order','0');p.check('#media-main');p.click('#media-save');p.wait_for_function('!mediaBusy')
   p.check('#media-privacy');p.check('#media-rights');p.check('#media-actual');p.click('#media-approve');p.wait_for_function('!mediaBusy')
   check(f'D-{width}-owner-review-approves-right-file',bridge.snapshot()['units'][0]['photoAssets'][0]['status']=='APPROVED')
   check(f'D-{width}-owner-uses-forms-not-JSON',p.locator('#media-manage textarea').evaluate_all("es=>es.every(e=>!e.id.includes('json'))") and p.locator('#media-manage [type=checkbox]').count()==4)
   if width in [390,1440]:snap(p,f'{width}-admin-media.png')
   p.fill('#media-revoke-reason','Thu hồi trong kiểm thử');p.click('#media-revoke');p.wait_for_function('!mediaBusy');check(f'D-{width}-owner-revoke-removes-public',bridge.snapshot()['units'][0]['photoAssets'][0]['status']=='REVOKED' and not pub('unit.photos.get',{'unitId':'TEST-UNIT-1'})['data']['photos'])
   # A13 owner inspection is a real revision, not a flag-clear approval.
   lead=bridge.rpc({'action':'__seedLead','data':{'eligibilityId':'reject'}});p.click('#inspect-open');p.fill('#inspect-id',lead['response']['data']['id']);p.click('#inspect-load');p.wait_for_function('!!inspectionRecord');p.select_option('#inspection-eligibilityId','clean');p.fill('#inspect-evidence','Đã trực tiếp kiểm tra dữ liệu giả lập, không giao dịch thật');p.check('#inspect-confirm');p.click('#inspect-save');p.wait_for_function('document.querySelector("#inspect-form").hidden')
   check(f'D-{width}-inspection-new-revision-old-intact',len(bridge.snapshot()['quotes'])==2 and bridge.snapshot()['quotes'][0]['isRejected'] and not bridge.snapshot()['quotes'][1]['isRejected'])
   check(f'D-{width}-inspection-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   check(f'D-{width}-inspection-no-money-or-order',not bridge.snapshot()['orders'] and not bridge.snapshot()['payments'])
   if width in [390,1440]:snap(p,f'{width}-admin-inspection.png')
   close(p)
  # QR lifetime subtracts full RTT, wall-clock shifts and stale permissions.
  for delay in [0,1000,5000,10000,59000,61000]:
   bridge.reset();o=order();p=page(browser,bridge);show(p,o);p.evaluate('ms=>delayFor["payment.get"]=ms',delay);p.evaluate('id=>fetchPayment(id)',o['paymentId']);idle(p)
   expected=delay<60000;check(f'D-QR-delay-{delay}-validity',p.locator('#payment').is_visible()==expected)
   check(f'D-QR-delay-{delay}-remaining-not-renewed',p.evaluate('qrTtl')<=max(0,60000-delay)+50)
   p.evaluate('__monoDelta+=Math.max(0,61000-'+str(delay)+');__wallDelta+=Math.max(0,61000-'+str(delay)+');hideExpiredQr()');check(f'D-QR-delay-{delay}-hidden-at-original-deadline',p.locator('#payment').is_hidden());close(p)
  bridge.reset();o=order();p=page(browser,bridge);show(p,o);p.evaluate('id=>fetchPayment(id)',o['paymentId']);bridge.rpc({'action':'__config','data':{'payments':False}});p.evaluate('checkPaymentAuthorization()');check('D-QR-payment-disabled-invalidates-on-refresh',p.locator('#payment').is_hidden());close(p)
  bridge.reset();o=order();p=page(browser,bridge);show(p,o);p.evaluate('id=>fetchPayment(id)',o['paymentId']);bridge.rpc({'action':'__receipt','id':o['paymentId'],'amount':21200000});p.evaluate('checkPaymentAuthorization()');check('D-QR-paid-invalidates-on-refresh',p.locator('#payment').is_hidden());close(p)
  bridge.reset();o=order();p=page(browser,bridge);show(p,o);p.evaluate('id=>fetchPayment(id)',o['paymentId']);p.evaluate('__wallDelta+=61000;hideExpiredQr()');check('D-QR-forward-wall-clock-hides',p.locator('#payment').is_hidden());close(p)
  # Lost response, exact payload and reload recovery for support.
  for mode in ['before','after','invalid']:
   bridge.reset();o=order();p=page(browser,bridge);show(p,o);p.select_option('#support-kind','COMPLAINT');p.fill('#support-issue','Nội dung yêu cầu gốc');p.evaluate('m=>transportMode=m',mode);p.click('#support-send');idle(p);stored=storage(p);pending=json.loads(stored['ct-pending-support.create']);check('D-NET-'+mode+'-exact-pending',pending['state']=='PENDING' and pending['data']['issue']=='Nội dung yêu cầu gốc');p.fill('#support-issue','Nội dung đã đổi');p.click('#support-send');idle(p);check('D-NET-'+mode+'-changed-request-not-replaced',json.loads(storage(p)['ct-pending-support.create'])['key']==pending['key'] and len(bridge.snapshot()['support'])<=1);close(p)
   p=page(browser,bridge,storage=stored);p.evaluate('recoverAftercare()');idle(p);check('D-NET-'+mode+'-reload-one-request',len(bridge.snapshot()['support'])==1 and p.locator('#support-thread').is_visible());check('D-NET-'+mode+'-same-operation-key',json.loads(storage(p)['ct-pending-support.create'])['key']==pending['key']);close(p)
  # Authoritative pre-journal refusal may be corrected; uncertain outcomes may not.
  bridge.reset();o=order();p=page(browser,bridge);show(p,o)
  d={'orderId':o['id'],'accessKey':o['data']['accessKey'],'kind':'COMPLAINT','issue':''}
  p.evaluate("d=>perform('support.create',d,true)",d);idle(p)
  check('D-REJECT-definitive-invalid-not-left-pending',json.loads(storage(p)['ct-pending-support.create'])['state']=='REJECTED')
  d['issue']='Đã bổ sung nội dung hợp lệ';p.evaluate("d=>perform('support.create',d,true)",d);idle(p)
  check('D-REJECT-corrected-request-saves-once',len(bridge.snapshot()['support'])==1 and json.loads(storage(p)['ct-pending-support.create'])['state']=='SAVED');close(p)
  bridge.reset();p=page(browser,bridge,'Admin');p.evaluate("boundedOwnerMutation('lead.inspect',{id:'MISSING',revision:1}).catch(()=>{})")
  check('D-OWNER-definitive-refusal-recorded',p.evaluate("JSON.parse(sessionStorage.getItem('ct-owner-pending-lead.inspect')).state==='REJECTED'"));close(p)
  # Actual order photo delivery, denial after revoke, no stale images after lookup.
  bridge.reset();media=bridge.rpc({'action':'__seedMedia'});o=order();p=page(browser,bridge);show(p,o);p.click('#order-photos');idle(p);p.wait_for_function('document.querySelector("#order-photo-list img")?.complete===true');check('D-ORDER-actual-photo-through-capability',p.locator('#order-photo-list img').evaluate('e=>e.naturalWidth>0'))
  bridge.rpc({'action':'__admin','name':'unitPhoto.revoke','data':{'unitId':media['unitId'],'photoId':media['id'],'revision':media['revision'],'reason':'Privacy revocation'}});p.click('#order-photos');idle(p);check('D-ORDER-revoked-photo-not-returned',p.locator('#order-photo-list img').count()==0);close(p)
  # No projection of old private history / XSS.
  bridge.reset();o=order();w=support(o);bridge.rpc({'action':'__admin','name':'support.reply','data':{'id':w['id'],'revision':1,'status':'WAITING_CUSTOMER','publicNote':'<img src=x onerror="window.pwned=1">','internalNote':'PRIVATE-HIDDEN'}});p=page(browser,bridge);r=pub('support.get',{'id':w['id'],'accessKey':o['data']['accessKey']})['data'];p.evaluate("x=>showRecord(x.r,'warranty',x.key)",{'r':r,'key':o['data']['accessKey']});check('D-SUPPORT-no-XSS-or-internal-notes',not p.evaluate('!!window.pwned') and not p.locator('#thread-history img').count() and 'PRIVATE-HIDDEN' not in p.locator('#thread-history').inner_text());close(p)
  check('D-UI-no-JavaScript-errors',not errors,errors);browser.close()
except Exception as e:check('D-UI-HARNESS',False,traceback.format_exc())
finally:bridge.close()
out={'suite':'rc3d-ui','mode':'ACTUAL_HTML_JS_GAS_LOCAL_SHEETS_DRIVE_TRANSPORT','liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results,'limitations':['Chromium content mode only, not native Google/Cloudflare/CORS or Safari','Storage reload transferred explicitly in local fixture','Contrast sampled, not full WCAG certification','Synthetic image is marked LOCAL, not an actual device offered for sale']};(E/'rc3d-ui.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['passed'],'PASS',out['failed'],'FAIL');sys.exit(bool(out['failed']))
