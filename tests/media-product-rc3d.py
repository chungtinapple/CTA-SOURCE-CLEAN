"""Actual product template + controlled per-unit image delivery. Local GAS/Drive only."""
from pathlib import Path
import functools,http.server,json,runpy,threading,traceback,sys
from playwright.sync_api import sync_playwright
from portal_fixture_rc3d import R,Bridge
E=R/'evidence/rc3d';S=E/'screens';results=[];errors=[];bridge=Bridge()
def check(i,v,d=None):results.append({'id':i,'status':'PASS' if v else 'FAIL','detail':d});print(results[-1]['status'],i,flush=True)
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(R)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
def load(browser,width=390,delay=0):
 p=browser.new_page(viewport={'width':width,'height':844 if width<700 else 1000},reduced_motion='reduce');p.set_default_timeout(7000);p.on('pageerror',lambda e:errors.append(str(e)));p.expose_function('localRpc',bridge.rpc)
 runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage'](p)
 p.evaluate('''t=>{const D=Date,now=performance.now.bind(performance);window.__mono=0;window.__wall=0;window.Date=class extends D{constructor(...a){super(...(a.length?a:[t+__wall]))}static now(){return t+__wall}};performance.now=()=>now()+__mono;}''',bridge.meta['clock'])
 brand=json.loads((R/'thong-tin.json').read_text());brand.update(priceVersion=bridge.meta['draft']['priceVersion'],leadEndpoint='https://script.google.com/macros/s/LOCALTESTONLY/exec',features={k:True for k in brand['features']})
 def route(rt):
  if not rt.request.url.startswith(base):rt.abort();return
  if rt.request.url.endswith('/assets/public-config.js'):rt.fulfill(status=200,content_type='text/javascript',body='window.CT_PUBLIC='+json.dumps(brand)+';');return
  if rt.request.url.endswith('/assets/ct-net.js'):
   adapter="\nCTNet={...CTNet,json:async(url,options)=>{const request=JSON.parse(options.body),r=await localRpc({action:'__public',request});if(request.action==='unit.photo.get'){__mono+="+str(delay)+";__wall+="+str(delay)+";}return r;}};"
   rt.fulfill(status=200,content_type='text/javascript',body=(R/'assets/ct-net.js').read_text()+adapter);return
  rt.continue_()
 p.route('**/*',route);h=(R/'may/up_15pm_256.html').read_text().replace('<head>','<head><base href="'+base+'may/">',1);p.set_content(h,wait_until='domcontentloaded');p.wait_for_function('window.CTProductDetail && document.querySelector("#detail-unit option[value=TEST-UNIT-1]")');return p
try:
 with sync_playwright()as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  for width in [360,390,412,768,1024,1366,1440,1920]:
   bridge.reset();m=bridge.rpc({'action':'__seedMedia'});p=load(b,width);check(f'D-PHOTO-{width}-starts-illustration','Ảnh minh họa' in p.locator('#detail-photo-caption').inner_text());p.select_option('#detail-unit','TEST-UNIT-1');p.wait_for_function('document.querySelector("#detail-main-image").src.startsWith("data:image/png;")');p.wait_for_function('document.querySelector("#detail-main-image").naturalWidth>0')
   check(f'D-PHOTO-{width}-actual-unit-label','Ảnh chiếc TEST-UNIT-1' in p.locator('#detail-photo-caption').inner_text())
   check(f'D-PHOTO-{width}-no-private-URL','drive.google' not in p.locator('#detail-main-image').get_attribute('src'))
   check(f'D-PHOTO-{width}-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
   check(f'D-PHOTO-{width}-thumbnail-keyboard',p.locator('#detail-thumbnails button').count()==1 and p.locator('#detail-thumbnails button').get_attribute('aria-label') is not None)
   if width in [390,1440]:
    p.add_style_tag(content='body:before{content:"KIỂM THỬ CỤC BỘ — ẢNH GIẢ LẬP KHÔNG PHẢI CHIẾC MÁY KINH DOANH";display:block;padding:12px;background:#fff;color:#111;font-weight:bold}')
    p.screenshot(path=str(S/f'{width}-product-controlled-photo.png'),full_page=True)
   bridge.rpc({'action':'__admin','name':'unitPhoto.revoke','data':{'unitId':m['unitId'],'photoId':m['id'],'revision':m['revision'],'reason':'Kiểm thử thu hồi quyền riêng tư'}})
   p.select_option('#detail-unit','');p.select_option('#detail-unit','TEST-UNIT-1');p.wait_for_timeout(150)
   check(f'D-PHOTO-{width}-revoked-new-read-is-illustration',not p.locator('#detail-main-image').get_attribute('src').startswith('data:') and 'minh họa' in p.locator('#detail-photo-caption').inner_text());p.context.close()
  bridge.reset();bridge.rpc({'action':'__seedMedia'});p=load(b,delay=31000);p.select_option('#detail-unit','TEST-UNIT-1');p.wait_for_timeout(200);check('D-PHOTO-delayed-expired-never-displays-actual',not p.locator('#detail-main-image').get_attribute('src').startswith('data:'));p.context.close()
  bridge.reset();bridge.rpc({'action':'__seedMedia'});p=load(b);p.select_option('#detail-unit','TEST-UNIT-1');p.wait_for_function('document.querySelector("#detail-main-image").src.startsWith("data:")');p.evaluate('__mono+=31000;__wall+=31000');p.wait_for_timeout(1100);check('D-PHOTO-original-lease-expires-visible-photo',not p.locator('#detail-main-image').get_attribute('src').startswith('data:'));p.context.close()
  bridge.reset();bridge.rpc({'action':'__unapprovedMedia'});p=load(b);p.select_option('#detail-unit','TEST-UNIT-1');p.wait_for_timeout(100);check('D-PHOTO-draft-not-shown',not p.locator('#detail-main-image').get_attribute('src').startswith('data:'));p.context.close()
  check('D-PHOTO-no-script-errors',not errors,errors);b.close()
except Exception:check('D-PHOTO-HARNESS',False,traceback.format_exc())
finally:bridge.close();server.shutdown()
out={'suite':'media-product-rc3d','mode':'ACTUAL_TEMPLATE_LOCAL_GAS_PRIVATE_DRIVE_MOCK','liveVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results};(E/'media-product-rc3d.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));sys.exit(bool(out['failed']))
