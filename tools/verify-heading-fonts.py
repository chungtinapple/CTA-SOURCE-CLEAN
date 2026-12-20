#!/usr/bin/env python3
"""RC3-E owner-approved HEADING profile for Playfair Display (upright + italic).

Separate from tools/verify-webfonts.py, whose strict 245-glyph requirement is
unchanged and still applies to Inter. This profile never edits a cmap, never
synthesises glyphs and never silently drops a code point: the code points the
heading faces lack are listed explicitly (DELEGATED) and must be served by Inter
through unicode-range / font stack.

Heading profile requires:
  * every ASCII printable character,
  * every precomposed Vietnamese letter + tone mark (NFC),
  * general punctuation used in headings,
  * the OFL licence + Reserved Font Name statement,
  * variable wght axis covering 400-900, correct upright/italic face,
  * embedding permitted (fsType) and unmodified name table.
DELEGATED to Inter (explicitly allowed to be absent in Playfair):
  U+031B COMBINING HORN (only needed for NFD ơ/ư; headings are NFC-normalised)
  U+20AB DONG SIGN (prices are set in Inter)
"""
from pathlib import Path
import argparse, hashlib, json, unicodedata

VI = 'aăâeêioôơuưy'
TONE = ['', '\u0300', '\u0301', '\u0303', '\u0309', '\u0323']
REQUIRED = {ord(c) for c in ''.join(chr(x) for x in range(32, 127)) + 'đĐ–—…“”‘’'}
REQUIRED.update(ord(unicodedata.normalize('NFC', c + t)) for c in VI + VI.upper() for t in TONE)
REQUIRED.update(ord(c) for c in '\u0300\u0301\u0302\u0303\u0306\u0309\u0323')
DELEGATED = {0x031B: 'COMBINING HORN', 0x20AB: 'DONG SIGN'}


def verify(path, license_path, italic):
    from fontTools.ttLib import TTFont
    path, license_path = Path(path), Path(license_path)
    raw = path.read_bytes()
    text = license_path.read_text(encoding='utf-8-sig')
    if raw[:4] != b'wOF2':
        raise ValueError(f'{path.name}: expected WOFF2')
    up = text.upper()
    if 'SIL OPEN FONT LICENSE' not in up or '1.1' not in text or 'RESERVED FONT NAME "PLAYFAIR DISPLAY"' not in up:
        raise ValueError('OFL 1.1 with Reserved Font Name "Playfair Display" statement required')
    if 'The Playfair Display Project Authors'.casefold() not in text.casefold():
        raise ValueError('Licence copyright holder mismatch')
    with TTFont(path, checkChecksums=2) as f:
        axes = {a.axisTag: [a.minValue, a.maxValue] for a in f['fvar'].axes} if 'fvar' in f else {}
        w = axes.get('wght')
        if not w or w[0] > 400 or w[1] < 900:
            raise ValueError('wght axis must cover 400-900')
        names = sorted({n.toUnicode() for n in f['name'].names if n.nameID in (1, 16)})
        if not any(n.casefold() == 'playfair display' for n in names):
            raise ValueError(f'Unexpected family {names}')
        cr = ' '.join(n.toUnicode() for n in f['name'].names if n.nameID == 0)
        if 'Playfair Display Project Authors'.casefold() not in cr.casefold():
            raise ValueError('Embedded copyright mismatch')
        fs = f['OS/2'].fsSelection
        if (bool(fs & 1) or f['post'].italicAngle != 0) != italic:
            raise ValueError('Incorrect upright/italic face')
        if f['OS/2'].fsType & 0x0202:
            raise ValueError('Restricted embedding flag')
        cmap = f.getBestCmap() or {}
        glyphs = set(f.getGlyphOrder())
        ok = lambda c: c in cmap and cmap[c] != '.notdef' and cmap[c] in glyphs
        missing = sorted(c for c in REQUIRED if not ok(c))
        if missing:
            raise ValueError('Heading profile glyphs missing: ' + ', '.join('U+%04X' % c for c in missing))
        absent = sorted(c for c in DELEGATED if not ok(c))
        unexpected_present = sorted(c for c in DELEGATED if ok(c))
        return {
            'profile': 'HEADING', 'italic': italic, 'familyNames': names, 'axes': axes,
            'requiredGlyphsChecked': len(REQUIRED), 'delegatedToInter': ['U+%04X %s' % (c, DELEGATED[c]) for c in absent],
            'delegatedNowPresent': ['U+%04X' % c for c in unexpected_present],
            'cmapUnmodified': 'name-table/cmap not touched by this tool',
            'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
            'licenseSha256': hashlib.sha256(license_path.read_bytes()).hexdigest(),
        }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for a in ('playfair', 'playfair-italic', 'playfair-license'):
        p.add_argument('--' + a, type=Path, required=True)
    a = p.parse_args()
    rows = {'Playfair Display': verify(a.playfair, a.playfair_license, False),
            'Playfair Display Italic': verify(a.playfair_italic, a.playfair_license, True)}
    print(json.dumps({'status': 'HEADING_PROFILE_BINARY_PREFLIGHT_PASS', 'faces': rows,
                      'limitations': ['Does not replace the strict 245-glyph profile for Inter',
                                      'Actual rendering, shaping and fallback are tested separately in Chromium',
                                      'Owner must confirm provenance and OFL terms']}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        raise SystemExit('HEADING FONT PREFLIGHT BLOCKED: ' + str(e))
