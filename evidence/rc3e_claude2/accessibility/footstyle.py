import sys,json,http.server,threading,functools,pathlib
from playwright.sync_api import sync_playwright
root=pathlib.Path(sys.argv[1]).resolve()
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(root)));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
out={}
with sync_playwright() as p:
    b=p.chromium.launch()
    for vw,(w,h) in {'m':(360,800),'d':(1280,900)}.items():
        for pg in ['index.html','gio-hang.html','may/up_15pm_256.html','chinh-sach.html']:
            c=b.new_context(viewport={'width':w,'height':h});pa=c.new_page();pa.goto(f'http://127.0.0.1:{port}/{pg}',wait_until='networkidle')
            out[f'{vw}:{pg}']=pa.evaluate("""()=>[...document.querySelectorAll('#ct-footer .store-footer-inner > div > h2,#ct-footer .store-footer-inner > div > h3')].map(e=>{const s=getComputedStyle(e);return [e.tagName,e.textContent,s.fontFamily,s.fontSize,s.fontWeight,s.letterSpacing,s.color,s.margin,s.lineHeight,s.textTransform,Math.round(e.getBoundingClientRect().height)]})""");c.close()
    b.close()
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k,[ (x[0],x[3],x[5],x[6],x[7]) for x in v][:4])
