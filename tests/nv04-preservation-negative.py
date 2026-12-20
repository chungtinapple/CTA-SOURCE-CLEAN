from pathlib import Path
import tempfile,shutil,json,hashlib,sys
from _nv04_approved_preservation import approved_preservation
R=Path(__file__).resolve().parents[1];rows=[]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ck(i,v):rows.append({"id":i,"status":"PASS" if v else "FAIL"});print(rows[-1]["status"],i,flush=True)
def valid(root,p):
 return all(h(root/n)==expected for group in ("files","formulas") for n,expected in p[group].items())
original=h(R/"tests/fixtures/rc3b-protected.json")
projection=approved_preservation(R)
ck("APPROVED-EXACT-187",len(projection["files"])==187 and valid(R,projection))
ck("ORIGINAL-181-IMAGES",sum(n.startswith("images/") for n in projection["files"])==181)
with tempfile.TemporaryDirectory() as td:
 c=Path(td)
 for n in set(projection["files"])|set(projection["formulas"])|{"tests/fixtures/rc3b-protected.json"}:
  (c/n).parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/n,c/n)
 for n in ["gia.json","quan-ly/thu-cu.csv","assets/ct-core.js","integrations/Core.gs",
           next(n for n in projection["files"] if n.startswith("images/"))]:
  prior=(c/n).read_bytes();(c/n).write_bytes(prior+b"CORRUPTION-SYNTHETIC-ONLY")
  ck("NEG-TAMPER-"+n,not valid(c,approved_preservation(c)))
  (c/n).write_bytes(prior);ck("RESTORED-"+n,valid(c,approved_preservation(c)))
 (c/"tests/fixtures/rc3b-protected.json").write_text("{}")
 try:approved_preservation(c);ck("NEG-BASELINE-REWRITE",False)
 except ValueError:ck("NEG-BASELINE-REWRITE",True)
ck("HISTORICAL-FIXTURE-UNCHANGED",h(R/"tests/fixtures/rc3b-protected.json")==original)
out={"scope":"Exact hash exceptions; synthetic copies only", "results":rows,"counts":{s:sum(r["status"]==s for r in rows) for s in ["PASS","FAIL"]}}
E=R/"evidence/nv05";E.mkdir(parents=True,exist_ok=True);(E/"preservation-negative.json").write_text(json.dumps(out,indent=2))
sys.exit(bool(out["counts"]["FAIL"]))
