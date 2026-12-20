import http.server,threading,functools,pathlib,json
from playwright.sync_api import sync_playwright
root=pathlib.Path('../applied/ban-dang').resolve()
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(root)));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
R=[]
def chk(n,ok,d=''):R.append({'id':n,'status':'PASS' if ok else 'FAIL','detail':str(d)});print(R[-1]['status'],n,d)
with sync_playwright() as p:
    b=p.chromium.launch()
    for vw,(w,h) in {'m390':(390,844),'d1280':(1280,900)}.items():
        pa=b.new_page(viewport={'width':w,'height':h});errs=[];pa.on('pageerror',lambda e:errs.append(str(e)))
        pa.goto(f'http://127.0.0.1:{port}/index.html',wait_until='networkidle');pa.wait_for_timeout(500)
        if vw=='m390' and pa.locator('#btn-mobile-search-toggle').is_visible(): pa.click('#btn-mobile-search-toggle')
        s=pa.locator('#p4-live-search')
        chk(f'{vw}-search-role',s.get_attribute('role')=='combobox' and s.get_attribute('aria-expanded')=='false')
        s.fill('17pm');pa.wait_for_timeout(600)
        chk(f'{vw}-search-expanded-sync',s.get_attribute('aria-expanded')=='true',s.get_attribute('aria-expanded'))
        pa.keyboard.press('Escape');pa.wait_for_timeout(300)
        chk(f'{vw}-search-collapsed-after-esc',s.get_attribute('aria-expanded')=='false' or pa.evaluate("getComputedStyle(document.getElementById('p4-search-dropdown')).display")=='none',s.get_attribute('aria-expanded'))
        # cart label
        pa.goto(f'http://127.0.0.1:{port}/index.html',wait_until='networkidle');pa.wait_for_timeout(300)
        pa.evaluate("sessionStorage.clear()")
        lab0=pa.locator('a.e3-header-cart').get_attribute('aria-label');chk(f'{vw}-cart-label-initial',lab0=='Giỏ lựa chọn 0 iPhone',lab0)
        errs and chk(f'{vw}-no-pageerror',False,errs)
        pa.close()
    b.close()
json.dump(R,open('dyn_after.json','w'),indent=1,ensure_ascii=False)
