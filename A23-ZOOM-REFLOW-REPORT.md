# A23 — Zoom / reflow
Nguồn cũ: 37 PASS, 8 FAIL, 1 NOT_RUN trên nguyên completion audit. Tám ca stress 390px × CSS zoom 2 giữ nguyên tại `evidence/rc3e_closure/audits/before/RESULTS.json`.

Sửa có mục tiêu `assets/e5-accessibility.css`: grid intrinsic cho secondary header giống A21; container query ở chiều rộng dưới 280 CSS px cho menu+logo, actions và search xuống dòng; thanh thông tin cho phép wrap. Không thêm overflow-x:hidden; 44px controls giữ nguyên. Desktop không sửa layout.

Nguồn mới d0491abf4f94024be9bc7208afecd45f37575f53299aa43ed1bbc1546b43b450: 8/8 ca `CMP-CSS-ZOOM200` theo predicate cũ PASS; 8/8 kiểm tra bổ sung effective CSS width 195 PASS (body.scrollWidth=195, documentElement.scrollWidth=390, header client=scroll=195; search/right tối đa 366, actions right tối đa 327 ở home/catalog, 283 ở secondary). 44/44 ca normal header 0/8 × 11 viewport × 2 trang PASS; 24/24 reflow 320/390/640 × 8 trang PASS; A21 tĩnh 308/308, tương tác 12/12. Lưu `audits/browser-closure/RESULTS.json`, `audits/A21-STATIC-ALL-PAGES.json`.

Phân biệt CSS zoom 2 tại viewport 390 (effective khoảng 195 CSS px), reflow 320/640, zoom UI Chrome/Edge 200%, WCAG reflow. Các vùng scroll ngang chủ đích như nav-series, swatches, thumbnails không được chứng nhận khả năng thao tác toàn bộ ở 195px từ phép đo header. Native browser zoom, device touch, VoiceOver/NVDA còn NOT RUN; không coi 195px là yêu cầu WCAG chuẩn hoặc kết luận WCAG 2.2 AA toàn bộ. Không thử bypass chính sách trình duyệt.
