# RC3-E2.2 — UI Polish

**Checkpoint:** 2.0.0-rc.3.e2.2. **Trạng thái:** LOCAL_TARGETED_TESTED — FULL REGRESSION PENDING.

- Tạo `assets/premium-e22.css` theo bảng màu đã khóa, tăng màu chữ/chiều cao vùng tương tác. Sửa tràn điều hướng tablet 768px.
- Không thay `assets/catalog.js`, nghiệp vụ backend, giá, dữ liệu pin, ảnh gốc hay công thức.
- Kiểm thử E1, E2 và Media Zoom đạt cục bộ; báo cáo có log. Bộ thử tương phản E22 kiểm 320, 360, 375, 390, 430, 768, 1024, 1280, 1440, 1920px; 52/52 đạt.
- Cỡ chữ và tương phản chỉ đo các thành phần trọng tâm; không chứng nhận WCAG toàn website. Kiểm tra thực tế ứng dụng Google/Cloudflare/iPhone/Safari chưa thực hiện.
- ImageGen báo lỗi. Hero hiện tại dùng tài nguyên 390×436; không tuyên bố là ảnh HD. Thiết kế concept không được đưa làm website.
- Self-host WOFF2/Playfair chưa thực hiện; fallback font cục bộ, không đóng gói font từ máy.
- E3 chưa bắt đầu trong checkpoint E2.2. Giao dịch thật vẫn khóa.
