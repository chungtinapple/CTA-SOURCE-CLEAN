#!/usr/bin/env python3
"""A21: detect physical body-width overflow and clipped header actions.

This uses actual built HTML/CSS/JS with set_content + localhost static assets.
It does NOT claim navigation/sessionStorage on a real browser origin.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import argparse,functools,http.server,threading,json,hashlib,sys
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--site',type=Path,default=ROOT/'ban-dang');p.add_argument('--mode',choices=['before','after'],default='after');p.add_argument('--screens',type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
site=a.site.resolve()
assert (site/'index.html').is_file()
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(site)))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/'
widths=[320,360,375,390,414,430,768,1024,1280,1440,1920]
files=['index.html','iphone.html','may/up_17_256.html','gio-hang.html','tra-cuu.html','bao-hanh.html']
if a.mode=='after':
 files=sorted(x.relative_to(site).as_posix() for x in site.rglob('*.html'))
assert files
if a.screens:a.screens.mkdir(parents=True,exist_ok=True)
checks=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 # On the baseline, limit the scope to 2 broken pages so it is quick and reproducible.
 if a.mode=='before': files=['index.html','iphone.html']
 for width in widths:
  # Measure all 26 pages at all requested viewports (no overlap assumption).
  for filename in files:
   pg=browser.new_page(viewport={'width':width,'height':900},device_scale_factor=1,reduced_motion='reduce')
   pg.set_default_timeout(4000)
   pg.route('**/*',lambda route:route.continue_() if route.request.url.startswith(base) else route.abort())
   try:
    html=(site/filename).read_text('utf8')
    prefix=base+('may/' if filename.startswith('may/') else '')
    pg.set_content(html.replace('<head>','<head><base href="'+prefix+'">',1),wait_until='domcontentloaded',timeout=10000)
    pg.wait_for_timeout(55)
    data=pg.evaluate('''() => {
      const b=document.body, de=document.documentElement;
      const selectors=['.ct-header-row','.store-header-inner','.header-search-box','.store-search','.e-header-actions','.e-header-actions a','.nav-dropdown-wrap','.ct-header-search-input','.store-search input'];
      const rects=[];for(const sel of selectors){for(const el of document.querySelectorAll(sel)){
       let r=el.getBoundingClientRect(),cs=getComputedStyle(el);
       if(r.width>0&&r.height>0&&cs.display!=='none')rects.push({selector:sel,text:(el.getAttribute('aria-label')||el.textContent||'').trim().slice(0,40),left:r.left,right:r.right,top:r.top,bottom:r.bottom,width:r.width,centerHits:(()=>{let x=Math.min(innerWidth-1,Math.max(1,r.left+r.width/2)),y=r.top+r.height/2,hit=document.elementFromPoint(x,y);return hit===el||el.contains(hit)})()});
      }}return {body:b.scrollWidth,html:de.scrollWidth,viewport:innerWidth,rects};}''')
    fails=[]
    if data['body']>width+1:fails.append('body overflow')
    if data['html']>width+1:fails.append('html overflow')
    for r in data['rects']:
     if r['selector'] in ['.header-search-box','.store-search','.e-header-actions a','.ct-header-search-input','.store-search input','.nav-dropdown-wrap'] and width<768:
      if r['left']<-1 or r['right']>width+1:fails.append('clipped '+r['selector']+' '+r['text'])
     if a.mode=='after' and r['selector']=='.e-header-actions a' and width<768:
      if r['width']<43.5 or r['bottom']-r['top']<43.5:fails.append('touch area too small: '+r['text'])
      if not r['centerHits']:fails.append('action covered: '+r['text'])
    checks.append({'id':f'A21-{filename}-{width}','status':'FAIL' if fails else 'PASS','metrics':data,'issues':fails})
    if filename in ('index.html','iphone.html') and width in [360,375,390] and a.screens:
     pg.screenshot(path=str(a.screens/(filename.replace('.html','')+'-'+str(width)+'.png')),full_page=True)
   except Exception as e:
    checks.append({'id':f'A21-{filename}-{width}','status':'FAIL','issues':['audit exception: '+repr(e)[:200]]})
   pg.close()
  print('VIEWPORT',width,'PASS',sum(x['status']=='PASS' for x in checks),'FAIL',sum(x['status']=='FAIL' for x in checks),flush=True)
 browser.close()
server.shutdown()
out={'mode':a.mode,'site':str(site),'limitations':'Chromium set_content with locally served actual assets; native same-origin navigation not tested','widths':widths,'pages':files,'cases':checks,'totals':{k:sum(x['status']==k for x in checks) for k in ('PASS','FAIL')}}
if a.output:a.output.write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('A21 RESULT',out['totals'], 'FIRST_FAILS',[(x['id'],x['issues']) for x in checks if x['status']=='FAIL'][:12]);sys.exit(0 if out['totals']['FAIL']==0 or a.mode=='before' else 1)
