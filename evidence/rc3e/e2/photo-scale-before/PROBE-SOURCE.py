"""Zoom cannot retain controlled unit images after lease expiry or unit change.
Real product module with explicitly local GAS/Drive/transport fixtures, no live access.
"""
from pathlib import Path
import functools,http.server,json,runpy,threading,traceback,sys
from playwright.sync_api import sync_playwright
from portal_fixture_rc3d import R,Bridge
E=R/'evidence/rc3e/e2/photo-scale-before';E.mkdir(parents=True,exist_ok=True);results=[];errors=[];bridge=Bridge()
def check(i,v):results.append({'id':i,'status':'PASS' if v else 'FAIL'});print(results[-1]['status'],i,flush=True)
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
def load(b):
 p=b.new_page(viewport={'width':390,'height':844},reduced_motion='reduce');p.set_default_timeout(6000);p.on('pageerror',lambda e:errors.append(str(e)));p.expose_function('localRpc',bridge.rpc);runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage'](p)
 p.evaluate('''t=>{const D=Date,n=performance.now.bind(performance);window.__mono=0;window.__wall=0;window.Date=class extends D{constructor(...a){super(...(a.length?a:[t+__wall]))}static now(){return t+__wall}};performance.now=()=>n()+__mono;}''',bridge.meta['clock'])
 c=json.loads((R/'thong-tin.json').read_text());c.update(priceVersion=bridge.meta['draft']['priceVersion'],leadEndpoint='https://script.google.com/macros/s/LOCALTESTONLY/exec',features={k:True for k in c['features']})
 def route(rt):
  if not rt.request.url.startswith(base):rt.abort();return
  if rt.request.url.endswith('/assets/public-config.js'):rt.fulfill(status=200,content_type='text/javascript',body='window.CT_PUBLIC='+json.dumps(c)+';');return
  if rt.request.url.endswith('/assets/ct-net.js'):rt.fulfill(status=200,content_type='text/javascript',body=(R/'assets/ct-net.js').read_text()+"\nCTNet={...CTNet,json:async(url,options)=>localRpc({action:'__public',request:JSON.parse(options.body)})};");return
  rt.continue_()
 p.route('**/*',route);p.set_content((R/'may/up_15pm_256.html').read_text().replace('<head>','<head><base href="'+base+'may/">',1),wait_until='domcontentloaded');p.wait_for_function('window.CTProductDetail&&document.querySelector("#detail-unit option[value=TEST-UNIT-1]")');p.select_option('#detail-unit','TEST-UNIT-1');p.wait_for_function('document.querySelector("#detail-main-image").src.startsWith("data:image/png;")');return p
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  bridge.reset();m=bridge.rpc({'action':'__seedMedia'});p=load(b);check('E2-ACTUAL-PHOTO-NO-SCALE-CROP',p.locator('#detail-main-image').evaluate('e=>getComputedStyle(e).transform==="none"'));p.locator('#detail-zoom').click();check('E2-MEDIA-ZOOM-permitted-photo-labelled',p.locator('#detail-zoom-image').get_attribute('src').startswith('data:image/png;') and 'Ảnh chiếc TEST-UNIT-1' in p.locator('#detail-zoom-caption').inner_text())
  p.evaluate('__mono+=31000;__wall+=31000');p.wait_for_timeout(1100);check('E2-MEDIA-ZOOM-expiry-clears-dialog-and-source',not p.locator('#detail-zoom-dialog').evaluate('e=>e.open') and not p.locator('#detail-zoom-image').get_attribute('src') and not p.locator('#detail-main-image').get_attribute('src').startswith('data:'));p.close()
  bridge.reset();m=bridge.rpc({'action':'__seedMedia'});p=load(b);p.locator('#detail-zoom').click();p.evaluate("document.querySelector('#detail-unit').value='';document.querySelector('#detail-unit').dispatchEvent(new Event('change'))");p.wait_for_timeout(60);check('E2-MEDIA-ZOOM-unit-change-clears-old-photo',not p.locator('#detail-zoom-dialog').evaluate('e=>e.open') and not p.locator('#detail-zoom-image').get_attribute('src'))
  bridge.rpc({'action':'__admin','name':'unitPhoto.revoke','data':{'unitId':m['unitId'],'photoId':m['id'],'revision':m['revision'],'reason':'E2 local revocation test'}});p.select_option('#detail-unit','TEST-UNIT-1');p.wait_for_timeout(160);p.locator('#detail-zoom').click();check('E2-MEDIA-ZOOM-revoked-new-read-only-illustration',not p.locator('#detail-zoom-image').get_attribute('src').startswith('data:') and 'minh họa' in p.locator('#detail-zoom-caption').inner_text());p.close()
  check('E2-MEDIA-ZOOM-no-js-errors',not errors);b.close()
except Exception:results.append({'id':'E2-MEDIA-ZOOM-HARNESS','status':'FAIL','error':traceback.format_exc()});print(traceback.format_exc())
finally:bridge.close();server.shutdown()
out={'tests':results,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'mode':'ACTUAL_PRODUCT_JS_LOCAL_SHEETS_PRIVATE_DRIVE_AND_TRANSPORT_MOCK','liveVerified':False};(E/'RESULTS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));raise SystemExit(bool(out['failed']))
