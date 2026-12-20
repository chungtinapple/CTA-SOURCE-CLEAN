# ACCESSIBILITY CLOSURE REPORT — RC3-E (Claude, account 2)
Status: **PARTIAL** — automated/structural evidence only; no WCAG conformance claim. Owner/assistive-technology review pending.

## Tooling and limits (honest)
- Chromium 158 + Playwright 1.63: available. **axe-core and Lighthouse: NOT available** (no network). Therefore the four rules were reproduced with a *custom* Playwright detector (`evidence/rc3e_claude2/accessibility/a11y4.py`) — an approximation of axe logic, **not axe-core**. Its validity was checked: on the BEFORE build it reproduced the exact elements and values Lighthouse/axe recorded historically (e.g. `#stale-price-warning` contrast 1.59, `aria-expanded` on `input#p4-live-search`, footer `h3` after `h1`, the Zalo/“Tra cứu”/cart/brand label mismatches).
- Known detector limits: contrast is only evaluated on solid backgrounds (432 text nodes over images/gradients were skipped); aria-allowed-attr is a limited table. A real axe-core run remains required for sign-off.
- Historical Lighthouse selectors came from `evidence/rc3e_claude/audits/lighthouse/*.json` (prior Claude run; source fingerprint of that run not recorded).

## Findings → cause → fix (28 pages × 360px & 1280px)
| Rule | Root cause | Fix | Before | After |
|---|---|---|---|---|
| color-contrast | `#stale-price-warning` used dark-theme `#FCA5A5` on light bg (1.59:1) — `index.html` inline CSS | `color:#74283D` (palette burgundy) | 2 | 0 |
| color-contrast (NEW, not in Lighthouse) | `storefront.css` `.panel p{color:#d7c8d2}` leftover dark theme on ivory panels (1.57:1) at `dat-hang.html`, `thanh-toan.html` | `.ct-premium .panel p{color:var(--e-muted)}` in premium.css | 8 | 0 |
| aria-allowed-attr | `aria-expanded` on `<input type=search>` without role | `role="combobox" aria-autocomplete="list"` (template `tools/mau/home-header.mau.html`); existing JS keeps aria-expanded in sync | 4 | 0 |
| label-content-name-mismatch | aria-label not containing visible text: footer “Tra cứu hồ sơ”; Zalo “Tư vấn Zalo”; cart badge “0”/“Giỏ lựa chọn 0”; logo+slogan | footer link: aria-label removed; Zalo: “Tư vấn Zalo, mở trong tab mới”; cart label now `Giỏ lựa chọn N iPhone` synced by `shopping-e3.js`; brand label includes slogan | 146 | 0 |
| heading-order | footer `<h3>` directly after `<h1>` | `<h2 class="e-footer-title">` (premium.py) with CSS reproducing the old h3 look | 6 | 0 |
Footer heading computed style verified unchanged except `index.html` letter-spacing −0.15px→normal (visually imperceptible).

## Additional checks (post-fix, 56 page×viewport runs)
- Form controls without accessible name: 0. `main` landmark = 1 and `h1` = 1 on every page. `html lang` present. No horizontal overflow at 320/360/390/480/768/1024/1280/1440/1920 on 7 key pages (scrollWidth ≤ clientWidth; no overflow hidden used to mask — note some pages keep pre-existing `overflow-x:hidden/clip` on html/body, not changed).
- Keyboard: Tab walk (≤70 stops/page): every focus stop has a visible outline or box-shadow indicator; 0 stops without indicator. (Indicator presence, not contrast of the indicator.)
- Target size: <24px targets 36 → 0 (`.e4-text-link`, standalone `dd>a` links given min-height 44px). Targets <44px: 863/2987 remain (WCAG 2.2 AA 2.5.8 requires 24px; 44px is best-practice/AAA) — recorded, not changed (design decision).
- Dynamic states (index, 390 & 1280): combobox aria-expanded false→true on typing, back to false on Escape; cart label `0 → 2` after two items in sessionStorage. 8/8 PASS.
- Re-run on fixed source: A21 12+308+308 PASS/0 FAIL; A22–A23 108 PASS (4 NOT_RUN); A24 21 PASS; A25 110 PASS; A26 33 PASS (2 NOT_RUN); 0 FAIL. Test change: only the Zalo *selector* in 3 tests (`a[aria-label=…]`→`a[href*="zalo.me"]`); assertions untouched.

## Not done / not claimed
No screen-reader testing, no real axe-core, no contrast of focus indicator, no 200%/400% native browser zoom, no reduced-motion/forced-colors audit. Overall WCAG conformance: **not claimed**.
Environment note: A24/A25 need Python `brotli`; unavailable offline → decompress-only shim (Node zlib) outside the source tree (`ENV-SHIM-…py`) was used for reading WOFF2.
