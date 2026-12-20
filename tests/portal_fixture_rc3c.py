"""Offline-only, content-mode transport fixture for actual Apps Script Portal HTML.
Not evidence of native Google routing, storage isolation, CORS or physical devices.
"""
from pathlib import Path
import json, runpy, subprocess
R=Path(__file__).resolve().parents[1]
BRAND=json.loads((R/'thong-tin.json').read_text())
transport='''<script>
window.localCalls=[];window.transportMode='normal';window.delayFor={};window.holdAction='';window.held=[];
window.google={script:{get run(){return{withSuccessHandler(f){this.ok=f;return this},withFailureHandler(f){this.bad=f;return this},publicRpc(request){
localCalls.push(JSON.parse(JSON.stringify(request)));const mutation=['lead.create','lead.update','order.create'].includes(request.action),mode=transportMode;if(mutation)transportMode='normal';
if(mutation&&mode==='before'){this.bad({message:'LOCAL disconnected before commit'});return;}
localRpc({action:'__public',request}).then(async r=>{
const delay=delayFor[request.action]||0;if(delay){__monoDelta+=delay;__wallDelta+=delay;await localRpc({action:'__advance',ms:delay});}
const respond=()=>{if(mutation&&mode==='after')this.bad({message:'LOCAL lost response after commit'});else if(mutation&&mode==='invalid')this.ok({});else this.ok(r);};
if(holdAction===request.action)held.push(respond);else respond();}).catch(e=>this.bad({message:String(e)}));
}}}}};
</script>'''
class Bridge:
 def __init__(self):self.p=subprocess.Popen(['node','tests/trade-ui-bridge.cjs'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1);self.calls=[];self.meta=self.rpc({'action':'__reset'})
 def rpc(self,r):
  self.calls.append(r);self.p.stdin.write(json.dumps(r)+'\n');self.p.stdin.flush();raw=self.p.stdout.readline()
  if not raw:raise RuntimeError('Local bridge stopped')
  out=json.loads(raw)
  if 'bridgeError' in out:raise RuntimeError(out['bridgeError'])
  return out
 def reset(self,options=None):self.meta=self.rpc({'action':'__reset','options':options or {}});return self.meta
 def close(self):self.p.terminate();self.p.wait(timeout=5)
 def snapshot(self):return self.rpc({'action':'__snapshot'})
def page(browser,bridge,boot=None,width=390,height=844,storage=None):
 p=browser.new_page(viewport={'width':width,'height':height},reduced_motion='reduce');p.errors=[];p.on('pageerror',lambda e:p.errors.append(str(e)));p.set_default_timeout(5000)
 p.expose_function('localRpc',bridge.rpc);runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage'](p)
 p.evaluate('''t=>{const D=Date,mono=performance.now.bind(performance);window.__monoDelta=0;window.__wallDelta=0;window.__clock=t;window.Date=class extends D{constructor(...a){super(...(a.length?a:[__clock+__wallDelta]))}static now(){return __clock+__wallDelta}};performance.now=()=>mono()+__monoDelta;}''',bridge.meta['clock'])
 if storage:p.evaluate('s=>Object.entries(s).forEach(([k,v])=>sessionStorage.setItem(k,typeof v==="string"?v:JSON.stringify(v)))',storage)
 p.route('**/*',lambda rt:rt.abort()) # Portal is inline; all real outgoing traffic blocked.
 boot=boot or {'view':'order','productId':'up_15pm_256','unitId':'TEST-UNIT-1'}
 h=(R/'integrations/Portal.html').read_text().replace("<?!= include_('Qr') ?>",(R/'integrations/Qr.html').read_text()).replace('<?!= brand ?>',json.dumps(BRAND)).replace('<?!= boot ?>',json.dumps(boot))
 h=h.replace("<script>\n'use strict';",transport+"<script>\n'use strict';",1)
 h=h.replace('<main>','<main><p class="notice" data-test-mark>KIỂM THỬ CỤC BỘ · DỮ LIỆU GIẢ LẬP · KHÔNG GIAO DỊCH THẬT</p>',1)
 p.set_content(h,wait_until='domcontentloaded');p.wait_for_function('typeof tradeBusy!=="undefined" && !tradeBusy');return p

def wait_trade(p):p.wait_for_function('!tradeBusy&&!inFlight');p.wait_for_timeout(30)
def snapshot_storage(p):return p.evaluate('''()=>Object.fromEntries(['ct-pending-trade','ct-trade-editor-draft','ct-pending-order.create'].map(k=>[k,sessionStorage.getItem(k)]).filter(x=>x[1]))''')
