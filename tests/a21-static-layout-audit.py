#!/usr/bin/env python3
"""Supplement A21 fast static Chromium CSS geometry audit (no scripts, no images)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import json,re,time,sys
R=Path(__file__).resolve().parents[1];P=R/'ban-dang';O=R/'evidence/rc3e_polished/a21';O.mkdir(parents=True,exist_ok=True)
widths=[320,360,375,390,414,430,768,1024,1280,1440,1920]
files=sorted(x for x in P.rglob('*.html'));checks=[]
htmls={}
for path in files:
 s=BeautifulSoup(path.read_text(encoding='utf8'),'html.parser')
 for tag in list(s.select('script,source,picture source')):tag.decompose()
 for img in s.select('img'):img['src']='data:image/gif;base64,R0lGODlhAQABAAD/ACwAAAAAAQABAAACADs='
 for link in s.select('link[rel=stylesheet]'):
  href=(link.get('href') or '').split('?')[0]
  cssfile=(path.parent/href).resolve()
  if not cssfile.is_relative_to(P.resolve()) or not cssfile.is_file():continue
  st=s.new_tag('style');st.string=cssfile.read_text('utf8');link.replace_with(st)
 htmls[path.relative_to(P).as_posix()]=str(s)
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 pg=b.new_page(device_scale_factor=1)
 pg.route('**/*',lambda r:r.abort())
 for w in widths:
  pg.set_viewport_size({'width':w,'height':900})
  for name,s in htmls.items():
   try:
    pg.set_content(s,wait_until='domcontentloaded',timeout=6000)
    x=pg.evaluate('''()=>{const es=[...document.querySelectorAll('.ct-header-row,.store-header-inner,.e-header-actions a,.header-search-box,.store-search,.ct-header-search-input,.store-search input')];return {body:document.body.scrollWidth,html:document.documentElement.scrollWidth,rects:es.map(e=>{let r=e.getBoundingClientRect();return {selector:e.className||e.tagName,left:r.left,right:r.right,width:r.width,height:r.height,display:getComputedStyle(e).display}})}}''')
    issue=[]
    if x['body']>w+1:issue.append('body overflow '+str(x['body']))
    if x['html']>w+1:issue.append('html overflow '+str(x['html']))
    if w<768:
     for e in x['rects']:
      if e['display']=='none' or e['width']<=0:continue
      if e['selector'] in ('header-search-box live-search-wrap','store-search','ct-header-search-input') and e['right']>w+1:issue.append('header clipped')
    checks.append({'id':'A21-STATIC-'+name+'-'+str(w),'status':'PASS' if not issue else 'FAIL','body':x['body'],'html':x['html'],'issues':issue})
   except Exception as ex:
    checks.append({'id':'A21-STATIC-'+name+'-'+str(w),'status':'FAIL','issues':[repr(ex)[:160]]})
  print(w,'PASS',sum(t['status']=='PASS' for t in checks),'FAIL',sum(t['status']=='FAIL' for t in checks),flush=True)
 pg.close();b.close()
result={'method':'Chromium CSS-rendered actual built HTML, all local CSS inlined; JavaScript and network images disabled; supplementary static layout only','widths':widths,'pages':len(files),'PASS':sum(x['status']=='PASS' for x in checks),'FAIL':sum(x['status']=='FAIL' for x in checks),'checks':checks}
(O/'A21-STATIC-ALL-PAGES.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(result['PASS'],result['FAIL'],'FAILS',[(x['id'],x['issues']) for x in checks if x['status']=='FAIL'][:10]);sys.exit(result['FAIL']>0)
