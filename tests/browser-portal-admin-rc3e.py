#!/usr/bin/env python3
# C03-NEXT: bounded legacy Browser subset, same independent Portal/Admin blocks.
# Original tests/browser.py SHA-256: 3bb475361b14a994f7bec9753125d7951a0c600141899b7acb5807c2a9071d06
# Only obsolete preceding homepage workflow is omitted in this alternate harness.
# All other 38 IDs stay NOT_RUN; original script remains in source.
# Original mock Google RPC, QR data and all eight check calls retained byte-for-byte.
"""Local content-mode regression. Does not bypass browser navigation policies or contact live services.
Use --native on an authorized environment to require real local HTTP navigation instead.
"""
from pathlib import Path
import argparse,json,re,sys,time,threading,mimetypes,datetime,functools,http.server,traceback,shutil
R=Path(__file__).resolve().parents[1];E=R/'evidence';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
a=argparse.ArgumentParser();a.add_argument('--native',action='store_true');a.add_argument('--root',type=Path);args=a.parse_args();root=args.root or R
try:from playwright.sync_api import sync_playwright
except ImportError:print('BLOCKED: Chưa cài Playwright. Không có kiểm thử trình duyệt.');sys.exit(2)

# Scope-specific input integrity: this alternate block assembles HTML directly
# from locked local files and does not require an HTTP response. The S02 observer
# must still reject any unexpected served root. Do not award credit if a byte
# changes before or after the independent assertions.
import hashlib
EMBEDDED_EXPECTED={'tests/content-fixture.py': 'df48de60073ebef5f14734e7db861150821d024bc07c5a32251031dd0470329f', 'integrations/Qr.html': 'ff789c2abeb2646168571265e3d893a9189db3390b903d6ffaa59eb6463258c1', 'integrations/Portal.html': '403efef119c60264df1676ffb5d968f05c75d910173ac8d31a98e639a16328df', 'integrations/Admin.html': '37a4f56a4293d8804fdd3c0766b6a7454b52374f18b6ea630deb48e32edda871', 'thong-tin.json': 'cc3d795d6b6c24eb8bb9de64af745ea449ba6fac90f418989894a5e78982fbc2', 'tests/fixtures/payment-view.json': '2ad91df3a158d113d1688cae59b283256e1a0dd060c8c8feab989b70083ae721'}
def verify_embedded_inputs():
 actual={n:hashlib.sha256((R/n).read_bytes()).hexdigest() for n in EMBEDDED_EXPECTED}
 if actual!=EMBEDDED_EXPECTED: raise RuntimeError('Embedded input hash mismatch')
 return actual
embedded_before=verify_embedded_inputs()

import runpy
content_storage=runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage']
results=[];blocked=[];now=int(datetime.datetime.fromisoformat('2026-12-02T00:00:00+07:00').timestamp()*1000)
def check(name,fn):
 try:d=fn();results.append({'name':name,'status':'PASS','detail':d});print('PASS',name,flush=True)
 except Exception as ex:results.append({'name':name,'status':'FAIL','error':str(ex)});print('FAIL',name,ex,flush=True)
