"""RC3-C UI evidence from actual Portal code, local Sheets and explicit storage model."""
import json,sys,re
from playwright.sync_api import sync_playwright
from portal_fixture_rc3c import R,Bridge,page,wait_trade,snapshot_storage
E=R/'evidence/rc3c';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
results=[];errors=[];bridge=Bridge()
def check(id,v,detail=None):results.append({'id':id,'status':'PASS' if v else 'FAIL','detail':detail});print(results[-1]['status'],id,flush=True)
def close(p):errors.extend(p.errors);p.context.close()
def seed(data=None):return bridge.rpc({'action':'__seedLead','data':data or {}})
def get(s):return bridge.rpc({'action':'__public','request':{'action':'lead.get','requestId':'1234567890abcdef1234567890abcdef','data':{'id':s['response']['data']['id'],'accessKey':s['data']['accessKey']}}})['data']
def editor(b,s,w=390):
 p=page(b,bridge,{'view':'lookup'},width=w);p.evaluate('''async x=>{showRecord(x.lead,'lead',x.token);await editLead(x.lead);}''',{'lead':get(s),'token':s['data']['accessKey']});wait_trade(p);return p
def preview(p):p.locator('#preview-trade').click();wait_trade(p)
def save(p):p.check('#lead-consent');p.locator('#save-lead').click();wait_trade(p)
contrast='''sel=>[...document.querySelectorAll(sel)].filter(e=>e.getClientRects().length&&!e.disabled).map(e=>{let layers=[],p=e,bg=[255,255,255];const rgb=s=>s.match(/[\\d.]+/g).map(Number);while(p){layers.push(rgb(getComputedStyle(p).backgroundColor));p=p.parentElement;}for(let c of layers.reverse()){const a=c[3]??1;bg=bg.map((v,i)=>c[i]*a+v*(1-a));}let fg=rgb(getComputedStyle(e).color),a=fg[3]??1;fg=bg.map((v,i)=>fg[i]*a+v*(1-a));let lum=c=>c.map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0),x=lum(fg),y=lum(bg);return{id:e.id,ratio:(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};})'''
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  # Exact restoration includes every field, not just contact/note.
  bridge.reset();s=seed({'regionId':'lla','batteryId':'bat_under80','appearanceId':'app_heavy','partsId':'part_rep','failedChecks':['chk_camera','chk_touch'],'tradeId':'trade_up','upgradeId':'up_15pm_256','deliveryId':'cod','region':'Khu vực thử','contactTime':'Giờ thử','note':'Ghi chú thử'});p=editor(b,s)
  for k in ['model','storage','regionId','eligibilityId','batteryId','appearanceId','partsId','tradeId','upgradeId','deliveryId']:check('RC3C-RESTORE-'+k,p.locator('#edit-'+k).input_value()==s['data'][k])
  check('RC3C-RESTORE-failedChecks',sorted(p.locator('#edit-checks input:checked').evaluate_all('(els)=>els.map(e=>e.value)'))==sorted(s['data']['failedChecks']))
  check('RC3C-RESTORE-contact',p.locator('#lead-name').input_value()==s['data']['customerName'] and p.locator('#lead-phone').input_value()==s['data']['customerPhone']);check('RC3C-RESTORE-no-reused-consent',not p.locator('#lead-consent').is_checked())
  p.select_option('#edit-model','iPhone 13 Pro Max');p.select_option('#edit-storage','256GB');p.select_option('#edit-regionId','vna');p.select_option('#edit-batteryId','bat_85_plus');p.select_option('#edit-appearanceId','app_99');p.select_option('#edit-partsId','part_zin');p.uncheck('#edit-chk_camera');p.uncheck('#edit-chk_touch');preview(p)
  check('RC3C-PREVIEW-amounts-separated',all(x in p.locator('#trade-preview').inner_text() for x in ['Giá cơ sở','Khấu trừ pin','Trợ giá','Khoản bù','Giá máy muốn lên đời']))
  check('RC3C-PREVIEW-not-committed',len(bridge.snapshot()['quotes'])==1 and not bridge.snapshot()['orders']);check('RC3C-PREVIEW-save-needs-consent',p.locator('#save-lead').is_disabled())
  save(p);check('RC3C-SAVE-one-new-revision',get(s)['revision']==2 and len(bridge.snapshot()['quotes'])==2);check('RC3C-SAVE-changed-device-restored',get(s)['conditions']['model']=='iPhone 13 Pro Max' and get(s)['conditions']['failedChecks']==[])
  p.wait_for_function('!historyBusy');check('RC3C-HISTORY-two-snapshots',p.locator('.quote-revision').count()==2);p.locator('.quote-revision').last.locator('summary').click();check('RC3C-HISTORY-old-choices-retained','LL/A' in p.locator('.quote-revision').last.inner_text() and 'Camera' in p.locator('.quote-revision').last.inner_text())
  check('RC3C-HISTORY-private-fields-not-rendered',not any(x in p.locator('#quote-history').inner_text() for x in ['tokenHash','approvedBy','adminNote','cost','imei']))
  close(p)
  # Each viewport: real restored editor, preview, history, geometry and interaction.
  for w in [360,390,412,768,1024,1366,1440,1920]:
   bridge.reset();s=seed();p=editor(b,s,w)
   check(f'RC3C-{w}-editor-no-horizontal-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   check(f'RC3C-{w}-condition-labels',p.locator('#trade-editor select').evaluate_all("es=>es.every(e=>!!document.querySelector('label[for=\"'+e.id+'\"]'))"))
   boxes=p.locator('#preview-trade,#trade-refresh,#trade-back,#trade-editor select,#edit-checks label').evaluate_all('es=>es.filter(e=>e.getClientRects().length).map(e=>({id:e.id,w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height}))')
   check(f'RC3C-{w}-touch-targets',all(x['h']>=44 and x['w']>=44 for x in boxes),boxes)
   p.focus('#edit-model');p.keyboard.press('Tab');check(f'RC3C-{w}-keyboard-field-navigation',p.evaluate("document.activeElement.id==='edit-storage'"));p.locator('#edit-partsId').focus();check(f'RC3C-{w}-visible-focus',p.locator('#edit-partsId').evaluate("e=>getComputedStyle(e).outlineStyle!=='none'"))
   ratios=p.evaluate(contrast,'#lead-title,#trade-feedback,#lead label,#preview-trade,#trade-refresh');check(f'RC3C-{w}-text-contrast-sample',all(x['ratio']>=4.5 for x in ratios),ratios)
   preview(p);check(f'RC3C-{w}-preview-usable',p.locator('#trade-preview').is_visible() and p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   if w in [390,1440]:p.screenshot(path=str(S/f'{w}-trade-editor-preview.png'),full_page=True)
   save(p);p.wait_for_function('!historyBusy');p.locator('.quote-revision summary').first.click();check(f'RC3C-{w}-history-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'));check(f'RC3C-{w}-actions-not-fixed-over-content',p.locator('#result-actions').evaluate("e=>getComputedStyle(e).position!=='fixed'"))
   if w in [390,1440]:p.screenshot(path=str(S/f'{w}-quote-history.png'),full_page=True)
   close(p)
  # New request uses official backend preview then durable session operation.
  bridge.reset();p=page(b,bridge,{'view':'lead','draft':bridge.meta['draft']});preview(p);save(p);check('RC3C-CREATE-one-record',len(bridge.snapshot()['leads'])==1);check('RC3C-CREATE-private-capability-visible',p.locator('#credentials').is_visible() and len(p.locator('#access').input_value())==64);close(p)
  for mode in ['before','after','invalid']:
   bridge.reset();s=seed();p=editor(b,s);p.select_option('#edit-batteryId','bat_under80');preview(p);p.evaluate('v=>transportMode=v',mode);save(p)
   saved=snapshot_storage(p);op=json.loads(saved['ct-pending-trade']);check('RC3C-NET-'+mode+'-exact-pending',op['state']=='PENDING' and op['data']['batteryId']=='bat_under80' and op['data']['revision']==1)
   check('RC3C-NET-'+mode+'-blocks-new-mutation',p.locator('#preview-trade').is_disabled() and p.locator('#edit-model').is_disabled());check('RC3C-NET-'+mode+'-not-false-success','Shop đã xác nhận lưu phiếu' not in p.locator('#status').inner_text());close(p)
   p=page(b,bridge,{'view':'lead'},storage=saved);p.evaluate('recoverTrade()');wait_trade(p);check('RC3C-NET-'+mode+'-one-revision-after-reload',get(s)['revision']==2 and len(bridge.snapshot()['quotes'])==2);new=json.loads(snapshot_storage(p)['ct-pending-trade']);check('RC3C-NET-'+mode+'-same-key-after-reload',new['key']==op['key'] and new['state']=='SAVED');close(p)
  bridge.reset();s=seed();p=editor(b,s);p.select_option('#edit-appearanceId','app_heavy');p.fill('#lead-note','Nháp riêng');saved=snapshot_storage(p);close(p);p=page(b,bridge,{'view':'lead'},storage=saved);check('RC3C-DRAFT-reload-restores-unsent-conditions',p.locator('#edit-appearanceId').input_value()=='app_heavy' and p.locator('#lead-note').input_value()=='Nháp riêng');check('RC3C-DRAFT-no-auto-send',len(bridge.snapshot()['quotes'])==1);close(p)
  bridge.reset();s=seed();p=editor(b,s);p.select_option('#edit-batteryId','bat_under80');preview(p);bridge.rpc({'action':'__update','id':s['response']['data']['id'],'accessKey':s['data']['accessKey'],'data':{'appearanceId':'app_heavy'}});save(p)
  check('RC3C-CONFLICT-does-not-overwrite-newer',get(s)['revision']==2 and get(s)['conditions']['appearanceId']=='app_heavy' and get(s)['conditions']['batteryId']=='bat_85_plus');check('RC3C-CONFLICT-keeps-user-selection',p.locator('#edit-batteryId').input_value()=='bat_under80');check('RC3C-CONFLICT-friendly-feedback','Phiếu đã được cập nhật' in p.locator('#status').inner_text());p.screenshot(path=str(S/'390-revision-conflict.png'));close(p)
  bridge.reset();s=seed();bridge.rpc({'action':'__approve','id':s['response']['data']['id'],'revision':1});p=editor(b,s);p.select_option('#edit-batteryId','bat_under80');preview(p);save(p);p.wait_for_function('!historyBusy');check('RC3C-HELD-kept-separate-from-new-estimate','Báo giá shop đã duyệt — giữ nguyên riêng' in p.locator('#result-body').inner_text() and get(s)['approvedQuote']['kind']=='HELD');check('RC3C-HELD-three-history-snapshots',p.locator('.quote-revision').count()==3);close(p)
  bridge.reset();s=seed();p=editor(b,s);p.evaluate("delayFor['lead.preview']=61000");preview(p);check('RC3C-PREVIEW-late-response-hidden',p.locator('#trade-preview').is_hidden() and p.locator('#save-lead').is_disabled());close(p)
  bridge.reset();s=seed();p=editor(b,s);preview(p);p.check('#lead-consent');p.evaluate('__monoDelta+=61000;syncTrade()');check('RC3C-PREVIEW-expires-while-editing',p.locator('#save-lead').is_disabled() and p.locator('#trade-preview').is_hidden());close(p)
  bridge.reset({'disabled':True});p=page(b,bridge,{'view':'lead','draft':bridge.meta['draft']});check('RC3C-GATE-no-submit-when-disabled',p.locator('#preview-trade').is_disabled() and p.locator('#save-lead').is_disabled() and not bridge.snapshot()['leads']);close(p)
  # Reopen the same original handoff in a new portal session: read the saved receipt.
  bridge.reset();s=seed();p=page(b,bridge,{'view':'lead','draft':{**s['data'],'requestId':s['key']}});wait_trade(p);check('RC3C-HANDOFF-reopen-saved-finds-original',p.locator('#credentials').is_visible() and p.locator('#record-id').input_value()==s['response']['data']['id'] and len(bridge.snapshot()['leads'])==1);close(p)
  # Old pending input only had a hash, not payload. Must not invent an update.
  bridge.reset();s=seed();p=page(b,bridge,{'view':'lead'},storage={'ct-pending-lead.create':{'key':s['key'],'accessKey':s['data']['accessKey'],'hash':'OLD'}});check('RC3C-LEGACY-pending-receipt-recovered',p.locator('#credentials').is_visible() and len(bridge.snapshot()['leads'])==1);close(p)
  bridge.reset();p=page(b,bridge,{'view':'lead'},storage={'ct-pending-lead.create':{'key':'a'*32,'accessKey':'b'*64,'hash':'OLD'}});check('RC3C-LEGACY-unknown-payload-never-reconstructed',not bridge.snapshot()['leads'] and p.locator('#save-lead').is_disabled());close(p)
  bridge.reset();s=seed({'note':'<img src=x onerror="window.pwned=1">'});p=editor(b,s);check('RC3C-SECURITY-note-is-text',not p.evaluate('!!window.pwned') and not p.locator('#result-body img').count());close(p)
  check('RC3C-UI-no-JS-errors',not errors,errors);b.close()
except Exception as e:check('RC3C-UI-HARNESS',False,repr(e))
finally:bridge.close()
out={'suite':'tradein-ui-rc3c','mode':'ACTUAL_HTML_JS_GS_LOCAL_SHEETS_TRANSPORT_STORAGE_ADAPTERS','liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results,'limitations':['Content mode is not native Google/Cloudflare/HTTPS/CORS','Session storage reload explicitly transferred by test fixture','Chromium only, no physical Safari/iPhone','Contrast samples are not a WCAG certificate']};(E/'tradein-ui-rc3c.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['passed'],'PASS',out['failed'],'FAIL');sys.exit(bool(out['failed']))
