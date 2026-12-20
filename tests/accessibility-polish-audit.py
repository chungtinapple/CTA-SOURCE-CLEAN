#!/usr/bin/env python3
"""Conservative static accessibility diagnostics. Not a WCAG certification."""
from pathlib import Path
from bs4 import BeautifulSoup
import json,collections,re,sys
R=Path(__file__).resolve().parents[1];P=R/'ban-dang';O=R/'evidence/rc3e_polished/a11y';O.mkdir(parents=True,exist_ok=True)
cases=[]
def ck(id,ok,detail=''):
 cases.append({'id':id,'status':'PASS' if ok else 'FAIL','detail':str(detail)[:220]})
for p in sorted(P.rglob('*.html')):
 rel=p.relative_to(P).as_posix();s=BeautifulSoup(p.read_text('utf8'),'html.parser');c='A11Y-'+rel.replace('/','-')+'-'
 ck(c+'lang',s.html.get('lang')=='vi')
 ck(c+'skip',any(a.get('href','').startswith('#') and s.select_one(a.get('href')) for a in s.select('a.skip[href],a.ct-skip[href]')))
 ck(c+'main',len(s.select('main'))==1)
 ck(c+'heading',len(s.select('h1'))==1)
 ck(c+'images-alt',all(x.has_attr('alt') for x in s.select('img')))
 ck(c+'controls-names',all(x.get('aria-label') or x.get('aria-labelledby') or x.get('title') or (x.get('id') and s.select_one('label[for="'+x.get('id')+'"]')) or x.get('type') in ('submit','button','hidden','reset') or x.find_parent('label') for x in s.select('input,select,textarea') if not x.get('aria-hidden')=='true' and x.get('type')!='hidden'))
 ck(c+'link-name',all(x.get('aria-label') or x.get('aria-labelledby') or x.get_text(strip=True) or x.select_one('img[alt]') for x in s.select('a[href]')))
 ids=[x.get('id') for x in s.select('[id]')];dups=[k for k,n in collections.Counter(ids).items() if n>1]
 ck(c+'unique-ids',not dups,dups)
 ck(c+'viewport',bool(s.select_one('meta[name="viewport"]')))
 ck(c+'accessibility-css',bool(s.select_one('link[href*="e5-accessibility.css"]')))
 ck(c+'reduced-motion-source','prefers-reduced-motion' in (P/'assets/e5-accessibility.css').read_text())
 ck(c+'focus-style-source',':focus-visible' in (P/'assets/e5-accessibility.css').read_text())
report={'scope':'Static semantics and presence of focus/contrast stylesheet; no real Assistive Technology, Safari VoiceOver, zoom 200%, modal keyboard-trap certification','pages':len(list(P.rglob('*.html'))),'PASS':sum(x['status']=='PASS' for x in cases),'FAIL':sum(x['status']=='FAIL' for x in cases),'cases':cases,'issues':[(x['id'],x['detail']) for x in cases if x['status']=='FAIL']}
(O/'A11Y-AUDIT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('A11Y',report['pages'],report['PASS'],report['FAIL'],report['issues'][:25]);sys.exit(report['FAIL']>0)
