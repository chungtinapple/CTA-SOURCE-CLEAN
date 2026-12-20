#!/usr/bin/env python3
"""RC3-E heading-font browser tests (Playfair Display via CTPlayfair). Local HTTP only.
Checks ACTUAL rendered platform fonts (CDP), not just computed font-family or HTTP 200.
Includes a negative test: with playfair.woff2 blocked, the same checks must FAIL."""
from pathlib import Path
import argparse, functools, http.server, json, sys, threading, unicodedata
from fontTools.ttLib import TTFont
from a25_font_predicates import dong_is_inter_not_playfair
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parents[1]; S = R / 'ban-dang'
PAGES = ['index.html', 'iphone.html', 'may/up_15pm_256.html', 'gio-hang.html', 'thu-cu-doi-moi.html', 'dat-hang.html',
         'tra-cuu.html', 'bao-hanh.html', 'chinh-sach.html', 'faq.html']
WIDTHS = [390, 1440]
TITLES = ['Bảo hành rõ ràng.', 'Uy tín từ tâm.', 'Rõ từng chiếc. Tín từng lời.', 'Thu cũ đổi mới', 'CHUNG TÍN APPLE', 'iPhone đã qua sử dụng']

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self): self.send_header('Cache-Control', 'no-store'); super().end_headers()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', type=Path, required=True); ap.add_argument('--browser-executable', type=Path); a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    cases = []
    def check(id, ok, detail=None):
        cases.append({'id': id, 'status': 'PASS' if ok else 'FAIL', 'details': detail}); print(cases[-1]['status'], id, flush=True)
    cm = TTFont(S / 'assets/typefaces/playfair.woff2').getBestCmap()
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(S)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{srv.server_port}/'
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(headless=True, **({'executable_path': str(a.browser_executable)} if a.browser_executable else {}), args=['--no-sandbox', '--disable-dev-shm-usage'])
            def open_page(f, w, block=False):
                pg = b.new_page(viewport={'width': w, 'height': 900}, reduced_motion='reduce'); pg.set_default_timeout(10000)
                if block: pg.route('**/typefaces/playfair*.woff2', lambda r: r.abort())
                pg.goto(base + f, wait_until='load'); pg.evaluate('document.fonts.ready'); return pg
            def platform(pg, cdp, doc, attr):
                nid = cdp.send('DOM.querySelector', {'nodeId': doc, 'selector': f'[{attr}]'})['nodeId']
                return cdp.send('CSS.getPlatformFontsForNode', {'nodeId': nid})['fonts'] if nid else []
            is_pf = lambda x: x['isCustomFont'] and 'Playfair' in x['familyName'] and x['glyphCount'] > 0
            # 1. Real headings on real pages
            for f in PAGES:
                for w in WIDTHS:
                    pg = open_page(f, w); cdp = pg.context.new_cdp_session(pg); cdp.send('DOM.enable'); cdp.send('CSS.enable')
                    doc = cdp.send('DOM.getDocument')['root']['nodeId']
                    info = pg.evaluate('''()=>{const out=[];let i=0;for(const e of document.querySelectorAll('h1,h2,h3,h4,.e-hero h1 em')){const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden'||r.width<=0||r.height<=0||!(e.textContent||'').trim())continue;const cd=e.closest('details');if(cd&&!cd.open&&!e.closest('summary'))continue;const own=s.fontFamily.indexOf('CTPlayfair')===0;e.setAttribute('data-ct-h',String(i));out.push({i,tag:e.tagName,text:e.textContent.trim().slice(0,60),own,style:s.fontStyle,weight:s.fontWeight,full:e.textContent.trim()});i++}return out}''')
                    faces = pg.evaluate("Array.from(document.fonts,f=>({family:f.family,style:f.style,status:f.status}))")
                    pf = [x for x in info if x['own']]; bad = []; nonnfc = []; uncovered = []
                    for x in pf:
                        pg.evaluate('i=>document.querySelector(`[data-ct-h="${i}"]`).scrollIntoView({block:"center"})', x['i']); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(30)
                        fonts = platform(pg, cdp, doc, f'data-ct-h="{x["i"]}"')
                        if not any(is_pf(t) for t in fonts): bad.append({'text': x['text'], 'fonts': fonts})
                        if unicodedata.normalize('NFC', x['full']) != x['full']: nonnfc.append(x['text'])
                        miss = sorted({c for c in x['full'] if ord(c) not in cm and not c.isspace() and c not in '\u00a0'})
                        if miss: uncovered.append({'text': x['text'], 'chars': ['U+%04X' % ord(c) for c in miss]})
                    check(f'HEAD-ACTUAL-{f}-{w}', bool(pf) and not bad, {'playfairHeadings': len(pf), 'allHeadings': len(info), 'notPlayfairRendered': bad})
                    check(f'HEAD-NFC-{f}-{w}', not nonnfc, nonnfc)
                    # Characters Playfair lacks are allowed only if delegated (U+20AB / U+031B) and then must come from Inter.
                    check(f'HEAD-COVERAGE-{f}-{w}', all(set(u['chars']) <= {'U+20AB', 'U+031B'} for u in uncovered), uncovered)
                    check(f'HEAD-FACES-LOADED-{f}-{w}', any(t['family'] == 'CTPlayfair' and t['status'] == 'loaded' for t in faces), faces)
                    pg.close()
            # 2. Hero italic + weights on home (desktop + mobile)
            for w in WIDTHS:
                pg = open_page('index.html', w); cdp = pg.context.new_cdp_session(pg); cdp.send('DOM.enable'); cdp.send('CSS.enable'); doc = cdp.send('DOM.getDocument')['root']['nodeId']
                d = pg.evaluate('''()=>{const h=document.querySelector('.e-hero h1');const em=h.querySelector('em,i,.e-italic')||null;if(em)em.setAttribute('data-ct-em','1');h.setAttribute('data-ct-h1','1');return {h1:h.textContent.trim(),h1w:getComputedStyle(h).fontWeight,hasEm:!!em,emStyle:em?getComputedStyle(em).fontStyle:null,emText:em?em.textContent.trim():null,faces:Array.from(document.fonts,f=>f.family+'|'+f.style+'|'+f.status)}}''')
                up = platform(pg, cdp, doc, 'data-ct-h1')
                check(f'HERO-UPRIGHT-RENDER-{w}', any(is_pf(t) for t in up) and d['h1w'] in ('700', '600', '800'), {'h1': d['h1'], 'weight': d['h1w'], 'fonts': up})
                if d['hasEm']:
                    it = platform(pg, cdp, doc, 'data-ct-em')
                    check(f'HERO-ITALIC-FACE-{w}', d['emStyle'] == 'italic' and any(is_pf(t) for t in it) and any(s.startswith('CTPlayfair|italic|loaded') for s in d['faces']), {'em': d['emText'], 'fonts': it, 'faces': d['faces']})
                pg.close()
            # 2b. Headings inside closed <details> are not rendered; open them and verify actual Playfair render
            for w in WIDTHS:
                pg = open_page('index.html', w); cdp = pg.context.new_cdp_session(pg); cdp.send('DOM.enable'); cdp.send('CSS.enable'); doc = cdp.send('DOM.getDocument')['root']['nodeId']
                n = pg.evaluate('''()=>{let c=0;for(const d of document.querySelectorAll('details'))d.open=true;for(const e of document.querySelectorAll('details h1,details h2,details h3')){if(getComputedStyle(e).fontFamily.indexOf('CTPlayfair')===0){e.scrollIntoView({block:'center'});e.setAttribute('data-ct-d',String(c));c++}}return c}''')
                pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(50); bad = []
                for i in range(n):
                    pg.evaluate('i=>document.querySelector(`[data-ct-d="${i}"]`).scrollIntoView({block:"center"})', i); fonts = platform(pg, cdp, doc, f'data-ct-d="{i}"')
                    if not any(is_pf(t) for t in fonts): bad.append(fonts)
                check(f'HEAD-ACTUAL-DETAILS-OPEN-index.html-{w}', n >= 1 and not bad, {'headingsInDetails': n, 'bad': bad}); pg.close()
            # 3. Synthetic NFC / NFD / fallback probes using the real title variable
            pg = open_page('index.html', 1440); cdp = pg.context.new_cdp_session(pg); cdp.send('DOM.enable'); cdp.send('CSS.enable'); doc = cdp.send('DOM.getDocument')['root']['nodeId']
            def probe(idn, text, style='normal', weight=700):
                pg.evaluate('''([id,t,st,wt])=>{const d=document.createElement('div');d.id=id;d.setAttribute('data-ct-probe',id);d.style.cssText='position:fixed;left:0;top:0;background:#fff;z-index:99999;font:'+st+' '+wt+' 32px var(--e-title)';d.textContent=t;document.body.append(d)}''', [idn, text, style, weight])
                pg.evaluate('document.fonts.ready'); nid = cdp.send('DOM.querySelector', {'nodeId': doc, 'selector': f'[data-ct-probe="{idn}"]'})['nodeId']
                fonts = cdp.send('CSS.getPlatformFontsForNode', {'nodeId': nid})['fonts']; pg.evaluate('id=>document.getElementById(id).remove()', idn); return fonts
            for n, t in enumerate(TITLES):
                nfc = unicodedata.normalize('NFC', t)
                fo = probe(f'nfc{n}', nfc); check(f'PROBE-NFC-{n}-{t}', fo and all(is_pf(x) for x in fo), fo)
                fi = probe(f'nfci{n}', nfc, 'italic', 700); check(f'PROBE-NFC-ITALIC-{n}-{t}', fi and all(is_pf(x) for x in fi), fi)
                nfd = unicodedata.normalize('NFD', t); fd = probe(f'nfd{n}', nfd)
                # NFD of these titles uses only U+0300-0323 marks which Playfair has; must still be Playfair (documented behaviour).
                check(f'PROBE-NFD-NO-HORN-{n}-{t}', bool(fd) and all(is_pf(x) for x in fd), {'fonts': fd, 'hasHorn': '\u031b' in nfd})
            # NFD with U+031B: Playfair lacks the combining horn glyph, but Chromium/HarfBuzz canonically composes o+U+031B -> U+01A1 which Playfair has.
            # Record the ACTUAL behaviour; the page still normalises headings to NFC. Fail only if a non-heading, non-Inter fallback is used (tofu risk).
            horn = probe('horn', 'Th' + 'o\u031b' + ' tu\u031b', 'normal', 700)
            ok_h = bool(horn) and all(is_pf(x) or ('Inter' in x['familyName'] and x['isCustomFont']) for x in horn)
            check('PROBE-NFD-HORN-ACTUAL-BEHAVIOUR', ok_h, {'fonts': horn, 'note': 'shaper composition observed; NFC remains the guaranteed path'})
            dong = probe('dong', '12.500.000 ₫', 'normal', 700)
            check('PROBE-DONG-FROM-INTER', any(x['isCustomFont'] and 'Inter' in x['familyName'] and x['glyphCount'] > 0 for x in dong), dong)
            dong_only = probe('dong-only', '\u20ab', 'normal', 700)
            check('PROBE-DONG-NOT-PLAYFAIR-SYNTH', dong_is_inter_not_playfair(dong_only),
                  {'fonts': dong_only, 'probe': 'U+20AB only; digits may legitimately use Playfair in the mixed string'})
            pg.close()
            # 4. Computed font properties preserved
            pg = open_page('index.html', 1440)
            k = pg.evaluate("({kern:getComputedStyle(document.body).fontKerning,title:getComputedStyle(document.documentElement).getPropertyValue('--e-title'),body:getComputedStyle(document.documentElement).getPropertyValue('--e-body')})")
            check('KERNING-AND-STACKS', k['kern'] == 'normal' and 'CTPlayfair' in k['title'] and 'CTInter' in k['body'] and 'serif' in k['title'], k); pg.close()
            # 5. NEGATIVE: block Playfair file -> real-render check must detect failure
            for w in WIDTHS:
                pg = open_page('index.html', w, block=True); cdp = pg.context.new_cdp_session(pg); cdp.send('DOM.enable'); cdp.send('CSS.enable'); doc = cdp.send('DOM.getDocument')['root']['nodeId']
                pg.evaluate("document.querySelector('.e-hero h1').setAttribute('data-ct-h1','1')")
                fonts = platform(pg, cdp, doc, 'data-ct-h1'); st = pg.evaluate("Array.from(document.fonts,f=>f.family+'|'+f.style+'|'+f.status)")
                check(f'NEG-BLOCKED-PLAYFAIR-DETECTED-{w}', not any(is_pf(t) for t in fonts) and not any(s.startswith('CTPlayfair|normal|loaded') for s in st), {'fonts': fonts, 'faces': st, 'meaning': 'detector reports FAIL condition when font does not load'})
                pg.close()
            b.close()
    finally:
        srv.shutdown()
        (a.out / 'RESULTS.json').write_text(json.dumps({'cases': cases, 'totals': {k: sum(c['status'] == k for c in cases) for k in ('PASS', 'FAIL', 'SKIP', 'NOT_RUN')}}, ensure_ascii=False, indent=2))
    return int(any(c['status'] == 'FAIL' for c in cases))

if __name__ == '__main__': sys.exit(main())
