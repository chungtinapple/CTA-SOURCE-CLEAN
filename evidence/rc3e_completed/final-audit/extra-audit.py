"""Supplemental reflow, accessible semantics, interactions, resource responses and screenshots.
Actual Chromium set_content using local static resources, not native browser zoom/navigation.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import functools,http.server,threading,json,hashlib,sys,importlib.util,urllib.request,time,collections,shutil
R=Path('./sample-source/ct_complete_work/CHUNG-TIN-APPLE-2.0');S=R/'ban-dang';E=Path('./sample-source/ct_complete_runs_v2/extra-new');E.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('inventory',R/'tests/run-release.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv);initial=inv.source_files();fp=inv.fingerprint(initial)
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');self.send_header('Timing-Allow-Origin','*');self.send_header('Cache-Control','no-store');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(S)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
cases=[];screens=[];resource_reports=[];http_rows=[]
def case(id,ok,d):cases.append({'id':id,'status':'PASS' if ok else 'FAIL','details':d});print(cases[-1]['status'],id,flush=True)
def save():
 (E/'EXTRA-RESULTS.json').write_text(json.dumps({'sourceFingerprint':fp,'sourceUnchanged':inv.source_files()==initial,'method':'set_content with local HTTP only; 640 and 320 CSS viewport approximations of 200% zoom on 1280/640 physical screen, not native zoom; sessionStorage fixture','cases':cases,'totals':dict(collections.Counter(x['status'] for x in cases)),'resourceReports':resource_reports,'screens':screens,'http':http_rows},ensure_ascii=False,indent=2)+'\n')
def geometry(pg):return pg.evaluate('''()=>{let boxes=[...document.querySelectorAll('header a,header input,header button')].map(e=>({e,r:e.getBoundingClientRect()})).filter(x=>x.r.width&&x.r.height&&getComputedStyle(x.e).visibility!=='hidden').filter(x=>!x.e.closest('[hidden],.e-mobile-nav[aria-hidden="true"]')).map(x=>({label:(x.e.getAttribute('aria-label')||x.e.innerText||x.e.id||'').slice(0,100),left:x.r.left,right:x.r.right}));return{width:innerWidth,body:document.body.scrollWidth,html:document.documentElement.scrollWidth,boxes}}''')
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage']);ids=[x['id'] for x in json.loads((S/'products.json').read_text())['products']][:8]
  def page(f,w,count=0,dpr=1):
   pg=b.new_page(viewport={'width':w,'height':900},device_scale_factor=dpr,reduced_motion='reduce');pg.set_default_timeout(5000)
   # Keep the production browser's navigation policy; use only an opaque-origin DOM fixture.
   pg.route('**/*',lambda q:q.continue_() if q.request.url.startswith(base) else q.abort());pg.evaluate('''ids=>{let m=new Map([['ct-iphone-interest-v1',JSON.stringify(ids)]]);Object.defineProperty(window,'sessionStorage',{configurable:true,value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})}''',ids[:count]);pg.set_content((S/f).read_text().replace('<head>','<head><base href="'+base+('may/' if f.startswith('may/') else '')+'">',1),wait_until='load');pg.evaluate('document.fonts.ready');return pg
  for f in ['index.html','iphone.html','may/up_15pm_256.html','gio-hang.html','thu-cu-doi-moi.html','dat-hang.html','tra-cuu.html','faq.html']:
   for w in [320,640]:
    pg=page(f,w,8 if f=='gio-hang.html' else 0,2);d=geometry(pg);case(f'REFLOW-{w}-{f}',d['html']<=w and d['body']<=w and all(x['left']>=-1 and x['right']<=w+1 for x in d['boxes']),d);pg.close();save()
  for count in [0,8]:
   pg=page('gio-hang.html',390,count);pg.wait_for_function(f"document.querySelectorAll('.e3-interest-item').length==={count}");d=geometry(pg);d.update(items=pg.locator('.e3-interest-item').count(),summary=pg.locator('#e3-cart-summary').inner_text(),checkout=pg.locator('#e3-cart-checkout').get_attribute('href'));case('CART-ACTUAL-DOM-'+str(count),d['items']==count and d['body']<=390 and d['html']<=390 and d['checkout'].startswith('https://zalo.me/'),d);pg.close()
  # Actual ARIA snapshots, not speech from a real screen reader.
  for f in ['index.html','thu-cu-doi-moi.html','tra-cuu.html','may/up_15pm_256.html','gio-hang.html']:
   pg=page(f,390);snap=pg.locator('body').aria_snapshot();(E/(f.replace('/','_')+'.aria.txt')).write_text(snap);case('ARIA-LANDMARK-'+f,'main' in snap and 'link' in snap and 'heading' in snap,{'snapshot':f.replace('/','_')+'.aria.txt'});pg.close()
  # Actual keyboard, tab and focus indicator sample (do not force focus via DOM).
  pg=page('index.html',390);pg.keyboard.press('Tab');d=pg.evaluate('''()=>{let e=document.activeElement,s=getComputedStyle(e);return {name:e.textContent,href:e.getAttribute('href'),outline:s.outlineStyle,width:s.outlineWidth,focusVisible:e.matches(':focus-visible')}}''');case('TAB-SKIP-LINK',d['href'] is not None and d['href'].startswith('#') and d['focusVisible'],d);pg.keyboard.press('Enter');d=pg.evaluate('''()=>({active:document.activeElement.id,tag:document.activeElement.tagName,role:document.activeElement.getAttribute('role')})''');case('SKIP-TO-MAIN',d['tag']=='MAIN' or d['role']=='main',d);pg.close();save()
  # Samples of actual computed foreground and opaque backgrounds, no gradient claims.
  pg=page('index.html',390);d=pg.evaluate('''()=>{function lin(x){x/=255;return x<=.04045?x/12.92:Math.pow((x+.055)/1.055,2.4)}function lum(x){return .2126*lin(x[0])+.7152*lin(x[1])+.0722*lin(x[2])}function parse(s){return s.match(/[\\d.]+/g)?.map(Number)}return ['.e-hero h1','.e-hero h1 em','.e-hero-desc','.e-hero-actions a','.e-hero-benefits a strong','.e-info-bar span'].map(sel=>{let e=document.querySelector(sel);if(!e)return null;let st=getComputedStyle(e),fg=parse(st.color),a=e,bg=null,gradient=false;while(a){let s=getComputedStyle(a),p=parse(s.backgroundColor);if(s.backgroundImage!=='none')gradient=true;if(p&&p.length===3||p&&p[3]===1){bg=p;break}a=a.parentElement}if(!bg||gradient||!fg)return {selector:sel,notMeasured:true};let l=[lum(fg),lum(bg)].sort((a,b)=>b-a);return{selector:sel,foreground:st.color,background:bg,ratio:(l[0]+.05)/(l[1]+.05)}}).filter(Boolean)}''');(E/'CONTRAST.json').write_text(json.dumps(d,indent=2));
  for x in d:
   if not x.get('notMeasured'):case('CONTRAST-'+x['selector'],x['ratio']>=4.5,x)
  pg.close()
  # Capture after scrolling to activate lazy images; screenshots include browser-rendered DOM.
  for f,w,label in [('index.html',1440,'home-desktop'),('index.html',390,'home-mobile'),('iphone.html',1440,'catalog-desktop'),('iphone.html',390,'catalog-mobile'),('may/up_15pm_256.html',1440,'detail-desktop'),('may/up_15pm_256.html',390,'detail-mobile'),('gio-hang.html',390,'cart-mobile'),('thu-cu-doi-moi.html',390,'trade-mobile'),('dat-hang.html',390,'checkout-mobile'),('tra-cuu.html',390,'lookup-mobile')]:
   pg=page(f,w,8 if f=='gio-hang.html' else 0);pg.evaluate('''async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,30))}scrollTo(0,0)}''');pg.wait_for_timeout(200)
   obs=pg.evaluate('''()=>({count:performance.getEntriesByType('resource').length,resources:performance.getEntriesByType('resource').map(x=>({url:x.name,initiator:x.initiatorType,duration:x.duration,transferSize:x.transferSize,encodedBodySize:x.encodedBodySize,decodedBodySize:x.decodedBodySize})),imgCount:document.images.length,loaded:Array.from(document.images).filter(x=>x.complete&&x.naturalWidth>0).length,failed:Array.from(document.images).filter(x=>x.complete&&x.naturalWidth===0&&x.getAttribute('src')).map(x=>x.getAttribute('src'))})''');resource_reports.append({'page':f,'viewport':w,**obs});p=E/(label+'.png');pg.screenshot(path=str(p),full_page=True);size=Image.open(p).size;screens.append({'file':p.name,'viewport':w,'width':size[0],'height':size[1],'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'page':f,'method':'Chromium set_content + local HTTP, scroll lazy images, no live data'});case('SCREEN-WIDTH-'+label,size[0]==w,{'width':size[0],'viewport':w});pg.close();save()
  b.close()
 # HTTP hashes and bytes (not browser navigation).
 for n in ['index.html','iphone.html','assets/typography.css','assets/illustrations/ct-hero-polished-desktop.webp','assets/illustrations/ct-hero-polished-mobile.webp']:
  start=time.monotonic();
  with urllib.request.urlopen(base+n,timeout=5) as f: raw=f.read();row={'path':n,'status':f.status,'bytes':len(raw),'elapsedMs':(time.monotonic()-start)*1000,'sha256':hashlib.sha256(raw).hexdigest(),'matches':raw==(S/n).read_bytes()};http_rows.append(row);case('HTTP-'+n,row['status']==200 and row['matches'],row)
except Exception as e:
 cases.append({'id':'EXTRA-HARNESS','status':'NOT_RUN','details':str(e)});print('ERROR',str(e),flush=True)
finally:server.shutdown();save()
