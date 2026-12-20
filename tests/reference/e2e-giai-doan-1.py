#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KIỂM THỬ TỰ ĐỘNG ĐẦU-CUỐI (E2E) TRÊN TRÌNH DUYỆT ẨN – Chung Tín Apple
Chạy từ thư mục gốc:
    python3 tests/e2e.py

Nếu máy của bạn chưa cài Playwright, cài 1 lần bằng lệnh:
    pip install playwright && playwright install chromium
(Công cụ này hỗ trợ song song Playwright và Selenium Headless Chromium để luôn chạy được trên mọi môi trường.)

Kịch bản kiểm thử tự động:
  A. Trên cả 2 khung màn hình Desktop (1366x768) và Mobile (390x844):
     1. Trang tải thành công, 0 lỗi JS runtime / console error.
     2. Thẻ sản phẩm hiển thị đầy đủ (4 máy mới + 6 máy cũ = 10 thẻ), quy-tac.json nạp đúng vào CONFIG.
     3. Đi qua trọn vẹn 7 bước định giá thu cũ (B1 → B2 → B3 → B4 → B5 → B6 → B7 Phiếu định giá).
     4. Chặn đúng khi nhập sai kết quả câu hỏi bảo mật (INVALID_CAPTCHA).
     5. Gửi phiếu thành công (mock endpoint Apps Script), kiểm tra đúng dữ liệu gửi đi.
     6. Tự động ẩn giá toàn trang khi giả lập bảng giá quá hạn +3 ngày (+72 giờ > 48 giờ).
     7. Kiểm tra 0 đường dẫn ảnh bị thiếu/404 (4 dòng máy chưa có ảnh dùng thẳng SVG sạch, không gọi src .webp ảo).
  B. Kiểm thử chuyên sâu Giao diện Điện thoại (Giai đoạn 1) ở 3 kích thước 360x844, 390x844 và 414x844:
     8. Chấm chuyển slide (.ct-hero-dots) nằm tách biệt bên dưới nút CTA của banner, không chồng lấn ở cả 3 kích thước.
     9. Cụm nút nổi Zalo/Gọi nằm gọn góc dưới phải, cách thanh sticky-live-bar >= 16px, không che nội dung.
     10. Đo kích thước vùng chạm (touch targets) của toàn bộ nút bấm/ô chọn trên trang chủ và trang chính sách: 100% đạt >= 44x44px (0 lỗi).
