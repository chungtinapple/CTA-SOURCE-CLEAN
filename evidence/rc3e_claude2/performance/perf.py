"""Lab mobile perf (NOT Lighthouse): Chromium+CDP, Slow-4G (1.6Mbps down/750Kbps up/150ms RTT), CPU x4, 412x823 DPR2.625 mobile UA, cold cache, gzip server.
Metrics from PerformanceObserver in page: LCP(+element), FCP, CLS, long tasks. INP not measured (needs real interaction/field data)."""
import sys,json,gzip,http.server,threading,functools,pathlib,statistics,time,mimetypes
from playwright.sync_api import sync_playwright
root=pathlib.Path(sys.argv[1]).resolve();out=sys.argv[2];N=int(sys.argv[3]) if len(sys.argv)>3 else 5
pages=sys.argv[4].split(',') if len(sys.argv)>4 else ['index.html','iphone.html','may/up_15pm_256.html','gio-hang.html','thu-cu-doi-moi.html']
GZ={'.html','.css','.js','.json','.svg','.webmanifest','.txt','.xml'}
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):pass
    def do_GET(self):
        p=pathlib.Path(self.translate_path(self.path.split('?')[0]))
        if p.is_dir():p=p/'index.html'
        if not p.is_file():self.send_error(404);return
        d=p.read_bytes();ct=mimetypes.guess_type(str(p))[0] or 'application/octet-stream'
        if p.suffix=='.woff2':ct='font/woff2'
        h={'Content-Type':ct+('; charset=utf-8' if ct.startswith('text') or 'json' in ct or 'javascript' in ct else ''),'Access-Control-Allow-Origin':'*'}
        if p.suffix in GZ: d=gzip.compress(d,6);h['Content-Encoding']='gzip'
        self.send_response(200)
        for k,v in h.items():self.send_header(k,v)
        self.send_header('Content-Length',str(len(d)));self.end_headers();self.wfile.write(d)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(root)));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
INIT="""window.__m={lcp:null,fcp:null,cls:0,lt:[]};
new PerformanceObserver(l=>{for(const e of l.getEntries()){const el=e.element;window.__m.lcp={t:e.startTime,size:e.size,url:e.url,tag:el?el.tagName:null,id:el&&el.id,cls:el&&String(el.className).slice(0,50),txt:el&&el.tagName!='IMG'?(el.textContent||'').trim().slice(0,40):null}}}).observe({type:'largest-contentful-paint',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())if(e.name=='first-contentful-paint')window.__m.fcp=e.startTime}).observe({type:'paint',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)window.__m.cls+=e.value}).observe({type:'layout-shift',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())window.__m.lt.push([e.startTime,e.duration])}).observe({type:'longtask',buffered:true});"""
R={'method':__doc__,'port':port,'runs':N,'pages':{}}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    for pg in pages:
        runs=[]
        for i in range(N):
            c=b.new_context(viewport={'width':412,'height':823},device_scale_factor=2.625,is_mobile=True,has_touch=True,user_agent='Mozilla/5.0 (Linux; Android 11; moto g power (2022)) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Mobile Safari/537.36')
            pa=c.new_page();cd=c.new_cdp_session(pa)
            cd.send('Network.enable');cd.send('Network.setCacheDisabled',{'cacheDisabled':True})
            cd.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':1.6*1024*1024/8,'uploadThroughput':750*1024/8})
            cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
            pa.add_init_script(INIT);res=[]
            cd.on('Network.responseReceived',lambda e:None)
            pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='load');pa.wait_for_timeout(2500)
            m=pa.evaluate('window.__m');
            nav=pa.evaluate("""()=>({res:performance.getEntriesByType('resource').map(r=>[r.name.split('/').slice(3).join('/'),r.initiatorType,Math.round(r.startTime),Math.round(r.responseEnd),r.transferSize,r.renderBlockingStatus||''])})""")
            runs.append({'lcp':m['lcp'],'fcp':m['fcp'],'cls':m['cls'],'longtasks':m['lt'],'res':nav['res']});c.close()
        lcps=[r['lcp']['t'] for r in runs if r['lcp']];med=statistics.median(lcps)
        mid=min(runs,key=lambda r:abs((r['lcp'] or {'t':1e9})['t']-med))
        R['pages'][pg]={'LCP_ms':[round(x) for x in lcps],'LCP_median':round(med),'FCP_median':round(statistics.median(r['fcp'] for r in runs)),'CLS_median':round(statistics.median(r['cls'] for r in runs),4),'lcpElement':mid['lcp'],
          'longTaskTotal_ms_median':round(statistics.median(sum(d for _,d in r['longtasks']) for r in runs)),'transferKB':round(sum(x[4] for x in mid['res'])/1024),'requests':len(mid['res']),'medianRunResources':mid['res']}
        print(pg,'LCP med',round(med),'runs',[round(x) for x in lcps],'FCP',R['pages'][pg]['FCP_median'],'CLS',R['pages'][pg]['CLS_median'],'LCPel',mid['lcp']['tag'] if mid['lcp'] else None,(mid['lcp'] or {}).get('url','')[-50:] if mid['lcp'] else '',flush=True)
    b.close()
json.dump(R,open(out,'w'),ensure_ascii=False,indent=1)
