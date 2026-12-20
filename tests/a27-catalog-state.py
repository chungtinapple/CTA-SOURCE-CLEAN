#!/usr/bin/env python3
"""A27 catalog grid states (loading/loaded/empty/error) + CLS reservation is released on bundle failure. Loopback only."""
import sys;from pathlib import Path;sys.path.insert(0,str(Path(__file__).parent))
from _ct_common import *
from playwright.sync_api import sync_playwright
S=R/'ban-dang';rep=Report('A27-catalog-state',outpath('evidence/rc3e_claude2/final/a27-catalog-state/RESULTS.json'))
srv,port=serve(S);G="['p4-new-grid','p4-store-grid'].map(i=>{const e=document.getElementById(i);return {h:Math.round(e.getBoundingClientRect().height),kids:e.querySelectorAll('.ct-card').length,msg:!!e.querySelector('.ct-catalog-state-msg')}})"
ST="document.documentElement.dataset.catalogState"
with sync_playwright() as p:
    b=launch(p)
    for vw,(w,h) in {'m390':(390,844),'d1280':(1280,900)}.items():
        c=b.new_context(viewport={'width':w,'height':h});pa=c.new_page();errs=[];pa.on('pageerror',lambda e:errs.append(str(e)))
        pa.goto(f'http://127.0.0.1:{port}/iphone.html',wait_until='domcontentloaded')
        rep.check(f'{vw}-STATE-set-early',pa.evaluate(ST) in('loading','loaded'),pa.evaluate(ST))
        pa.wait_for_load_state('networkidle');pa.wait_for_timeout(700);g=pa.evaluate(G)
        rep.check(f'{vw}-STATE-loaded',pa.evaluate(ST)=='loaded' and all(x['kids']>0 and not x['msg'] for x in g),g)
        rep.check(f'{vw}-NO-PAGE-ERROR',not errs,errs);c.close()
        c=b.new_context(viewport={'width':w,'height':h});pa=c.new_page();pa.route('**/assets/js/generated/inline-*.js',lambda r:r.abort())
        pa.goto(f'http://127.0.0.1:{port}/iphone.html',wait_until='load');pa.wait_for_timeout(800);g=pa.evaluate(G)
        rep.check(f'{vw}-STATE-error',pa.evaluate(ST)=='error' and all(x['msg'] for x in g),(pa.evaluate(ST),g))
        rep.check(f'{vw}-ERROR-RELEASES-RESERVED-SPACE',all(x['h']<200 for x in g),[x['h'] for x in g]);c.close()
        c=b.new_context(viewport={'width':w,'height':h});pa=c.new_page();pa.goto(f'http://127.0.0.1:{port}/iphone.html',wait_until='networkidle');pa.wait_for_timeout(500)
        if pa.locator('#btn-mobile-search-toggle').is_visible():pa.click('#btn-mobile-search-toggle')
        pa.fill('#p4-live-search','zzzzqqxx');pa.wait_for_timeout(900);pa.keyboard.press('Enter');pa.wait_for_timeout(900);g=pa.evaluate(G)
        rep.check(f'{vw}-STATE-empty-no-reserve',all(x['h']==0 and x['kids']==0 and not x['msg'] for x in g),g)
        rep.check(f'{vw}-STATE-empty-after-loaded-filter',pa.evaluate(ST)=='empty',pa.evaluate(ST))
        pa.fill('#p4-live-search','');pa.wait_for_timeout(900);pa.keyboard.press('Enter');pa.wait_for_timeout(1200);g=pa.evaluate(G)
        rep.check(f'{vw}-STATE-loaded-again-after-clear',pa.evaluate(ST)=='loaded' and all(x['kids']>0 for x in g),(pa.evaluate(ST),g));c.close()
        c=b.new_context(viewport={'width':w,'height':h},java_script_enabled=False);pa=c.new_page();pa.goto(f'http://127.0.0.1:{port}/iphone.html',wait_until='load');pa.wait_for_timeout(500)
        rep.check(f'{vw}-JS-DISABLED-no-reserved-gap-no-fake-cards',pa.evaluate("document.querySelectorAll('.ct-card').length")==0 and pa.evaluate("['p4-new-grid','p4-store-grid'].every(i=>document.getElementById(i).getBoundingClientRect().height<200)"),pa.evaluate(ST) if False else 'static page, no catalog data invented');c.close()
    c=b.new_context(viewport={'width':390,'height':844});pa=c.new_page()
    pa.add_init_script("window.__hist=[];new MutationObserver(()=>{const s=document.documentElement.getAttribute('data-catalog-state');if(s&&window.__hist[window.__hist.length-1]!==s)window.__hist.push(s)}).observe(document,{subtree:true,attributes:true,attributeFilter:['data-catalog-state']})")
    cd=c.new_cdp_session(pa);cd.send('Network.enable');cd.send('Network.emulateNetworkConditions',{'offline':False,'latency':300,'downloadThroughput':100000,'uploadThroughput':50000})
    pa.goto(f'http://127.0.0.1:{port}/iphone.html',wait_until='load');pa.wait_for_function("document.documentElement.dataset.catalogState==='loaded'",timeout=60000);h=pa.evaluate('window.__hist')
    rep.check('SLOW-NETWORK-state-history-loading-then-loaded',h[:1]==['loading'] and h[-1]=='loaded' and 'error' not in h and 'empty' not in h,h);c.close()
    # CLS guard (no throttling; layout-shift observer) on category page mobile
    c=b.new_context(viewport={'width':412,'height':823},is_mobile=True,device_scale_factor=2.625);pa=c.new_page()
    pa.add_init_script("window.__cls=0;new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)window.__cls+=e.value}).observe({type:'layout-shift',buffered:true})")
    cd=c.new_cdp_session(pa);cd.send('Network.enable');cd.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':200000,'uploadThroughput':90000});cd.send('Emulation.setCPUThrottlingRate',{'rate':4})
    pa.goto(f'http://127.0.0.1:{port}/iphone.html',wait_until='load');pa.wait_for_timeout(2500);cls=pa.evaluate('window.__cls')
    rep.check('CLS-category-mobile-lab<=0.1',cls<=0.1,round(cls,4));c.close();b.close()
sys.exit(rep.save())
