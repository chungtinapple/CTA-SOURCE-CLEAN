# Giao diện trước/sau — RC.2.2 → RC3-A

Ảnh thật trong Chromium content-mode, không phải mockup. Hai phía giữ cùng bảng giá, cùng ảnh và đồng hồ thử 02/12/2026 09:00 +07. Ảnh RC.2.2: evidence/rc3a/screens/before. Ảnh RC3-A: evidence/rc3a/screens/after. Bổ sung ảnh trang con trong evidence/ui/after, ảnh trước tương ứng ở evidence/ui/before.

| Phần | Thay đổi | Nguồn | Bằng chứng |
|---|---|---|---|
| Header | Nhận diện CT, tìm kiếm, menu có quản lý focus và không lặp series | home-header.mau.html, index.html, rc3a.css | 390x844-home/menu, 1440x1000-home |
| Hero | Hai hành động ngắn, ảnh gốc, sản phẩm sớm trên mobile | home-hero.mau.html | 8 viewport home |
| Danh mục | Bộ lọc gọn có đếm và trạng thái không kết quả; không dựng tồn thật từ danh mục | home-catalog.mau.html, catalog.js | filters/no-verified-stock |
| Thẻ | Tỷ lệ ảnh vuông, chiều cao hàng và CTA thống nhất; đổi màu sau ảnh lỗi | index.html, rc3a.css | catalog-ui-rc3a.json |
| Tìm kiếm | Có dấu/không dấu/viết tắt, bàn phím, giữ lựa chọn qua URL | catalog.js, index.html | 390x844-search.png |
| Giá | Tab mở vượt hạn → Liên hệ; lọc giá hết hạn không ra giá giao dịch giả | index.html | 390x844-expired.png |
| Tái lập | Sửa CSV, thêm/xóa mẫu, thêm ảnh, restore không làm mất thiết kế | home_layout.py, dung-trang.py | rebuild-rc3a.json |

Các scope ngoài RC3-A chưa được tuyên bố hoàn thành. Shared header lan sang trang con là thay đổi dùng chung, không phải hoàn thành trang chi tiết hay Mua ngay RC3-B.
