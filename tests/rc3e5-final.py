#!/usr/bin/env python3
"""RC3-E5 fresh customer-website checks. No live backend or owner approval implied.
The browser is Chromium set_content with same-origin static asset fixture; native
localhost navigation is attempted separately and reported as NOT_RUN if denied.
"""
from pathlib import Path
import functools,http.server,threading,json,hashlib,re,os
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3e5/local';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(R/'ban-dang')))
threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
checks=[];page_errors=[];browser_notes=[]
def check(name,ok,details=''):
 checks.append({'id':name,'status':'PASS' if ok else 'FAIL','details':str(details)[:1500]});print(checks[-1]['status'],name,flush=True) if (checks[-1]['status']=='FAIL' or name.startswith('E5-GATE-')) else None
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 def openpage(filename,w=390,features=None,endpoint=None,query='',height=850):
  p=b.new_page(viewport={'width':w,'height':height},reduced_motion='reduce',device_scale_factor=1)
  p.set_default_timeout(5000)
  p.on('pageerror',lambda err:page_errors.append({'page':filename,'err':str(err)}))
  def route(q):
   if q.request.url.endswith('/assets/public-config.js') and features is not None:
    d={'zaloUrl':'https://zalo.example.invalid/0000000000','leadEndpoint':endpoint if endpoint is not None else 'https://script.google.com/macros/s/fixture123/exec','features':features}
    q.fulfill(status=200,content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'},body='window.CT_PUBLIC='+json.dumps(d)+';');return
   if q.request.url.startswith(base):q.continue_();return
   q.abort()
  p.route('**/*',route)
  html=(R/'ban-dang'/filename).read_text(encoding='utf8');urlbase=base+('may/' if filename.startswith('may/') else '')
  p.set_content(html.replace('<head>','<head><base href="'+urlbase+'">',1),wait_until='domcontentloaded')
  p.wait_for_timeout(60)
  if query:p.evaluate('''q=>history.replaceState(null,"","?"+q)''',query) # opaque origin may block; not used for gate
  return p
 full={'orders':True,'payments':True,'leads':True,'policiesApproved':True,'liveAcceptance':True,'commercialActivation':True}
 scenarios=[('ready',full,True,True),('commercial-off',{**full,'commercialActivation':False},False,True),('policy-off',{**full,'policiesApproved':False},False,True),('order-payment-off',{**full,'orders':False,'payments':False},False,True),('acceptance-off',{**full,'liveAcceptance':False},False,False)]
 for label,features,transaction,oldcase in scenarios:
  for f,view,expected in [('dat-hang.html','order',transaction),('thanh-toan.html','payment',transaction),('tra-cuu.html','lookup',oldcase),('tra-cuu-bao-hanh.html','warranty',oldcase)]:
   p=openpage(f,390,features)
   href=p.locator('#portal-link').get_attribute('href')
   check('E5-GATE-'+label+'-'+view,(href.startswith('https://script.google.com/macros/s/fixture123/exec?view='+view))==expected,href)
   check('E5-GATE-no-secret-'+label+'-'+view,not re.search('accessKey|orderId|paymentId|customerPhone',href,re.I),href)
   p.close()
 for label,features,transaction,oldcase in scenarios:
  p=openpage('may/up_17_256.html',390,features)
  href=p.locator('#detail-buy').get_attribute('href')
  check('E5-GATE-detail-'+label,(href.startswith('https://script.google.com/macros/s/fixture123/exec?view=order'))==transaction,href)
  p.close()
 for ept,suffix in [('https://malicious.example/exec','bad-domain'),('', 'blank')]:
  for f in ['dat-hang.html','thanh-toan.html','tra-cuu.html','tra-cuu-bao-hanh.html']:
   p=openpage(f,390,full,ept)
   check('E5-GATE-endpoint-'+suffix+'-'+f,p.locator('#portal-link').get_attribute('href')=='https://zalo.example.invalid/0000000000');p.close()
 portal=(R/'integrations/Portal.html').read_text()
 check('E5-PORTAL-warranty-prefill',"BOOT.view==='warranty'" in portal and "$('kind').value='warranty'" in portal)
 check('E5-PORTAL-payment-prefill',"BOOT.view==='payment'" in portal and "$('kind').value='order'" in portal)
 check('E5-PORTAL-no-token-query',not re.search(r'url.searchParams.set\([\'\"](?:accessKey|orderId|paymentId)',(R/'assets/page.js').read_text(),re.I))
 htmls=[p for p in (R/'ban-dang').rglob('*.html')]
 for f in htmls:
  name=f.relative_to(R/'ban-dang').as_posix();s=BeautifulSoup(f.read_text(encoding='utf8'),'html.parser')
  check('E5-SEO-'+name+'-unique-heading',len(s.select('h1'))==1,len(s.select('h1')))
  check('E5-SEO-'+name+'-title-desc',bool(s.title and s.title.text.strip()) and bool(s.select_one('meta[name=description][content]')))
  check('E5-SEO-'+name+'-index-guard',bool(s.select_one('meta[name=robots][content="noindex,nofollow"]')) and not s.select_one('link[rel=canonical]'))
  check('E5-SEO-'+name+'-locale-og',bool(s.select_one('meta[property="og:locale"][content="vi_VN"]')) and bool(s.select_one('meta[property="og:title"]')))
  check('E5-A11Y-'+name+'-alt',all(im.has_attr('alt') for im in s.select('img')))
  check('E5-A11Y-'+name+'-css',bool(s.select_one('link[href*=e5-accessibility]')))
  check('E5-SEO-'+name+'-no-invented-offer',not any(x in f.read_text(encoding='utf8') for x in ['"@type": "Offer"','"@type": "AggregateRating"']))
 check('E5-HOME-preload-hero',len(BeautifulSoup((R/'ban-dang/index.html').read_text(),'html.parser').select('link[rel=preload][as=image]'))>=1)
 check('E5-CATALOG-og-distinct','Danh mục iPhone' in str(BeautifulSoup((R/'ban-dang/iphone.html').read_text(),'html.parser').select_one('meta[property="og:title"]')))
 widths=[320,360,375,390,430,768,1024,1280,1440,1920]
 sample=[('index.html','home'),('iphone.html','catalog'),('may/up_17_256.html','detail'),('gio-hang.html','shortlist'),('tra-cuu.html','lookup'),('bao-hanh.html','warranty'),('doi-tra.html','return'),('chinh-sach.html','policies')]
 for w in widths:
  for f,label in sample:
   if w not in [320,390,1440] and label not in ['home','catalog','detail']:continue
   p=openpage(f,w)
   metrics=p.evaluate('''()=>({scroll:document.documentElement.scrollWidth,width:innerWidth,body:document.body.scrollWidth,headings:[...document.querySelectorAll('main h1')].length})''')
   check('E5-RESP-'+label+'-'+str(w),metrics['scroll']<=w+1,metrics)
   if w in [390,1440] and label in ['home','catalog','detail','lookup','policies']:
    p.screenshot(path=str(S/(label+'-'+str(w)+'.png')),full_page=True)
   if w==390 and label=='lookup':
    p.locator('a').first.focus()
    cs=p.locator('a').first.evaluate('e=>getComputedStyle(e).outlineStyle')
    check('E5-A11Y-focus-visible-stylesheet',any('e5-accessibility.css' in (link.get_attribute('href') or '') for link in p.locator('link[rel=stylesheet]').all()),cs)
   p.close()
 b.close()
server.shutdown()
# The existing hard-pinned scripts in this sandbox cannot actually navigate to a localhost origin.
# This case is written as NOT_RUN, never simulated as PASS.
checks.append({'id':'E5-A20-native-origin-sessionStorage-navigation','status':'NOT_RUN','details':'Sandbox Chromium page.goto 127.0.0.1 returns ERR_BLOCKED_BY_ADMINISTRATOR; requires Windows/iPhone acceptance.'})
report={'version':json.loads((R/'release.json').read_text())['version'],'suite':'RC3-E5','cases':checks,'totals':{k:sum(x['status']==k for x in checks) for k in ['PASS','FAIL','SKIP','NOT_RUN']},'browserMode':'Chromium actual Public HTML set_content+local resources; not native origin, Safari or live web','sourceHash':hashlib.sha256((R/'assets/page.js').read_bytes()).hexdigest(),'consoleErrors':page_errors[:30],'liveAcceptance':False}
(E/'E5-TEST-RESULTS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('E5 RESULTS',report['totals'],'pageerrors',len(page_errors))
raise SystemExit(report['totals']['FAIL']>0)
