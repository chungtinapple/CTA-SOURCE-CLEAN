import sys,json,http.server,threading,functools,pathlib,gzip,mimetypes
from playwright.sync_api import sync_playwright
root=pathlib.Path(sys.argv[1]).resolve();pg=sys.argv[2];thr=len(sys.argv)>3
from pserver import serve
INIT="""window.__s=[];new PerformanceObserver(l=>{for(const e of l.getEntries()){if(e.hadRecentInput)continue;window.__s.push({t:Math.round(e.startTime),v:+e.value.toFixed(4),src:(e.sources||[]).map(s=>{const n=s.node;return (n?n.tagName+(n.id?'#'+n.id:'')+'.'+String(n.className).split(' ')[0]:'?')+' '+JSON.stringify(s.previousRect)+'->'+JSON.stringify(s.currentRect)})})}}).observe({type:'layout-shift',buffered:true});"""
port=serve(root)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox']);c=b.new_context(viewport={'width':412,'height':823},device_scale_factor=2.625,is_mobile=True,has_touch=True);pa=c.new_page();cd=c.new_cdp_session(pa)
    if thr:
        cd.send('Network.enable');cd.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':1.6*1024*1024/8,'uploadThroughput':750*1024/8});cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
    pa.add_init_script(INIT);pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='load');pa.wait_for_timeout(3000)
    for s in pa.evaluate('window.__s'):print(s['t'],s['v'],s['src'][:2])
    print('total',round(sum(s['v'] for s in pa.evaluate('window.__s')),4))
    b.close()
