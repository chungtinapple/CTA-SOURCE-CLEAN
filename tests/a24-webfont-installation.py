#!/usr/bin/env python3
"""A24 transaction and validation tests, entirely on temporary project copies."""
from pathlib import Path
import argparse, json, importlib.util, tempfile, shutil, subprocess, sys
from types import SimpleNamespace
from unittest.mock import patch
R=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('installer',R/'tools/install-webfonts.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
FONT=R/'assets/typefaces/inter.woff2'; LICENSE=R/'assets/typefaces/INTER-OFL.txt'; ORIGINAL=(R/'design/typography-before-local-install.css').read_bytes()
CASES=[]
def check(id,ok,detail=''):
 CASES.append(dict(id='A24-'+id,status='PASS' if ok else 'FAIL',detail=str(detail)));print(CASES[-1]['status'],id,detail,flush=True)
def reject(fn):
 try:fn();return False
 except (ValueError, OSError, Exception):return True

def args(**kw):return SimpleNamespace(**({'inter':FONT,'inter_license':LICENSE,'playfair':None,'playfair_italic':None,'playfair_license':None}|kw))
def fresh(root):
 (root/'assets').mkdir(parents=True);(root/'design').mkdir();(root/'tools').mkdir();(root/'assets/typography.css').write_bytes(ORIGINAL)
 for name in ['install-webfonts.py','verify-webfonts.py']:shutil.copy2(R/'tools'/name,root/'tools'/name)
 return root

def clean(root):return (root/'assets/typography.css').read_bytes()==ORIGINAL and not any((root/n).exists() for n in ['assets/typefaces','design/LOCAL-FONT-INSTALL.json','design/typography-before-local-install.css'])
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True);a=parser.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory() as td:
  p=Path(td);root=fresh(p/'copy');payload,faces=mod.prepare(args());check('VALID_INTER_PREFLIGHT',faces['inter.woff2']['glyphsChecked']==245 and faces['inter.woff2']['axes']['wght']==[100.0,900.0])
  invalid=p/'bad.woff2';invalid.write_bytes(b'wOF2'+b'0'*500);wrong=p/'bad-license.txt';wrong.write_text('SIL OPEN FONT LICENSE 1.1 COPYRIGHT');symlink=p/'link.woff2';symlink.symlink_to(FONT)
  for id,kwargs in [('MAGIC_ONLY',{'inter':invalid}),('BAD_LICENSE',{'inter_license':wrong}),('DIRECTORY',{'inter':p}),('SYMLINK',{'inter':symlink}),('MISSING_FILE',{'inter':p/'not-here'}),('INCOMPLETE_PAIR',{'playfair':FONT}),('WRONG_FAMILY',{'playfair':FONT,'playfair_italic':FONT,'playfair_license':LICENSE})]:
   check('REJECT_'+id,reject(lambda:mod.prepare(args(**kwargs))))
  cmd=[sys.executable,str(root/'tools/install-webfonts.py'),'--inter',str(invalid),'--inter-license',str(LICENSE),'--apply'];run=subprocess.run(cmd,capture_output=True,text=True);check('CLI_INVALID_APPLY_NO_WRITES',run.returncode!=0 and clean(root),run.stderr.strip())
  good=[sys.executable,str(root/'tools/install-webfonts.py'),'--inter',str(FONT),'--inter-license',str(LICENSE)]
  run=subprocess.run(good,capture_output=True,text=True);check('CLI_PREVIEW_NO_WRITES',run.returncode==0 and clean(root),run.stderr.strip())
  run=subprocess.run(good+['--apply'],capture_output=True,text=True);check('CLI_VALID_APPLY',run.returncode==0 and (root/'assets/typefaces/inter.woff2').read_bytes()==FONT.read_bytes(),run.stderr.strip())
  css=(root/'assets/typography.css').read_bytes();check('PRESERVE_CSS',css.startswith(ORIGINAL) and b'font-kerning:normal' in css and b'font-variant-numeric:tabular-nums' in css)
  check('REFUSE_REINSTALL',subprocess.run(good+['--apply'],capture_output=True).returncode!=0 and (root/'assets/typography.css').read_bytes()==css)
  check('ROLLBACK',subprocess.run([sys.executable,str(root/'tools/install-webfonts.py'),'--rollback'],capture_output=True).returncode==0 and clean(root))
  for i,target in enumerate(['typography-before-local-install.css','LOCAL-FONT-INSTALL.json','typefaces','typography.css']):
   actual=mod.os.replace
   def failed(src,dst):
    if Path(dst).name==target:raise OSError('injected transaction failure')
    return actual(src,dst)
   with patch.object(mod.os,'replace',side_effect=failed):bad=reject(lambda:mod.install(root,payload,faces))
   check('ROLLBACK_FAILURE_'+str(i),bad and clean(root),target)
  # Simulate crash before the final CSS commit; rollback is possible from backup and record.
  mod.install(root,payload,faces);(root/'assets/typography.css').write_bytes(ORIGINAL);mod.rollback(root);check('RECOVER_PRECOMMIT_CRASH',clean(root))
  check('PUBLIC_FONT_HASH',(R/'ban-dang/assets/typefaces/inter.woff2').read_bytes()==FONT.read_bytes())
  check('PUBLIC_LICENSE_HASH',(R/'ban-dang/assets/typefaces/INTER-OFL.txt').read_bytes()==LICENSE.read_bytes())
 report={'scope':'A24 local transaction/strict preflight; no live deployment','cases':CASES,'totals':{s:sum(x['status']==s for x in CASES) for s in ['PASS','FAIL','SKIP','NOT_RUN']}}
 a.out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(report['totals']);return int(report['totals']['FAIL']>0)
if __name__=='__main__':sys.exit(main())
