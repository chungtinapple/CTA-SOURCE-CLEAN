# PERFORMANCE CLOSURE REPORT — RC3-E (Claude, account 2)
Status: **PARTIAL** — CLS target met in lab; mobile LCP target NOT met on the category page. Lab only; no field data; INP not measured.

## Method and limits
- **Not Lighthouse** (unavailable offline). Custom harness `evidence/rc3e_claude2/performance/perf.py`: Chromium 158, CDP Slow-4G (1.6 Mbps down / 750 Kbps up / 150 ms RTT), CPU x4, 412x823 @2.625 mobile UA, cold cache, local gzip server (Cloudflare-style compression approximated; no HTTP/2, no CDN, no brotli). 5 runs per page, median reported. LCP/CLS/FCP from PerformanceObserver.
- Numbers are **not comparable** with historical Lighthouse (home 5.7s, category 6.0s, product 3.8s, cart/trade-in 1.9s). One discrepancy is unexplained: historical Lighthouse CLS for the category page was 0.03 vs 0.55 here before the fix.
- INP: not measured (needs real interaction/field data). TBT was not substituted.
- Real-user (CrUX/RUM) data: none.

## Results (median of 5, lab)
| Page | LCP before | LCP after | CLS before | CLS after | LCP element |
|---|---|---|---|---|---|
| index.html | 1348 ms | 1288 ms | 0.0073 | 0.0073 | hero mobile webp (unchanged, HD preserved) |
| iphone.html (category) | 3156 ms | **2768 ms** | **0.554** | **0.057** | product card image (JS-rendered) |
| may/up_15pm_256.html | 1020 ms | 864 ms | 0.0003 | 0.0003 | product image |
| gio-hang.html | 888 ms | 768 ms | 0.0001 | 0.0001 | text (p) |
| thu-cu-doi-moi.html | 900 ms | 792 ms | 0.0012 | 0.0012 | h1 |
Target LCP <= 2.5 s: met on 4/5 pages in lab; **category 2.77 s misses**. CLS <= 0.1: met on all.

## Root causes (measured)
1. **CLS 0.55 (category):** `#sec-may-moi-wrap` grows 54px -> 335px when JS renders `#p4-new-grid`/`#p4-store-grid` (~2.1 s), pushing the in-viewport footer. Fix: `.ct-grid-4:empty,.ct-grid-5:empty{min-height:70vh}` (premium.css). With zero search results the sections are hidden (height 0) - no blank gap (verified).
2. **Bandwidth contention:** two hidden images (`#wizard-live-model-img`, `#p4-detail-img`) were fetched at page start. Fix: `loading="lazy"` (index.html -> iphone.html). Verified wizard image still loads (800x600), no page errors. Gain ~0.2 s.
3. **Remaining LCP chain (not fixed):** app JS 273 KB raw / 58 KB gz finishes ~1.95 s, executes ~0.3 s at CPU x4, then renders the grid and requests product images (2.4-3.2 s).
4. **Fonts are not the main cause:** diagnostic (no code change) blocking all woff2 lowered category LCP only 2976 -> 2584 ms; blocking Inter alone: no gain. Playfair is not the bottleneck. Inter (344 KB) does compete for bandwidth (~0.4 s combined).
5. `fetchpriority="high"` on the app script: no measurable effect (not applied).

## Options NOT applied (need owner decision - architecture/asset changes)
- Split/defer the 273 KB inline app bundle or render the first product row in static HTML.
- Subset Inter (Latin + Vietnamese + currency) to cut 344 KB; touches an owner-approved font asset; must keep the strict 245-char test green.
- Real Lighthouse + field measurement on Cloudflare Pages.
Protected resources, hero HD, Inter and Playfair untouched.
