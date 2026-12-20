"""Actual Admin.html + actual Apps Script through local service adapters; NO bank/Google calls."""
from pathlib import Path
import json, runpy, subprocess, sys
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc21';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
tests=[]
def check(name,condition):
    tests.append({'name':name,'status':'PASS' if condition else 'FAIL'})
    print(tests[-1]['status'],name,flush=True)
bridge=subprocess.Popen(['node','tests/admin-finance-bridge.cjs'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1)
def call(req):
    bridge.stdin.write(json.dumps(req)+'\n');bridge.stdin.flush()
    line=bridge.stdout.readline()
    if not line: raise RuntimeError('Local backend bridge ended: '+bridge.stderr.read())
    return json.loads(line)
try:
    meta=call({'action':'__reset'})
    h=(R/'integrations/Admin.html').read_text().replace("<?!= include_('Qr') ?>",(R/'integrations/Qr.html').read_text()).replace('<?!= nonce ?>','"LOCAL_NONCE"').replace('<?!= brand ?>',json.dumps(json.loads((R/'thong-tin.json').read_text())))
    transport='''<script>window.calls=[];window.loseReply=false;window.google={script:{get run(){return {withSuccessHandler(f){this.ok=f;return this},withFailureHandler(f){this.bad=f;return this},adminRpc(action,data,nonce){calls.push({action,data});window.localOwnerRpc({action,data}).then(r=>{if(loseReply){loseReply=false;this.bad({message:'LOCAL lost after commit'})}else this.ok(r)}).catch(e=>this.bad({message:String(e)}));}}}}};</script>'''
    h=h.replace('<script>\n\'use strict\';',transport+'<script>\n\'use strict\';',1)
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
        p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce');p.expose_function('localOwnerRpc',call)
        runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage'](p)
        errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('dialog',lambda d:d.accept());p.route('**/*',lambda r:r.abort());p.set_content(h)
        def select(action,values):
            p.select_option('#job',action)
            for k,v in values.items():
                loc=p.locator('#'+k)
                if isinstance(v,bool):loc.set_checked(v)
                elif loc.evaluate('el=>el.tagName')=='SELECT':loc.select_option(str(v))
                else:loc.fill(str(v))
        def execute():
            p.locator('#execute').click();p.wait_for_function('busy===false');p.wait_for_timeout(60)
        select('ledger.preview',{'id':meta['id']});execute()
        text=p.locator('#summary-content').inner_text()
        check('AF01 actual ledger distinguishes principal/excess obligations','21.200.000' in text and '1.000.000' in text and '22.200.000' in text)
        check('AF02 ledger read does not expose a mutating confirm button',p.locator('#preview-panel').is_hidden())
        p.locator('#summary').scroll_into_view_if_needed();p.screenshot(path=str(S/'390x844-ledger-before.png'),full_page=False)
        select('refund.confirm',{'id':meta['id'],'amount':21200000,'bankRef':'UI-PRINCIPAL','note':'LOCAL UI checked return and bank record','checkedInBank':True})
        n=p.evaluate('calls.length');execute();check('AF03 must explicitly select refund purpose',p.evaluate('calls.length')==n)
        p.select_option('#purpose','RETURN');execute();snapshot=call({'action':'__snapshot'})
        check('AF04 A05 principal refund via real form keeps mismatch',snapshot['order']['refunded']==21200000 and snapshot['order']['needsResolution'] and snapshot['order']['status']=='RETURN_REFUND_PENDING')
        select('return.restock',{'id':meta['id'],'condition':'LOCAL TEST inspected','inspectionNote':'LOCAL TEST inspected','checked':True});execute()
        check('AF05 backend rejects restock before excess resolved',call({'action':'__snapshot'})['unit']['status']=='UNCHECKED' and p.locator('#status').evaluate('el=>el.classList.contains("error")'))
        select('refund.confirm',{'id':meta['id'],'amount':1000000,'purpose':'EXCESS','bankRef':'UI-EXCESS','note':'LOCAL UI transfer checked in bank','checkedInBank':True})
        p.evaluate('loseReply=true');execute();ids=p.evaluate('calls.filter(x=>x.action==="refund.confirm").map(x=>x.data.requestId)');execute();newids=p.evaluate('calls.filter(x=>x.action==="refund.confirm").map(x=>x.data.requestId)');snapshot=call({'action':'__snapshot'})
        check('AF06 lost response replays same key after actual commit',ids[-1]==newids[-1] and snapshot['order']['refunded']==22200000 and len([x for x in snapshot['ledger'] if x['kind']=='REFUND'])==2)
        check('AF07 resolved obligations close return but do not restock automatically',snapshot['order']['status']=='RETURNED' and not snapshot['order']['needsResolution'] and snapshot['unit']['status']=='UNCHECKED')
        select('return.restock',{'id':meta['id'],'condition':'LOCAL TEST inspected','inspectionNote':'LOCAL TEST reinspection complete','checked':True});execute()
        check('AF08 restock succeeds only after checked controlled action',call({'action':'__snapshot'})['unit']['status']=='READY')
        call({'action':'__late','amount':500000})
        select('refund.confirm',{'id':meta['id'],'amount':500000,'purpose':'EXCESS','bankRef':'UI-LATE-A06','note':'LOCAL UI late money checked in bank','checkedInBank':True});execute();snapshot=call({'action':'__snapshot'})
        check('AF09 A06 UI refunds late money without reopening sale',snapshot['order']['status']=='RETURNED' and snapshot['order']['refunded']==22700000 and snapshot['unit']['status']=='READY')
        check('AF10 local backend consistency after full UI journey',not snapshot['issues'])
        meta=call({'action':'__reset','legacy':True})
        select('return.adopt.preview',{'id':meta['id'],'approvedAmount':21200000,'evidence':'LOCAL historical return agreement matched to bank statements','checkedInBank':True});execute()
        inputs=p.locator('#preview .return-classification')
        check('AF11 legacy preview has numeric per-refund fields, not JSON',inputs.count()==1 and inputs.first.input_value()=='0' and inputs.first.get_attribute('max')=='1000000')
        inputs.first.fill('1000000');p.locator('#preview-panel').scroll_into_view_if_needed();p.screenshot(path=str(S/'390x844-legacy-return-review.png'))
        p.locator('#confirm-preview').click();p.wait_for_function('busy===false');snapshot=call({'action':'__snapshot'})
        check('AF12 form classifies historical principal with durable backup',snapshot['order'].get('returnSettlement',{}).get('adoptedRefunded')==1000000 and bool(snapshot['order'].get('returnSettlement',{}).get('backupFileId')) and snapshot['order']['returnRefundDue']==20200000)
        check('AF13 anonymous cannot read owner ledger',call({'action':'__anonymous'})['code']=='FORBIDDEN')
        select('refund.confirm',{'id':meta['id']});p.locator('#operation').scroll_into_view_if_needed();p.screenshot(path=str(S/'390x844-refund-purpose.png'))
        for width in [360,390,412,768,1024,1366,1440,1920]:
            p.set_viewport_size({'width':width,'height':844});check('AF-responsive-'+str(width),p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
        check('AF14 no uncaught JavaScript errors',not errors)
        b.close()
finally:
    bridge.terminate();bridge.wait(timeout=5)
result={'version':'2.0.0-rc.2.1','suite':'admin-finance-rc21','mode':'Actual Admin HTML and actual .gs via local RPC/Sheets/Drive adapters; opaque-origin storage/WebCrypto doubles; not live Google','passed':sum(x['status']=='PASS' for x in tests),'failed':sum(x['status']=='FAIL' for x in tests),'tests':tests}
(E/'admin-finance-rc21.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(result['passed'],'PASS',result['failed'],'FAIL');sys.exit(bool(result['failed']))
