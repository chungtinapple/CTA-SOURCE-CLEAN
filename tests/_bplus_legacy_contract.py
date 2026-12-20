"""Legacy-ID migration checks: ten preserved business records are NOT twenty-nine reference models.
Pure expectations plus live DOM observations. No network, stock, price or order authority added.
"""
from pathlib import Path
import hashlib, json, subprocess
from bs4 import BeautifulSoup
BUSINESS_HASH = "be71a345fc140477e18dc8cf8320352bb97a2d979bf7283476588854f02bc4a3"
BUSINESS_IDS = ['up_13pm_256', 'up_14pro_128', 'up_14pm_256', 'up_15pm_256', 'up_16pro_128', 'up_16pm_256', 'up_16pm_256_new', 'up_17_256', 'up_17pro_256', 'up_17pm_256']
FEATURED_IDS = ["iphone-13","iphone-15-pro","iphone-17","iphone-air"]

def dataset(root):
    root=Path(root); raw=(root/"products.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest()==BUSINESS_HASH, "Business source changed outside the approved scope"
    obj=json.loads(raw); products=obj["products"]; ids=[p["id"] for p in products]
    assert ids==BUSINESS_IDS and len(ids)==len(set(ids))==10, "Ten business record identities required"
    assert sum(p["group"]=="new" for p in products)==4 and sum(p["group"]=="used" for p in products)==6
    ref=json.loads((root/"assets/model-reference.json").read_text())
    models=ref["models"]
    assert ref["kind"]=="REFERENCE_NOT_COMMERCIAL_STOCK"
    assert ref["count"]==len(models)==len({m["id"] for m in models})==29
    assert not(set(ids)&{m["id"] for m in models})
    return obj,models

def commercial_core(root, filters):
    # Run the real catalog selector on preserved commercial inputs. Does NOT claim these controls are visible on the new homepage.
    script="""const fs=require('fs'),p=require('path'),r=process.argv[1],f=JSON.parse(process.argv[2]);
const c=require(p.resolve(r,'assets/catalog.js'));
const obj=JSON.parse(fs.readFileSync(p.join(r,'products.json'),'utf8'));
console.log(JSON.stringify(c.select(obj.products,f,{expired:true,verifiedUnits:()=>[]}).map(x=>x.id)));"""
    p=subprocess.run(["node","-e",script,str(Path(root).resolve()),json.dumps(filters)],capture_output=True,text=True,timeout=10)
    assert p.returncode==0,p.stderr
    return json.loads(p.stdout)

def assert_home_contract(page, root):
    obj,models=dataset(root)
    observed=page.evaluate("""()=>({
      ready:document.documentElement.dataset.previewReady,
      init:document.body.dataset.bplusInitialized,
      embedded:JSON.parse(document.getElementById('products-data').textContent),
      refs:window.CT_MODELS.map(m=>m.id),
      featured:[...document.querySelectorAll('#featured-grid .product-card')].map(e=>({
         id:e.dataset.model,sku:e.dataset.sku||null,
         quote:e.querySelector('.quote')?.textContent.trim(),
         availability:e.querySelector('.availability')?.textContent.trim(),
         href:e.querySelector('h3 a')?.getAttribute('href')})),
      generations:[...document.querySelectorAll('#generation-grid a')].map(e=>e.getAttribute('href'))
    })""")
    assert observed["ready"]=="true" and observed["init"]=="home"
    assert observed["embedded"]==obj, "Original 10 commercial records must survive embedding unchanged"
    assert observed["refs"]==[m["id"] for m in models]
    assert [r["id"] for r in observed["featured"]]==FEATURED_IDS,"Only the approved featured reference selection"
    assert observed["generations"]==["iphone.html?generation="+str(g) for g in [11,12,13,14,15,16,17,"air"]]
    byid={m["id"]:m for m in models}
    for card in observed["featured"]:
        assert card["sku"] is None,"Reference card must not masquerade as an actual business listing"
        assert card["quote"]=="Liên hệ báo giá"
        assert card["availability"]=="Chưa xác nhận máy thực tế"
        assert card["href"]==byid[card["id"]]["detailPath"]
        assert (Path(root)/card["href"]).is_file()
    for p in obj["products"]:
        detail=Path(root)/"may"/(p["id"]+".html")
        parsed=BeautifulSoup(detail.read_text(),"html.parser")
        block=parsed.find("script",id="product-detail-data")
        assert block is not None,"Missing business listing detail data"
        payload=json.loads(block.text)["product"]
        assert payload["id"]==p["id"] and payload["name"]==p["name"] and payload["group"]==p["group"]
    return {"businessRecordsPreserved":10,"modelReferences":29,"visibleFeaturedModels":4,"generationGroups":8,
            "note":"Historical ID retained; ten is the commercial data contract, not the new reference-card count."}

def assert_reference_cards(page, root, expected_ids=None):
    _,models=dataset(root)
    want=[m["id"] for m in models] if expected_ids is None else expected_ids
    cards=page.locator("#catalog-grid .product-card").evaluate_all("""es=>es.map(e=>({
     id:e.dataset.model,sku:e.dataset.sku||null,
     quote:e.querySelector('.quote')?.textContent.trim(),
     availability:e.querySelector('.availability')?.textContent.trim()
    }))""")
    ids=[c["id"] for c in cards]
    assert len(ids)==len(set(ids))==len(want) and set(ids)==set(want),{"actual":ids,"expected":want}
    assert all(c["sku"] is None and c["quote"]=="Liên hệ báo giá" and c["availability"]=="Chưa xác nhận máy thực tế" for c in cards)
    return {"referenceCards":len(ids),"realStockAsserted":False}

def assert_combined_filters(page,root):
    _,models=dataset(root)
    expected=[m["id"] for m in models if 256 in m["capacities"] and m["variant"]=="Pro Max"]
    result=assert_reference_cards(page,root,expected)
    business=commercial_core(root,{"group":"used","storage":"256GB"})
    assert 0<len(business)<10, "Original commercial selector subset guarantee"
    result["businessSelectorMatches"]=business
    return result

def assert_reset_filters(page,root):
    result=assert_reference_cards(page,root)
    ids=commercial_core(root,{})
    assert len(ids)==10 and set(ids)==set(BUSINESS_IDS)
    result["businessRecordsAfterCoreReset"]=10
    return result

def assert_no_fake_inventory(page,root):
    result=assert_reference_cards(page,root)
    assert commercial_core(root,{"stock":"VERIFIED"})==[], "No verified inventory can be invented from model records"
    assert "không xác nhận shop có máy" in page.locator("#catalog-notice").inner_text() or "không phải danh sách máy" in page.locator("#catalog-notice").inner_text()
    result["verifiedCommercialInventoryCount"]=0
    return result
