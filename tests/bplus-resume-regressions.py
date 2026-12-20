#!/usr/bin/env python3
"""B+ resume regression; synthetic payloads confined to TemporaryDirectory."""
import argparse,importlib.util,json,tempfile,sys,hashlib,re,unittest
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'tools'));sys.path.insert(0,str(R/'tests'))
from common import sync_embedded
from a25_font_predicates import dong_is_inter_not_playfair
CASES=[]
def check(id,fn):
 try: fn();CASES.append({"id":id,"status":"PASS"})
 except Exception as e:CASES.append({"id":id,"status":"FAIL","error":repr(e)})
def expect(value):assert value
def font(f="Inter",c=True,n=1):return {"familyName":f,"isCustomFont":c,"glyphCount":n}
def predicate_tests():
 cases=[
 ("A25-POS-INTER",[font()],True),
 ("A25-POS-CTINTER",[font("CTInter")],True),
 ("A25-POS-APPROVED-VARIABLE-FAMILY",[font("Inter Variable")],True),
 ("A25-POS-INACTIVE-PLAYFAIR",[font(),font("Playfair Display",True,0)],True),
 ("A25-NEG-PLAYFAIR",[font("Playfair Display")],False),
 ("A25-NEG-SYSTEM-INTER",[font("Inter",False)],False),
 ("A25-NEG-EMPTY",[],False),("A25-NEG-NONE",None,False),
 ("A25-NEG-ZERO-GLYPHS",[font(n=0)],False),
 ("A25-NEG-MIXED-WRONG-GLYPH",[font(),font("Playfair Display")],False),
 ("A25-NEG-FALLBACK-ARIAL",[font("Arial",False)],False),
 ("A25-NEG-MISSING-FIELDS",[{}],False),
 ("A25-NEG-NONDICT",["Inter"],False),
 ("A25-NEG-BOOL-GLYPHS",[font(n=True)],False),
 ("A25-NEG-NEGATIVE-COUNT",[font(n=-1)],False),
 ("A25-NEG-SPOOF-NAME",[font("NotInter")],False)]
 for id,observed,want in cases:
  check(id,lambda observed=observed,want=want:expect(dong_is_inter_not_playfair(observed) is want))
def pipeline_tests():
 ids=[("gia-hom-nay","gia.json"),("products-data","products.json"),("quy-tac-data","quy-tac.json")]
 for order in ["type-first","id-first","extra-attributes","single-quotes"]:
  def test(order=order):
   with tempfile.TemporaryDirectory() as t:
    r=Path(t);(r/'tools/mau/bplus').mkdir(parents=True)
    data={"syntheticTestOnly":True,"text":"</script><b>not markup</b>","value":17}
    for _,f in ids:(r/f).write_text(json.dumps(data))
    tags=[]
    for id,_ in ids:
     attrs={"type-first":f'type="application/json" id="{id}"',
            "id-first":f'id="{id}" type="application/json"',
            "extra-attributes":f'data-check="1" id = "{id}" type = "application/json"',
            "single-quotes":f"id='{id}' type='application/json'"}[order]
     tags.append(f'<script {attrs}>{{}}</script>')
    page='<main data-bplus="must-preserve">B+ unchanged</main>'+"".join(tags)
    names=['index.html','iphone.html','dinh-gia.html','tools/mau/legacy-application.mau.html']
    for name in names:(r/name).write_text(page)
    hashes={f:hashlib.sha256((r/f).read_bytes()).hexdigest() for _,f in ids}
    sync_embedded(r)
    for name in names:
     text=(r/name).read_text()
     assert text.startswith('<main data-bplus="must-preserve">B+ unchanged</main>')
     values=re.findall(r'<script[^>]*>(.*?)</script>',text,re.S)
     assert len(values)==3 and all(json.loads(x)==data for x in values)
     assert "</script><b>" not in text
    assert hashes=={f:hashlib.sha256((r/f).read_bytes()).hexdigest() for _,f in ids}
    before={name:(r/name).read_bytes() for name in names}
    sync_embedded(r);assert before=={name:(r/name).read_bytes() for name in names}
  check("PIPELINE-SYNC-"+order,test)
 for defect in ["missing","duplicate"]:
  def negative(defect=defect):
   with tempfile.TemporaryDirectory() as t:
    r=Path(t);(r/'tools/mau/bplus').mkdir(parents=True)
    for _,f in ids:(r/f).write_text('{"syntheticTestOnly":true}')
    valid="".join(f'<script id="{id}" type="application/json">{{}}</script>' for id,_ in ids)
    (r/'index.html').write_text(valid)
    broken=valid.replace('id="gia-hom-nay"','id="absent"',1) if defect=="missing" else valid+valid
    (r/'iphone.html').write_text(broken)
    before={n:(r/n).read_bytes() for n in ["index.html","iphone.html"]}
    try:sync_embedded(r)
    except ValueError:pass
    else:raise AssertionError("invalid embedded data was accepted")
    assert before=={n:(r/n).read_bytes() for n in before}
  check("PIPELINE-NEG-ATOMIC-"+defect,negative)
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--out",required=True,type=Path);a=ap.parse_args()
 predicate_tests();pipeline_tests()
 spec=importlib.util.spec_from_file_location("rr",R/'tests/run-release.py')
 rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
 report={"scope":"predicate and embedded-data synchronization; not native A25/browser acceptance",
         "sourceFingerprint":rr.fingerprint(rr.source_files()),"cases":CASES,
         "totals":{s:sum(x["status"]==s for x in CASES) for s in ["PASS","FAIL"]}}
 a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(report,ensure_ascii=False,indent=2))
 print(json.dumps(report["totals"]));return bool(report["totals"]["FAIL"])
if __name__=="__main__":sys.exit(main())
