# REMAINING ACCEPTANCE — PARTIAL

**Không mở bán, không deploy, không RC4.**

1. PARTIAL: Inter local verified; Playfair pair BLOCKED do U+031B/U+20AB. Cần tài nguyên đạt preflight hoặc phương án title-only fallback được chủ shop duyệt. Xem WEBFONT-FINAL-REPORT.
2. NOT RUN: LCP/CLS/INP/Lighthouse chuẩn trên navigation; xem PERFORMANCE-FINAL-REPORT và lưu log trên Windows Chrome/Edge.
3. PARTIAL: A22 static 336/336, A23 stress 8/8 + 8/8 effective check PASS; native zoom 200%, screen reader VoiceOver/NVDA, touch & Safari NOT RUN. Normal viewport A21 local đạt với Inter.
4. NOT RUN: native-origin sessionStorage. Không sử dụng fixture làm chứng cứ native.
5. PENDING OWNER: duyệt hình thức và chính sách, quyền/điều kiện giao nhận, thương mại pháp lý.
6. PENDING LIVE: domain, Apps Script/Sheets/Drive, Cloudflare, ngân hàng, live capability/consent/inventory/payment/reconciliation, warranty/returns và thiết bị vật lý. Giữ nguyên 12 OWNER REQUIREMENTS, 28 criteria và backlog RC4.

## Native-origin checklist — Windows Chrome/Edge
Giải nén preview và chạy START-WEB.cmd (127.0.0.1:8000). Mở **cùng một tab**. Vào chi tiết iPhone từ danh mục; lưu 1 mẫu; kiểm count=1, thông báo chỉ quan tâm; mở giỏ; refresh; mẫu và số lượng còn đúng. Xóa, thêm mẫu khác; thêm tối đa 8 ID khác nhau, mẫu thứ chín phải bị từ chối, nút mẫu thứ chín không aria-pressed true, count vẫn 8; xóa một mẫu rồi thêm lại. DevTools Application > Session Storage: chỉ mảng ID, không giá/token/PII. Reload và điều hướng cùng tab; kiểm UI. Không nhấn tạo đơn/thanh toán. Thử Chrome và Edge, ghi phiên bản, thời điểm, URL origin, viewport, ảnh/log trước sau và PASS/FAIL/NOT RUN theo từng bước.

## Safari iPhone
Local server trong preview chỉ bind loopback, iPhone không truy cập được loopback của laptop. Không đổi bind ra LAN/Internet tự động. Dùng server cục bộ chạy trên iPhone nếu có công cụ phù hợp, hoặc **staging riêng có noindex và cờ thương mại tắt được chủ shop phê duyệt**. Không sử dụng production. Làm từng bước như Windows trong cùng tab Safari, thử touch, hướng dọc/ngang, Dynamic Type/zoom, VoiceOver, modal/focus, 0/8 mẫu, nút Zalo/tra cứu không cắt. Ghi model/iOS/Safari, origin và chứng cứ. Nếu chưa có môi trường phù hợp, giữ NOT RUN.

## Zoom 200%
Chrome/Edge menu Zoom 200% trên laptop tại chiều rộng 1280/1440 vật lý. Kiểm header, nút tìm kiếm/tra cứu/Zalo, tên dài, cart 0/8, form/FAQ, modal keyboard. Ghi innerWidth, body.scrollWidth, documentElement.scrollWidth, bounding boxes và screenshot. Không thay kết quả CSS zoom stress bằng PASS chỉ vì viewport reflow pass. Đối chiếu WCAG bằng kiểm thử thực tế.

## Local gate còn mở
Xem hồi quy mới tại REGRESSION-TEST-RESULTS.json. A22/A23/A24 đạt phạm vi local đã kiểm. Playfair, native zoom/storage/CWV và owner/live gate còn mở; không đưa lỗi chưa xử lý sang RC4 như đã giải quyết.
