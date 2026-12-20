"""CT custom 4-rule structural audit (NOT axe-core). Rules approximated: heading-order, aria-allowed-attr(limited),
label-content-name-mismatch, color-contrast (solid backgrounds; skips text over images/gradients -> reported as 'skipped')."""
import sys,json,http.server,threading,functools,pathlib
from playwright.sync_api import sync_playwright
root=pathlib.Path(sys.argv[1]);out=sys.argv[2]
JS=r"""
() => {
const res={heading:[],aria:[],label:[],contrast:[],skipped:0};
const sel=e=>{const p=[];while(e&&e.nodeType==1&&p.length<5){let s=e.tagName.toLowerCase();if(e.id){p.unshift(s+'#'+e.id);break}if(e.classList.length)s+='.'+e.classList[0];p.unshift(s);e=e.parentElement}return p.join(' > ')};
const vis=e=>{const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return cs.visibility!='hidden'&&cs.display!='none'&&r.width>0&&r.height>0};
// heading-order
let prev=0;document.querySelectorAll('h1,h2,h3,h4,h5,h6,[role=heading]').forEach(h=>{if(!vis(h))return;const l=h.getAttribute('aria-level')?+h.getAttribute('aria-level'):(h.tagName[1]?+h.tagName[1]:2);if(prev&&l>prev+1)res.heading.push({sel:sel(h),level:l,prev});prev=l});
// aria-allowed-attr (limited): attrs by implicit role
const widgetAttrs=['aria-expanded','aria-haspopup','aria-controls','aria-autocomplete','aria-activedescendant','aria-owns'];
document.querySelectorAll('input,textarea,select').forEach(i=>{if(!vis(i)&&i.type!='hidden')return;const role=i.getAttribute('role');const t=(i.type||'text');
 ['aria-expanded'].forEach(a=>{if(i.hasAttribute(a)&&!['combobox'].includes(role)&&!(t=='checkbox'&&false))res.aria.push({sel:sel(i),attr:a,role:role||'implicit-'+t})});
 if(i.hasAttribute('aria-autocomplete')&&!role&&!['text','search','email','tel','url'].includes(t)) res.aria.push({sel:sel(i),attr:'aria-autocomplete',role:t})});
document.querySelectorAll('a[href]:not([role]),div:not([role]),span:not([role]),p:not([role])').forEach(e=>{['aria-expanded','aria-pressed','aria-checked','aria-selected'].forEach(a=>{if(e.hasAttribute(a))res.aria.push({sel:sel(e),attr:a,role:'none('+e.tagName.toLowerCase()+')'})})});
// label-content-name-mismatch
const norm=s=>s.replace(/\s+/g,' ').trim().toLowerCase().replace(/[^\p{L}\p{N} ]/gu,'').trim();
document.querySelectorAll('a[aria-label],button[aria-label],[role=button][aria-label],[role=link][aria-label]').forEach(e=>{if(!vis(e))return;
 let txt='';const w=document.createTreeWalker(e,NodeFilter.SHOW_ALL);let n;while(n=w.nextNode()){if(n.nodeType==3){const p=n.parentElement;if(p.closest('[aria-hidden=true]'))continue;const cs=getComputedStyle(p);if(cs.display=='none'||cs.visibility=='hidden')continue;txt+=' '+n.textContent}else if(n.nodeType==1&&n.tagName=='IMG'&&n.alt&&vis(n)&&!n.closest('[aria-hidden=true]'))txt+=' '+n.alt}
 const v=norm(txt),l=norm(e.getAttribute('aria-label'));if(v&&!l.includes(v))res.label.push({sel:sel(e),label:e.getAttribute('aria-label'),visible:txt.trim().replace(/\s+/g,' ')})});
// color-contrast
const parse=c=>{const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}};
const blend=(f,b)=>({r:f.r*f.a+b.r*(1-f.a),g:f.g*f.a+b.g*(1-f.a),b:f.b*f.a+b.b*(1-f.a),a:1});
const lum=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c.r)+.7152*f(c.g)+.0722*f(c.b)};
const bgOf=e=>{const chain=[];let x=e;while(x&&x.nodeType==1){const cs=getComputedStyle(x);if(cs.backgroundImage!='none')return null;const c=parse(cs.backgroundColor);if(c&&c.a>0)chain.unshift(c);if(c&&c.a==1)break;x=x.parentElement}
 let b={r:255,g:255,b:255,a:1};chain.forEach(c=>b=blend(c,b));return b};
const w2=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n2;const seen=new Set();
while(n2=w2.nextNode()){if(!n2.textContent.trim())continue;const e=n2.parentElement;if(seen.has(e))continue;seen.add(e);if(!vis(e)||e.closest('[aria-hidden=true],script,style,noscript'))continue;if(e.closest('[disabled]'))continue;
 const cs=getComputedStyle(e);const bg=bgOf(e);if(!bg){res.skipped++;continue}const fg0=parse(cs.color);if(!fg0)continue;const op=(()=>{let o=1,x=e;while(x&&x.nodeType==1){o*=+getComputedStyle(x).opacity;x=x.parentElement}return o})();
 const fg=blend({...fg0,a:fg0.a*op},bg);const L1=lum(fg),L2=lum(bg);const ratio=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
 const px=parseFloat(cs.fontSize),bold=+cs.fontWeight>=700;const large=px>=24||(bold&&px>=18.66);const need=large?3:4.5;
 if(ratio<need)res.contrast.push({sel:sel(e),ratio:+ratio.toFixed(2),need,fg:`rgb(${fg.r|0},${fg.g|0},${fg.b|0})`,bg:`rgb(${bg.r|0},${bg.g|0},${bg.b|0})`,text:e.textContent.trim().slice(0,40)})}
return res}
"""
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):pass
H=functools.partial(Q,directory=str(root));srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
pages=sorted(str(p.relative_to(root)) for p in root.rglob('*.html'))
R={'port':port,'pages':len(pages),'results':{}}
with sync_playwright() as p:
    b=p.chromium.launch()
    for vw,(w,h) in {'mobile360':(360,800),'desktop1280':(1280,900)}.items():
        for pg in pages:
            ctx=b.new_context(viewport={'width':w,'height':h});page=ctx.new_page()
            page.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='networkidle');page.wait_for_timeout(400)
            if len(sys.argv)>3 and sys.argv[3]=='force-state':
                page.evaluate("document.querySelectorAll('#stale-price-warning').forEach(e=>e.style.display='block')")
            r=page.evaluate(JS);R['results'][f'{vw}:{pg}']=r;ctx.close()
    b.close()
tot={k:sum(len(v[k]) for v in R['results'].values()) for k in ['heading','aria','label','contrast']}
R['totals']=tot;json.dump(R,open(out,'w'),ensure_ascii=False,indent=1);print(len(pages),'pages x2 viewports',tot)
