#!/usr/bin/env python3
"""A24: offline, verified and transactional owner-supplied webfont installation.

Run only on a development copy; no network, activation or deployment.
Inter can be installed alone. Playfair faces must be supplied as a complete pair
and must pass the unchanged full glyph coverage requirement before installation.
"""
from pathlib import Path
import argparse, hashlib, importlib.util, json, os, shutil, tempfile
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('font_preflight', Path(__file__).with_name('verify-webfonts.py'))
preflight = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preflight)

def regular(path):
    path = Path(path)
    if path.is_symlink() or not path.is_file():
        raise ValueError('Expected regular, non-symlink input: '+str(path))
    return path.resolve(strict=True)

def sha(data): return hashlib.sha256(data).hexdigest()

def prepare(a):
    optional = (a.playfair, a.playfair_italic, a.playfair_license)
    if any(optional) and not all(optional):
        raise ValueError('Playfair requires upright, italic and original OFL together')
    definitions = [('inter.woff2', a.inter, a.inter_license, 'INTER-OFL.txt', 'Inter',100,900,False)]
    if all(optional):
        definitions += [('playfair.woff2', a.playfair, a.playfair_license, 'PLAYFAIR-OFL.txt','Playfair Display',400,900,False),
                        ('playfair-italic.woff2', a.playfair_italic, a.playfair_license, 'PLAYFAIR-OFL.txt','Playfair Display',400,900,True)]
    payload={}; faces={}
    for name, font, license_file, license_name, family, low, high, italic in definitions:
        font, license_file = regular(font), regular(license_file)
        if font == license_file: raise ValueError('Font and license must be different files')
        data, license_data = font.read_bytes(), license_file.read_bytes()
        face = preflight.verify(font, license_file, family, low, high, italic)
        if face['sha256'] != sha(data) or face['licenseSha256'] != sha(license_data):
            raise ValueError('Input changed during preflight')
        payload[name]=data; payload[license_name]=license_data; faces[name]=face
    return payload, faces

def css_for(original, with_playfair):
    # Preserve every existing byte, including kerning and numeric formatting.
    if b'/* A24 SELF-HOSTED WEBFONTS */' in original: raise ValueError('Already installed; use a clean copy or rollback first')
    extra='\n/* A24 SELF-HOSTED WEBFONTS */\n@font-face{font-family:CTInter;src:url("typefaces/inter.woff2") format("woff2");font-weight:100 900;font-style:normal;font-display:swap}\n:root{--e-body:CTInter,Inter,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}\n'
    if with_playfair:
        extra+='@font-face{font-family:CTPlayfairTrial;src:url("typefaces/playfair.woff2") format("woff2");font-weight:400 900;font-style:normal;font-display:swap}\n@font-face{font-family:CTPlayfairTrial;src:url("typefaces/playfair-italic.woff2") format("woff2");font-weight:400 900;font-style:italic;font-display:swap}\n:root{--e-title:CTPlayfairTrial,"CT Editorial",Georgia,"Times New Roman",serif}\n'
    return original+extra.encode('utf8')

