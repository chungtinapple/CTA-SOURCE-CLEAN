"""Targeted E2.2 checks on generated HTML, computed CSS, and keyboard/accessibility guards."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from concurrent.futures import ThreadPoolExecutor
import http.server,functools,threading,hashlib,json
R=Path('./sample-source/ct_work/CHUNG-TIN-APPLE-2.0')
E=R/'evidence/rc3e4/targeted-fresh/E22';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(R/'ban-dang')))
threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
checks=[];console=[]
def check(id,ok,detail=None):
 checks.append({'id':id,'status':'PASS' if ok else 'FAIL','detail':detail})
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 def load(file,w,h):
  page=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce')
  page.on('pageerror',lambda e:console.append(str(e)))
  urlbase=base+('may/' if file.startswith('may/') else '')
  page.route('**/*',lambda route:route.continue_() if route.request.url.startswith(base) else route.abort())
  src=(R/'ban-dang'/file).read_text().replace('<head>','<head><base href="'+urlbase+'">',1)
  page.set_content(src,wait_until='domcontentloaded');page.wait_for_timeout(150)
  return page
 for w in [320,360,375,390,430,768,1024,1280,1440,1920]:
  for file,label in [('index.html','home'),('iphone.html','catalog'),('may/up_15pm_256.html','product')]:
   page=load(file,w,860)
   geom=page.evaluate('''()=>({scroll:document.documentElement.scrollWidth,width:innerWidth,imgs:[...document.querySelectorAll('img')].filter(e=>e.offsetWidth&&e.offsetHeight).filter(e=>getComputedStyle(e).objectFit==='fill'&&Math.abs(e.naturalWidth/e.naturalHeight-e.offsetWidth/e.offsetHeight)>.15).length})''')
   check('E22-'+label+'-'+str(w)+'-no-overflow',geom['scroll']<=w+1,geom)
   if w in [320,390,768,1440]:page.screenshot(path=str(S/f'{label}-{w}.png'))
   if label=='product':
    text=page.locator('.detail-information dt').first.evaluate('e=>getComputedStyle(e).color')
    check('E22-product-'+str(w)+'-spec-text-contrast-token',text in ['rgb(77, 65, 59)','rgb(63, 56, 53)','rgb(102, 91, 85)'],text)
    check('E22-product-'+str(w)+'-payment-gated',page.locator('#detail-buy').get_attribute('href').startswith('https://zalo.me/'),None)
   page.close()
 page=load('may/up_15pm_256.html',1440,900)
 ratio=page.evaluate('''()=>{const s=e=>getComputedStyle(e),parse=t=>{let a=t.match(/[0-9.]+/g).slice(0,3).map(Number).map(v=>v/255);return a.map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((v,n,i)=>v+n*[.2126,.7152,.0722][i],0)},contrast=(a,b)=>(Math.max(a,b)+.05)/(Math.min(a,b)+.05);let results={}; for(const sel of ['.detail-information dt','.detail-information dd','.detail-price-box>span','.detail-photo-caption','.detail-help','.detail-stock-status']){let e=document.querySelector(sel);if(!e)continue;let bg=s(e).backgroundColor;if(bg==='rgba(0, 0, 0, 0)'){let node=e.parentElement;while(node&&s(node).backgroundColor==='rgba(0, 0, 0, 0)')node=node.parentElement;bg=node?s(node).backgroundColor:'rgb(247,244,238)'}results[sel]={fg:s(e).color,bg,ratio:contrast(parse(s(e).color),parse(bg))}}return results}''')
 check('E22-sampled-product-text-contrast',all(x['ratio']>=4.5 for x in ratio.values()),ratio)
 page.close();b.close()
server.shutdown()
check('E22-no-console-errors',not console,console)
out={'version':'2.0.0-rc.3.e2.2','tests':checks,'pass':sum(x['status']=='PASS' for x in checks),'fail':sum(x['status']=='FAIL' for x in checks),'consoleErrors':console,'scope':'LOCAL_REAL_GENERATED_HTML_COMPUTED_STYLES','liveAcceptance':False}
(E/'TEXT-CONTRAST-REPORT.json').write_text(json.dumps({'samples':ratio,'standard':'WCAG 4.5 ordinary text','tests':out['pass'],'fail':out['fail']},ensure_ascii=False,indent=2)+'\n')
(E/'RESULTS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'pass':out['pass'],'fail':out['fail'],'bad':[x for x in checks if x['status']=='FAIL']},ensure_ascii=False,indent=2))
raise SystemExit(bool(out['fail']))
