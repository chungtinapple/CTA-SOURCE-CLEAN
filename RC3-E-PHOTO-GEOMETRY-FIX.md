# E2 — bảo toàn vùng nhìn ảnh thật
Phép thử trước sửa trên checkpoint E2 trước hồi quy cho thấy ảnh ACTUAL cũng chịu transform scale(1.12) dùng nhấn mạnh ảnh minh họa. Với khung overflow:hidden, quy tắc này có nguy cơ cắt mép ảnh cần kiểm tra; chưa có bằng chứng mất dữ liệu ảnh gốc.
Bản sửa gắn data-photo-kind từ dữ liệu gallery đã kiểm và chỉ scale ảnh ILLUSTRATION. ACTUAL giữ contain, transform:none. Không sửa pixel ảnh nguồn, quyền API hoặc snapshot kho.
Probe lỗi trước sửa: evidence/rc3e/e2/photo-scale-before; ca E2-ACTUAL-PHOTO-NO-SCALE-CROP được bổ sung vào kiểm tra zoom. Hồi quy toàn bộ lần 1 bị dừng có chủ đích, giữ log; chỉ lần 2 được dùng khi hoàn tất.
Chú thích ảnh hero mobile cũng được đưa lên phía trên vùng ảnh để không nằm dưới bốn ô quyền lợi. Đây là sửa bố cục, không sửa cam kết.
