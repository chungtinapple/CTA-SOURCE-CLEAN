#!/usr/bin/env python3
"""Mở bản công khai đã giải nén bằng content-mode; không gọi Google/Zalo thật.
python tests/archive_smoke.py THU_MUC_BAN_DANG --report FILE_JSON
Không chứng minh điều hướng HTTP, CORS hay security header trên dịch vụ thật.
"""
from pathlib import Path
from _bplus_legacy_contract import assert_home_contract
import argparse,functools,http.server,json,shutil,sys,threading
p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('--report',type=Path);a=p.parse_args();root=a.root.resolve()
try:from playwright.sync_api import sync_playwright
except ImportError:print('BLOCKED: Thiếu Playwright.');sys.exit(2)
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
    def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/';results=[]
try:
    with sync_playwright() as pw:
        try:b=pw.chromium.launch(executable_path=shutil.which('chromium') or None,headless=True,args=['--no-sandbox'])
        except Exception as ex:print('BLOCKED: '+str(ex));sys.exit(2)
        for width,height in [(390,844),(1366,768)]:
            for name in ['index.html','may/up_15pm_256.html','chinh-sach.html','thanh-toan.html']:
                ctx=b.new_context(viewport={'width':width,'height':height});page=ctx.new_page();errors=[];bad=[];outside=[]
                page.on('pageerror',lambda err:errors.append(str(err)))
                page.on('response',lambda response:bad.append([response.url,response.status]) if response.status>=400 else None)
                def route(rt):
                    if rt.request.url.startswith(base):rt.continue_()
                    else:outside.append(rt.request.url);rt.abort()
                page.route('**/*',route)
                try:
                    source=(root/name).read_text(encoding='utf-8').replace('<head>','<head><base href="'+base+name+'">',1)
                    page.set_content(source,wait_until='domcontentloaded');page.wait_for_timeout(500)
                    if name=='index.html':
                        page.wait_for_function("document.documentElement.dataset.previewReady==='true' && document.body.dataset.bplusInitialized==='home'",timeout=10000)
                        assert_home_contract(page, root)
                    assert not errors,errors
                    assert not bad,bad
                    assert not outside,outside
                    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),'Tràn ngang'
                    assert page.locator('a[href="tel:+84000000000"]').count()>0,'Thiếu hotline chính thức'
                    result={'id':str(len(results)),'page':name,'viewport':[width,height],'status':'PASS','externalRequests':0}
                except Exception as ex:result={'id':str(len(results)),'page':name,'viewport':[width,height],'status':'FAIL','error':str(ex)}
                results.append(result);print(result);ctx.close()
        b.close()
finally:server.shutdown()
report={'status':'FAIL' if any(x['status']!='PASS' for x in results) else 'PASS','mode':'content-mode with local HTTP assets','tests':results,'liveServicesVerified':False}
if a.report:a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2))
sys.exit(0 if report['status']=='PASS' else 1)
