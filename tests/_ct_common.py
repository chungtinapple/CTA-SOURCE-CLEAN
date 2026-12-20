"""Shared helpers for A27-A30 (local HTTP server, fingerprint, result writer). No network beyond loopback."""
import functools,http.server,importlib.util,json,sys,threading
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def _rr():
    s=importlib.util.spec_from_file_location('rr',R/'tests/run-release.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
_m=_rr()
def fingerprint():return _m.fingerprint(_m.source_files())
class _H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
def serve(root):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(_H,directory=str(root)));threading.Thread(target=srv.serve_forever,daemon=True).start();return srv,srv.server_address[1]
def launch(pw):return pw.chromium.launch(headless=True,**({'executable_path':'/usr/bin/chromium'} if __import__('os').path.exists('/usr/bin/chromium') else {}),args=['--no-sandbox','--disable-dev-shm-usage'])
class Report:
    def __init__(s,name,out):
        s.name=name;s.out=Path(out);s.cases=[];s.fp0=fingerprint()
    def check(s,id,ok,details=''):
        s.cases.append({'id':id,'status':'PASS' if ok else 'FAIL','details':details if isinstance(details,(str,int,float,list,dict)) else str(details)})
    def notrun(s,id,why):s.cases.append({'id':id,'status':'NOT_RUN','details':why})
    def save(s):
        t={k:sum(c['status']==k for c in s.cases) for k in ['PASS','FAIL','NOT_RUN']}
        d={'name':s.name,'sourceFingerprint':s.fp0,'sourceUnchanged':fingerprint()==s.fp0,'totals':t,'cases':s.cases}
        s.out.parent.mkdir(parents=True,exist_ok=True);s.out.write_text(json.dumps(d,ensure_ascii=False,indent=1));print(s.name,t,'sourceUnchanged',d['sourceUnchanged'])
        return 1 if t['FAIL'] or not d['sourceUnchanged'] else 0
def outpath(default):
    return Path(sys.argv[sys.argv.index('--out')+1]) if '--out' in sys.argv else R/default