def install(root, payload, faces):
    root=Path(root).resolve(strict=True); assets=root/'assets'; design=root/'design'; css=assets/'typography.css'; dest=assets/'typefaces'
    backup=design/'typography-before-local-install.css'; record=design/'LOCAL-FONT-INSTALL.json'
    if any(p.is_symlink() for p in (assets, design, css, dest, backup, record)) or not css.is_file() or not design.is_dir():
        raise ValueError('Unexpected target paths; use a regular project copy')
    if any(p.exists() for p in (dest,backup,record)):
        raise ValueError('Existing font installation or backup; inspect/rollback before replacing')
    original=css.read_bytes(); new=css_for(original,'playfair.woff2' in payload)
    result={'status':'INSTALLED_BINARY_PREFLIGHT_PASS_BROWSER_ACCEPTANCE_PENDING','faces':faces,
            'files':{k:{'bytes':len(v),'sha256':sha(v)} for k,v in payload.items()},
            'previousCssSha256':sha(original),'installedCssSha256':sha(new),'commercialActivation':False}
    # Stage outside the public allowlist on the same filesystem. CSS is committed
    # last, so an interrupted earlier step cannot reference missing font files.
    with tempfile.TemporaryDirectory(prefix='.ct-font-install-',dir=root) as td:
        stage=Path(td); staged=stage/'typefaces';staged.mkdir()
        for name,data in payload.items():(staged/name).write_bytes(data)
        (stage/'original.css').write_bytes(original);(stage/'new.css').write_bytes(new)
        (stage/'record.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
        created=[]; committed=False
        try:
            if css.read_bytes()!=original or any(p.exists() for p in (dest,backup,record)):
                raise ValueError('Target changed while staging')
            os.replace(stage/'original.css',backup);created.append(backup)
            os.replace(stage/'record.json',record);created.append(record)
            os.replace(staged,dest);created.append(dest)
            for n,d in payload.items():
                if sha((dest/n).read_bytes()) != sha(d): raise ValueError('Staged font hash mismatch')
            os.replace(stage/'new.css',css);committed=True
        except BaseException:
            if committed or css.read_bytes()!=original:
                recovery=stage/'restore.css';recovery.write_bytes(original);os.replace(recovery,css)
            for p in reversed(created):
                if p.is_dir():shutil.rmtree(p)
                else:p.unlink(missing_ok=True)
            raise
    return result

def rollback(root):
    root=Path(root).resolve(strict=True);assets=root/'assets';design=root/'design';css=assets/'typography.css';dest=assets/'typefaces';backup=design/'typography-before-local-install.css';record=design/'LOCAL-FONT-INSTALL.json'
    if any(p.is_symlink() for p in (assets,design,css,dest,backup,record)):raise ValueError('Unexpected symlink')
    if not backup.is_file(): raise ValueError('No backup to restore')
    original=backup.read_bytes()
    if record.exists():
        d=json.loads(record.read_text());current=sha(css.read_bytes())
        if sha(original)!=d['previousCssSha256'] or current not in (d['installedCssSha256'],d['previousCssSha256']):raise ValueError('CSS or backup changed; manual recovery required')
        if dest.exists():
            if not dest.is_dir() or set(p.name for p in dest.iterdir())!=set(d['files']):raise ValueError('Unexpected font directory contents')
            for n,item in d['files'].items():
                if (dest/n).is_symlink() or sha((dest/n).read_bytes())!=item['sha256']:raise ValueError('Font payload changed; manual recovery required')
    elif css.read_bytes()!=original:
        raise ValueError('Incomplete installation with modified CSS; manual recovery required')
    elif dest.exists():
        raise ValueError('Incomplete installation without record; inspect font directory before removing it')
    # Restore CSS first; if interrupted later, it does not reference removed fonts.
    with tempfile.TemporaryDirectory(prefix='.ct-font-rollback-',dir=root) as td:
        tmp=Path(td)/'restore.css';tmp.write_bytes(original);os.replace(tmp,css)
    if dest.exists():shutil.rmtree(dest)
    record.unlink(missing_ok=True);backup.unlink()
    return {'status':'ROLLED_BACK','cssSha256':sha(original)}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ['inter','inter-license','playfair','playfair-italic','playfair-license']:p.add_argument('--'+arg,type=Path)
    mode=p.add_mutually_exclusive_group();mode.add_argument('--apply',action='store_true');mode.add_argument('--rollback',action='store_true')
    a=p.parse_args()
    if a.rollback:
        if any(getattr(a,x) for x in ['inter','inter_license','playfair','playfair_italic','playfair_license']):p.error('Rollback takes no input font paths')
        result=rollback(ROOT)
    else:
        if not a.inter or not a.inter_license:p.error('Inter and its original license are required')
        payload,faces=prepare(a)
        result=install(ROOT,payload,faces) if a.apply else {'status':'BINARY_PREFLIGHT_PASS_NO_WRITES','faces':faces,'files':{k:sha(v) for k,v in payload.items()}}
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
    try:main()
    except Exception as ex:raise SystemExit('FONT SETUP STOPPED: '+str(ex))
