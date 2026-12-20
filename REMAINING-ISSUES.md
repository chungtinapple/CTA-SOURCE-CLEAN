# Điều kiện còn mở RC3-E2.1

1. Chủ shop chưa nghiệm thu thẩm mỹ bản mới. Không tự ghi OWNER_APPROVED cho ảnh website.
2. Font web còn PARTIAL: chưa có WOFF2, chưa trình được Playfair thực, chưa bảo đảm cùng glyph/metrics trên mọi thiết bị. Không chia sẻ tệp font; mã hỗ trợ same-origin và mẫu so sánh được bàn giao. Giữ Inter local/system và serif fallback.
3. Hero mới là crop trang trí 390×436 từ concept đã duyệt, không phải ảnh tạo mới độ phân giải cao. Công cụ tạo ảnh đã lỗi. Có thể mềm khi phóng lớn/retina. Không coi crop là ảnh chiếc thực tế.
4. Native Chromium localhost bị ERR_BLOCKED_BY_ADMINISTRATOR trong môi trường. UI tests nạp HTML/JS thật với tài nguyên local server; không tuyên bố đã nghiệm thu điều hướng HTTP/HTTPS thật. Local Python HTTP được kiểm riêng.
5. Chưa nghiệm thu Windows CMD, Excel/Sheets (không thuộc lượt này), Safari/iPhone vật lý, screen reader, WCAG toàn bộ, Lighthouse/CWV thực, CSP/CORS triển khai, Google, Cloudflare, Zalo hoặc ngân hàng.
6. Bảng giá gốc không gia hạn. Giá chưa hiện hành trả Liên hệ báo giá; không đủ điều kiện mua sẽ tư vấn. Chưa triển khai E3 cart/thu cũ/checkout redesign, E4/E5 hoặc RC4.
7. Thông tin pháp lý, năng lực bảo hành, nguồn hàng và điều kiện live acceptance còn theo checklist BUSINESS; không mở giao dịch hoặc công bố cam kết chưa đủ căn cứ.

A19 và hồi quy hiện hành xem REGRESSION-TEST-RESULTS.json; log lịch sử FAIL vẫn giữ, không dùng làm kết quả mới. Không thay số liệu để tự kết luận hoàn thành 100%.
