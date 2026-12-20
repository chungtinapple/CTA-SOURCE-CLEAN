"""Independent supplemental measurements for two empty CDP font observations.
No assertion altered in the earlier audit; record the unpainted selected nodes and
measure actually visible text nodes instead. No native navigation.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import functools,http.server,threading,json,hashlib
R=Path('./sample-source/ct_closure/CHUNG-TIN-APPLE-2.0/ban-dang');O=Path('./sample-source/ct_closure_runs/visible-font-retest');O.mkdir(exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');self.send_header('Cache-Control','no-store');super().end_headers()
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R)));threading.Thread(target=s.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{s.server_port}/';out=[];screens=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for f,old,choices in [('iphone.html','.e-catalog-title p',['.e-catalog-title p','.ct-card-title','.ct-card .ct-price-contact','.ct-catalog-controls summary']),('may/up_15pm_256.html','main p',['.detail-summary p','.detail-summary','.detail-intro p','.product-detail h1','.product-detail p','main .subtitle'])]:
  p=b.new_page(viewport={'width':390,'height':900},device_scale_factor=1);p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort());p.set_content((R/f).read_text().replace('<head>','<head><base href="'+base+('may/' if f.startswith('may/') else '')+'">',1),wait_until='load');p.evaluate('document.fonts.ready');session=p.context.new_cdp_session(p);session.send('DOM.enable');session.send('CSS.enable');doc=session.send('DOM.getDocument')['root']['nodeId']
  def inspect(sel):
   loc=p.locator(sel).first
   if not loc.count():return {'selector':sel,'exists':False}
   d=loc.evaluate('''e=>{let r=e.getBoundingClientRect(),c=getComputedStyle(e);return {text:e.textContent.trim().slice(0,100),rect:{x:r.x,y:r.y,width:r.width,height:r.height},display:c.display,visibility:c.visibility,font:c.fontFamily,connected:e.isConnected}}''');node=session.send('DOM.querySelector',{'nodeId':doc,'selector':sel})['nodeId'];d['fonts']=session.send('CSS.getPlatformFontsForNode',{'nodeId':node})['fonts'] if node else [];return {'selector':sel,**d}
  old_detail=inspect(old);observed=[inspect(x) for x in choices];print(f,old_detail,observed,flush=True)
  # Inspect visible body text independently using a selector chosen by measured visibility and a unique test attribute.
  probe=p.evaluate('''()=>{let candidates=[...document.querySelectorAll('main p, main a, main button, main span, main h2, main h3, #app-shell p, #app-shell button, #app-shell span')];let e=candidates.find(e=>{let r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>30&&r.height>10&&r.top>=0&&r.bottom<=innerHeight&&c.visibility==='visible'&&c.fontFamily.includes('CTInter')&&e.childElementCount===0&&e.textContent.trim().length>8});if(e){e.setAttribute('data-ct-audit-visible','true');return e.textContent.trim()}return null}''');visible=inspect('[data-ct-audit-visible="true"]') if probe else {};actual=visible.get('fonts',[]);ok=any(x.get('isCustomFont') and 'Inter' in x['familyName'] and x['glyphCount']>0 for x in actual)
  out.append({'id':'FONT-VISIBLE-NODE-'+f,'status':'PASS' if ok else 'FAIL','oldSelectorObservation':old_detail,'alternatives':observed,'visibleNode':visible});p.close()
 # Actual viewport captures after fonts ready; no placeholder or generated concept.
 for f,w in [('index.html',390),('index.html',1440),('iphone.html',390),('iphone.html',1440),('may/up_15pm_256.html',390),('may/up_15pm_256.html',1440),('gio-hang.html',390),('tra-cuu.html',390),('faq.html',390)]:
  p=b.new_page(viewport={'width':w,'height':900 if w<768 else 1000},device_scale_factor=1,reduced_motion='reduce');p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort());p.set_content((R/f).read_text().replace('<head>','<head><base href="'+base+('may/' if f.startswith('may/') else '')+'">',1),wait_until='load');p.evaluate('document.fonts.ready');name=f.replace('/','-').replace('.html','')+'-'+str(w)+'-viewport.png';p.screenshot(path=str(O/name));screens.append({'file':name,'page':f,'viewportWidth':w,'viewportHeight':900 if w<768 else 1000,'sha256':hashlib.sha256((O/name).read_bytes()).hexdigest()});p.close()
 b.close()
s.shutdown();(O/'RESULTS.json').write_text(json.dumps({'method':'set_content, actual local assets and CDP rendered font observation; earlier empty observation retained','cases':out,'screens':screens},ensure_ascii=False,indent=2)+'\n')
