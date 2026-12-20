#!/usr/bin/env python3
"""Local B+ publication workflow. Synthetic color in a disposable clone; no price edits, network or activation."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,shutil,subprocess,sys,tempfile
R=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location("rr",R/"tests/run-release.py");rr=importlib.util.module_from_spec(s);s.loader.exec_module(rr)
ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,required=True);a=ap.parse_args()
a.out.mkdir(parents=True,exist_ok=False);fp=rr.fingerprint(rr.source_files());cases=[]
def check(id,ok,details=None):cases.append({"id":id,"status":"PASS" if ok else "FAIL","details":details})
def embedded(path):
 t=path.read_text()
 m=re.search(r'<script\b(?=[^>]*\sid=["\']products-data["\'])(?=[^>]*\stype=["\']application/json["\'])[^>]*>(.*?)</script>',t,re.S)
 return json.loads(m[1]) if m else None
with tempfile.TemporaryDirectory(prefix="bplus-publication-regression-") as temp:
 clone=Path(temp)/"source"
 shutil.copytree(R,clone,ignore=shutil.ignore_patterns("evidence","__pycache__","*.pyc","sao-luu"))
 payload=json.loads((clone/"products.json").read_text())
 payload["products"][0]["color"]="SYNTHETIC PIPELINE TEST ONLY — NOT A COMMERCIAL PRODUCT"
 (clone/"products.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n")
 prices=json.loads((clone/"gia.json").read_text());rules=(clone/"quy-tac.json").read_bytes()
 cmd=[sys.executable,"-S","tools/xuat-ban.py","--khong-doi-gia","--yes"]
 try:
  done=subprocess.run(cmd,cwd=clone,capture_output=True,text=True,timeout=90)
  (a.out/"command.log").write_text(done.stdout+"\n"+done.stderr)
  check("PUBLISH-LOCAL-COMMAND",done.returncode==0,{"returncode":done.returncode})
 except subprocess.TimeoutExpired as e:
  (a.out/"command.log").write_text(str(e));check("PUBLISH-LOCAL-COMMAND",False,{"reason":"TIMEOUT"})
 for name in ["index.html","iphone.html","dinh-gia.html"]:
  expected=json.loads((clone/"products.json").read_text())
  check("PUBLISH-ROOT-DATA-"+name,embedded(clone/name)==expected)
  check("PUBLISH-PUBLIC-DATA-"+name,embedded(clone/"ban-dang"/name)==expected)
 check("PUBLISH-BPLUS-HOME-PRESERVED",'data-design="BPLUS"' in (clone/"index.html").read_text())
 check("PUBLISH-BPLUS-CATALOG-PRESERVED",'data-design="BPLUS"' in (clone/"iphone.html").read_text())
 check("PUBLISH-29-REFERENCES",len(list((clone/"may").glob("ref-*.html")))==29)
 after=json.loads((clone/"gia.json").read_text())
 check("PUBLISH-PRICE-VALUES-UNCHANGED",all(after[k]==prices[k] for k in ["updatedAt","tradeIn","catalog"]))
 check("PUBLISH-RULES-UNCHANGED",(clone/"quy-tac.json").read_bytes()==rules)
 check("PUBLISH-FLAGS-STILL-FALSE",not any(json.loads((clone/"thong-tin.json").read_text())["features"].values()))
result={"sourceFingerprint":fp,"sourceUnchanged":rr.fingerprint(rr.source_files())==fp,
 "scope":"actual local publish CLI on a temporary clone; synthetic content only, no price amount edit",
 "cases":cases,"totals":{s:sum(c["status"]==s for c in cases) for s in ["PASS","FAIL"]}}
(a.out/"RESULTS.json").write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result["totals"]))
sys.exit(int(result["totals"]["FAIL"]>0 or not result["sourceUnchanged"]))
