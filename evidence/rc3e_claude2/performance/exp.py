import shutil,re,sys,pathlib,subprocess,statistics
from playwright.sync_api import sync_playwright
from pserver import serve
src=open('perf.py').read();INIT=src.split('INIT="""')[1].split('"""')[0]
base=pathlib.Path('../applied/ban-dang')
def variant(name,fn):
    d=pathlib.Path('/tmp/exp_'+name);shutil.rmtree(d,ignore_errors=True);shutil.copytree(base,d)
    for f in ['iphone.html','index.html']:
        p=d/f;t=p.read_text(encoding='utf8');p.write_text(fn(t),encoding='utf8')
    return d
def lazy(t):
    t=t.replace('id="wizard-live-model-img" src="images/models/iphone-13-pro-max.webp"','id="wizard-live-model-img" loading="lazy" src="images/models/iphone-13-pro-max.webp"')
    return t.replace('id="p4-detail-img" src="images/products/up_15pm_256.webp"','id="p4-detail-img" loading="lazy" src="images/products/up_15pm_256.webp"')
def hi(t): return re.sub(r'<script src="(assets/js/generated/inline-[^"]+)">',r'<script src="\1" fetchpriority="high">',t)
def reserve(t): return t.replace('</head>','<style>.ct-grid-4:empty,.ct-grid-5:empty{min-height:70vh}</style></head>',1)
V={'A_lazy':lazy,'B_lazy+hi':lambda t:hi(lazy(t)),'C_lazy+hi+reserve':lambda t:reserve(hi(lazy(t))),'D_reserve_only':reserve}
def measure(d,pg,N=5):
    port=serve(d);L=[];C=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'])
        for i in range(N):
            c=b.new_context(viewport={'width':412,'height':823},device_scale_factor=2.625,is_mobile=True,has_touch=True);pa=c.new_page();cd=c.new_cdp_session(pa)
            cd.send('Network.enable');cd.send('Network.setCacheDisabled',{'cacheDisabled':True});cd.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':1.6*1024*1024/8,'uploadThroughput':750*1024/8});cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
            pa.add_init_script(INIT);pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='load');pa.wait_for_timeout(2500);m=pa.evaluate('window.__m');L.append(m['lcp']['t']);C.append(m['cls']);c.close()
        b.close()
    return round(statistics.median(L)),round(statistics.median(C),3)
print('baseline iphone',measure(base,'iphone.html'))
for k,f in V.items():
    d=variant(k,f);print(k,'iphone',measure(d,'iphone.html'),'index',measure(d,'index.html',3),flush=True)
