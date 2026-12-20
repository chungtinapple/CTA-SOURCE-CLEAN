#!/usr/bin/env python3
"""A29 contrast of text over images/gradients: hide text, screenshot real background, worst-case (p2) pixel contrast of text colour.
Content box only; closed <details> excluded; static render (no hover/animation). Not a WCAG certification."""
import sys,io,re;from pathlib import Path;sys.path.insert(0,str(Path(__file__).parent))
from _ct_common import *
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
S=R/'ban-dang';rep=Report('A29-image-bg-contrast',outpath('evidence/rc3e_claude2/final/a29-image-bg-contrast/RESULTS.json'))
FIND=(R/'evidence/rc3e_claude2/accessibility/contrast_bg.py').read_text(encoding='utf8').split('FIND=r"""')[1].split('"""')[0]
def lum(a):
    a=a/255.0;a=np.where(a<=0.03928,a/12.92,((a+0.055)/1.055)**2.4);return 0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
srv,port=serve(S);pages=sorted(str(p.relative_to(S)) for p in S.rglob('*.html'));n=0;SC={'pageViewportCombos':0,'combosWithNoImageBackedText':0,'combosTooTall':0,'elementsEvaluated':0}
with sync_playwright() as p:
    b=launch(p)
    for vw,(w,h) in {'m360':(360,800),'d1280':(1280,900)}.items():
        for pg in pages:
            c=b.new_context(viewport={'width':w,'height':h});pa=c.new_page();pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='networkidle');pa.wait_for_timeout(500)
            pa.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')");pa.wait_for_timeout(700)
            items=pa.evaluate(FIND);SC['pageViewportCombos']+=1
            if not items:SC['combosWithNoImageBackedText']+=1;c.close();continue
            if pa.evaluate('document.documentElement.scrollHeight')>16000:rep.notrun(f'IMGBG-{vw}-{pg}','page taller than 16000px');SC['combosTooTall']+=1;c.close();continue
            pa.add_style_tag(content='*{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important}');pa.wait_for_timeout(200)
            im=np.array(Image.open(io.BytesIO(pa.screenshot(full_page=True))).convert('RGB')).astype(float)
            for k,it in enumerate(items):
                m=re.findall(r'[\d.]+',it['color']);fg=np.array([float(v) for v in m[:3]]);fa=(float(m[3]) if len(m)>3 else 1.0)*it['op']
                x0,y0=int(max(0,it['x'])),int(max(0,it['y']));x1,y1=int(min(im.shape[1],it['x']+it['w'])),int(min(im.shape[0],it['y']+it['h']))
                if x1<=x0 or y1<=y0:rep.notrun(f'IMGBG-{vw}-{pg}-{k}','empty crop');continue
                crop=im[y0:y1,x0:x1].reshape(-1,3);fgc=fg*fa+crop*(1-fa);Lf,Lb=lum(fgc),lum(crop);ratio=(np.maximum(Lf,Lb)+.05)/(np.minimum(Lf,Lb)+.05)
                need=3.0 if it['large'] else 4.5;worst=float(np.percentile(ratio,2));n+=1;SC['elementsEvaluated']+=1
                rep.check(f'IMGBG-{vw}-{pg}-{k}-{it["sel"][-40:]}',worst>=need,{'p2':round(worst,2),'need':need,'text':it['text']})
            c.close()
    b.close()
rep.check('IMGBG-COVERAGE-NONEMPTY',n>0,n)
rep.check('IMGBG-SCOPE-SUMMARY',SC['pageViewportCombos']==2*len(pages) and SC['elementsEvaluated']==n,dict(SC,pages=len(pages),method='p2 = 2nd percentile of per-pixel contrast over the element content box (98% of pixels >= value); NOT absolute minimum; not axe-core; not WCAG certification'))
sys.exit(rep.save())
