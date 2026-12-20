import sys,json,statistics,pathlib
from playwright.sync_api import sync_playwright
from pserver import serve
exec(open('perf.py').read().split('INIT="""')[1].join(['INIT="""','']) if False else '')
src=open('perf.py').read();INIT=src.split('INIT="""')[1].split('"""')[0]
root=pathlib.Path(sys.argv[1]).resolve();port=serve(root);pg=sys.argv[2];N=int(sys.argv[3])
def run(label,block=None,delay_fonts=False,N=N):
    L=[];C=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        for i in range(N):
            c=b.new_context(viewport={'width':412,'height':823},device_scale_factor=2.625,is_mobile=True,has_touch=True);pa=c.new_page();cd=c.new_cdp_session(pa)
            cd.send('Network.enable');cd.send('Network.setCacheDisabled',{'cacheDisabled':True});cd.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':1.6*1024*1024/8,'uploadThroughput':750*1024/8});cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
            if block:pa.route(block,lambda r:r.abort())
            pa.add_init_script(INIT);pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='load');pa.wait_for_timeout(2500)
            m=pa.evaluate('window.__m');L.append(m['lcp']['t']);C.append(m['cls']);c.close()
        b.close()
    print(f'{label:34s} LCP med {round(statistics.median(L))} {[round(x) for x in L]} CLS med {round(statistics.median(C),3)}',flush=True)
run('baseline')
run('DIAG block all woff2','**/*.woff2')
run('DIAG block inter only','**/inter.woff2')
