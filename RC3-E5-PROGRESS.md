# RC3-E5 — checkpoint kỹ thuật trước hồi quy tổng

- Bắt đầu từ E4 SHA-256 `54f5e5bdb8c94bbe64ea932ee5fbed1a3086c924ab91bb3f89402f9181e6b5ef`.
- Đồng bộ cổng giao dịch mới: `assets/page.js`, `assets/product-detail.js` chỉ dẫn đến Portal đặt hàng/thanh toán khi commercialActivation, các điều kiện khác và endpoint hợp lệ. Tra cứu/bảo hành hồ sơ cũ dùng luồng riêng khi endpoint đã nghiệm thu.
- `integrations/Portal.html` chỉnh **một tệp backend** phần khởi tạo view bảo hành và thanh toán. 21/22 tệp backend còn lại không đổi; không tự báo 22/22 giữ nguyên.
- Thêm generator `tools/seo_e5.py` và stylesheet `assets/e5-accessibility.css`, bảo toàn noindex khi chưa có domain; H1/OG của danh mục độc lập; font và hero gốc chưa có HD/font tự lưu trữ đạt điều kiện.
- `tools/dung-trang.py` build ổn định và `tools/build-rc2.py` tạo Public 249 tệp trước ghi thêm báo cáo.
- E5 300 PASS, 0 FAIL, 1 NOT_RUN (origin thật bị Chromium sandbox chặn); E4 97 PASS, 0 FAIL sau sửa.
- Chưa đóng kết luận hồi quy 3.199 ca, chưa có Lighthouse field data, chưa kiểm iOS/Safari/Windows vật lý, chưa owner approval, chưa triển khai production.

**Điểm dừng an toàn:** mã nguồn E5 theo manifest mới; chỉ tiếp tục RC3-E FINAL sau khi chạy lại hồi quy và bảo toàn dữ liệu.
