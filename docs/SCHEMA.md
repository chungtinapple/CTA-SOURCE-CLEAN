# Schema RC.2

setup_ giữ 13 tab nền; migration.preview/apply có sao lưu bổ sung 4 tab. Phiên bản dữ liệu mở rộng = 3, giao thức = 2, phát hành = 2.0.0-rc.2. Không coi ba con số này là mâu thuẫn.

- Leads
- Báo_Giá
- Kho_Chiếc
- Đơn_Hàng
- Thanh_Toán
- Bảo_Hành
- Bảng_Giá
- Quy_Tắc
- Bị_Chặn
- Nhật_Ký_Hệ_Thống
- Yêu_Cầu_Xử_Lý
- Cấu_Hình
- Tổng_Quan
- Ảnh_Riêng
- Tác_Vụ
- Sự_Kiện
- Chống_Trùng_Lưu_Trữ

Hàng 1 phải trùng CT_TABLES_ / CT_EXTRA_TABLES_ trong mã. Cột data là JSON riêng tư, chủ shop dùng biểu mẫu không sửa trực tiếp. Migration không biến đơn cũ thành tiền hợp lệ; legacyOrdersRequireManualReview phải xử lý thủ công. Archive giữ mã chống trùng và sổ Thanh_Toán. Khóa truy cập không lưu dạng rõ trong Sheet.
