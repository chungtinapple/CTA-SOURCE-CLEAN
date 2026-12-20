#!/usr/bin/env python3
"""A28 structural accessibility gate (NOT axe-core, NOT WCAG certification): heading-order, aria-allowed-attr(limited),
label-content-name, color-contrast on solid backgrounds, unnamed controls, landmarks, target size >=24px, focus indicator presence."""
import sys;from pathlib import Path;sys.path.insert(0,str(Path(__file__).parent))
from _ct_common import *
from playwright.sync_api import sync_playwright
S=R/'ban-dang';rep=Report('A28-accessibility-structural',outpath('evidence/rc3e_claude2/final/a28-accessibility-structural/RESULTS.json'))
src=(R/'evidence/rc3e_claude2/accessibility/a11y4.py').read_text(encoding='utf8');JS=src.split('JS=r"""')[1].split('"""')[0]
src2=(R/'evidence/rc3e_claude2/accessibility/a11y_ops.py').read_text(encoding='utf8');STAT=src2.split('STAT=r"""')[1].split('"""')[0]
srv,port=serve(S);pages=sorted(str(p.relative_to(S)) for p in S.rglob('*.html'))
with sync_playwright() as p:
    b=launch(p)
    for vw,(w,h) in {'m360':(360,800),'d1280':(1280,900)}.items():
        for pg in pages:
            c=b.new_context(viewport={'width':w,'height':h});pa=c.new_page();pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='networkidle');pa.wait_for_timeout(300)
            pa.evaluate("document.querySelectorAll('#stale-price-warning').forEach(e=>e.style.display='block')")
            r=pa.evaluate(JS);o=pa.evaluate(STAT)
            for k in ['heading','aria','label','contrast']:rep.check(f'A11Y-{k.upper()}-{vw}-{pg}',not r[k],r[k][:3])
            rep.check(f'A11Y-FIELD-NAMES-{vw}-{pg}',not o['noName'],o['noName'])
            rep.check(f'A11Y-LANDMARK-H1-{vw}-{pg}',o['mainCount']==1 and o['h1']==1 and bool(o['lang']),(o['mainCount'],o['h1'],o['lang']))
            rep.check(f'A11Y-TARGET24-{vw}-{pg}',not o['small24'],o['small24'][:3])
            rep.check(f'A11Y-NO-OVERFLOW-{vw}-{pg}',not o['overflowX'],o['overflowX'])
            seen=set();bad=[]
            for _ in range(60):
                pa.keyboard.press('Tab');i=pa.evaluate("()=>{const e=document.activeElement;if(!e||e==document.body)return null;const cs=getComputedStyle(e);return {k:e.tagName+(e.id?'#'+e.id:'')+(typeof e.className=='string'?'.'+e.className.split(' ')[0]:''),ok:(cs.outlineStyle!='none'&&parseFloat(cs.outlineWidth)>0)||cs.boxShadow!='none'}}")
                if not i or i['k'] in seen:break
                seen.add(i['k']);bad+= [] if i['ok'] else [i['k']]
            rep.check(f'A11Y-FOCUS-INDICATOR-{vw}-{pg}',not bad,bad);c.close()
    b.close()
rep.notrun('A11Y-AXE-CORE','axe-core unavailable offline; this gate is a custom approximation');rep.notrun('A11Y-SCREEN-READER','no assistive-technology testing performed')
sys.exit(rep.save())
