# An toàn tài chính tích hợp

Giữ một Financial Ledger Thanh_Toán, không tạo sổ thứ hai. RECEIPT fact và eligible allocation khác nhau. A17 cho receipt REVIEW khi hợp đồng/revision sai, giữ reason/case và refundDue; phân bổ và fulfill vẫn xác minh hợp đồng và nghĩa vụ thực.

biCapitalState_ dùng vốn có dấu F và N = remainingSpend - allocation hợp lệ, shortfall = max(0,N-F). Không cắt âm để kết luận đủ vốn. Capital snapshot cần owner, thời điểm/hạn/evidence; UNKNOWN không thành0. Tiền khách chưa kết thúc/tiền dư phải hoàn hạn chế vốn; ngân sách committed được khóa theo entity. Tiền supplier hold PAID/REFUNDED/CREDITED/LOST thuộc sự kiện nguồn riêng, không cộng vào ledger khách. Giải phóng budget cần nghĩa vụ hết và vô hiệu snapshot cũ để buộc đối soát mới. Không tính khoản vay dự kiến, hàng tồn hoặc COD chưa về thành cash.

Tất cả bằng chứng đầu vào là xác nhận có thẩm quyền của shop; mã không xác minh được chứng từ/bank thật. Không coi các số mẫu là vốn thực có. Dashboard tài chính và quản lý nợ đầy đủ thuộc RC4-C.

Thanh toán CASH có reference/evidence/đã đếm/đã nhận, không giả bank transfer. Chuyển khoản checkedInBank là thao tác chủ shop đã đối chiếu, không từ ảnh khách. Không tự hoàn tiền. REFUND chỉ sau xác nhận chứng từ; hoàn đủ không tự giải phóng SOLD/WARRANTY/chưa sở hữu/custody hoặc chiếc của đơn khác. inventory.recheck có căn cứ khi đủ điều kiện; recovery không thể dùng kế hoạch READY cũ để bỏ guard.
