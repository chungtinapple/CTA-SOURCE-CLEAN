# A08 — phân biệt yêu cầu và chiếc máy thực tế

Schema bảng không đổi: các trường thêm trong JSON nghiệp vụ là tùy chọn, không cần migration xóa/sửa dữ liệu cũ.

Bảo_Hành: requestStage (trạng thái đơn lúc nhận yêu cầu), requestClassification (PRE_SALE_REQUEST/AFTER_SALE_REQUEST), physicalState (UNVERIFIED_REQUEST/RECEIVED/RETURNED_TO_CUSTOMER), physicallyReceivedAt/receivedBy, returnedToCustomerAt/returnedToCustomerBy. RETURN vẫn giữ returnReceivedAt và quy trình return.receive riêng. history ghi actor/time/note/status.

Khách chỉ tạo REQUESTED. Không có trường khách gửi lên nào xác nhận đã nhận máy hoặc cho quyền hoàn tiền/giải phóng kho. Chủ shop xác nhận qua biểu mẫu theo chiếc thực sự. Hồ sơ đã có bằng chứng nhận thực tế trong lịch sử vẫn được xử lý thận trọng, không chỉ dựa vào nhãn CLOSED.

Máy chưa giao + hết hạn + không còn nghĩa vụ → EXPIRED/READY đúng quyền giữ. Tiền chưa hoàn/sai lệch chưa xong → PAYMENT_REVIEW/RESERVED. Máy đã giao → không giải phóng theo cơ chế hết giữ. Bảo hành nhận thực tế → WARRANTY; trả lại khách → SOLD. Đổi trả thực tế → UNCHECKED cho đến hoàn tất quy trình riêng và kiểm tra tái nhập.

Hồ sơ A08 cũ: dùng order.closeSettled trong biểu mẫu quản trị sau khi đối chiếu, hoặc đóng yêu cầu chưa phù hợp bằng warranty.update. Không cần khoản hoàn bằng 0 hay chỉnh Sheet trực tiếp. Nếu có PHYSICAL_REVIEW_REQUIRED, UNIT_OWNERSHIP_CHANGED hoặc nghĩa vụ tiền, dừng để đối chiếu; không ép READY.

Các trường hợp thiếu dữ liệu vật lý trong hồ sơ cũ không thể được suy đoán là đã trả máy. Chủ shop cần kiểm tra chứng từ. Không tự sửa/xóa lịch sử.
