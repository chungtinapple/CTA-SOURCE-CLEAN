# Hai hồi quy đã tái hiện trong lần khôi phục này

Log gốc của phiên bị gián đoạn: NOT RECOVERED. Không suy đoán test ID lịch sử. Bằng chứng dưới đây được thực thi lại từ mã tiếp tục hiện tại.

## Payment lookup
F21-05-revision-drift-review trong payments-rc2.cjs thất bại vì order.get bị chặn rộng, trả data null khi revision lệch nhưng hash snapshot vẫn nguyên. Ledger REVIEW đã có tiền, tuy vậy đường tra cứu tiền cũ không còn hoạt động. Sửa order.get giữ hợp đồng đọc cũ cho revision drift, chi tiết hợp đồng trả POLICY_REVIEW_REQUIRED và khả năng thu thêm bị tắt. Với snapshot mất/sai hash, route order.get vẫn chặn như assertion BI01, route payment.history.get có capability cung cấp tiền/receipt/refund đã lọc, không QR/evidence/bankRef hay điều khoản hỏng. Portal fallback vào route đọc này.

Kiểm tra lại F18-03/F18-04 phát hiện việc cách ly toàn bộ khoản tiếp theo chỉ vì có case cũ là quá rộng; loại điều kiện này, giữ review theo contract/intent/reference/tình trạng thực tế. Tổng PAID vẫn bị chặn đến khi mọi case được xử lý. Tiền cọc trước kiểm máy được phân bổ trong giới hạn cọc của snapshot, tính từ depositTarget-eligibleReceived, không từ depositRemaining bị cắt 0 khi needsResolution.

## Post-refund inventory
Probe tests/probe-post-refund-recovered.cjs: đơn hết hạn có 200.000 chuyển sai; quyền sở hữu chiếc bị thu hồi; refund.confirm bị OWNERSHIP_OR_INSPECTION_REQUIRED vì reservationClosure lập READY rồi validator chặn toàn bộ WAL. Trước sửa: refunded=0, refundDue=200000, PREPARED. Sau sửa: refunded=200000, refundDue=0, RESERVED có closureReviewRequired, không còn PREPARED.

Sửa điều kiện kết thúc giữ trước lập READY: yêu cầu đúng chiếc/đơn, sở hữu và kiểm tra đủ, không custody/máy đã giao/đã bán. Recovery tái kiểm kế hoạch refund đã lưu khi quyền thay đổi, giữ tiền đã nhận/đã hoàn và nhật ký điều chỉnh, bỏ riêng READY không hợp lệ. inventory.recheck cho owner xác minh chiếc thật sau đó kết thúc khi đủ điều kiện.

21 ca tests/bi05-regressions.cjs kiểm tra dữ liệu lưu, phân quyền, replay, hoàn một phần/toàn bộ, sai chiếc, SOLD/WARRANTY/UNCHECKED, 8 điểm lỗi ghi và revoked ownership sau PREPARED. Kết quả là cục bộ GAS mock/Node; không nghiệm thu ngân hàng hoặc Sheets thật.
