#!/usr/bin/env python3
"""Synchronize RC3-E5 packaging metadata *only* for already verified tests.

This command MUST NOT re-label E4/historical test results as E5 by replacing their
fingerprint. After any source edit, rerun the regression and reconcile case IDs
before running this script. It never changes test status, counts, or evidence.

Use --check for a non-mutating provenance audit; without it, update only the
source manifest/checksum and matching package metadata.
"""
from pathlib import Path
import argparse, hashlib, importlib.util, json, sys

ROOT = Path(__file__).resolve().parents[1]
file_spec = importlib.util.spec_from_file_location('ct_releaser', ROOT/'tests/run-release.py')
release_module = importlib.util.module_from_spec(file_spec)
file_spec.loader.exec_module(release_module)

def load(rel):
    p = ROOT/rel
    if not p.is_file():
        raise RuntimeError('Missing required evidence: '+str(rel))
    return json.loads(p.read_text(encoding='utf8'))

def dump(rel, obj):
    (ROOT/rel).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf8')

def require(condition, message):
    if not condition:
        raise RuntimeError('SOURCE/EVIDENCE PROVENANCE MISMATCH: '+message)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Only verify; write no files')
    args=parser.parse_args()
    release=load('release.json')
    files=release_module.source_files()
    fingerprint=release_module.fingerprint(files)
    report=load('REGRESSION-TEST-RESULTS.json')
    require(report.get('version')==release.get('version'), 'regression version differs from release')
    require(report.get('sourceFingerprint')==fingerprint,
            'regression fingerprint differs from live source; perform a NEW run, do not rewrite it')
    require(report.get('sourceFiles')==files,
            'regression source-file hashes differ from live source; perform a NEW run')
    require(report.get('mainSuiteCaseCount')==3199 and report.get('BI04SupplementalSuiteCaseCount')==118,
            'expected main/supplemental counted IDs not independently reconciled')
    require(report.get('baselineTotals',{}).get('PASS')==2980 and
            report.get('supplementalTotals',{}).get('PASS')==118,
            'baseline/supplemental results do not support a final release')
    for suite, expected in [('A20',22),('E2.2',52),('E3',48),('E4',97),('E5',300)]:
        require(report.get('targetedTotals',{}).get(suite,{}).get('PASS')==expected,
                'targeted '+suite+' has no verified PASS count')
    baseline_rel=report.get('baselineReport')
    require(isinstance(baseline_rel,str) and baseline_rel.startswith('evidence/rc3e21/'),
            'no fresh full-regression report')
    baseline=load(baseline_rel)
    require(baseline.get('sourceFingerprint')==fingerprint and baseline.get('sourceFiles')==files,
            'the full-regression evidence is from a different source')
    require(baseline.get('sourceUnchanged') is True, 'source changed during full regression')
    rec_rel=report.get('reconciledEvidence')
    require(isinstance(rec_rel,str) and rec_rel.startswith('evidence/rc3e5/regression/'),
            'no reconciled QR record')
    reconciled=load(rec_rel)
    require(reconciled.get('sourceFingerprint')==fingerprint and
            reconciled.get('reconciled',{}).get('totals',{}).get('PASS')==2980,
            'reconciliation source/count is not supported')
    require(report.get('qrOriginalRunRetained') is True and report.get('qrRerunCountedOnce') is True,
            'QR original attempt / independent retest evidence not preserved')
    latest_e5=load('evidence/rc3e5/local/E5-TEST-RESULTS.json')
    require(latest_e5.get('version')==release['version'] and
            latest_e5.get('sourceHash')==hashlib.sha256((ROOT/'assets/page.js').read_bytes()).hexdigest() and
            latest_e5.get('totals',{}).get('PASS')==300 and
            latest_e5.get('totals',{}).get('NOT_RUN')==1,
            'E5 results do not match current source and expected status')
    status=load('TASK-STATUS.json')
    require(status.get('sourceFingerprint')==fingerprint and status.get('version')==release['version'],
            'TASK-STATUS fingerprint/version differs from tested source')
    source_doc=load('SOURCE-FINGERPRINT.json')
    require(source_doc.get('sourceFingerprint')==fingerprint and source_doc.get('files')==files,
            'SOURCE-FINGERPRINT.json not independently computed from live source')
    if args.check:
        print(json.dumps({'status':'VERIFIED_NO_WRITES','version':release['version'],
                          'sourceFingerprint':fingerprint,'sourceFiles':len(files)},ensure_ascii=False))
        return
    # Test metadata is intentionally NOT rewritten. Only derive package index.
    skip={'MANIFEST.json','SHA256SUMS.txt','SOURCE-MANIFEST.json'}
    entries={}
    for p in sorted(ROOT.rglob('*')):
        if not p.is_file():continue
        rel=p.relative_to(ROOT);name=rel.as_posix()
        if name in skip or any(x in rel.parts for x in
             ['__pycache__','.git','.cache','node_modules']) or any(x.startswith('.ban-dang-')
             for x in rel.parts) or p.suffix=='.pyc':continue
        entries[name]=hashlib.sha256(p.read_bytes()).hexdigest()
    manifest={'schemaVersion':2,'version':release['version'],'branch':release['branch'],
              'sourceFingerprint':fingerprint,
              'notes':'All package source files except self-referential manifest, checksum and outer SOURCE-MANIFEST.',
              'fileCount':len(entries),'files':entries}
    dump('MANIFEST.json',manifest)
    (ROOT/'SHA256SUMS.txt').write_text(''.join(f'{h}  {n}\n' for n,h in entries.items()),encoding='utf8')
    print(json.dumps({'status':'SAFE_METADATA_ONLY','version':release['version'],
                      'fingerprint':fingerprint,'fingerprintFiles':len(files),
                      'manifestFiles':len(entries)},ensure_ascii=False))

if __name__=='__main__':
    try:main()
    except RuntimeError as ex:raise SystemExit('BLOCKED: '+str(ex))
