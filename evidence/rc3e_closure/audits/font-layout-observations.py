from pathlib import Path
import functools,http.server,threading,json,hashlib
from playwright.sync_api import sync_playwright
R=Path('./sample-source/ct_closure/CHUNG-TIN-APPLE-2.0/ban-dang')
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{s.server_port}/';rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for w in [390,1440]:
  p=b.new_page(viewport={'width':w,'height':900},device_scale_factor=1);net=[];p.on('response',lambda res:net.append({'url':res.url,'status':res.status,'resourceType':res.request.resource_type}));p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort());p.set_content((R/'index.html').read_text().replace('<head>','<head><base href="'+base+'">',1),wait_until='load');p.evaluate('document.fonts.ready')
  def boxes():return p.evaluate('''()=>({bodyScroll:document.body.scrollWidth,viewport:innerWidth,boxes:Object.fromEntries(['.ct-site-header','.e-hero','.e-hero-description','.e-hero-visual','.e-hero-actions','.e-featured'].map(s=>{let e=document.querySelector(s),r=e.getBoundingClientRect();return[s,{x:r.x,y:r.y,width:r.width,height:r.height}]}))})''')
  actual=boxes();p.evaluate("document.documentElement.style.setProperty('--e-body','system-ui,-apple-system, sans-serif')");p.evaluate('document.fonts.ready');fallback=boxes();p.evaluate("document.documentElement.style.removeProperty('--e-body')");p.evaluate('document.fonts.ready');restored=boxes();rows.append({'viewport':w,'actualInter':actual,'forcedFallback':fallback,'restored':restored,'deltaInterMinusFallback':{s:{k:actual['boxes'][s][k]-fallback['boxes'][s][k] for k in ['x','y','width','height']} for s in actual['boxes']},'fontResponses':[x for x in net if x['resourceType']=='font'],'requestsObserved':len(net)});p.close()
 b.close()
s.shutdown();Path('./sample-source/ct_closure_runs/font-layout-observations.json').write_text(json.dumps({'scope':'Static geometry contrast actual Inter vs forced fallback, resource responses from DOM fixture; not measured CLS or native navigation','rows':rows},ensure_ascii=False,indent=2)+'\n');print(json.dumps(rows,ensure_ascii=False))
