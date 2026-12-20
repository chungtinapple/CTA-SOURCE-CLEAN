# BI-02 — Nguồn, quyền sở hữu, tiền giữ kho và vốn có dấu

Đã triển khai IntegrationSupply.gs, tích hợp stock.save/catalog/checkout/order.create và journal. Giữ nguồn/ảnh/giá gốc.

READY mới cần quyền sở hữu SHOP_OWNED, chứng từ và kiểm tra; legacy chưa có nguồn vẫn tra cứu được nhưng không được dùng để đặt mới. Nguồn ngoài dùng trạng thái UNCHECKED/UNAVAILABLE kèm source.state, không bị gán giả READY.

Vốn: snapshot tiền mặt thực đối soát thủ công có thời hạn tối đa 24 giờ và căn cứ, trừ tiền khách đang ràng buộc, nghĩa vụ khác, dự phòng, ngân sách theo mã chiếc và các nhu cầu mới đã khóa. Công thức signed F, N, max(0,N-F) giữ nguyên; snapshot không cộng khoản thu mới chưa đối soát lại. Các khoản chi Ledger và tiền giữ kho sau snapshot làm giảm tiền; tiền kho chưa hoàn và khoản vay dự kiến không cộng tiền. Nhiều đơn không dùng chung một allocation. Sau giải phóng cam kết vốn cần snapshot mới. Đây là kiểm soát tối thiểu, không thay dashboard/kế toán RC4-C.

Tiền giữ kho dùng SUPPLIER_CASH_EVENT riêng, không ghi thành receipt của khách. Hoàn/cấn/mất không vượt khoản đã trả; không tính cấn như tiền mặt. 300k cần căn cứ riêng; không đổi pháp lý ADVANCE hoặc tự mất cọc.

Kiểm thử BI02: 32/32; ba ca hai worker dùng shared store và Atomics: 3/3. BI01 hồi quy 28/28; backend 51/51. Lỗi đầu tiên do helper test gọi advance không tồn tại, đã đổi đúng setClock; log thất bại được giữ, không phải sửa kỳ vọng nghiệp vụ.

Fixture nền cấp dữ liệu sở hữu/cash TỔNG HỢP GIẢ có tên LOCAL SYNTHETIC. Không có production bypass; BI tests tắt adapter, xác nhận qua route thật. Không kiểm dịch vụ thật, ngân hàng, chứng từ hoặc năng lực kinh doanh. Tất cả cờ sản xuất tắt.
