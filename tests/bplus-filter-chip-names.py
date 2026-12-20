#!/usr/bin/env python3
"""Actual Chromium DOM rendering of implemented public files with in-memory assets.
NOT native HTTP/CSP, sessionStorage or service integration acceptance.
No browser policy overrides. fetch is a strict local fixture for products.json;
currentScript.src in inlined scripts receives a logical source URL for URL parsing.
"""
from pathlib import Path
import argparse,base64,hashlib,importlib.util,json,mimetypes,re,time,sys,traceback
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];P=R/"ban-dang"
sys.path.insert(0,str(R/"tests"))
from a25_font_predicates import dong_is_inter_not_playfair
ap=argparse.ArgumentParser();ap.add_argument("--out",required=True,type=Path);ap.add_argument("--quick",action="store_true");a=ap.parse_args()
if a.out.exists():raise SystemExit("Refuse to overwrite a prior run")
a.out.mkdir(parents=True);(a.out/"screenshots").mkdir()
spec=importlib.util.spec_from_file_location("rr",R/"tests/run-release.py");rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
fp=rr.fingerprint(rr.source_files());cases=[];shots=[];resources={};errors=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def uri(p):
 p=p.resolve()
 if not p.is_relative_to(P):raise ValueError("Outside public: "+str(p))
 if p not in resources:
  resources[p]="data:"+(mimetypes.guess_type(p.name)[0] or "application/octet-stream")+";base64,"+base64.b64encode(p.read_bytes()).decode()
 return resources[p]
def local(path,base):
 return (base/path.split("?")[0].split("#")[0]).resolve()
def document(rel,negative=None):
 path=P/rel;soup=BeautifulSoup(path.read_text(),"html.parser");scripts=[]
 for link in list(soup.select('link[rel="stylesheet"]')):
  f=local(link["href"],path.parent)
  css=f.read_text()
  def rewrite(m):
   u=m[1].strip("'\" ")
   if u.startswith(("data:","http:","https:","#")):return m[0]
   return 'url("'+uri(local(u,f.parent))+'")'
  css=re.sub(r"url\(([^)]+)\)",rewrite,css)
  tag=soup.new_tag("style");tag.string=css;link.replace_with(tag)
 for link in list(soup.select('link[rel="preload"],link[rel="icon"]')):link.decompose()
 for image in soup.select("img[src]"):
  u=image["src"]
  if not u.startswith(("data:","http:","https:")):image["src"]=uri(local(u,path.parent))
 for tag in soup.select("[srcset]"):
  candidates=[]
  for item in tag["srcset"].split(","):
   parts=item.strip().split(maxsplit=1)
   if not parts:continue
   u=parts[0]
   if not u.startswith(("http:","https:","data:")):u=uri(local(u,path.parent))
   candidates.append(u+(" "+parts[1] if len(parts)>1 else ""))
  tag["srcset"]=", ".join(candidates)
 for tag in list(soup.select("script[src]")):
  original=tag["src"];f=local(original,path.parent)
  if negative=="missing-bundle" and f.name=="bplus.js":tag.decompose();continue
  code=f.read_text().replace("document.currentScript.src",json.dumps("https://source-render.invalid/"+f.relative_to(P).as_posix()))
  scripts.append(code);tag.decompose()
  if f.name=="bplus-models.js":
   dictionary={}
   models=json.loads((R/"assets/model-reference.json").read_text())["models"]
   dm=json.loads((R/"assets/model-display-map.json").read_text())["images"]
   allpaths={m["image"] for m in models}|{c["image"] for m in models for c in m["colors"]}|{e["display"] for e in dm.values()}
   prefix="../" if "/" in rel else ""
   dictionary={prefix+p:uri(P/p) for p in allpaths}
   scripts.append("(()=>{const map="+json.dumps(dictionary)+";for(const m of window.CT_MODELS){m.image=map[m.image]||m.image;if(m.originalImage)m.originalImage=map[m.originalImage]||m.originalImage;for(const c of m.colors){c.image=map[c.image]||c.image;if(c.originalImage)c.originalImage=map[c.originalImage]||c.originalImage;}}})();")
   if negative=="invalid-models":scripts.append("window.CT_MODELS=[];")
 products=(R/"products.json").read_text()
 fixture=soup.new_tag("script");fixture.string="""window.fetch=async function(input){const url=String(input);if(url.endsWith('/products.json'))return new Response("""+json.dumps(products)+""",{status:200,headers:{'Content-Type':'application/json'}});throw Error('ISOLATED_NO_NETWORK:'+url);};"""
 soup.head.insert(0,fixture)
 for code in scripts:
  tag=soup.new_tag("script");tag.string=code;soup.body.append(tag)
 return str(soup)
