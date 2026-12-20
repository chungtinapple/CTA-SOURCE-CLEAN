# BI04 — hậu mãi và thu cũ

Trạng thái: triển khai và kiểm thử thành phần cục bộ, chưa nghiệm thu hồi quy cuối. Không khôi phục được nguồn/log BI04 cũ; tiếp tục đúng BI03 đã kiểm toán, không viết lại BI01–03.

IntegrationAftercare.gs bổ sung hồ sơ kiểm máy thu cũ có quyền sở hữu/khóa tài khoản/đầu ra/vốn, đóng băng điều kiện cùng revision đơn. Giá trị máy thu cũ không ghi thành tiền mặt; phải nhận máy thực tế trước bàn giao máy bán. Trả lại máy thu cũ trước giao có chứng từ, không tạo khoản hoàn tiền giả.

Bảo hành dùng snapshot chính sách của giao dịch, tính tháng lịch và không công bố 6 tháng khi chưa đủ năng lực. Không có kỳ hạn được duyệt thì không tự thêm kỳ hạn. Quy trình trả hàng/kiểm tra lại vẫn giữ các guard A08 và ledger.

Hoàn tiền đã xác nhận được ghi dù máy chưa đủ điều kiện READY. Có thao tác inventory.recheck có bằng chứng thực tế để giải phóng đúng chiếc khi nghĩa vụ đã hết. Recovery kế hoạch hoàn tiền cũ được tái kiểm quyền sở hữu trước READY; chỉ triệt tiêu thay đổi kho không còn hợp lệ, không xóa tiền và lưu lý do điều chỉnh WAL.

Kiểm thử mới: bi04 28 ca; bi04-concurrency 5 ca. Bi05-regressions 21 ca bổ sung kiểm hai hồi quy và recovery. Các báo cáo có hash trong SOURCE-FINGERPRINT.json. Số ca có thể phủ trùng hành vi. Không cộng vào 2513 ca nền.

Fixture legacy đã được bổ sung điều kiện kiểm thu cũ và quyền quy định hạn bảo hành trong dữ liệu giả lập. Bản gốc lưu evidence/business-integration/recovery/before/bi-legacy-fixture.cjs. Không sửa assertion bộ kiểm thử cũ, không có bypass TEST trong production.
