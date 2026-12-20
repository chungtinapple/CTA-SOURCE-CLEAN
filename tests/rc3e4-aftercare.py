#!/usr/bin/env python3
"""RC3-E4 static aftercare + safe Portal handoff, real HTML/CSS via Chromium.
Opaque-origin set_content and mocked public flags mean this does not assert live Google acceptance.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import functools,http.server,threading,json,hashlib,re
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3e4/local';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(R/'ban-dang')))
threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
records=[];errors=[];external=[]
def check(k,ok,note=None):
 records.append({'id':k,'status':'PASS' if ok else 'FAIL','detail':note});print(records[-1]['status'],k,flush=True)
files=['tra-cuu.html','bao-hanh.html','tra-cuu-bao-hanh.html','doi-tra.html','ho-tro.html','faq.html','giao-nhan.html','thu-cu-doi-moi.html','bao-ve-du-lieu.html','gioi-thieu.html','chinh-sach.html']
with sync_playwright() as pw:
 browser=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 def open_page(file,w=390,enabled=False,bad_endpoint=False):
  p=browser.new_page(viewport={'width':w,'height':850},reduced_motion='reduce');p.set_default_timeout(5000)
  p.on('pageerror',lambda err:errors.append(str(err)))
  def route(r):
   url=r.request.url
   if url.endswith('public-config.js') and enabled:
    ept='https://untrusted.example/exec' if bad_endpoint else 'https://script.google.com/macros/s/fixture123/exec'
    cfg={'zaloUrl':'https://zalo.example.invalid/0000000000','leadEndpoint':ept,'features':{'orders':True,'leads':True,'payments':True,'policiesApproved':True,'liveAcceptance':True,'commercialActivation':True}}
    r.fulfill(status=200,body='window.CT_PUBLIC='+json.dumps(cfg)+';',content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'});return
   if url.startswith(base):r.continue_();return
   external.append(url);r.abort()
  p.route('**/*',route)
  p.set_content((R/'ban-dang'/file).read_text().replace('<head>','<head><base href="'+base+'">',1),wait_until='domcontentloaded');p.wait_for_timeout(120)
  return p
 for file in files:
  p=open_page(file)
  check('E4-'+file+'-main-heading',p.locator('main h1').count()==1)
  check('E4-'+file+'-brand-and-premium',p.locator('header.store-header').count()==1 and p.locator('.e4-hero').count()==1 and 'Chung Tín Apple' in p.title())
  check('E4-'+file+'-no-horizontal-scroll',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),p.evaluate('document.documentElement.scrollWidth'))
  check('E4-'+file+'-indexing-disabled',p.locator('meta[name="robots"]').get_attribute('content')=='noindex,nofollow')
  check('E4-'+file+'-no-secret-collection',p.locator('input[name="accessKey"],input[name="otp"],form[action*="order"],img[src*="vietqr"]').count()==0)
  if file in ['tra-cuu.html','bao-hanh.html','tra-cuu-bao-hanh.html','doi-tra.html','ho-tro.html']:
   check('E4-'+file+'-orders-off-fallback',p.locator('#portal-link').get_attribute('href')=='https://zalo.example.invalid/0000000000')
   check('E4-'+file+'-no-frontend-state-fake',p.locator('[data-order-status],.fake-timeline,.mock-order').count()==0)
  if file=='faq.html':
   check('E4-faq-questions',p.locator('details').count()>=11)
   p.locator('.e4-faq summary').first.click();check('E4-faq-native-accordion',p.locator('.e4-faq details').first.evaluate('e=>e.open'))
  if file=='chinh-sach.html':
   for anchor in ['bao-hanh','doi-tra','giao-nhan','thu-cu','thanh-toan','du-lieu','khieu-nai']:
    check('E4-policy-'+anchor,p.locator('#'+anchor).count()==1)
   check('E4-policy-not-unconditional','chưa' in p.locator('main').inner_text().lower())
  if file in ['tra-cuu.html','bao-hanh.html','doi-tra.html','faq.html','chinh-sach.html']:
   p.screenshot(path=str(S/(file.replace('.html','')+'-390.png')),full_page=True)
  p.close()
 for file in ['tra-cuu.html','bao-hanh.html','doi-tra.html','faq.html','chinh-sach.html']:
  p=open_page(file,1440)
  check('E4-'+file+'-desktop-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
  p.screenshot(path=str(S/(file.replace('.html','')+'-1440.png')),full_page=True);p.close()
 for file,view in [('tra-cuu.html','lookup'),('bao-hanh.html','warranty'),('doi-tra.html','warranty'),('ho-tro.html','warranty')]:
  p=open_page(file,390,enabled=True)
  href=p.locator('#portal-link').get_attribute('href')
  check('E4-'+file+'-gated-portal-target',href=='https://script.google.com/macros/s/fixture123/exec?view='+view,href)
  check('E4-'+file+'-no-secret-query',not any(x in href for x in ['accessKey','customerPhone','orderId','paymentId']))
  p.close()
 p=open_page('tra-cuu.html',390,enabled=True,bad_endpoint=True)
 check('E4-invalid-endpoint-refused',p.locator('#portal-link').get_attribute('href')=='https://zalo.example.invalid/0000000000');p.close()
 for file in ['tra-cuu.html','doi-tra.html','faq.html']:
  p=open_page(file,320)
  check('E4-'+file+'-small-mobile-no-overflow',p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
  check('E4-'+file+'-mobile-readable',p.locator('h1').evaluate('e=>getComputedStyle(e).fontSize')!='0px')
  p.close()
 browser.close()
server.shutdown()
check('E4-no-page-script-errors',not errors,errors)
check('E4-no-external-script-requests',not external,external[:8])
report={'version':json.loads((R/'release.json').read_text())['version'],'suite':'rc3e4-aftercare','sourceHash':hashlib.sha256((R/'tools/aftercare_e4.py').read_bytes()).hexdigest(),'cases':records,'PASS':sum(x['status']=='PASS' for x in records),'FAIL':sum(x['status']=='FAIL' for x in records),'SKIP':0,'NOT_RUN':0,'liveVerified':False,'browserMode':'Actual public files using Chromium set_content, localhost resource requests; no live external services'}
(E/'TEST-RESULTS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('RESULT',report['PASS'],report['FAIL']);raise SystemExit(report['FAIL']>0)