def check(id,condition,details=None):
 row={"suite":"BPLUS-IMPLEMENTATION-ISOLATED","id":id,"status":"PASS" if condition else "FAIL","details":details,"sourceFingerprint":fp}
 cases.append(row)
 with (a.out/"cases.jsonl").open("a") as f:f.write(json.dumps(row,ensure_ascii=False)+"\n")
def ready(pg,rel):
 errors.clear();pg.set_content(document(rel),wait_until="load",timeout=15000)
 pg.wait_for_function("document.documentElement.dataset.previewReady==='true'",timeout=7000)
 pg.evaluate("document.fonts.ready")
 pg.evaluate("[...document.images].forEach(i=>i.loading='eager')")
 pg.evaluate("""async()=>{await Promise.all([...document.images].filter(i=>i.getClientRects().length).map(i=>Promise.race([i.decode().catch(()=>false),new Promise(r=>setTimeout(r,1800))])))}""")
 pg.wait_for_timeout(50)
def capture(pg,label):
 p=a.out/"screenshots"/(label+".png");pg.screenshot(path=str(p),full_page=True,animations="disabled")
 shots.append({"file":p.name,"sha256":sha(p),"viewport":pg.viewport_size,"sourceFingerprint":fp,
               "mode":"ISOLATED_IMPLEMENTED_PUBLIC_WITH_BYTE_IDENTICAL_MEMORY_ASSETS","nativeNavigation":False})
def fonts_for(pg,text,family):
 pg.evaluate("""([text,family])=>{document.querySelector('#font-probe')?.remove();let e=document.createElement('div');e.id='font-probe';e.textContent=text;e.style.cssText='position:fixed;top:10px;left:10px;font:700 32px '+family;document.body.append(e);}""",[text,family])
 pg.evaluate("document.fonts.ready")
 c=pg.context.new_cdp_session(pg);c.send("DOM.enable");c.send("CSS.enable")
 doc=c.send("DOM.getDocument")["root"]["nodeId"];nid=c.send("DOM.querySelector",{"nodeId":doc,"selector":"#font-probe"})["nodeId"]
 f=c.send("CSS.getPlatformFontsForNode",{"nodeId":nid})["fonts"];c.detach();pg.evaluate("document.querySelector('#font-probe').remove()");return f

fatal=None
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path="/usr/bin/chromium",headless=True,args=["--no-sandbox","--disable-dev-shm-usage"])
  p=browser.new_page(viewport={"width":1440,"height":1000},reduced_motion="reduce")
  p.set_default_timeout(6000)
  p.route("**/*",lambda rt:rt.abort())
  ready(p,"iphone.html")
  for w in [390,1440]:
   p.set_viewport_size({"width":w,"height":1000})
   for key,val in [("model","iphone-12-mini"),("condition","new"),("condition","used"),("capacity","1024"),("generation","air")]:
    p.evaluate("([key,val])=>{const e=document.querySelector('#filter-'+key);e.value=val;e.dispatchEvent(new Event('change',{bubbles:true}));}",[key,val])
    chip=p.locator("[data-clear-filter='"+key+"']")
    detail=chip.evaluate("e=>({visible:e.textContent.replace('×','').trim(),accessible:e.getAttribute('aria-label')})")
    check(f"CHIP-{w}-{key}-{val}-LABEL-MATCH", detail["visible"] in detail["accessible"],detail)
    p.evaluate("key=>document.querySelector('[data-clear-filter='+key+']').click()",key)
    check(f"CHIP-{w}-{key}-{val}-CLEARS", p.locator("[data-clear-filter='"+key+"']").count()==0)
  browser.close()
except Exception as e:
 fatal={"type":type(e).__name__,"error":str(e),"trace":traceback.format_exc()}
out={"fingerprint":fp,"method":"isolated built-public DOM, not native HTTP","cases":cases,"fatal":fatal,
     "PASS":sum(x["status"]=="PASS" for x in cases),"FAIL":sum(x["status"]=="FAIL" for x in cases)}
(a.out/"RESULTS.json").write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps({k:out[k] for k in ["fingerprint","PASS","FAIL","fatal"]},ensure_ascii=False))

raise SystemExit(1 if fatal or out['FAIL'] else 0)
