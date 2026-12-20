# A18 — khôi phục tra cứu quản trị giao dịch

## Trước sửa
Probe chạy trực tiếp BI05: RECEIPT tiền mặt 200.000 VND đã lưu, eligible=0, needsResolution=true; `business.payment.lookup` trả INVALID_ADMIN_ACTION. Cùng probe BI04 trả kết quả có khoản nhận. Đây là mất hợp đồng API quản trị, không phải mất Ledger. Xem evidence/a18/before-bi05.json và before-bi04.json.

## Bản sửa
Khôi phục module IntegrationPayments.gs từ hợp đồng BI04, thích nghi `biContractProblem_` của BI05. Route read nằm sau adminAuth và khóa hiện hành; không dùng journal mutation. Form Admin phân loại read đúng, không chờ trạng thái một giao dịch ghi không tồn tại.

Hỗ trợ RECEIPT, CASE, INTENT, REFUND và exact reference kèm CASH/BANK_TRANSFER. Nhiều receipt cùng intent được gom theo liên kết thực tế. Mã không tồn tại bị từ chối; tham chiếu legacy mơ hồ bị chặn, không chọn tùy tiện. Không sửa số dư, phân bổ, hoàn tiền, order, kho hoặc snapshot khi tra. Customer dùng capability và lịch sử redacted riêng; không lộ reference/evidence/capability qua API công khai. QR không được đưa lại vào REVIEW.

Alias `payment.history` được giữ cho tích hợp BI04; `payment.history.get` hiện hành không bị xóa. Các bảng nghiệp vụ được chụp trước/sau trong test để chứng minh read-only. Lớp anti-rate có thể ghi đếm an toàn truy cập riêng theo cơ chế sẵn có, không sửa Ledger.

## Kiểm thử
23 ca backend mới (tests/a18.cjs) bao phủ CASH/BANK, RECEIPT/CASE/INTENT/REFUND, nhiều giao dịch, exact reference, partial/full refund, late money, permission/capability, redaction, mã không có, legacy ambiguity và journal recovery. Test giao diện bi05-ui.py thêm tra cứu thực qua biểu mẫu Admin, kiểm receipt và dữ liệu không đổi, tại 390/1440px.

Probe sau sửa evidence/a18/after-bi05.json. Kết quả trên mã nguồn cuối được ghi riêng trong REGRESSION-TEST-RESULTS.json; các log thành phần không thay hồi quy toàn bộ.

Không thêm Ledger thứ hai, không sửa A16/A17 hoặc cho phép receipt chưa phân bổ thành PAID. Không thực hiện giao dịch thật.

## Đối chiếu bổ sung trường thời điểm lịch sử
Probe sau hòa giải phát hiện alias payment.history dùng createdAt thay receivedAt khi hai mốc khác nhau. Bản cuối đọc đúng receivedAt từ RECEIPT đã được capability cho phép; không bịa thời điểm cho bản ghi cũ thiếu trường. Hai ca bổ sung đưa backend A18 lên 25 ca. Bằng chứng before/after và diff tại evidence/a18/history-time-*. Không sửa Ledger. Toàn bộ hồi quy được chạy lại sau thay đổi này.
