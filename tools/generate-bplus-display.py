#!/usr/bin/env python3
"""Generate B+ display-only crops. Requires Pillow; ordinary site build does not.
No resampling. All source photos remain untouched; rights inherit from source.
"""
from pathlib import Path
import argparse,hashlib,json
from PIL import Image,ImageChops
R=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--write",action="store_true");a=ap.parse_args()
    models=json.loads((R/"assets/model-reference.json").read_text())["models"]
    paths=sorted({m["image"] for m in models}|{c["image"] for m in models for c in m["colors"]})
    entries={}
    for rel in paths:
        path=(R/rel).resolve()
        if not path.is_relative_to(R) or not path.is_file():raise ValueError(rel)
        im=Image.open(path).convert("RGBA")
        bg=Image.new("RGBA",im.size,(255,255,255,255));bg.alpha_composite(im)
        mask=ImageChops.difference(bg.convert("RGB"),Image.new("RGB",im.size,"white")).convert("L").point(lambda x:255 if x>10 else 0)
        box=mask.getbbox()
        if not box:raise ValueError("Blank image: "+rel)
        x0,y0,x1,y1=box;box=(max(0,x0-10),max(0,y0-10),min(im.width,x1+10),min(im.height,y1+10))
        dst="assets/bplus-display/"+rel.removeprefix("images/");p=R/dst
        if a.write:
            p.parent.mkdir(parents=True,exist_ok=True);im.crop(box).save(p,format="WEBP",lossless=True,method=6)
        if not p.is_file():raise ValueError("Missing derivative; run --write on approved working copy: "+dst)
        entries[rel]={"source":rel,"sourceSha256":sha(path),"display":dst,"sha256":sha(p),
          "sourceWidth":im.width,"sourceHeight":im.height,"width":box[2]-box[0],"height":box[3]-box[1],
          "cropBox":list(box),"method":"lossless border crop; 10 px margin; no rescale","rights":"INHERITS_SOURCE_PERMISSION_STATUS"}
    data={"schemaVersion":1,"scope":"DISPLAY_DERIVATIVES_NOT_NEW_PHOTOGRAPHY","images":entries}
    target=R/"assets/model-display-map.json"
    if a.write:target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    else:assert json.loads(target.read_text())==data,"Map or files changed"
    print(json.dumps({"images":len(entries),"mode":"write" if a.write else "verify"}))
if __name__=="__main__":main()
