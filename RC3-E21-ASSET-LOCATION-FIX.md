# Phân tách ảnh minh họa giao diện và ảnh nguồn

Lượt final-e21-1 có 2.977 PASS / 2 FAIL: RC3A-BUILD01-187-protected-files và RC3B-BUILD02-187-original-data-unchanged. Nguyên nhân: ảnh trang trí mới thêm vào images/decor khiến kiểm kê ảnh nguồn 181 trở thành 182. Toàn bộ 187 hash gốc vẫn đúng, nhưng cấu trúc vùng bảo toàn đã thay đổi.

Đã chuyển duy nhất ảnh mới sang assets/illustrations/ct-hero-scene.webp, cập nhật template và provenance. Không xóa hoặc sửa ảnh gốc; không nới 2 assertion đang lỗi. Suite UI mới đổi kiểm tra tiền tố đường dẫn đúng vị trí mới, không thay hành vi kỳ vọng. Bản vá không sửa backend hoặc CTCatalog.

Lượt final-e21-1 giữ nguyên như bằng chứng lịch sử; chỉ lần hồi quy sau sửa được dùng chứng nhận nguồn cuối. Kết quả sau sửa xem REGRESSION-TEST-RESULTS.json hiện hành.
