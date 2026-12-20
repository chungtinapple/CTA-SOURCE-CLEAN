#!/usr/bin/env python3
"""A31 preservation: 187 protected files / 181 source images / 22 backend files byte-identical to the completed baseline hashes
recorded in PROTECTED-FILES-VERIFICATION.json (completedSha256); hero HD hashes; seven real-transaction flags false; price data untouched."""
import sys,json,hashlib,re;from pathlib import Path;sys.path.insert(0,str(Path(__file__).parent))
from _ct_common import *
rep=Report('A31-preservation',outpath('evidence/rc3e_claude2/final/a31-preservation/RESULTS.json'))
sh=lambda p:hashlib.sha256((R/p).read_bytes()).hexdigest() if (R/p).is_file() else None
V=json.loads((R/'PROTECTED-FILES-VERIFICATION.json').read_text(encoding='utf8'))
for key,label,n in [('files','PROTECTED',187),('sourceImages','IMAGES',181),('backend','BACKEND',22)]:
    items=V[key];bad=[i['path'] for i in items if sh(i['path'])!=i['completedSha256']]
    rep.check(f'PRESERVE-{label}-COUNT',len(items)==n,len(items));rep.check(f'PRESERVE-{label}-IDENTICAL',not bad,bad[:5])
for h in V['hero']:rep.check('HERO-HASH-'+h['path'].split('-')[-1],sh(h['path'])==h['sha256'],h['path'])
from PIL import Image
for f,wh in [('assets/illustrations/ct-hero-polished-desktop.webp',(1672,941)),('assets/illustrations/ct-hero-polished-mobile.webp',(872,941))]:rep.check('HERO-DIM-'+f.split('-')[-1],Image.open(R/f).size==wh,Image.open(R/f).size)
cfg=(R/'assets/public-config.js').read_text(encoding='utf8')
flags=['leads','orders','payments','policiesApproved','liveAcceptance','COD','commercialActivation']
for fl in flags:
    m=re.findall(r'"'+fl+r'"\s*:\s*(true|false)',cfg);rep.check('FLAG-FALSE-'+fl,bool(m) and all(x=='false' for x in m),m)
rel=json.loads((R/'release.json').read_text(encoding='utf8'));rep.check('RELEASE-NOT-LIVE',rel['liveVerified'] is False and rel['commercialActivation'] is False,{k:rel[k] for k in('liveVerified','commercialActivation')})
sys.exit(rep.save())
