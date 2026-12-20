"""Independent counterexamples for 10-business / 29-reference B+ test migration.
DOM observations are explicit fixtures; archive_smoke/ui-proof supply the real browser observations.
"""
from pathlib import Path
import argparse,copy,hashlib,importlib.util,json,shutil,tempfile,traceback
from bs4 import BeautifulSoup
ap=argparse.ArgumentParser();ap.add_argument("--root",type=Path,required=True);ap.add_argument("--out",type=Path,required=True);a=ap.parse_args()
a.out.mkdir(parents=True,exist_ok=False)
s=importlib.util.spec_from_file_location("contract",a.root/"tests/_bplus_legacy_contract.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
rows=[]
def check(id,ok,detail=None):
 r={"id":id,"status":"PASS" if ok else "FAIL","detail":detail};rows.append(r)
 with (a.out/"CASES.jsonl").open("a") as f:f.write(json.dumps(r,ensure_ascii=False)+"\n")
 print(r["status"],id,flush=True)
obj,models=m.dataset(a.root);byid={x["id"]:x for x in models}
obs={"ready":"true","init":"home","embedded":obj,"refs":[x["id"] for x in models],
 "featured":[{"id":id,"sku":None,"quote":"Liên hệ báo giá","availability":"Chưa xác nhận máy thực tế","href":byid[id]["detailPath"]} for id in m.FEATURED_IDS],
 "generations":["iphone.html?generation="+str(x) for x in [11,12,13,14,15,16,17,"air"]]}
class Page:
 def __init__(self,o):self.o=o
 def evaluate(self,js):return self.o
def accepts(o,root):
 try:m.assert_home_contract(Page(o),root);return True
 except (AssertionError,KeyError,FileNotFoundError,TypeError,ValueError):return False
check("POSITIVE-TEN-BUSINESS-FOUR-FEATURED-29-REF",accepts(obs,a.root))
for id,mutate in [
 ("business-record-deleted",lambda o:o["embedded"]["products"].pop()),
 ("business-record-duplicated",lambda o:o["embedded"]["products"].__setitem__(0,o["embedded"]["products"][1])),
 ("business-record-covert-price-or-stock",lambda o:o["embedded"]["products"][0].__setitem__("stock",999)),
 ("model-ref-missing",lambda o:o["refs"].pop()),
 ("model-ref-duplicated",lambda o:o["refs"].__setitem__(0,o["refs"][1])),
 ("featured-card-missing",lambda o:o["featured"].pop()),
 ("featured-card-duplicated",lambda o:o["featured"].__setitem__(0,o["featured"][1])),
 ("reference-as-sku",lambda o:o["featured"][0].__setitem__("sku","up_fake")),
 ("fake-price",lambda o:o["featured"][0].__setitem__("quote","0đ")),
 ("fake-inventory",lambda o:o["featured"][0].__setitem__("availability","Sẵn hàng")),
 ("wrong-pdp",lambda o:o["featured"][0].__setitem__("href","may/wrong.html")),
 ("missing-air-generation",lambda o:o["generations"].pop()),
 ("not-ready",lambda o:o.__setitem__("ready","false")),
 ("wrong-page",lambda o:o.__setitem__("init","catalog")),
]:
 o=copy.deepcopy(obs);mutate(o);check("NEGATIVE-"+id,not accepts(o,a.root))
with tempfile.TemporaryDirectory(prefix="ct-contract-mutations-") as td:
 t=Path(td);(t/"assets").mkdir();(t/"may").mkdir()
 shutil.copy2(a.root/"products.json",t/"products.json");shutil.copy2(a.root/"assets/model-reference.json",t/"assets/model-reference.json")
 for p in (a.root/"may").glob("*.html"):shutil.copy2(p,t/"may"/p.name)
 check("POSITIVE-DISPOSABLE-CLONE",accepts(obs,t))
 for name in ["products.json","may/up_15pm_256.html",byid["iphone-air"]["detailPath"]]:
  p=t/name;b=p.read_bytes();p.unlink()
  check("NEGATIVE-MISSING-FILE-"+name,not accepts(obs,t));p.write_bytes(b)
 p=t/"products.json";b=p.read_bytes();d=json.loads(b);d["products"].pop();p.write_text(json.dumps(d))
 check("NEGATIVE-PRODUCTS-SOURCE-HASH",not accepts(obs,t));p.write_bytes(b)
 p=t/"may/up_15pm_256.html";b=p.read_bytes()
 h=BeautifulSoup(b,"html.parser");h.find("script",id="product-detail-data").decompose();p.write_text(str(h))
 check("NEGATIVE-BUSINESS-PDP-DATA-REMOVED",not accepts(obs,t));p.write_bytes(b)
check("CORE-STOCK-UNVERIFIED-EMPTY",m.commercial_core(a.root,{"stock":"VERIFIED"})==[])
check("CORE-RESET-STILL-TEN",m.commercial_core(a.root,{})==m.BUSINESS_IDS)
doc={"scope":"Independent DOM observation/data mutation fixtures; actual browser assertions tested by legacy suites",
 "PASS":sum(r["status"]=="PASS" for r in rows),"FAIL":sum(r["status"]=="FAIL" for r in rows),"tests":rows}
(a.out/"RESULTS.json").write_text(json.dumps(doc,ensure_ascii=False,indent=2))
raise SystemExit(bool(doc["FAIL"]))
