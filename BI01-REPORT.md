# BI-01 — Thương hiệu và snapshot chính sách

Nguồn: TECH-FIX kiểm hash, không quay lại RC3-D1.

Đã tích hợp policy version bất biến, phê duyệt/điều kiện tách kích hoạt, hợp đồng đơn có hash và consent, journal phục hồi, đọc legacy không tự gán điều khoản mới. Các trường ngân hàng giữ nguyên. Brand Kit được sao chép vector nguyên byte vào assets/brand; 181 ảnh gốc không thay. Font Inter là lựa chọn CSS, chưa thêm font tải ngoài hoặc gói font.

Kiểm cục bộ: bi01 28 PASS, backend nền 51 PASS, checkout nền 56 PASS. Không phải nghiệm thu dịch vụ thật.

Fixture nền cần bổ sung bộ policy/readiness tổng hợp giả lập vì nguồn mới không cho mở tạo đơn khi chưa có policy. tests/bi-legacy-fixture.cjs chỉ seed phụ thuộc kiểm thử; không thay kết quả RPC hay assertion. Các bài BI dùng biFixture:false, cấu hình qua route thật. Giữ nguyên input số 2 triệu của hợp đồng kiểm thử lịch sử; cấu hình chủ shop vẫn là 200–300 nghìn và chưa active.

Nội dung chính sách thực tế còn chờ khả năng, pháp lý, nguồn hàng. Không tự công bố bảo hành 6 tháng. BI02–05 chưa thực hiện ở checkpoint này.
