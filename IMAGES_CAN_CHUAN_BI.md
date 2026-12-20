# Chuẩn bị ảnh
181 tài nguyên ảnh của gói nguồn được giữ. Chưa có bằng chứng ảnh đúng từng chiếc hoặc quyền khai thác thương mại; chủ shop kiểm tra nguồn trước công bố.
Mỗi niêm yết có thể có ảnh `images/products/<id>.webp`. Ảnh màu tại `images/colors/` chỉ minh họa, không xác nhận còn chiếc. Mã chiếc thật, pin, vết trầy, sửa chữa và ảnh thật khai trong sidebar Kho.
Ảnh chụp chiếc không nên chứa giấy tờ, khuôn mặt không liên quan, đầy đủ IMEI hoặc dữ liệu khách. Xóa EXIF vị trí trước công bố. Không tải ảnh nội bộ Google Drive công khai chỉ để có đường dẫn.
Có thể đặt WebP đã chuẩn bị trực tiếp vào images/products. Để chuyển JPG/PNG: cài Pillow từ requirements-optional.txt, bỏ ảnh vào anh-goc/<id>.jpg rồi chạy `python tools/nap-anh.py`. Công cụ kế thừa hỗ trợ nhận diện tên model/màu; cần mở kiểm ảnh sau chuyển, không tin tự phân loại ảnh là tình trạng chiếc.
Thêm đường dẫn HTTPS của ảnh chiếc trong sidebar. Bản portal hiện chỉ hiển thị đường dẫn HTTPS; đường dẫn tương đối images/ cần đổi thành URL website đã đăng. Luồng tải ảnh khách lên Drive chưa triển khai; không thông báo ảnh đã gửi chỉ vì chọn ảnh cục bộ.
