#!/usr/bin/env python3
"""RC3-E native-origin sessionStorage + viewport-equivalent zoom tests.
REAL page.goto navigation on a loopback origin, real sessionStorage, no set_content/mock.
Zoom: Chromium has no browser-UI zoom in headless Playwright, so 200%/400% are tested as the
WCAG 1.4.10 layout-equivalent (1280 CSS px window at 200% => 640 CSS px; at 400% => 320 CSS px, DPR 2/4).
Those cases are labelled VIEWPORT-EQUIVALENT, and true browser-UI zoom stays NOT_RUN."""
from pathlib import Path
import argparse, functools, http.server, json, sys, threading
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[1]; S = R / 'ban-dang'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self): self.send_header('Cache-Control', 'no-store'); super().end_headers()
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', type=Path, required=True); a = ap.parse_args(); a.out.mkdir(parents=True, exist_ok=True)
    cases = []; reqs = []
    def check(id, ok, d=None): cases.append({'id': id, 'status': 'PASS' if ok else 'FAIL', 'details': d}); print(cases[-1]['status'], id, flush=True)
    ids = [p['id'] for p in json.loads((S / 'products.json').read_text(encoding='utf-8'))['products']]
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(S))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_port}/'; origin = base[:-1]
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(headless=True, args=['--no-sandbox', '--disable-dev-shm-usage'])
            ctx = b.new_context(viewport={'width': 1280, 'height': 900}, reduced_motion='reduce'); pg = ctx.new_page(); pg.set_default_timeout(10000)
            pg.on('request', lambda r: reqs.append((r.method, r.url))); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            def count(): return pg.evaluate("(JSON.parse(sessionStorage.getItem('ct-iphone-interest-v1')||'[]')).length")
            def stored(): return pg.evaluate("JSON.parse(sessionStorage.getItem('ct-iphone-interest-v1')||'[]')")
            def add_via_page(pid):
                pg.goto(f'{base}may/{pid}.html', wait_until='load'); pg.locator('[data-save-interest]').first.click(); pg.wait_for_function("document.getElementById('e3-cart-feedback')&&document.getElementById('e3-cart-feedback').textContent.length>0")
                return pg.evaluate("document.getElementById('e3-cart-feedback').textContent")
            first = ids[0]
            pg.goto(base + 'index.html', wait_until='load'); check('NATIVE-ORIGIN-IS-REAL-LOOPBACK', pg.evaluate('location.origin') == origin and pg.evaluate('typeof sessionStorage')=='object', pg.evaluate('location.href'))
            msg = add_via_page(first)
            check('NATIVE-ADD-FROM-PRODUCT-PAGE', stored() == [first] and 'Chưa tạo đơn' in msg, {'stored': stored(), 'msg': msg})
            pg.goto(base + 'gio-hang.html', wait_until='load'); pg.wait_for_selector('#e3-cart-items *')
            txt = pg.locator('#e3-cart-items').inner_text(); links = pg.locator(f'#e3-cart-items a[href*="{first}"]').count()
            check('NATIVE-CART-SHOWS-CORRECT-MODEL', links >= 1 and stored() == [first], {'links': links, 'text': txt[:160]})
            pg.reload(wait_until='load'); pg.wait_for_selector('#e3-cart-items *')
            check('NATIVE-RELOAD-PERSISTS', stored() == [first] and pg.locator(f'#e3-cart-items a[href*="{first}"]').count() >= 1, stored())
            pg.goto(base + 'iphone.html', wait_until='load'); pg.wait_for_function("document.querySelector('[data-cart-count]')")
            check('NATIVE-CROSS-PAGE-COUNT-CONSISTENT', all(v == '1' for v in pg.evaluate("[...document.querySelectorAll('[data-cart-count]')].map(e=>e.textContent)")), pg.evaluate("[...document.querySelectorAll('[data-cart-count]')].map(e=>e.textContent)"))
            pg.goto(base + 'gio-hang.html', wait_until='load'); pg.wait_for_selector('#e3-cart-items *')
            pg.locator('#e3-cart-items button').first.click(); pg.wait_for_function("JSON.parse(sessionStorage.getItem('ct-iphone-interest-v1')||'[]').length===0")
            check('NATIVE-REMOVE-ITEM', stored() == [], stored())
            add_via_page(ids[1]); check('NATIVE-ADD-DIFFERENT-ITEM', stored() == [ids[1]], stored())
            for pid in ids[2:9]: add_via_page(pid)
            check('NATIVE-EIGHT-ITEMS-STORED', count() == 8 and len(set(stored())) == 8, stored())
            msg9 = add_via_page(ids[9])
            check('NATIVE-NINTH-REJECTED', count() == 8 and ids[9] not in stored() and '8 mẫu' in msg9, {'count': count(), 'msg': msg9})
            pg.goto(base + 'gio-hang.html', wait_until='load'); pg.wait_for_selector('#e3-cart-items *')
            check('NATIVE-CART-RENDERS-EIGHT', pg.locator('#e3-cart-items > *').count() >= 8 and count() == 8, pg.locator('#e3-cart-items > *').count())
            body = pg.locator('body').inner_text().lower()
            check('CART-NOT-A-HOLD-WORDING', 'giữ chỗ' in body or 'chưa giữ' in body or 'không giữ' in body or 'chưa có chiếc nào' in body, 'cart page states no reservation')
            p2 = ctx.new_page(); p2.goto(base + 'gio-hang.html', wait_until='load')
            check('NATIVE-NEW-TAB-HAS-ISOLATED-SESSION', p2.evaluate("JSON.parse(sessionStorage.getItem('ct-iphone-interest-v1')||'[]').length") == 0, 'sessionStorage is per-tab by design'); p2.close()
            bad = [r for r in reqs if not r[1].startswith(base) or r[0] != 'GET']
            check('NATIVE-NO-EXTERNAL-OR-NONGET-REQUESTS', not bad and not errs, {'bad': bad[:5], 'errors': errs})
            ctx.close()
            # Viewport-equivalent zoom reflow (CSS px = window/zoom, DPR = zoom)
            for z, w in [(2, 640), (4, 320)]:
                for f in ['index.html', 'iphone.html', 'may/up_15pm_256.html', 'gio-hang.html', 'thu-cu-doi-moi.html', 'dat-hang.html', 'tra-cuu.html', 'bao-hanh.html', 'chinh-sach.html', 'faq.html']:
                    c2 = b.new_context(viewport={'width': w, 'height': 900 // 1}, device_scale_factor=z, reduced_motion='reduce'); q = c2.new_page(); q.goto(base + f, wait_until='load'); q.evaluate('document.fonts.ready')
                    d = q.evaluate("({body:document.body.scrollWidth,html:document.documentElement.scrollWidth,w:innerWidth,dpr:devicePixelRatio})")
                    check(f'VIEWPORT-EQUIV-ZOOM{z*100}-{f}', d['html'] <= d['w'] and d['body'] <= d['w'], d); c2.close()
            b.close()
    finally:
        srv.shutdown()
        for i, why in [('NATIVE-BROWSER-UI-ZOOM200', 'headless Playwright cannot drive browser-UI zoom; manual Windows Chrome/Edge + iPhone Safari guide provided'), ('REAL-DEVICE-SAFARI-IPHONE', 'no physical device')]:
            cases.append({'id': i, 'status': 'NOT_RUN', 'details': why})
        (a.out / 'RESULTS.json').write_text(json.dumps({'cases': cases, 'totals': {k: sum(c['status'] == k for c in cases) for k in ('PASS', 'FAIL', 'SKIP', 'NOT_RUN')}}, ensure_ascii=False, indent=2))
    return int(any(c['status'] == 'FAIL' for c in cases))
if __name__ == '__main__': sys.exit(main())
