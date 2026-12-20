from pathlib import Path
import json,time,threading,http.server,socketserver,contextlib,shutil,os
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];public=R/'ban-dang';E=R/'evidence/rc2-final';screens=E/'screens';screens.mkdir(parents=True,exist_ok=True)
results=[];measurements=[];errors=[];mode='localhost HTTP, Chromium; external requests blocked'
class Handler(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(public),**kw)
 def log_message(self,*a):pass
 def end_headers(self):
  h=(public/'_headers').read_text() if (public/'_headers').exists() else ''
  for line in h.splitlines():
   if line.startswith('  ') and ':' in line:
    k,v=line.strip().split(':',1)
    if k.lower() in {'content-security-policy','x-content-type-options','referrer-policy'}:self.send_header(k,v.strip())
  super().end_headers()
server=socketserver.TCPServer(('127.0.0.1',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start();origin='http://127.0.0.1:'+str(server.server_address[1])
def mark(name,ok,detail=''):results.append({'id':name,'status':'PASS' if ok else 'FAIL','detail':detail})
try:
 with sync_playwright() as p:
  binary=shutil.which('chromium') or shutil.which('chromium-browser')
  browser=p.chromium.launch(headless=True,executable_path=binary,args=['--no-sandbox','--disable-dev-shm-usage'])
  for w,h in [(360,640),(390,844),(412,915),(768,1024),(1024,768),(1366,768),(1440,1000),(1920,1080)]:
   context=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
   page=context.new_page();local_errors=[];page.on('pageerror',lambda e:local_errors.append(str(e)))
   page.route('**/*',lambda route:route.continue_() if route.request.url.startswith(origin) or route.request.url.startswith('data:') else route.abort())
   try:
    start=time.perf_counter();page.goto(origin+'/',wait_until='networkidle',timeout=18000);elapsed=(time.perf_counter()-start)*1000
    body=page.locator('body').inner_text();mark(f'home-{w}x{h}-brand','CHUNG' in body.upper() and 'TÍN' in body.upper())
    dimensions=page.evaluate('({scroll:document.documentElement.scrollWidth,viewport:innerWidth})');mark(f'home-{w}x{h}-overflow',dimensions['scroll']<=dimensions['viewport']+1,str(dimensions))
    page.screenshot(path=str(screens/f'{w}x{h}_home.png'),full_page=False)
    nav=page.evaluate("performance.getEntriesByType('navigation').map(x=>({domContentLoadedMs:x.domContentLoadedEventEnd,loadMs:x.loadEventEnd,transferSize:x.transferSize}))[0]||{}")
    measurements.append({'viewport':f'{w}x{h}','mode':mode,'wallNavigationMs':round(elapsed,2),**nav})
    mark(f'home-{w}x{h}-script-errors',not local_errors,' | '.join(local_errors[:5]));errors.extend(local_errors)
   except Exception as ex:mark(f'home-{w}x{h}-load',False,str(ex)[:1600])
   context.close()
  # Private admin rendering and payload test; synthetic Google API, no live auth claimed.
  context=browser.new_context(viewport={'width':390,'height':844});page=context.new_page()
  fake="""window.__requests=[];function chain(){let yes=()=>{},no=()=>{};return new Proxy({}, {get(t,k){if(k==='withSuccessHandler')return fn=>{yes=fn;return this.get(t,'__self')};if(k==='withFailureHandler')return fn=>{no=fn;return this.get(t,'__self')};if(k==='__self')return new Proxy(t,this);return req=>{try{if(k==='adminBoot')yes({status:'ok',data:{nonce:'LOCAL-UI-NONCE',config:{leadIntakeEnabled:false,orderIntakeEnabled:false,paymentsEnabled:false,depositAmount:2000000}}});else{window.__requests.push(req);yes({status:'ok',data:req.action==='metrics'?{leadCount:0,orderCount:0,receivedVnd:0,eligibleVnd:0,refundVnd:0,inventoryUnits:0,pendingCases:0,conversionRate:null,averageOrderValue:null,grossProfit:null}:{id:'LOCAL-ONLY',status:'LOCAL_UI_TEST'}});}}catch(e){no(e)}}}})}Object.defineProperty(window,'google',{value:{script:{get run(){return chain()}}}});"""
  html=(R/'integrations/Admin.html').read_text();html=html.replace('<head>','<head><script>'+fake+'</script>',1)
  page.route(origin+'/__admin_local_mock.html',lambda route:route.fulfill(status=200,content_type='text/html',body=html));page.goto(origin+'/__admin_local_mock.html',wait_until='load');page.wait_for_timeout(400)
  mark('admin-mobile-no-json-textarea',page.locator('textarea').evaluate_all("xs=>xs.every(x=>!((x.placeholder||'')+' '+(x.id||'')).toLowerCase().includes('json'))"))
  page.get_by_role('button',name='Thao tác',exact=True).click();page.locator('#field-id').fill('PAY-LOCAL');page.locator('#field-amount').fill('1000');page.locator('#field-bankRef').fill('TX-LOCAL');page.locator('#checkedInBank').check();page.on('dialog',lambda d:d.accept());page.screenshot(path=str(screens/'390x844_admin-local-mock.png'),full_page=True)
  # crypto.randomUUID/subtle may be unavailable in an opaque set_content origin; report, never fake it.
  page.locator('#submitOperation').click();page.wait_for_timeout(500);requests=page.evaluate('window.__requests')
  payment=[q for q in requests if q.get('action')=='payment.confirm']
  mark('admin-payment-form-payload',bool(payment) and payment[-1]['data'].get('amount')==1000 and payment[-1]['data'].get('checkedInBank') is True,json.dumps(requests,ensure_ascii=False)[:700])
  (E/'admin-ui-synthetic-requests.json').write_text(json.dumps(requests,ensure_ascii=False,indent=2))
  context.close();browser.close()
except Exception as ex:mark('browser-harness',False,str(ex))
finally:server.shutdown();server.server_close()
out={'environment':mode,'liveServicesVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'tests':results,'performance':measurements,'pageErrors':errors}
(E/'browser-final.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps({'passed':out['passed'],'failed':out['failed'],'screenshots':len(list(screens.glob('*.png')))},ensure_ascii=False));raise SystemExit(1 if out['failed'] else 0)
