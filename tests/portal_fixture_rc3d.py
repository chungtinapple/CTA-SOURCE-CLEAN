"""Real Portal/Admin HTML and GAS via local stdio adapter, not a live deployment."""
from pathlib import Path
import json,runpy,subprocess
R=Path(__file__).resolve().parents[1]
BRAND=json.loads((R/'thong-tin.json').read_text())
TRANSPORT='''<script>
window.localCalls=[];window.transportMode='normal';window.delayFor={};window.holdAction='';window.held=[];
function simulate(req,ok,bad,name){localCalls.push(JSON.parse(JSON.stringify({name,req})));const mode=transportMode;transportMode='normal';if(mode==='before'){bad({message:'LOCAL before'});return;}localRpc(req).then(async r=>{const delay=delayFor[name]||0;if(delay){__monoDelta+=delay;__wallDelta+=delay;await localRpc({action:'__advance',ms:delay});}const done=()=>{if(mode==='after')bad({message:'LOCAL after commit'});else if(mode==='invalid')ok({});else ok(r);};if(holdAction===name)held.push(done);else done();}).catch(e=>bad({message:String(e)}));}
window.google={script:{get run(){return{withSuccessHandler(f){this.ok=f;return this},withFailureHandler(f){this.bad=f;return this},publicRpc(request){simulate({action:'__public',request},this.ok,this.bad,request.action);},adminRpc(name,data){simulate({action:'__admin',name,data},this.ok,this.bad,name);},adminUnitPhotoUpload(payload){simulate({action:'__upload',payload},this.ok,this.bad,'unitPhoto.upload');}}}}};
</script>'''
class Bridge:
 def __init__(self):
  self.p=subprocess.Popen(['node','tests/rc3d-ui-bridge.cjs'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,bufsize=1);self.meta=self.rpc({'action':'__reset'})
 def rpc(self,r):
  self.p.stdin.write(json.dumps(r)+'\n');self.p.stdin.flush();raw=self.p.stdout.readline()
  if not raw:raise RuntimeError('Local bridge stopped')
  out=json.loads(raw)
  if 'bridgeError' in out:raise RuntimeError(out['bridgeError'])
  return out
 def reset(self,options=None):self.meta=self.rpc({'action':'__reset','options':options or {}});return self.meta
 def close(self):self.p.terminate();self.p.wait(timeout=5)
 def snapshot(self):return self.rpc({'action':'__snapshot'})
def page(browser,bridge,view='Portal',width=390,storage=None):
 p=browser.new_page(viewport={'width':width,'height':844 if width<700 else 1000},reduced_motion='reduce');p.errors=[];p.on('pageerror',lambda e:p.errors.append(str(e)));p.set_default_timeout(7000);p.expose_function('localRpc',bridge.rpc)
 runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage'](p)
 p.evaluate('''t=>{const D=Date,mono=performance.now.bind(performance);window.__monoDelta=0;window.__wallDelta=0;window.__clock=t;window.Date=class extends D{constructor(...a){super(...(a.length?a:[__clock+__wallDelta]))}static now(){return __clock+__wallDelta}};performance.now=()=>mono()+__monoDelta;}''',bridge.meta['clock'])
 if storage:p.evaluate('s=>Object.entries(s).forEach(([k,v])=>sessionStorage.setItem(k,v))',storage)
 p.route('**/*',lambda rt:rt.abort())
 h=(R/f'integrations/{view}.html').read_text().replace("<?!= include_('Qr') ?>",(R/'integrations/Qr.html').read_text()).replace('<?!= brand ?>',json.dumps(BRAND)).replace('<?!= nonce ?>','"LOCAL_NONCE"').replace('<?!= boot ?>','{"view":"lookup"}')
 # Both documents contain exactly one business script after their vendored QR include.
 pos=h.index("'use strict';",h.index("<?") if '<?' in h else 0) if False else -1
 marker="<script>\n'use strict';" if "<script>\n'use strict';" in h else "<script>\n'use strict'"
 if marker in h:h=h.replace(marker,TRANSPORT+marker,1)
 else:
  marker="<script>\n'use strict';";h=h.replace("<script>\n'use strict'",TRANSPORT+"<script>\n'use strict'",1)
 if TRANSPORT not in h:
  # Admin has no line break before strict? Match exact main script, not QR library.
  import re
  h=re.sub(r'(<script>\s*[\'\"]use strict[\'\"];)',lambda m:TRANSPORT+m.group(1),h,count=1)
 if TRANSPORT not in h:raise RuntimeError('Transport not inserted')
 h=h.replace('<main>','<main><p data-test-mark>KIỂM THỬ CỤC BỘ · DỮ LIỆU GIẢ LẬP · KHÔNG CHUYỂN TIỀN</p>',1)
 p.set_content(h,wait_until='domcontentloaded');p.wait_for_function('typeof google!=="undefined"');return p

def idle(p):p.wait_for_function('!inFlight');p.wait_for_timeout(40)
def storage(p):return p.evaluate("Object.fromEntries(['support.create','support.message','payment.create','payment.notify','order.accept'].map(a=>['ct-pending-'+a,sessionStorage.getItem('ct-pending-'+a)]).filter(x=>x[1]))")
