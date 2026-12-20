"""Contrast for text over images/gradients (the nodes skipped by a11y4.py). Hides all text, screenshots real rendered background,
measures worst-case contrast of the text colour vs sampled pixels (p2 worst, ignoring 2% outliers). Large text threshold 3:1 else 4.5:1.
Samples the content box only (padding/border excluded). Limits: static render only (no hover/animation states), DPR1, text-shadow ignored, opacity folded into fg alpha."""
import sys,json,io,pathlib,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
sys.path.insert(0,'../perf');from pserver import serve
root=pathlib.Path(sys.argv[1]);out=sys.argv[2];port=serve(root)
pages=sorted(str(p.relative_to(root)) for p in root.rglob('*.html'))
FIND=r"""()=>{const vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return c.visibility!='hidden'&&c.display!='none'&&r.width>0&&r.height>0};
const sel=e=>{const p=[];while(e&&e.nodeType==1&&p.length<4){let s=e.tagName.toLowerCase();if(e.id){p.unshift(s+'#'+e.id);break}if(e.classList.length)s+='.'+e.classList[0];p.unshift(s);e=e.parentElement}return p.join('>')};
const bgOf=e=>{let x=e;while(x&&x.nodeType==1){const cs=getComputedStyle(x);if(cs.backgroundImage!='none')return true;const m=cs.backgroundColor.match(/rgba?\(([^)]+)\)/);if(m){const p=m[1].split(/[ ,\/]+/).map(Number);if((p.length<4||p[3]==1)&&p[3]!==0)return false}x=x.parentElement}return false};
const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;const seen=new Set();
while(n=w.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;if(seen.has(e))continue;seen.add(e);if(!vis(e)||e.closest('[aria-hidden=true],script,style,noscript,[disabled]'))continue;const dt=e.closest('details:not([open])');if(dt&&!e.closest('summary'))continue;
 // image-backed: any ancestor with background-image, or sits over an <img>/picture sibling stack (check via elementsFromPoint)
 let over=bgOf(e);const r=e.getBoundingClientRect();if(!over){const pts=document.elementsFromPoint(r.left+r.width/2,r.top+Math.min(r.height/2,5));over=false;for(const q of pts){const m=getComputedStyle(q).backgroundColor.match(/rgba?\(([^)]+)\)/);if(m){const v=m[1].split(/[ ,\/]+/).map(Number);if((v.length<4||v[3]==1)&&q!==document.documentElement&&q!==document.body){break}}if(q.tagName=='IMG'||q.tagName=='VIDEO'||q.tagName=='CANVAS'||q.tagName=='SVG'){over=true;break}}}
 if(!over)continue;const cs=getComputedStyle(e);let o=1,x=e;while(x&&x.nodeType==1){o*=+getComputedStyle(x).opacity;x=x.parentElement}
 const px=parseFloat(cs.fontSize),bold=+cs.fontWeight>=700;out.push({sel:sel(e),text:e.textContent.trim().slice(0,40),color:cs.color,op:o,large:px>=24||(bold&&px>=18.66),x:r.left+scrollX+parseFloat(cs.paddingLeft)+parseFloat(cs.borderLeftWidth),y:r.top+scrollY+parseFloat(cs.paddingTop)+parseFloat(cs.borderTopWidth),w:r.width-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)-parseFloat(cs.borderLeftWidth)-parseFloat(cs.borderRightWidth),h:r.height-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom)-parseFloat(cs.borderTopWidth)-parseFloat(cs.borderBottomWidth)})}
return out}"""
def lum(a):
    a=a/255.0;a=np.where(a<=0.03928,a/12.92,((a+0.055)/1.055)**2.4);return 0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
R={'method':__doc__,'items':[]}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for vw,(w,h) in {'m360':(360,800),'d1280':(1280,900)}.items():
        for pg in pages:
            c=b.new_context(viewport={'width':w,'height':h});pa=c.new_page();pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='networkidle');pa.wait_for_timeout(500)
            pa.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')");pa.wait_for_timeout(700)
            items=pa.evaluate(FIND)
            if not items:c.close();continue
            H=pa.evaluate('document.documentElement.scrollHeight')
            pa.add_style_tag(content='*{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important}');pa.wait_for_timeout(200)
            if H>16000: 
                for it in items:R['items'].append({**it,'page':pg,'vp':vw,'status':'NOT_RUN','why':'page taller than 16000px'});
                c.close();continue
            im=np.array(Image.open(io.BytesIO(pa.screenshot(full_page=True))).convert('RGB')).astype(float)
            for it in items:
                import re
                m=re.findall(r'[\d.]+',it['color']);fg=np.array([float(v) for v in m[:3]]);fa=(float(m[3]) if len(m)>3 else 1.0)*it['op']
                x0,y0=int(max(0,it['x'])),int(max(0,it['y']));x1,y1=int(min(im.shape[1],it['x']+it['w'])),int(min(im.shape[0],it['y']+it['h']))
                if x1<=x0 or y1<=y0: R['items'].append({**it,'page':pg,'vp':vw,'status':'NOT_RUN','why':'empty crop'});continue
                crop=im[y0:y1,x0:x1].reshape(-1,3);fgc=fg*fa+crop*(1-fa)
                Lf=lum(fgc);Lb=lum(crop);ratio=(np.maximum(Lf,Lb)+.05)/(np.minimum(Lf,Lb)+.05)
                worst=float(np.percentile(ratio,2));need=3.0 if it['large'] else 4.5
                R['items'].append({'page':pg,'vp':vw,'sel':it['sel'],'text':it['text'],'ratio_p2':round(worst,2),'ratio_min':round(float(ratio.min()),2),'need':need,'status':'PASS' if worst>=need else 'FAIL'})
            c.close()
    b.close()
s={k:sum(1 for i in R['items'] if i['status']==k) for k in ['PASS','FAIL','NOT_RUN']};R['summary']=s
json.dump(R,open(out,'w'),ensure_ascii=False,indent=1);print(s)
import collections
f=collections.Counter((i['sel'],i['text'][:25],i['ratio_p2'],i['need']) for i in R['items'] if i['status']=='FAIL')
for k,v in f.most_common(25):print(v,k)
