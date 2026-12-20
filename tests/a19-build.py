"""A19: actual independent builds plus adversarial filesystem enumeration order.
Python stdlib; no live services. Includes BUILD-MANIFEST in all output comparisons.
"""
from pathlib import Path
import hashlib,json,re,shutil,subprocess,sys,tempfile,traceback
from html.parser import HTMLParser
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3e21/a19/current';E.mkdir(parents=True,exist_ok=True)
results=[];details={}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inv(d):return {p.relative_to(d).as_posix():sha(p) for p in sorted(d.rglob('*')) if p.is_file()}
def test(id,fn):
 try:
  value=fn();assert value is not False;results.append({'id':id,'status':'PASS','detail':value});print('PASS',id,flush=True)
 except Exception as ex:results.append({'id':id,'status':'FAIL','error':str(ex)});print('FAIL',id,ex,flush=True)
def need(v):assert v;return True
def cmd(args,cwd):
 p=subprocess.run(args,cwd=cwd,capture_output=True,text=True,timeout=90);assert p.returncode==0,p.stdout+p.stderr;return p.stdout+p.stderr
with tempfile.TemporaryDirectory(prefix='ct-a19-') as td:
 T=Path(td); files=[]
 for p in R.iterdir():
  if p.is_file():files.append(p)
 for d in ['assets','tools','images','may','quan-ly','integrations']:
  files.extend(p for p in (R/d).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
 files=sorted(set(files),key=lambda p:p.relative_to(R).as_posix()); builds=[]
 for label,seq in [('ascending',files),('descending',list(reversed(files)))]:
  d=T/label;d.mkdir()
  for p in seq:
   q=d/p.relative_to(R);q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
  log=cmd([sys.executable,'tools/dung-trang.py'],d)+cmd([sys.executable,'tools/build-rc2.py'],d)
  (E/(label+'.log')).write_text(log);builds.append(d/'ban-dang')
 a,b=map(inv,builds);diff=[k for k in sorted(a.keys()|b.keys()) if a.get(k)!=b.get(k)];details['independentBuilds']={'createdOrders':['ascending','descending'],'counts':[len(a),len(b)],'differences':diff,'filesA':a,'filesB':b}
 test('A19-01-independent-source-creation-orders',lambda:need(a==b))
 test('A19-02-build-manifest-included',lambda:need(a['BUILD-MANIFEST.json']==b['BUILD-MANIFEST.json']))
 test('A19-03-matches-current-public',lambda:need(a==inv(R/'ban-dang')))
 # The host filesystem may give the same rglob order regardless of insertion order.
 # Inject both permitted traversal orders to check the actual finalizer independently.
 injected=[]
 for reverse in [False,True]:
  d=T/('enum-'+str(reverse));d.mkdir()
  for n in ['index.html','iphone.html','dinh-gia.html','_headers']:(d/n).write_bytes((R/n).read_bytes())
  harness="""from pathlib import Path
import runpy,sys
original=Path.rglob
def enumeration(self,pattern,*a,**kw):
 v=list(original(self,pattern,*a,**kw))
 return iter(sorted(v,key=lambda p:p.relative_to(self).as_posix(),reverse=REVERSE)) if pattern=='*.html' else iter(v)
Path.rglob=enumeration
script,folder=sys.argv[1:3];sys.argv=[script,folder];runpy.run_path(script,run_name='__main__')
""".replace('REVERSE',str(reverse))
  cmd([sys.executable,'-c',harness,str(R/'tools/security-finalize.py'),str(d)],R);injected.append(inv(d))
 test('A19-04-forced-permitted-enumeration-orders',lambda:need(injected[0]==injected[1]))
 details['injectedEnumerationEqual']=injected[0]==injected[1]
 def manifest_check():
  m=json.loads((builds[0]/'BUILD-MANIFEST.json').read_text());return need(all(a[n]==h for n,h in m['files'].items()) and set(m['files'])==set(a)-{'BUILD-MANIFEST.json'})
 test('A19-05-manifest-content-verifies',manifest_check)
 def handler_check():
  class Events(HTMLParser):
   def __init__(self):super().__init__(convert_charrefs=True);self.events=[]
   def handle_starttag(self,tag,attrs):
    self.events.extend((k[2:].lower(),v or '') for k,v in attrs if k.lower().startswith('on') and len(k)>2)
  totals=[];expected_total=0;pages=0
  for sourcepage in sorted(builds[0].parent.rglob('*.html')):
   if 'ban-dang' in sourcepage.relative_to(builds[0].parent).parts or 'tools' in sourcepage.relative_to(builds[0].parent).parts:continue
   n=sourcepage.relative_to(builds[0].parent).as_posix()
   if not (builds[0]/n).is_file():continue
   parser=Events();parser.feed(sourcepage.read_text());expected_total+=len(parser.events);pages+=1
   text=(builds[0]/n).read_text();ids=re.findall(r'data-ct-(\w+)="([^"]+)"',text)
   paths=re.findall(r'<script[^>]+src="([^"]*events-[^"]+)"',text)
   code='\n'.join(((builds[0]/n).parent/p).read_text() for p in paths)
   assert len(ids)==len(parser.events),(n,ids,parser.events)
   for (event,id),(original_event,original_code) in zip(ids,parser.events):
    assert event==original_event and '[data-ct-%s="%s"]'%(event,id) in code and original_code in code
   assert not re.search(r'\son(?:error|load|click)\s*=',text,re.I)
   totals.extend(ids)
  assert pages>=56 and expected_total>0, (pages,expected_total)
  assert len(totals)==expected_total
  return {'handlersPreserved':len(totals),'pages':pages,'ids':totals}
 test('A19-06-handlers-preserved-associated-to-page',handler_check)
 def csp():
  text=(builds[0]/'_headers').read_text();m=re.search(r'script-src\s+([^;\n]+)',text);assert m and "'unsafe-inline'" not in m.group(1);return m.group(0)
 test('A19-07-script-csp-still-hardened',csp)
 def repeat():
  prior=inv(builds[0]); cmd([sys.executable,'tools/build-rc2.py'],builds[0].parent); return need(prior==inv(builds[0]))
 test('A19-08-repeat-build-identical',repeat)
report={'suite':'a19-build','tests':results,'passed':sum(t['status']=='PASS' for t in results),'failed':sum(t['status']=='FAIL' for t in results),'details':details,'liveVerified':False}
(E/'RESULTS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');sys.exit(bool(report['failed']))
