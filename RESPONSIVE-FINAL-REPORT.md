# RESPONSIVE-FINAL-REPORT — RC3-E FINAL POLISHED

- Viewport: 320, 360, 375, 390, 414, 430, 768, 1024, 1280, 1440, 1920px.
- Lỗi A21 trước sửa: `body.scrollWidth=409` khi viewport là 360/375/390px; thực hiện tái hiện trên trang chủ và danh mục bằng Chromium và CSS/JS thật.
- Sau sửa: kiểm tra browser CSS geometry **308/308 PASS** trên **28 tệp HTML** ở **11 viewport**. Phần kiểm tra static này tắt JS và ảnh mạng để chạy đủ ma trận; **không** được mô tả là nghiệm thu hành vi toàn bộ 28 trang.
- Thử nghiệm JS/tài nguyên thật trên `index.html` và `iphone.html` từ 320–768px và test tương tác 390px **12/12 PASS**. Lượt audit đầy đủ tất cả trang có JS thật bị timeout, phải ghi NOT RUN cho phần còn lại.
- Mẫu hero mới: mobile 872×941 WebP, desktop 1672×941 WebP, `<picture>`; tương ứng `naturalWidth` đã kiểm ở 390/1440. Không còn ảnh 390×436 bị scale quá mức.
- Chưa kiểm zoom 200%, notch/keyboard iPhone thật, Safe Area trên Safari và các trạng thái đầy đủ giỏ tám chiếc bằng native sessionStorage. Cần nghiệm thu trên thiết bị thực.

Ảnh before/after A21: `evidence/rc3e_polished/a21/{before,after}/`, ảnh hero sau sửa: `evidence/rc3e_polished/hero/`.
