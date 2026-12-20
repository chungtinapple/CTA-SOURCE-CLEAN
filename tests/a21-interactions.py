#!/usr/bin/env python3
"""Focused A21 interactive DOM/headless check, no browser cross-page navigation."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import functools,http.server,threading,json,sys
R=Path(__file__).resolve().parents[1];S=R/'ban-dang'
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(S)))
threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
cases=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 for name in ['index.html','iphone.html']:
  pg=b.new_page(viewport={'width':390,'height':850},device_scale_factor=1)
  pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
  pg.set_content((S/name).read_text('utf8').replace('<head>','<head><base href="'+base+'">',1),wait_until='domcontentloaded')
  pg.wait_for_timeout(80)
  d=pg.evaluate('''() => {
    const sel=['a.e3-header-cart','.e-header-actions a[aria-label="Tra cứu đơn hàng"]','.e-header-actions a[href*="zalo.me"]'];
    const actions=sel.map(x=>{let e=document.querySelector(x),r=e.getBoundingClientRect(),hit=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return {selector:x,label:e.getAttribute('aria-label'),href:e.getAttribute('href'),minSize:Math.min(r.width,r.height),visible:r.left>=0&&r.right<=innerWidth&&r.width>0&&r.height>0,hit:hit===e||e.contains(hit)}});
    let btn=document.getElementById('btn-nav-menu');let before=btn.getAttribute('aria-expanded');btn.click();let after=btn.getAttribute('aria-expanded');btn.click();let closed=btn.getAttribute('aria-expanded');
    let inp=document.getElementById('p4-live-search');inp.focus();let focused=document.activeElement===inp;inp.value='iPhone 15';inp.dispatchEvent(new Event('input',{bubbles:true}));
    return {width:innerWidth,body:document.body.scrollWidth,actions,before,after,closed,focused,search:inp.value};}''')
  for i,x in enumerate(d['actions']): cases.append({'id':name+'-action-'+str(i),'status':'PASS' if x['visible'] and x['hit'] and x['minSize']>=44 and x['label'] else 'FAIL','details':x})
  cases.append({'id':name+'-menu-toggle','status':'PASS' if d['before']=='false' and d['after']=='true' and d['closed']=='false' else 'FAIL','details':d})
  cases.append({'id':name+'-search-focus-input','status':'PASS' if d['focused'] and d['search']=='iPhone 15' else 'FAIL','details':d})
  cases.append({'id':name+'-body-width','status':'PASS' if d['body']==390 else 'FAIL','details':d})
  pg.close()
 b.close()
server.shutdown()
report={'method':'Chromium set_content + real JS/CSS, click via DOM (not native pointer navigation); independent hit testing elementFromPoint','PASS':sum(x['status']=='PASS' for x in cases),'FAIL':sum(x['status']=='FAIL' for x in cases),'cases':cases,'nativeOrigin':'NOT RUN'}
_out=Path(sys.argv[sys.argv.index('--out')+1]) if '--out' in sys.argv else R/'evidence/rc3e_claude2/a21/A21-INTERACTIONS.json'
assert 'rc3e_polished' not in str(_out),'refusing to overwrite historical evidence'
_out.parent.mkdir(parents=True,exist_ok=True);_out.write_text(json.dumps(report,ensure_ascii=False,indent=2))
print('A21 INTERACTION',report['PASS'],report['FAIL'],[(x['id'],x['details']) for x in cases if x['status']=='FAIL']);sys.exit(report['FAIL']!=0)
