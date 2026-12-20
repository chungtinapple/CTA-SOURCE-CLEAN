# RC3-E3 — trải nghiệm khách hàng và an toàn giao dịch

**Version:** `2.0.0-rc.3.e3`. **Trạng thái:** `LOCAL_TESTED_PENDING_OWNER_DESIGN_AUDIT` (phần giao dịch E3 vẫn chưa hoàn thành toàn bộ).

**Hồi quy cuối:** 2.980/2.980 chính, 118/118 BI04 bổ sung, 52/52 E2.2, 48/48 E3; test legacy navigation migrated with original preserved. Xem `evidence/rc3e3/final/FINAL-TEST-RESULTS.json`.

## Đã triển khai và có kiểm thử cục bộ

- Trang `gio-hang.html`: lưu **mẫu máy quan tâm** trong sessionStorage hoặc trong bộ nhớ trang nếu trình duyệt chặn lưu trữ; xóa/khử trùng, liên kết tới trang chi tiết. Không có dữ liệu cá nhân, giá tiền, IMEI hoặc token trong danh sách.
- Trang chi tiết: nút **Lưu mẫu máy quan tâm** và thông báo trung thực. Không giữ máy hoặc tạo đơn.
- Guest checkout: trang đặt máy có hướng dẫn bốn bước, khi thương mại chưa kích hoạt chỉ dẫn Zalo; khi đủ cờ và URL API hợp lệ chuyển giao cho **Google Apps Script Portal hiện có**. Không tạo API mua khác.
- Trang thanh toán mô tả rõ tiền mặt/chuyển khoản, trạng thái đối soát và không có QR khi chưa có đơn hợp lệ.
- Wizard thu cũ hiện có bảy bước, công thức định giá và API không thay đổi. CSS E3 làm rõ bước, nhãn và nút.
- Kiểm thử giao diện E3 trên các viewport 320–1920px với các ca an toàn nghiệp vụ và dữ liệu công khai.

## Giới hạn bắt buộc phải công khai

- **Chưa có giỏ hàng giao dịch nhiều chiếc**; tính năng mới chỉ lưu mẫu để tham khảo, backend hiện hỗ trợ đơn theo chiếc riêng lẻ.
- Giỏ lưu mẫu không đồng nghĩa chiếc READY, giá hợp lệ hay có quyền giữ; giá/nguồn/đơn chỉ xác nhận tại Portal.
- Trang tĩnh không tự thu thập tên/số điện thoại khi cờ tắt; khách chỉ nhập thông tin trong Portal khi có backend hợp lệ, checkout preview và consent.
- Không tự động thanh toán/hoàn tiền, không tự xác nhận `PAID`, không tự cấp QR từ ảnh minh họa.
- Không có nhận đơn, COD, thu cũ hoặc chuyển tiền thật. Không xác nhận Google/Cloudflare/Zalo/ngân hàng thực tế.
- Thử nghiệm trên bản dựng thật và tài nguyên localhost; không nghiệm thu trên thiết bị iOS vật lý.
- Không hoàn tất phạm vi E3 nếu thiếu chứng cứ hồi quy tổng thể hoặc các tình huống mua thực tế; kiểm toán và các mục còn lại thuộc backlog được liệt kê.

## Kiến trúc không thay đổi

Cloudflare Pages Direct Upload, HTML/CSS/JS thuần, Python build, Apps Script, Sheets/Drive. Không sửa 22 tệp backend, bảng giá, công thức thu cũ, Financial Ledger, quyền giữ máy hoặc Checkout preview.
