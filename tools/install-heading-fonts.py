#!/usr/bin/env python3
"""RC3-E: add owner-approved Playfair heading faces to an existing A24 Inter install.
Offline, transactional, with preflight (verify-heading-fonts profile), backup and rollback.
Never touches Inter files or the strict verifier. Run on a development copy only."""
from pathlib import Path
import argparse, hashlib, importlib.util, json, os, shutil, tempfile
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('hp', Path(__file__).with_name('verify-heading-fonts.py'))
hp = importlib.util.module_from_spec(spec); spec.loader.exec_module(hp)
MARK = b'/* RC3-E HEADING WEBFONTS */'
CSS = ('\n/* RC3-E HEADING WEBFONTS */\n'
 '@font-face{font-family:CTPlayfair;src:url("typefaces/playfair.woff2") format("woff2");font-weight:400 900;font-style:normal;font-display:swap;unicode-range:U+0000-031A,U+031C-20AA,U+20AC-10FFFF}\n'
 '@font-face{font-family:CTPlayfair;src:url("typefaces/playfair-italic.woff2") format("woff2");font-weight:400 900;font-style:italic;font-display:swap;unicode-range:U+0000-031A,U+031C-20AA,U+20AC-10FFFF}\n'
 ':root{--e-title:CTPlayfair,CTInter,"CT Editorial",Georgia,"Times New Roman",serif}\n').encode()
sha = lambda b: hashlib.sha256(b).hexdigest()
FILES = ['playfair.woff2', 'playfair-italic.woff2', 'PLAYFAIR-OFL.txt']

def paths(root):
    root = Path(root); a = root/'assets'
    return a/'typography.css', a/'typefaces', root/'design'/'typography-before-heading-install.css', root/'design'/'LOCAL-HEADING-FONT-INSTALL.json'

def install(root, pf, pfi, lic):
    css, dest, backup, record = paths(root)
    if any(p.is_symlink() for p in (css, dest, backup, record)) or not css.is_file() or not (dest/'inter.woff2').is_file():
        raise ValueError('Expected regular project copy with A24 Inter install')
    if backup.exists() or record.exists() or any((dest/n).exists() for n in FILES): raise ValueError('Heading fonts already installed; rollback first')
    faces = {'playfair.woff2': hp.verify(pf, lic, False), 'playfair-italic.woff2': hp.verify(pfi, lic, True)}
    original = css.read_bytes()
    if MARK in original: raise ValueError('CSS already contains heading block')
    inter_before = sha((dest/'inter.woff2').read_bytes())
    new = original + CSS
    data = {'playfair.woff2': Path(pf).read_bytes(), 'playfair-italic.woff2': Path(pfi).read_bytes(), 'PLAYFAIR-OFL.txt': Path(lic).read_bytes()}
    rec = {'status': 'HEADING_FONTS_INSTALLED_BINARY_PREFLIGHT_PASS_BROWSER_TESTS_SEPARATE', 'faces': faces,
           'files': {k: {'bytes': len(v), 'sha256': sha(v)} for k, v in data.items()},
           'previousCssSha256': sha(original), 'installedCssSha256': sha(new), 'interSha256Unchanged': inter_before, 'commercialActivation': False}
    created = []; committed = False
    try:
        for n, d in data.items():
            tmp = dest/(n+'.tmp'); tmp.write_bytes(d); os.replace(tmp, dest/n); created.append(dest/n)
        backup.write_bytes(original); created.append(backup)
        record.write_text(json.dumps(rec, ensure_ascii=False, indent=2)+'\n'); created.append(record)
        for n, d in data.items():
            if sha((dest/n).read_bytes()) != sha(d): raise ValueError('Staged font hash mismatch')
        if sha((dest/'inter.woff2').read_bytes()) != inter_before: raise ValueError('Inter changed')
        with tempfile.TemporaryDirectory(prefix='.ct-head-', dir=Path(root)) as td:
            t = Path(td)/'new.css'; t.write_bytes(new); os.replace(t, css); committed = True
    except BaseException:
        if committed or css.read_bytes() != original: css.write_bytes(original)
        for p in reversed(created): p.unlink(missing_ok=True)
        raise
    return rec

def rollback(root):
    css, dest, backup, record = paths(root)
    if not backup.is_file() or not record.is_file(): raise ValueError('No heading installation record/backup')
    d = json.loads(record.read_text()); orig = backup.read_bytes()
    if sha(orig) != d['previousCssSha256']: raise ValueError('Backup changed; manual recovery required')
    css.write_bytes(orig)
    for n in FILES: (dest/n).unlink(missing_ok=True)
    record.unlink(); backup.unlink()
    return {'status': 'HEADING_FONTS_ROLLED_BACK', 'cssSha256': sha(orig)}

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for a in ('playfair', 'playfair-italic', 'playfair-license'): p.add_argument('--'+a, type=Path)
    m = p.add_mutually_exclusive_group(); m.add_argument('--apply', action='store_true'); m.add_argument('--rollback', action='store_true')
    a = p.parse_args()
    try:
        if a.rollback: r = rollback(ROOT)
        else:
            if not (a.playfair and a.playfair_italic and a.playfair_license): p.error('all three Playfair inputs required')
            if a.apply: r = install(ROOT, a.playfair, a.playfair_italic, a.playfair_license)
            else: r = {'status': 'PREFLIGHT_ONLY_NO_WRITES', 'faces': {'upright': hp.verify(a.playfair, a.playfair_license, False)['sha256'], 'italic': hp.verify(a.playfair_italic, a.playfair_license, True)['sha256']}}
        print(json.dumps(r, ensure_ascii=False, indent=2))
    except Exception as e: raise SystemExit('HEADING FONT SETUP STOPPED: '+str(e))
