#!/usr/bin/env python3
"""Offline validation of owner-obtained WOFF2. Never downloads, deploys or installs.
Requires fonttools[woff] on the local development laptop. The report is a binary
preflight, not proof of publisher provenance, rendering, WCAG or Core Web Vitals.
"""
from pathlib import Path
import argparse, hashlib, json, unicodedata

VI='aăâeêioôơuưy'
TONE=['','\u0300','\u0301','\u0303','\u0309','\u0323']
GLYPHS={ord(c) for c in ''.join(chr(x) for x in range(32,127))+'đĐ₫–—…“”‘’'}
GLYPHS.update(ord(unicodedata.normalize('NFC', c+t)) for c in VI+VI.upper() for t in TONE)
GLYPHS.update(ord(c) for c in '\u0300\u0301\u0302\u0303\u0306\u0309\u031b\u0323')

def verify(path,license_path,family,minimum,maximum,italic=False):
    from fontTools.ttLib import TTFont
    path,license_path=Path(path),Path(license_path)
    if any(p.is_symlink() or not p.is_file() for p in (path,license_path)):raise ValueError('Expected regular, non-symlink files')
    raw=path.read_bytes(); text=license_path.read_text(encoding='utf-8-sig')
    if not 48<=len(raw)<=5*1024*1024 or raw[:4]!=b'wOF2':raise ValueError(f'{path.name}: expected WOFF2')
    if 'SIL OPEN FONT LICENSE' not in text.upper() or '1.1' not in text or 'COPYRIGHT' not in text.upper():raise ValueError('Full publisher OFL 1.1 including copyright required')
    if len(text)>100000 or not any(h in text for h in ('PERMISSION & CONDITIONS','PERMISSION AND CONDITIONS')) or 'DISCLAIMER' not in text or 'TERMINATION' not in text:raise ValueError('Incomplete license text')
    owner='The Inter Project Authors' if family=='Inter' else 'The Playfair Display Project Authors'
    if owner.casefold() not in text.casefold():raise ValueError('License copyright holder does not match requested font family')
    with TTFont(path,checkChecksums=2) as f:
        names=sorted({x.toUnicode() for x in f['name'].names if x.nameID in (1,16)})
        if not any(n.casefold()==family.casefold() or (family=='Inter' and n.casefold() in ('inter variable','inter var')) for n in names):raise ValueError(f'Unexpected family {names}; expected {family}')
        axes={a.axisTag:[a.minValue,a.maxValue] for a in f['fvar'].axes} if 'fvar' in f else {}
        weights=axes.get('wght',[])
        if not weights or weights[0]>minimum or weights[1]<maximum:raise ValueError('Required variable weight range missing')
        copyright_text=' '.join(n.toUnicode() for n in f['name'].names if n.nameID==0)
        license_text=' '.join(n.toUnicode() for n in f['name'].names if n.nameID in (13,14))
        if owner.casefold() not in copyright_text.casefold() or ('open font license' not in license_text.casefold() and 'ofl' not in license_text.casefold()):raise ValueError('Embedded copyright/license metadata mismatch')
        fs=f['OS/2'].fsSelection
        italic_face=bool(fs&1) or f['post'].italicAngle!=0
        if italic_face!=italic:raise ValueError('Incorrect upright/italic face')
        cmap=f.getBestCmap() or {}; glyphs=set(f.getGlyphOrder()); missing=sorted(c for c in GLYPHS if c not in cmap or cmap[c]=='.notdef' or cmap[c] not in glyphs)
        if missing:raise ValueError('Missing Vietnamese/commerce glyphs: '+', '.join('U+%04X'%c for c in missing))
        if f['OS/2'].fsType & 0x0202:raise ValueError('Restricted embedding flag')
        return {'familyNames':names,'italic':italic,'axes':axes,'glyphsChecked':len(GLYPHS),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'licenseSha256':hashlib.sha256(license_path.read_bytes()).hexdigest()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ['inter','inter-license','playfair','playfair-italic','playfair-license']:p.add_argument('--'+arg,type=Path,required=True)
    a=p.parse_args()
    rows={'Inter':verify(a.inter,a.inter_license,'Inter',100,900),'Playfair Display':verify(a.playfair,a.playfair_license,'Playfair Display',400,900),'Playfair Display Italic':verify(a.playfair_italic,a.playfair_license,'Playfair Display',400,900,True)}
    print(json.dumps({'status':'BINARY_PREFLIGHT_PASS','faces':rows,'limitations':['Owner must verify publisher provenance and OFL terms','Browser font use, zoom, A21, LCP and CLS require separate actual tests','No installation performed']},ensure_ascii=False,indent=2))
if __name__=='__main__':
    try:main()
    except Exception as e:raise SystemExit('FONT PREFLIGHT BLOCKED: '+str(e))
