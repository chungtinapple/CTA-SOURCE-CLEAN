# BI-03 — Báo phí, kiểm máy và tiền mặt

Đã tích hợp `IntegrationDelivery.gs`, Checkout/Payments/Portal/Admin và các hook journal. Giao nhận chuẩn bị không ghi PAID hoặc SOLD. Backend dùng báo phí đúng chiếc có capability, hash, hạn và bằng chứng; không lấy `deliveryFeeVnd` chung làm báo phí cho đơn mới. STORE là điểm hẹn đã xác nhận, không địa chỉ cửa hàng giả. Carrier/COD chưa nghiệm thu nên chặn.

Luồng thực tế: PREPARING → IN_TRANSIT/AWAITING_INSPECTION → CUSTOMER_ACCEPTED; chủ shop đếm tiền mặt hoặc đối soát ngân hàng → PAID → bàn giao. Khách có quyền xác nhận qua mã truy cập; chủ shop ghi bằng chứng khi làm trực tiếp. Tiền mặt có mã biên nhận riêng, `bankRef` rỗng. Ghi tiền đã nhận bất thường vẫn tạo RECEIPT và CASE, không tự dùng để hoàn tất. Hoàn tiền mặt yêu cầu chứng cứ đã giao lại tiền, không thực hiện chuyển/hoàn tiền tự động.

Phát hiện và xử lý liên quan: không giải phóng chiếc khi shop đang mang máy ngoài kho; hết hạn/khách từ chối cần nhận máy về, kiểm lại và tất toán tiền trước READY. Phiếu chuẩn bị có revision, retry giữ key, WAL cùng cơ chế khóa.

30 ca nghiệp vụ mới chạy tại mốc này, 28 BI01, 32 BI02, 3 worker concurrency và backend51 đã chạy hồi quy nhóm; Admin UI18 chạy trên HTML thật trong Chromium. Chưa phải 2570 ca hồi quy cuối. Những UI chuyên biệt mới tiếp tục được kiểm tại BI05. Dịch vụ thật, iPhone vật lý và toàn bộ RC3-E chưa nghiệm thu.
