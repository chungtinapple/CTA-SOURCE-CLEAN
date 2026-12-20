"""Rebuild on an isolated copy. No live deployment, no date/price renewal."""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys,tempfile
R=Path(__file__).resolve().parents[1];results=[];expectedVersion=json.loads((R/'release.json').read_text())['version']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def mark(id,v):
    results.append({'id':id,'status':'PASS' if v else 'FAIL'});print(results[-1]['status'],id,flush=True)
def hashes(root):return {p.relative_to(root).as_posix():sha(p) for p in root.rglob('*') if p.is_file()}
protected=['gia.json','products.json','quy-tac.json','quan-ly/may-ban.csv','quan-ly/thu-cu.csv','quan-ly/da-ap-dung.json']+[p.relative_to(R).as_posix() for p in (R/'images').rglob('*') if p.is_file()]
before={n:sha(R/n) for n in protected}
with tempfile.TemporaryDirectory(prefix='ct-rc212-build-') as tmp:
    c=Path(tmp)/'source';shutil.copytree(R,c,ignore=shutil.ignore_patterns('evidence','__pycache__','ban-dang','.git'))
    run=lambda f:subprocess.run([sys.executable,str(c/f)],cwd=c,check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    run('tools/dung-trang.py');version=json.loads((c/'release.json').read_text())
    mark('RC212-BUILD01-version-and-branch-survive-generation',version['version']==expectedVersion and version['branch']=='AI-PRO-INDEPENDENT')
    mark('RC212-BUILD02-original-prices-csv-images-unchanged',before=={n:sha(c/n) for n in protected})
    cfg=json.loads((c/'thong-tin.json').read_text());mark('RC212-BUILD03-business-disabled-and-official-bank',not any(cfg['features'].values()) and cfg['bank']['account']=='00000000000' and cfg['bank']['holder']=='CTA DEMO ONLY' and cfg['hotline']=='0000000000' and version['commercialActivation'] is False)
    run('tools/build-rc2.py');m=json.loads((c/'ban-dang/BUILD-MANIFEST.json').read_text());pub=hashes(c/'ban-dang')
    mark('RC212-BUILD04-final-manifest-and-no-extras',m['release']['version']==expectedVersion and all(pub.get(n)==h for n,h in m['files'].items()) and set(pub)==set(m['files'])|{'BUILD-MANIFEST.json'})
    forbidden={'integrations','tests','docs','quan-ly','evidence','.env','.git'}
    mark('RC212-BUILD05-private-directories-not-public',not any(forbidden.intersection(Path(n).parts) or n.endswith(('.gs','.py','.cjs','.zip','.csv')) for n in pub))
    run('tools/build-rc2.py');mark('RC212-BUILD06-deterministic-rebuild',pub==hashes(c/'ban-dang'))
out={'version':expectedVersion,'inheritedSuite':'RC.2.2','mode':'LOCAL_ISOLATED_SOURCE_REBUILD','passed':sum(t['status']=='PASS' for t in results),'failed':sum(t['status']=='FAIL' for t in results),'results':results,'protectedFiles':len(protected)}
E=R/'evidence/rc212';E.mkdir(parents=True,exist_ok=True);(E/'release-rc212.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));sys.exit(bool(out['failed']))
