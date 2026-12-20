#!/usr/bin/env python3
"""RC3-E5 metadata synchronization; no deploy or business activation.
Use after the last test/report changes, before checkpoint.pack. SOURCE-MANIFEST
is a packaging manifest replaced by checkpoint.py at the outer ZIP layer.
"""
from pathlib import Path
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tests'))
import importlib.util
p=ROOT/'tests/run-release.py'
spec=importlib.util.spec_from_file_location('ct_releaser',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def dump(name,obj): (ROOT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def main():
 release=json.loads((ROOT/'release.json').read_text());files=m.source_files();fingerprint=m.fingerprint(files)
 current=json.loads((ROOT/'SOURCE-FINGERPRINT.json').read_text())
 current.update(version=release['version'],branch=release['branch'],sourceFingerprint=fingerprint,files=files,hashMethod='SHA-256 of canonical sorted source-files JSON (run-release.py)')
 current.pop('testedSourceReport',None)
 dump('SOURCE-FINGERPRINT.json',current)
 status=json.loads((ROOT/'TASK-STATUS.json').read_text());status.update(version=release['version'],sourceFingerprint=fingerprint);dump('TASK-STATUS.json',status)
 regression=json.loads((ROOT/'REGRESSION-TEST-RESULTS.json').read_text())
 regression.update(version=release['version'],sourceFingerprint=fingerprint,sourceFiles=files,liveVerified=False,commercialActivation=False)
 dump('REGRESSION-TEST-RESULTS.json',regression)
 skip={'MANIFEST.json','SHA256SUMS.txt','SOURCE-MANIFEST.json'}
 entries={p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(ROOT.rglob('*')) if p.is_file() and p.relative_to(ROOT).as_posix() not in skip and not any(x in p.relative_to(ROOT).parts for x in ['__pycache__','.git','.cache','node_modules']) and not any(x.startswith('.ban-dang-') for x in p.relative_to(ROOT).parts) and not p.name.endswith('.pyc')}
 manifest={'schemaVersion':2,'version':release['version'],'branch':release['branch'],'sourceFingerprint':fingerprint,'notes':'All source files except MANIFEST.json, SHA256SUMS.txt and outer packaging SOURCE-MANIFEST.json; matches SHA256SUMS.txt.','fileCount':len(entries),'files':entries}
 dump('MANIFEST.json',manifest)
 (ROOT/'SHA256SUMS.txt').write_text(''.join(f'{h}  {n}\n' for n,h in entries.items()),encoding='utf8')
 print(json.dumps({'version':release['version'],'fingerprint':fingerprint,'fingerprintFiles':len(files),'manifestFiles':len(entries)},ensure_ascii=False))
if __name__=='__main__':main()