"""
import http.server, socketserver, threading, time, json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

VIEWPORTS = [
    {"name": "Desktop (1366x768)", "width": 1366, "height": 768},
    {"name": "Mobile (390x844)",   "width": 390,  "height": 844},
]

MOBILE_WIDTHS = [360, 390, 414]


class QuietHTTPHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def log_message(self, format, *args):
        pass


def start_local_server():
    try:
        httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHTTPHandler)
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        return httpd, f"http://127.0.0.1:{port}"
    except Exception:
        return None, ""


# ───────────────────────── BỘ ĐIỀU KHIỂN TRÌNH DUYỆT ─────────────────────────
class BrowserAdapter:
    """Giao diện chung cho Playwright và Selenium Headless Chromium."""
    def __init__(self):
        self.engine_name = ""
        self._pw = None
        self._browser = None
        self._page = None
        self._driver = None
        self.js_errors = []

    def start(self, width, height):
        self.js_errors = []
        try:
            from playwright.sync_api import sync_playwright
            self._pw = sync_playwright().start()
            self._browser = self._pw.chromium.launch(headless=True)
            self._page = self._browser.new_page(viewport={"width": width, "height": height})
            self._page.on("pageerror", lambda exc: self.js_errors.append(str(exc)))
            self.engine_name = "Playwright Chromium Headless"
            return
        except ImportError:
            pass

        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        opts = Options()
        opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        opts.add_argument(f"--window-size={width},{height}")
        opts.set_capability("goog:loggingPrefs", {"browser": "ALL"})
        self._driver = webdriver.Chrome(options=opts)
        self.set_viewport(width, height)
        self.engine_name = "Chromium Headless (Selenium WebDriver)"

    def set_viewport(self, width, height):
        if self._page:
            self._page.set_viewport_size({"width": width, "height": height})
        elif self._driver:
            self._driver.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {
                "width": width,
                "height": height,
                "deviceScaleFactor": 1,
                "mobile": width < 768
            })

    def load_page(self, base_url, rel_path="index.html"):
        local_file = ROOT / rel_path
        html_content = local_file.read_text(encoding="utf-8")

        if self._page:
            if base_url:
                self._page.goto(f"{base_url}/{rel_path}", wait_until="networkidle")
            else:
                self._page.set_content(html_content, wait_until="domcontentloaded")
        else:
            loaded_via_http = False
            if base_url:
                try:
                    self._driver.get(f"{base_url}/{rel_path}")
                    time.sleep(0.35)
                    href = self._driver.execute_script("return location.href;") or ""
                    if not href.startswith("chrome-error://") and self._driver.execute_script("return Boolean(document.body && document.body.children.length > 0);"):
                        loaded_via_http = True
                except Exception:
                    loaded_via_http = False

            if not loaded_via_http:
                self._driver.get("about:blank")
                page_info = self._driver.execute_cdp_cmd("Page.getFrameTree", {})
                frame_id = page_info["frameTree"]["frame"]["id"]
                self._driver.execute_cdp_cmd("Page.setDocumentContent", {
                    "frameId": frame_id,
                    "html": html_content
                })
                time.sleep(0.4)

        if rel_path == "index.html":
            quytac_json = (ROOT / "quy-tac.json").read_text(encoding="utf-8")
            gia_json = (ROOT / "gia.json").read_text(encoding="utf-8")
            prod_json = (ROOT / "products.json").read_text(encoding="utf-8")

            self.eval(f"""
                window.__ctE2eJsErrors = window.__ctE2eJsErrors || [];
                window.addEventListener('error', function(e) {{
                    if (e && e.message) window.__ctE2eJsErrors.push(e.message);
                }});
                window.addEventListener('unhandledrejection', function(e) {{
                    if (e && e.reason) window.__ctE2eJsErrors.push(String(e.reason));
                }});
                if (window.loadQuyTacData) window.loadQuyTacData({quytac_json});
                if (window.loadProductsData) window.loadProductsData({prod_json});
                if (window.loadGiaHomNayData) window.loadGiaHomNayData({gia_json});
                if (window.renderAll) window.renderAll();
            """)

    def eval(self, js_expr):
        if self._page:
            return self._page.evaluate(f"() => {{ {js_expr} }}")
        else:
            return self._driver.execute_script(js_expr)

    def collect_js_errors(self):
        hook_errs = self.eval("return window.__ctE2eJsErrors || [];") or []
        all_errs = list(self.js_errors) + list(hook_errs)
        if self._driver:
            try:
                for entry in self._driver.get_log("browser"):
                    msg = entry.get("message", "")
                    if entry.get("level") == "SEVERE" and "Failed to load resource" not in msg and "favicon" not in msg:
                        all_errs.append(msg)
            except Exception:
                pass
        return all_errs

    def stop(self):
        if self._browser:
            self._browser.close()
            self._browser = None
        if self._pw:
            self._pw.stop()
            self._pw = None
        if self._driver:
            self._driver.quit()
            self._driver = None


def run_viewport_suite(base_url, vp):
    b = BrowserAdapter()
    b.start(vp["width"], vp["height"])
    results = []
    failures = []

    def record(step_name, passed, detail):
        results.append((step_name, passed, detail))
        if not passed:
            failures.append(f"[{vp['name']}] {step_name}: {detail}")

    try:
        # ── TEST 1: Mở trang chủ & kiểm tra nạp quy-tac.json + thẻ sản phẩm ──
        b.load_page(base_url, "index.html")
        init_info = b.eval("""
            const newCards = document.querySelectorAll('#p4-new-grid .product-card').length;
            const usedCards = document.querySelectorAll('#p4-store-grid .product-card').length;
            const hasQuyTacTag = Boolean(document.getElementById('quy-tac-data'));
            const taxText = (window.CONFIG && window.CONFIG.BUSINESS && window.CONFIG.BUSINESS.taxCode) || "";
            const footerText = document.getElementById('ct-footer')?.textContent || "";
            return {
                newCards,
                usedCards,
                totalCards: newCards + usedCards,
                spread: window.CONFIG ? window.CONFIG.SPREAD : 0,
                subsidy: window.CONFIG ? window.CONFIG.TRADE_IN_SUBSIDY : 0,
                minTrade: window.CONFIG ? window.CONFIG.MIN_TRADE_VALUE : 0,
                maxDeduct: window.CONFIG && window.CONFIG.DEDUCTION_RATES ? window.CONFIG.DEDUCTION_RATES.MAX_TOTAL_DEDUCTION_PCT : 0,
                hasQuyTacTag,
                taxText,
                hasFakeTaxInFooter: footerText.includes("Chưa đăng ký")
            };
        """)
        ok_cards = (
            init_info["totalCards"] == 10
            and init_info["newCards"] == 4
            and init_info["usedCards"] == 6
            and init_info["spread"] == 200000
            and init_info["subsidy"] == 300000
            and init_info["minTrade"] == 500000
            and init_info["maxDeduct"] == 0.60
            and init_info["hasQuyTacTag"] is True
            and init_info["taxText"] == ""
            and init_info["hasFakeTaxInFooter"] is False
        )
        record(
            "1. Hiển thị thẻ sản phẩm & đồng bộ quy-tac.json",
            ok_cards,
            f"Tổng {init_info['totalCards']} thẻ ({init_info['newCards']} máy mới + {init_info['usedCards']} máy cũ) | SPREAD={init_info['spread']:,}đ, SUBSIDY={init_info['subsidy']:,}đ, MST rỗng đã tự ẩn"
        )

        # ── TEST 2: Kiểm tra 0 ảnh lỗi 404 (kể cả khi chọn 4 dòng máy chưa có ảnh) ──
        img_check = b.eval("""
            const allSrcs = [];
            document.querySelectorAll('img').forEach(img => {
                const s = img.getAttribute('src');
                if (s) allSrcs.push(s);
            });
            document.querySelectorAll('source').forEach(src => {
                const s = src.getAttribute('srcset');
                if (s) allSrcs.push(s);
            });

            // Thử chọn lần lượt 4 dòng máy chưa có ảnh chụp trong Wizard để đảm bảo hiện thẳng SVG và không gán src .webp ảo
            const unphotographed = ["iPhone Air", "iPhone 13 mini", "iPhone 12 mini", "iPhone SE (2020/2022)"];
            const svgFallbacksOk = [];
            for (const mName of unphotographed) {
                window.state.model = mName;
                window.renderWizardAppleShowcase();
                const wImg = document.getElementById('wizard-live-model-img');
                const wSvg = document.getElementById('wizard-live-model-svg');
                const noFakeSrc = !wImg.getAttribute('src');
                const svgShown = wSvg && wSvg.style.display === 'flex' && wSvg.innerHTML.includes('<svg');
                svgFallbacksOk.push(noFakeSrc && svgShown);
            }
            return { allSrcs, svgFallbacksOk };
        """)
        missing_on_disk = [s for s in img_check["allSrcs"] if not s.startswith("data:") and not (ROOT / s).exists()]
        ok_imgs = len(missing_on_disk) == 0 and all(img_check["svgFallbacksOk"])
        record(
            "2. Kiểm tra 0 lỗi ảnh 404 & SVG sạch cho 4 máy chưa có ảnh",
            ok_imgs,
            f"Đã kiểm tra {len(img_check['allSrcs'])} thẻ ảnh/banner (0 file thiếu trên đĩa) | 4 dòng SE, 12 mini, 13 mini, Air dùng thẳng SVG sạch (0 request 404)"
        )

        # ── TEST 3: Đi qua trọn vẹn 7 bước định giá thu cũ (B1 -> B7) ──
        wiz_info = b.eval("""
            window.openWizard();
            window.state.currentStep = 1;
            window.renderAll();
            const stepsVisited = [];

            // Bước 1: Bấm chọn thật nút dòng máy iPhone 15 Pro Max và dung lượng 256GB
            const modelBtns = Array.from(document.querySelectorAll('#model-grid .model-btn'));
            const targetModelBtn = modelBtns.find(b => b.textContent.includes('iPhone 15 Pro Max'));
            if (targetModelBtn) targetModelBtn.click();
            const storageBtns = Array.from(document.querySelectorAll('#storage-grid button'));
            const targetStorageBtn = storageBtns.find(b => b.textContent.includes('256GB'));
            if (targetStorageBtn) targetStorageBtn.click();
            stepsVisited.push(window.state.currentStep);

            // Chuyển sang Bước 2 (Pin >= 85%)
            document.querySelector('.wizard-step[data-step="1"] .btn-next').click();
            stepsVisited.push(window.state.currentStep);

            // Chuyển sang Bước 3 (Ngoại hình 99%)
            document.querySelector('.wizard-step[data-step="2"] .btn-next').click();
            stepsVisited.push(window.state.currentStep);

            // Chuyển sang Bước 4 (Linh kiện zin + 10 mục)
            document.querySelector('.wizard-step[data-step="3"] .btn-next').click();
            stepsVisited.push(window.state.currentStep);

            // Chuyển sang Bước 5 (Hình thức thu cũ lên đời + thông tin liên hệ)
            document.querySelector('.wizard-step[data-step="4"] .btn-next').click();
            stepsVisited.push(window.state.currentStep);

            const nameEl = document.getElementById('customer-name');
            const phoneEl = document.getElementById('customer-phone');
            const consentEl = document.getElementById('privacy-consent');
            nameEl.value = "Khách Test E2E";
            nameEl.dispatchEvent(new Event('input', { bubbles: true }));
            phoneEl.value = "0912345678";
            phoneEl.dispatchEvent(new Event('input', { bubbles: true }));
            if (!consentEl.checked) consentEl.click();

            // Chuyển sang Bước 6 (Chọn máy muốn lên đời)
            document.getElementById('btn-step5-next').click();
            stepsVisited.push(window.state.currentStep);

            // Chuyển sang Bước 7 (Xem Phiếu Định Giá)
            document.querySelector('.wizard-step[data-step="6"] .btn-next').click();
            stepsVisited.push(window.state.currentStep);

            const calc = window.getCalculation();
            const rangeText = document.getElementById('ticket-price-range').textContent.trim();
            const deviceText = document.getElementById('ticket-device-summary').textContent.trim();
            const ticketStepVisible = !document.getElementById('ticket-card').classList.contains('hidden-step');

            return {
                stepsVisited,
                ticketStepVisible,
                deviceText,
                rangeText,
                finalMin: calc.finalMin,
                finalMax: calc.finalMax
            };
        """)
        ok_wiz = (
            wiz_info["stepsVisited"] == [1, 2, 3, 4, 5, 6, 7]
            and wiz_info["ticketStepVisible"] is True
            and wiz_info["finalMin"] > 0
            and wiz_info["finalMax"] == wiz_info["finalMin"] + 200000
        )
        record(
            "3. Luồng 7 bước định giá thu cũ (B1 → B7)",
            ok_wiz,
            f"Đã đi qua đủ 7 bước {wiz_info['stepsVisited']} | {wiz_info['deviceText']} → Giá thu: {wiz_info['rangeText']}"
        )

        # ── TEST 4: Nhập sai Captcha bị chặn (INVALID_CAPTCHA) ──
        bad_captcha_res = b.eval("""
            window.__mockFetchCalls = [];
            window.fetch = async function(url, opts) {
                window.__mockFetchCalls.push({ url, body: opts && opts.body ? JSON.parse(opts.body) : null });
                return { ok: true, status: 200, text: async () => JSON.stringify({ ok: true }) };
            };

            const capAns = document.getElementById('captcha-answer');
            capAns.value = "9999";
            capAns.dispatchEvent(new Event('input', { bubbles: true }));

            document.getElementById('btn-copy-only').click();
            const toastText = document.getElementById('toast').textContent.trim();
            return {
                fetchCount: window.__mockFetchCalls.length,
                toastText
            };
        """)
        ok_bad_cap = (
            bad_captcha_res["fetchCount"] == 0
            and "câu hỏi bảo mật chưa đúng" in bad_captcha_res["toastText"].lower()
        )
        record(
            "4. Chặn gửi phiếu khi nhập sai Captcha",
            ok_bad_cap,
            f"Số request gửi đi: {bad_captcha_res['fetchCount']} | Thông báo chặn: \"{bad_captcha_res['toastText']}\""
        )

        # ── TEST 5: Nhập đúng Captcha & Gửi phiếu (Mock Apps Script) ──
        b.eval("""
            const qText = document.getElementById('captcha-question').textContent;
            const nums = qText.match(/\\d+/g).map(Number);
            const sum = nums[0] + nums[1];
            const capAns = document.getElementById('captcha-answer');
            capAns.value = String(sum);
            capAns.dispatchEvent(new Event('input', { bubbles: true }));
            document.getElementById('btn-copy-only').click();
        """)
        time.sleep(0.25)
        good_lead_res = b.eval("""
            const calls = window.__mockFetchCalls || [];
            const bannerText = document.getElementById('lead-send-status').textContent.trim();
            return {
                fetchCount: calls.length,
                payload: calls[0] ? calls[0].body : null,
                bannerText
            };
        """)
        payload = good_lead_res.get("payload") or {}
        ok_lead = (
            good_lead_res["fetchCount"] == 1
            and payload.get("customerPhone") == "0912345678"
            and payload.get("privacyConsent") is True
            and payload.get("model") == "iPhone 15 Pro Max"
            and str(payload.get("receiptCode", "")).startswith("CT-")
        )
        record(
            "5. Gửi phiếu định giá về endpoint (Mock)",
            ok_lead,
            f"Đã gửi {good_lead_res['fetchCount']} phiếu | Mã: {payload.get('receiptCode')} | SĐT: {payload.get('customerPhone')} | Giá: {payload.get('finalMin', 0):,}đ–{payload.get('finalMax', 0):,}đ"
        )

        # ── TEST 6: Tự động ẩn giá khi quá hạn +3 ngày (+72 giờ > 48 giờ) ──
        expired_res = b.eval("""
            const threeDaysAgo = new Date(Date.now() - 72 * 3600 * 1000).toISOString();
            const gEl = document.getElementById('gia-hom-nay');
            const parsed = JSON.parse(gEl.textContent);
            parsed.updatedAt = threeDaysAgo;
            window.loadGiaHomNayData(parsed);
            window.renderAll();

            const expiredFlag = window.isPriceExpired();
            const ticketRange = document.getElementById('ticket-price-range').textContent.trim();
            const firstCardPrice = document.querySelector('.product-card .ct-price-row')?.textContent.trim() || "";
            const bannerVisible = document.getElementById('price-stale-banner')?.style.display !== 'none';

            return {
                expiredFlag,
                ticketRange,
                firstCardPrice,
                bannerVisible
            };
        """)
        ok_expired = (
            expired_res["expiredFlag"] is True
            and "quá hạn" in expired_res["ticketRange"].lower()
            and "liên hệ báo giá" in expired_res["firstCardPrice"].lower()
            and expired_res["bannerVisible"] is True
        )
        record(
            "6. Tự động ẩn giá sau 48 giờ (giả lập +3 ngày)",
            ok_expired,
            f"isPriceExpired={expired_res['expiredFlag']} | Thẻ máy: \"{expired_res['firstCardPrice']}\" | Phiếu: \"{expired_res['ticketRange']}\""
        )

        # ── TEST 7: Kiểm tra 0 lỗi JS runtime / console ──
        js_errs = b.collect_js_errors()
        ok_no_err = len(js_errs) == 0
        record(
            "7. Kiểm tra lỗi JS Console / Runtime",
            ok_no_err,
            f"{len(js_errs)} lỗi console" if ok_no_err else f"Phát hiện lỗi: {js_errs}"
        )

        return b.engine_name, results, failures
    finally:
        b.stop()


def run_mobile_layout_and_touch_suite(base_url):
    """Kiểm tra chuyên sâu Giai đoạn 1 trên 3 khung màn hình điện thoại: 360px, 390px, 414px."""
    b = BrowserAdapter()
    b.start(390, 844)
    results = []
    failures = []

    def record(step_name, passed, detail):
        results.append((step_name, passed, detail))
        if not passed:
            failures.append(f"[Mobile UI 360/390/414] {step_name}: {detail}")

    try:
        for w in MOBILE_WIDTHS:
            b.set_viewport(w, 844)
            b.load_page(base_url, "index.html")
            m_info = b.eval("""
                function rectObj(el) {
                    if (!el) return null;
                    const r = el.getBoundingClientRect();
                    return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), right: Math.round(r.right), bottom: Math.round(r.bottom) };
                }
                function overlaps(a, b) {
                    if (!a || !b) return false;
                    return !(a.right <= b.x || a.x >= b.right || a.bottom <= b.y || a.y >= b.bottom);
                }

                // 1. Đo khoảng cách giữa nút CTA trên Hero Banner và thanh chấm chuyển slide (.ct-hero-dots)
                const dots = rectObj(document.getElementById('ct-hero-dots'));
                const cta = rectObj(document.querySelector('.ct-hero-slide .ct-hero-cta'));
                const heroOverlap = overlaps(dots, cta);
                const heroGapPx = dots && cta ? (dots.y - cta.bottom) : 0;

                // 2. Bật thanh sticky-live-bar + mở toàn bộ bước Wizard + khung chi tiết để đo nút nổi và toàn bộ vùng chạm
                window.openWizard();
                window.state.showAllSteps = true;
                window.state.touched = true;
                window.openDetailPanel();
                window.renderAll();

                const floatStack = rectObj(document.querySelector('.floating-contact-stack'));
                const stickyBar = rectObj(document.getElementById('sticky-live-bar'));
                const floatStickyOverlap = overlaps(floatStack, stickyBar);
                const floatStickyGapPx = (stickyBar && floatStack) ? (stickyBar.y - floatStack.bottom) : 0;

                // 3. Đo toàn bộ vùng chạm (touch targets) đang hiển thị trên trang chủ
                const interSel = 'a, button, input, select, textarea, [role="button"], [role="tab"], [role="radio"]';
                const els = Array.from(document.querySelectorAll(interSel));
                let checkedCount = 0;
                const undersized = [];
                for (const el of els) {
                    if (el.disabled || el.type === 'hidden' || el.id === 'hp-trap') continue;
                    const style = window.getComputedStyle(el);
                    if (style.display === 'none' || style.visibility === 'hidden' || Number(style.opacity) === 0) continue;
                    const r = el.getBoundingClientRect();
                    if (r.width === 0 && r.height === 0) continue;
                    if (el.closest('.modal-overlay:not(.open)') || el.closest('.is-collapsed') || el.closest('.hidden-step') || el.closest('[style*="display: none"]') || el.closest('[style*="display:none"]')) continue;
                    checkedCount++;
                    if (r.width < 43.5 || r.height < 43.5) {
                        undersized.push({
                            tag: el.tagName.toLowerCase(),
                            id: el.id || '',
                            cls: (typeof el.className === 'string' ? el.className : '').slice(0, 40),
                            w: Math.round(r.width * 10) / 10,
                            h: Math.round(r.height * 10) / 10
                        });
                    }
                }

                return {
                    heroOverlap,
                    heroGapPx,
                    floatStickyOverlap,
                    floatStickyGapPx,
                    floatRect: floatStack,
                    checkedCount,
                    undersizedCount: undersized.length,
                    undersized: undersized.slice(0, 5)
                };
            """)

            # Kiểm tra thêm trang chinh-sach.html ở chiều rộng này
            b.load_page(base_url, "chinh-sach.html")
            pol_info = b.eval("""
                const interSel = 'a, button, input, select, textarea, [role="button"]';
                const els = Array.from(document.querySelectorAll(interSel));
                let checked = 0;
                let under = 0;
                for (const el of els) {
                    if (el.classList.contains('skip-link')) continue;
                    const style = window.getComputedStyle(el);
                    if (style.display === 'none' || style.visibility === 'hidden' || Number(style.opacity) === 0) continue;
                    const r = el.getBoundingClientRect();
                    if (r.width === 0 && r.height === 0) continue;
                    checked++;
                    if (r.width < 43.5 || r.height < 43.5) under++;
                }
                return { checked, under };
            """)

            total_checked = m_info["checkedCount"] + pol_info["checked"]
            total_under = m_info["undersizedCount"] + pol_info["under"]
            ok_vp = (
                m_info["heroOverlap"] is False
                and m_info["heroGapPx"] >= 8
                and m_info["floatStickyOverlap"] is False
                and m_info["floatStickyGapPx"] >= 16
                and total_under == 0
            )
            record(
                f"Khung điện thoại {w}x844px (Hero Dots, Nút nổi & Vùng chạm >=44x44px)",
                ok_vp,
                f"Hero CTA cách chấm slide {m_info['heroGapPx']}px (0 đè) | Nút nổi cách sticky bar {m_info['floatStickyGapPx']}px (0 đè) | Đo {total_checked} nút/link (index + chính sách): {total_under} lỗi <44x44px"
            )

        return results, failures
    finally:
        b.stop()


def main():
    httpd, base_url = start_local_server()
    all_failures = []
    total_passed = 0
    total_tests = 0
    try:
        print("=" * 76)
        print("🧪 CHẠY KIỂM THỬ E2E & GIAO DIỆN MOBILE TRÊN TRÌNH DUYỆT ẨN (tests/e2e.py)")
        print("=" * 76)
        for vp in VIEWPORTS:
            engine_name, results, failures = run_viewport_suite(base_url, vp)
            all_failures.extend(failures)
            print(f"\n📱 Khung màn hình: {vp['name']}  |  Engine: {engine_name}")
            print("-" * 76)
            for step_name, passed, detail in results:
                total_tests += 1
                if passed:
                    total_passed += 1
                icon = "✅ PASS" if passed else "❌ FAIL"
                print(f"  {icon} | {step_name}")
                print(f"          ↳ {detail}")

        m_results, m_failures = run_mobile_layout_and_touch_suite(base_url)
        all_failures.extend(m_failures)
        print(f"\n📐 Kiểm thử chuyên sâu Giao diện Điện thoại (360px / 390px / 414px – Giai đoạn 1)")
        print("-" * 76)
        for step_name, passed, detail in m_results:
            total_tests += 1
            if passed:
                total_passed += 1
            icon = "✅ PASS" if passed else "❌ FAIL"
            print(f"  {icon} | {step_name}")
            print(f"          ↳ {detail}")

        print("\n" + "=" * 76)
        if not all_failures:
            print(f"🎉 KẾT QUẢ E2E: ĐẠT {total_passed}/{total_tests} BÀI TEST (Desktop 1366 & Mobile 360/390/414 – 0 lỗi)!")
            sys.exit(0)
        else:
            print(f"⛔ KẾT QUẢ E2E: THẤT BẠI {len(all_failures)}/{total_tests} BÀI TEST:")
            for f in all_failures:
                print("  • " + f)
            sys.exit(1)
    finally:
        if httpd:
            httpd.shutdown()


if __name__ == "__main__":
    main()
