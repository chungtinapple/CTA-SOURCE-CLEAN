import sys,json,http.server,threading,functools,pathlib
from playwright.sync_api import sync_playwright
root=pathlib.Path(sys.argv[1]).resolve();out=sys.argv[2]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(root)));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
pages=sorted(str(p.relative_to(root)) for p in root.rglob('*.html'))
STAT=r"""()=>{const vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return c.visibility!='hidden'&&c.display!='none'&&r.width>0&&r.height>0};
const sel=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.classList[0]?'.'+e.classList[0]:'');
const o={noName:[],small24:[],small44:0,interactive:0,mainCount:document.querySelectorAll('main,[role=main]').length,h1:document.querySelectorAll('h1').length,overflowX:document.documentElement.scrollWidth>document.documentElement.clientWidth+1,lang:document.documentElement.lang,skip:!!document.querySelector('a.skip,a[href="#content"]')};
document.querySelectorAll('input:not([type=hidden]),select,textarea').forEach(e=>{if(!vis(e))return;const id=e.id;const has=e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||e.title||(id&&document.querySelector('label[for="'+CSS.escape(id)+'"]'))||e.closest('label');if(!has)o.noName.push(sel(e))});
document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[tabindex="0"]').forEach(e=>{if(!vis(e)||e.closest('.skip')||e.classList.contains('skip'))return;if(e.tagName=='A'&&e.closest('p,li,small')&&getComputedStyle(e).display=='inline')return;o.interactive++;const r=e.getBoundingClientRect();if(r.width<24||r.height<24)o.small24.push(sel(e)+' '+Math.round(r.width)+'x'+Math.round(r.height));if(r.width<44||r.height<44)o.small44++});
return o}"""
R={'port':port,'pages':{}, 'focus':{}, 'overflow':{}}
with sync_playwright() as p:
    b=p.chromium.launch()
    for vw,(w,h) in {'m360':(360,800),'d1280':(1280,900)}.items():
        for pg in pages:
            c=b.new_context(viewport={'width':w,'height':h});pa=c.new_page();pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='networkidle');pa.wait_for_timeout(300)
            R['pages'][f'{vw}:{pg}']=pa.evaluate(STAT)
            # keyboard walk (max 70 stops): visible focus indicator
            bad=[];seen=set();stops=0
            for _ in range(70):
                pa.keyboard.press('Tab')
                info=pa.evaluate("""()=>{const e=document.activeElement;if(!e||e==document.body)return null;const cs=getComputedStyle(e);const r=e.getBoundingClientRect();return {k:e.tagName+(e.id?'#'+e.id:'')+'.'+(e.className&&e.className.baseVal===undefined?String(e.className).split(' ')[0]:''),ol:cs.outlineStyle!='none'&&parseFloat(cs.outlineWidth)>0,sh:cs.boxShadow!='none',bg:cs.backgroundColor,w:r.width,h:r.height,inview:r.bottom>0&&r.top<innerHeight}}""")
                if not info: break
                if info['k'] in seen: break
                seen.add(info['k']);stops+=1
                if not(info['ol'] or info['sh']): bad.append(info['k'])
            R['focus'][f'{vw}:{pg}']={'stops':stops,'noIndicator':bad}
            c.close()
    # overflow across viewports on key pages
    for w in [320,360,390,480,768,1024,1280,1440,1920]:
        for pg in ['index.html','iphone.html','gio-hang.html','thu-cu-doi-moi.html','may/up_15pm_256.html','thanh-toan.html','tra-cuu.html']:
            c=b.new_context(viewport={'width':w,'height':800});pa=c.new_page();pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='networkidle')
            R['overflow'][f'{w}:{pg}']=pa.evaluate("()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth,getComputedStyle(document.body).overflowX,getComputedStyle(document.documentElement).overflowX]");c.close()
    b.close()
json.dump(R,open(out,'w'),ensure_ascii=False,indent=1)
P=R['pages'];print('pages',len(P))
print('unnamed fields',sum(len(v['noName']) for v in P.values()),'| targets<24px',sum(len(v['small24']) for v in P.values()),'| targets<44px',sum(v['small44'] for v in P.values()),'of',sum(v['interactive'] for v in P.values()))
print('main!=1:',[k for k,v in P.items() if v['mainCount']!=1][:5],'| h1!=1:',[k for k,v in P.items() if v['h1']!=1][:5],'| overflowX:',[k for k,v in P.items() if v['overflowX']][:5],'| no lang:',[k for k,v in P.items() if not v['lang']][:3])
print('focus no indicator:',{k:v['noIndicator'] for k,v in R['focus'].items() if v['noIndicator']})
print('overflow hits:',{k:v for k,v in R['overflow'].items() if v[0]>v[1]+1}, '| overflow-x hidden on body/html:',sorted({(v[2],v[3]) for v in R['overflow'].values()}))
