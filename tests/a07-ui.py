"""A07 in actual Admin/Portal HTML + actual Apps Script via local models. No real services."""
from pathlib import Path
import json, runpy, subprocess, sys
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc212';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
results=[]
def check(id,condition):
    results.append({'id':id,'status':'PASS' if condition else 'FAIL'});print(results[-1]['status'],id,flush=True)
bridge=subprocess.Popen(['node','tests/a07-ui-bridge.cjs'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1)
def call(req):
    bridge.stdin.write(json.dumps(req)+'\n');bridge.stdin.flush();line=bridge.stdout.readline()
    if not line:raise RuntimeError('local bridge ended')
    return json.loads(line)
brand=json.loads((R/'thong-tin.json').read_text());qr=(R/'integrations/Qr.html').read_text()
transport='''<script>window.calls=[];window.loseReply=false;window.google={script:{get run(){return {withSuccessHandler(f){this.ok=f;return this},withFailureHandler(f){this.bad=f;return this},adminRpc(action,data,nonce){calls.push({action,data});window.localRpc({action,data}).then(r=>{if(loseReply){loseReply=false;this.bad({message:'LOCAL response lost AFTER commit'})}else this.ok(r)}).catch(e=>this.bad({message:String(e)}));},publicRpc(request){window.localRpc({action:'__public',request}).then(r=>this.ok(r)).catch(e=>this.bad({message:String(e)}));}}}}};</script>'''
try:
    meta=call({'action':'__reset'})
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);errors=[]
        def load(name):
            p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce');p.expose_function('localRpc',call)
            runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage'](p)
            p.route('**/*',lambda rt:rt.abort());p.on('pageerror',lambda e:errors.append(str(e)))
            h=(R/'integrations'/name).read_text().replace("<?!= include_('Qr') ?>",qr).replace('<?!= nonce ?>','"LOCAL_NONCE"').replace('<?!= brand ?>',json.dumps(brand)).replace('<?!= boot ?>',json.dumps({'view':'lookup'}))
            h=h.replace("<script>\n'use strict';",transport+"<script>\n'use strict';",1);p.set_content(h)
            return p
        p=load('Admin.html')
        def select(action,data):
            p.select_option('#job',action)
            for k,v in data.items():
                loc=p.locator('#'+k)
                if isinstance(v,bool):loc.set_checked(v)
                elif loc.evaluate('x=>x.tagName')=='SELECT':loc.select_option(str(v))
                else:loc.fill(str(v))
        def execute():
            p.locator('#execute').click();p.wait_for_function('busy===false');p.wait_for_timeout(50)
        select('refund.confirm',{'id':meta['id'],'purpose':'EXCESS','amount':400000,'bankRef':'LOCAL-A07-UI-1','note':'LOCAL statement verified, synthetic refund','checkedInBank':True});execute()
        snap=call({'action':'__snapshot'});check('A07-UI01-partial-keeps-reservation',snap['order']['refundDue']==600000 and snap['unit']['status']=='RESERVED')
        q=load('Portal.html');q.evaluate('([d,k])=>showRecord(d,"order",k)',[snap['view'],meta['accessKey']]);check('A07-UI02-expired-review-no-payment-buttons',q.locator('#result-actions').inner_text().find('QR')<0 and q.locator('#payment').is_hidden());check('A07-UI03-public-no-deposit-obligation',snap['view']['depositRemaining']==0 and snap['view']['remaining']==0)
        q.locator('#result').scroll_into_view_if_needed();q.screenshot(path=str(S/'390x844-a07-expired-review.png'))
        select('refund.confirm',{'id':meta['id'],'purpose':'EXCESS','amount':600000,'bankRef':'LOCAL-A07-UI-2','note':'LOCAL verified final refund','checkedInBank':True});p.evaluate('loseReply=true');execute()
        snap=call({'action':'__snapshot'});check('A07-UI04-lost-response-still-committed',snap['order']['status']=='EXPIRED' and snap['unit']['status']=='READY' and snap['order']['refunded']==1000000)
        first=p.evaluate('calls.filter(x=>x.action==="refund.confirm").at(-1).data.requestId');execute();snap=call({'action':'__snapshot'});second=p.evaluate('calls.filter(x=>x.action==="refund.confirm").at(-1).data.requestId')
        check('A07-UI05-retry-same-key-no-extra-refund',first==second and len([x for x in snap['ledger'] if x['kind']=='REFUND'])==2)
        q.evaluate('([d,k])=>showRecord(d,"order",k)',[snap['view'],meta['accessKey']]);check('A07-UI06-closed-order-no-QR',q.locator('#result-actions').inner_text().find('QR')<0 and q.locator('#payment').is_hidden())
        meta=call({'action':'__reset','legacy':True});p.locator('#health').click();p.wait_for_function('busy===false');check('A07-UI07-health-surfaces-old-stuck-order','EXPIRED_SETTLED_RESERVATION_NOT_CLOSED' in p.locator('#summary-content').inner_text())
        select('order.closeSettled',{'id':meta['id'],'note':'LOCAL checked ledger and handset','confirm':False});count=p.evaluate('calls.length');execute();check('A07-UI08-confirm-checkbox-required',p.evaluate('calls.length')==count)
        p.locator('#confirm').check();execute();snap=call({'action':'__snapshot'});check('A07-UI09-owner-form-closes-old-record',snap['order']['status']=='EXPIRED' and snap['unit']['status']=='READY' and not snap['issues'])
        p.locator('#operation').scroll_into_view_if_needed();p.screenshot(path=str(S/'390x844-a07-owner-closure.png'))
        for width in [360,390,412,768,1024,1366,1440,1920]:
            p.set_viewport_size({'width':width,'height':844});check('A07-UI-responsive-'+str(width),p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
        check('A07-UI10-no-uncaught-javascript-errors',not errors);b.close()
finally:
    bridge.terminate();bridge.wait(timeout=5)
out={'version':'2.0.0-rc.2.2','suite':'a07-ui','mode':'Chromium content mode; actual HTML and .gs; local Google/Sheets and storage adapters','liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results}
(E/'a07-ui.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));sys.exit(bool(out['failed']))
