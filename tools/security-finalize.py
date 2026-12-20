#!/usr/bin/env python3
"""Externalize public inline JavaScript without third-party Python packages.
Run only on a disposable public build. Never run on Apps Script HTML templates.
"""
from pathlib import Path
from html.parser import HTMLParser
import argparse,hashlib,json,re,os,html
p=argparse.ArgumentParser();p.add_argument('directory',type=Path);args=p.parse_args();root=args.directory.resolve()
if not (root/'index.html').is_file():raise SystemExit('Missing public index.html')
out=root/'assets/js/generated';out.mkdir(parents=True,exist_ok=True)
count=0;event_count=0
# A19: global event IDs must not depend on filesystem enumeration order.
# Relative POSIX paths are stable across roots, creation order and OS separators.
for page in sorted(root.rglob('*.html'), key=lambda p: p.relative_to(root).as_posix()):
 text=page.read_text(encoding='utf-8');handlers=[]
 def external(m):
  global count
  attrs,code=m.group(1),m.group(2)
  if re.search(r'\bsrc\s*=',attrs,re.I):return m.group(0)
  t=re.search(r'\btype\s*=\s*[\"\x27]([^\"\x27]+)',attrs,re.I)
  if t and t.group(1).lower() not in {'text/javascript','application/javascript','module'}:return m.group(0)
  if not code.strip():return m.group(0)
  name='inline-'+hashlib.sha256(code.encode()).hexdigest()[:20]+'.js';(out/name).write_text(code,encoding='utf-8');count+=1
  src=os.path.relpath(out/name,page.parent).replace('\\','/')
  return '<script'+attrs+' src="'+html.escape(src,quote=True)+'"></script>'
 text=re.sub(r'<script\b([^>]*)>([\s\S]*?)</script\s*>',external,text,flags=re.I)
 class HandlerParser(HTMLParser):
  def __init__(self,s):
   super().__init__(convert_charrefs=False);self.s=s;self.patches=[];self.offsets=[0]
   for m in re.finditer('\n',s):self.offsets.append(m.end())
  def handle_starttag(self,tag,attrs):
   global event_count
   raw=self.get_starttag_text();new=raw
   for name,value in attrs:
    if not name.lower().startswith('on') or len(name)<3:continue
    event=name[2:].lower();ident='e'+str(event_count);event_count+=1
    pattern=r'\s+'+re.escape(name)+r'\s*=\s*(?:"[^"]*"|\x27[^\x27]*\x27|[^\s>]+)'
    new,n=re.subn(pattern,' data-ct-'+event+'="'+ident+'"',new,count=1,flags=re.I)
    if n:
     handlers.append("document.querySelectorAll('[data-ct-%s=\"%s\"]').forEach(el=>el.addEventListener(%s,function(event){const result=(function(event){%s\n}).call(this,event);if(result===false)event.preventDefault();}));"%(event,ident,json.dumps(event),value or ''))
   if new!=raw:
    line,col=self.getpos();a=self.offsets[line-1]+col;self.patches.append((a,a+len(raw),new))
  handle_startendtag=handle_starttag
 parser=HandlerParser(text);parser.feed(text)
 for a,b,s in reversed(parser.patches):text=text[:a]+s+text[b:]
 if handlers:
  code="'use strict';\n"+'\n'.join(handlers);name='events-'+hashlib.sha256(code.encode()).hexdigest()[:20]+'.js';(out/name).write_text(code,encoding='utf-8')
  tag='<script src="'+html.escape(os.path.relpath(out/name,page.parent).replace('\\','/'),quote=True)+'"></script>'
  text=text.replace('</body>',tag+'\n</body>') if '</body>' in text else text+tag
 page.write_text(text,encoding='utf-8')
headers=root/'_headers';s=headers.read_text() if headers.exists() else '/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: no-referrer\n'
if 'Content-Security-Policy:' in s:s=re.sub(r"(script-src[^;\n]*?)\s+'unsafe-inline'",r'\1',s)
else:s+="  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; frame-src https://script.google.com https://script.googleusercontent.com; connect-src 'self' https://script.google.com https://script.googleusercontent.com; object-src 'none'; base-uri 'self'\n"
headers.write_text(s)
print(json.dumps({'externalized_scripts':count,'externalized_event_handlers':event_count,'script_unsafe_inline':bool(re.search(r"script-src[^;\n]*'unsafe-inline'",s))}))
