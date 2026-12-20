#!/usr/bin/env python3
"""Technical SEO & internal-link scan of built public website. No external live SEO assertions."""
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit,unquote
import json,re,collections,sys
R=Path(__file__).resolve().parents[1];P=R/'ban-dang';E=R/'evidence/rc3e_polished/seo';E.mkdir(parents=True,exist_ok=True)
checks=[];issues=[]
def ck(id,ok,details=None):
 checks.append({'id':id,'status':'PASS' if ok else 'FAIL','detail':details});
 if not ok:issues.append((id,details))
for f in sorted(P.rglob('*.html')):
 rel=f.relative_to(P).as_posix();content=f.read_text('utf8');s=BeautifulSoup(content,'html.parser');prefix=rel.replace('/','-')
 ck(prefix+'-title',bool(s.title and 10<len(s.title.text)<120),s.title.text if s.title else '')
 ck(prefix+'-meta',bool(s.select_one('meta[name=description][content]')))
 ck(prefix+'-h1',len(s.select('h1'))==1,len(s.select('h1')))
 ck(prefix+'-lang',s.html.get('lang')=='vi')
 ck(prefix+'-robots',bool(s.select_one('meta[name=robots][content="noindex,nofollow"]')))
 ck(prefix+'-canonical',not bool(s.select_one('link[rel=canonical]')))
 ck(prefix+'-og',bool(s.select_one('meta[property="og:title"]') and s.select_one('meta[property="og:description"]')))
 ck(prefix+'-alt',all(x.has_attr('alt') for x in s.select('img')))
 ck(prefix+'-structureddata',all(x.string and 'Offer' not in x.string and 'AggregateRating' not in x.string for x in s.select('script[type="application/ld+json"]')))
 for a in s.select('a[href]'):
  h=a.get('href','').strip();u=urlsplit(h)
  if not h or h.startswith(('javascript:','data:')):ck(prefix+'-unsafe-url-'+str(len(checks)),False,h);continue
  if u.scheme or u.netloc or h.startswith(('mailto:','tel:','#')):continue
  if u.path:
   d=(f.parent/unquote(u.path)).resolve()
   if not d.is_relative_to(P.resolve()) or not d.is_file():
    # Browser-route navigation to anchored JS-created content is not a file path.
    ck(prefix+'-broken-'+str(len(checks)),False,h)
# allowlist, domain, indexing
r=(P/'robots.txt').read_text();ck('robots-disallow',bool(re.search(r'(?mi)^disallow:\s*/\s*$',r)))
sm=(P/'sitemap.xml').read_text();ck('sitemap-no-invented-domain','<loc>' not in sm)
ck('commercial-flags-off','"commercialActivation": false' in (P/'assets/public-config.js').read_text())
ck('no-internal-html-public','integrations' not in [x.name for x in P.iterdir()] and not any(x.suffix in ('.gs','.cjs') for x in P.rglob('*') if x.is_file()))
report={'method':'Static SEO/internal links of generated Public; no Google Search Console/indexing or live robots fetch','pages':len(list(P.rglob('*.html'))),'PASS':sum(x['status']=='PASS' for x in checks),'FAIL':sum(x['status']=='FAIL' for x in checks),'issues':issues,'checks':checks}
(E/'SEO-AUDIT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('SEO',report['pages'],'PASS',report['PASS'],'FAIL',report['FAIL'],'issues',issues[:40]);sys.exit(bool(issues))