def need(v,message='Không khớp kỳ vọng'):
 if not v:raise AssertionError(message)
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(root)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
with sync_playwright() as pw:
 try:b=pw.chromium.launch(executable_path=shutil.which('chromium') or None,headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 except Exception as ex:print('BLOCKED: Không khởi chạy được trình duyệt:',ex);sys.exit(2)
 def new(width=390,height=844,slow=False,failimages=False):
  ctx=b.new_context(viewport={'width':width,'height':height},accept_downloads=True);p=ctx.new_page();p._errors=[];p._requests=[]
  if not args.native:content_storage(p)
  p.on('pageerror',lambda e:p._errors.append(str(e)))
  def route(rt):
   url=rt.request.url;p._requests.append(url)
   if not url.startswith(base):rt.abort();return
   if failimages and '/images/products/' in url:rt.abort();return
   if slow and re.search(r'/(gia|products|quy-tac)\.json',url):rt.abort();return
   rt.continue_()
  p.route('**/*',route)
  p.evaluate('''(t)=>{window.__testNow=t;window.NativeDate=Date;window.Date=class extends NativeDate{constructor(...a){super(...(a.length?a:[window.__testNow]));}static now(){return window.__testNow;}};}''',now)
  return p
 def load(p,filename='index.html',html=None):
  if args.native and html is None:p.goto(base+filename,wait_until='domcontentloaded')
  else:
   h=html if html is not None else (root/filename).read_text();h=h.replace('<head>','<head><base href="'+base+'">',1);p.set_content(h,wait_until='domcontentloaded')
  p.wait_for_timeout(350)
  if filename=='index.html' and html is None:p.wait_for_function('typeof window.calculateTradeIn === "function" && document.querySelectorAll(".product-card").length>0',timeout=10000)
 def shot(p,name,selector=None):
  p.add_style_tag(content='html,body,* {scroll-behavior:auto!important; animation:none!important;transition:none!important}')
  if selector:p.locator(selector).first.evaluate('(e)=>e.scrollIntoView({block:"start"})')
  p.wait_for_timeout(100);p.screenshot(path=str(S/(name+'.png')))
 def overflow(p):return p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 # HtmlService templates are rendered with an explicitly synthetic google.script.run adapter.
 brand=json.loads((R/'thong-tin.json').read_text());fixture=json.loads((R/'tests/fixtures/payment-view.json').read_text());fixture['expiresAt']='2026-12-02T00:30:00+07:00';qr=(R/'integrations/Qr.html').read_text()
 h=(R/'integrations/Portal.html').read_text().replace("<?!= include_('Qr') ?>",qr).replace('<?!= boot ?>',json.dumps({'view':'lookup'})).replace('<?!= brand ?>',json.dumps(brand)).replace('<base target="_top">','')
 mock='''<script>window.__calls=[];window.__fixture=FIXTURE;window.google={script:{get run(){let success,failure;return {withSuccessHandler(f){success=f;return this},withFailureHandler(f){failure=f;return this},publicRpc(r){__calls.push(r);let data=r.action==='payment.get'?__fixture:r.action==='order.get'?__fixture.order:{id:__fixture.id};setTimeout(()=>success({schemaVersion:2,requestId:r.requestId,status:r.action.endsWith('.get')?'OK':'SAVED',serverTime:'2026-12-02T00:00:00+07:00',data}),5);}};}}};</script>'''.replace('FIXTURE',json.dumps(fixture))
 h=h.replace('<script>\n\'use strict\';',mock+'<script>\n\'use strict\';',1)
 p=new(390,844);load(p,html=h)
 def qrview():
  p.evaluate('(id)=>CTPortal.fetchPayment(id)',fixture['id']);need(p.locator('#payment').is_visible());need(p.locator('#pay-detail').inner_text().find('CTA DEMO ONLY')>=0);need(p.locator('#pay-amount').inner_text().startswith('21.200.000'));need(p.locator('#qr').evaluate('e=>e.width')>100)
 check('Giao diện QR đúng dữ liệu backend giả lập',qrview)
 check('Portal QR không tràn ngang 390px',lambda:need(overflow(p)))
 p.set_viewport_size({'width':360,'height':640});check('Portal QR không tràn ngang 360px',lambda:need(overflow(p)));p.set_viewport_size({'width':390,'height':844})
 shot(p,'portal-payment','#payment')
 def notified():
  p.locator('#reported').click();p.wait_for_timeout(100);need('Chưa xác nhận tiền' in p.locator('#status').inner_text());need(p.evaluate('__calls.filter(x=>x.action==="payment.notify").length')==1)
 check('Nút đã chuyển khoản chỉ báo chờ đối soát',notified)
 def badreceipt():
  p.evaluate("google.script.runDummy=1;Object.defineProperty(google.script,'run',{get(){let h;return {withSuccessHandler(f){h=f;return this},withFailureHandler(){return this},publicRpc(r){h({schemaVersion:2,requestId:r.requestId,status:'OK',data:{id:'FAKE-STATUS-001'}})}}}})")
  r=p.evaluate('async()=>{try{await CTPortal.call("lead.create",{},"test");return false}catch(e){return true}}');need(r)
 check('Portal không nhận trạng thái OK giả làm đã ghi',badreceipt)
 check('Portal không lỗi JavaScript',lambda:need(not p._errors,str(p._errors)));p.context.close()
 # Sidebar screenshot, owner UI only. Not proof of real Google authorization.
 h=(R/'integrations/Admin.html').read_text().replace("<?!= include_('Qr') ?>",qr).replace('<?!= nonce ?>','"LOCAL-TEST-NONCE"').replace('<?!= brand ?>',json.dumps(brand));p=new(450,960);load(p,html=h);p.select_option('#job','payment.confirm');shot(p,'admin-reconciliation');check('Sidebar đối soát có hai xác nhận ngân hàng',lambda:need(p.locator('#checkedInBank').count()==1 and p.locator('#referenceMatches').count()==1));check('Sidebar không lỗi JS khi mở biểu mẫu',lambda:need(not p._errors,str(p._errors)));p.context.close()
 b.close()
server.shutdown()
embedded_after=verify_embedded_inputs()
(E/'browser-embedded-inputs.json').write_text(json.dumps({'scope':'EMBEDDED_HTML_LOCAL_MOCK','expected':EMBEDDED_EXPECTED,'before':embedded_before,'after':embedded_after},indent=2))
report={'mode':'native' if args.native else 'content: original HTML/JS with local HTTP assets; no navigation policy bypass','browser':'Chromium system via Playwright','liveServicesVerified':False,'opaqueOriginTestDoubles':'sessionStorage map and SHA256 bridge; not native HTTPS validation','screenshots':len(list(S.glob('*.png'))),'tests':results,'blocked':['Google deployment, real Sheets/locks/quota, actual bank app, physical iPhone/Safari, actual Cloudflare headers/redirect/CORS and live performance']}
(E/'browser-tests.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print('TOTAL',len(results),'PASS',sum(x['status']=='PASS' for x in results),'FAIL',sum(x['status']=='FAIL' for x in results));sys.exit(any(x['status']=='FAIL' for x in results))
