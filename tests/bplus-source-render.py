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
  b=pw.chromium.launch(executable_path="/usr/bin/chromium",headless=True,args=["--no-sandbox","--disable-dev-shm-usage"])
  context=b.new_context(viewport={"width":1440,"height":1000},reduced_motion="reduce")
  pg=context.new_page();pg.set_default_timeout(4000);pg.on("pageerror",lambda e:errors.append(str(e)))
  pages=[("index.html","HOME"),("iphone.html","CATALOG"),("may/ref-iphone-16-pro.html","PDP")]
  for rel,label in pages:
   ready(pg,rel)
   for width in ([390,1440] if a.quick else [360,375,390,412,768,1024,1366,1440,1920]):
    pg.set_viewport_size({"width":width,"height":900 if width<800 else 1000});pg.wait_for_timeout(40)
    metrics=pg.evaluate("""()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,body:document.body.scrollWidth,h1:document.querySelectorAll('h1').length,main:document.querySelectorAll('main').length,columns:document.querySelector('#catalog-grid')?getComputedStyle(document.querySelector('#catalog-grid')).gridTemplateColumns.split(' ').length:null,small:[...document.querySelectorAll('button,a[href],select:not(:disabled),summary')].filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden').map(e=>({text:(e.getAttribute('aria-label')||e.textContent).trim().slice(0,80),w:e.getBoundingClientRect().width,h:e.getBoundingClientRect().height})).filter(e=>e.w<43.9||e.h<43.9)})""")
    check(label+f"-{width}-REFLOW",metrics["scroll"]<=width+1 and metrics["body"]<=width+1,metrics)
    check(label+f"-{width}-STRUCTURE",metrics["h1"]==1 and metrics["main"]==1,metrics)
    image_states=pg.evaluate("""async()=>{const imgs=[...document.images].filter(i=>i.getClientRects().length&&getComputedStyle(i).visibility!=='hidden');return await Promise.all(imgs.map(async i=>{let decoded=false;try{decoded=await Promise.race([i.decode().then(()=>true),new Promise(r=>setTimeout(()=>r(false),2000))])}catch(_){}return {alt:i.alt,decoded,width:i.naturalWidth,height:i.naturalHeight}}))}""")
    check(label+f"-{width}-VISIBLE-IMAGES",bool(image_states) and all(i["decoded"] and i["width"]>0 and i["height"]>0 for i in image_states),image_states)

    check(label+f"-{width}-TARGET44",not metrics["small"],metrics["small"])
    if label=="CATALOG" and width in [390,1440]:check(label+f"-{width}-COLUMNS",metrics["columns"]==(2 if width==390 else 4),metrics["columns"])
    if width in [390,1440]:capture(pg,label+"-"+str(width))
   check(label+"-NO-UNCAUGHT-ERRORS",not errors,list(errors))
  # All source models and each color are checked using the real runtime selection UI.
  models=json.loads((R/"assets/model-reference.json").read_text())["models"]
  for model in models:
   ready(pg,model["detailPath"])
   im=pg.locator(".main-image")
   actual=im.evaluate("async e=>{let decoded=false;try{await e.decode();decoded=true}catch(_){}return {decoded,w:e.naturalWidth,h:e.naturalHeight,alt:e.alt,hidden:e.hidden}}")
   check("MODEL-"+model["id"]+"-MAIN-DECODE",actual["decoded"] and actual["w"]>0 and actual["h"]>0 and model["name"] in actual["alt"] and not actual["hidden"],actual)
  for mid in ["iphone-12-mini","iphone-13-mini","iphone-air"]:
   model=next(m for m in models if m["id"]==mid)
   for width in [390,1440]:
    pg.set_viewport_size({"width":width,"height":900 if width<800 else 1000});ready(pg,model["detailPath"])
    for i,color in enumerate(model["colors"]):
     pg.locator(f'[data-color="{i}"]').click()
     decoded=pg.locator(".main-image").evaluate("async e=>{await e.decode();return {w:e.naturalWidth,h:e.naturalHeight,alt:e.alt}}")
     check(f"ASSET16-{mid}-{color['key']}-{width}",color["name"] in decoded["alt"] and decoded["w"]>0 and decoded["h"]>0,decoded)
     pg.locator("#gallery-zoom").click()
     original=pg.locator("#zoom-img").evaluate("async e=>{await e.decode();return {w:e.naturalWidth,h:e.naturalHeight}}")
     check(f"ASSET16-ZOOM-{mid}-{color['key']}-{width}",original=={"w":306,"h":380},original)
     pg.keyboard.press("Escape")
    if mid=="iphone-air" and width==390:capture(pg,"AIR-390")
  pg.set_viewport_size({"width":390,"height":900});ready(pg,"iphone.html")
  for aquery,bquery in [("256GB","256 GB"),("512GB","512 GB"),("1TB","1 TB"),("2TB","2 TB")]:
   found=[]
   for q in [aquery,bquery]:
    pg.locator("#global-search").fill(q);pg.locator("#global-search").press("Enter")
    found.append(pg.locator(".product-card").evaluate_all("(es)=>es.map(e=>e.dataset.model)"))
   check("SEARCH-NORMALIZE-"+aquery,bool(found[0]) and found[0]==found[1],{"compact":found[0],"spaced":found[1]})
  ready(pg,"iphone.html")
  pg.locator("#open-filters").click()
  check("FILTER-DIALOG",pg.locator("#filters").get_attribute("aria-modal")=="true")
  pg.locator("#filter-generation").select_option("12");pg.locator("#filter-variant").select_option("mini")
  check("FILTER-12-MINI",pg.locator(".product-card").count()==1 and pg.locator(".product-card").get_attribute("data-model")=="iphone-12-mini")
  pg.keyboard.press("Escape")
  check("FILTER-RETURN-FOCUS",pg.evaluate("document.activeElement.id")=="open-filters")
  pg.locator("#global-search").fill("no-model-xyz");pg.locator("#global-search").press("Enter")
  check("EMPTY-NOT-ERROR",pg.locator(".product-card").count()==0 and "Chưa tìm" in pg.locator("#catalog-state").inner_text())
  pg.locator("#empty-reset").click();check("RESET-29",pg.locator(".product-card").count()==29)
  ready(pg,"may/ref-iphone-12-mini.html")
  pg.locator('[data-request-condition="new"]').click();check("NEW-PROFILE","Hộp" in pg.locator("#condition-grid").inner_text())
  pg.locator('[data-request-condition="used"]').click();check("USED-PROFILE","Ngoại hình" in pg.locator("#condition-grid").inner_text())
  actual=fonts_for(pg,"₫","CTPlayfair, CTInter, serif")
  check("A25-ISOLATED-DONG-ACTUAL-INTER",dong_is_inter_not_playfair(actual),actual)
  wrong=fonts_for(pg,"₫","CTPlayfair, serif")
  check("A25-ISOLATED-NEGATIVE-FALLBACK-REJECTED",not dong_is_inter_not_playfair(wrong),wrong)
  # Invalid data and missing bundle must be explicit error, never empty/success.
  for defect in ["invalid-models","missing-bundle"]:
   pg.set_content(document("iphone.html",defect),wait_until="load",timeout=15000)
   pg.wait_for_function("document.documentElement.dataset.previewState==='error'",timeout=8000)
   check("BOOT-NEGATIVE-"+defect,pg.locator("#app-feedback").is_visible() and pg.get_attribute("html","data-preview-ready")!="true",
         pg.locator("#app-feedback").inner_text())
  b.close()
except Exception as e:
 fatal=traceback.format_exc();(a.out/"fatal.log").write_text(fatal)
finally:
 report={"mode":"ISOLATED_SOURCE_RENDER_NOT_NATIVE_ACCEPTANCE","sourceFingerprint":fp,"sourceUnchanged":rr.fingerprint(rr.source_files())==fp,
  "cases":cases,"totals":{s:sum(c["status"]==s for c in cases) for s in ["PASS","FAIL"]},"fatal":fatal,
  "limits":["No native navigation/CSP acceptance","No native sessionStorage or live fetch; products.json strict local fixture only","No WCAG or field performance certification"]}
 (a.out/"RESULTS.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
 (a.out/"SCREENSHOT-INDEX.json").write_text(json.dumps(shots,ensure_ascii=False,indent=2))
 print(json.dumps({"totals":report["totals"],"fatal":fatal[-1800:] if fatal else None,"screens":len(shots),"sourceFingerprint":fp}))
sys.exit(1 if fatal or report["totals"]["FAIL"] else 0)
