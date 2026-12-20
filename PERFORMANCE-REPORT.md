# RC3-E5 — Hiệu năng và tài nguyên

**Trạng thái:** `PARTIAL — static asset audit verified, Core Web Vitals NOT RUN`. Source fingerprint: `2b195114bfd8edab6596a88cd0cf3ba1102dbe2551baabdefb4b7b9bf564cab4`.

## Số liệu có thể tái hiện (Public Build, dung lượng trên đĩa chưa nén)

| Hạng mục | Giá trị |
|---|---:|
| Số tệp Public (gồm BUILD-MANIFEST) | 249 |
| Tổng kích thước | 3,275,572 bytes |
| CSS | 132,815 bytes |
| JavaScript | 355,697 bytes |
| HTML | 696,033 bytes |
| WebP | 1,909,964 bytes |
| Hero gốc | 24,902 bytes, 390 × 436 px |

Tối ưu E5 đã thực hiện: preload ảnh hero chính, giữ `fetchpriority=high` và kích thước HTML 390×436 để giảm biến động bố cục; giữ lazy loading cho ảnh sản phẩm phía dưới và đặt lazy cho logo footer; giảm tần suất kiểm tra giá nền từ 1 giây còn 60 giây (vẫn cập nhật khi focus/visibility/pageshow), thêm CSS riêng nhỏ cho keyboard và reduced motion.

Bản gốc hero **không phải HD**. Không phóng ảnh và không gắn nhãn HD. Không cài WOFF2 Playfair/Inter tự lưu trữ vì chưa có gói đã kiểm tra nguồn gốc và nghiệm thu tải font/dấu tiếng Việt trong sản phẩm; fallback còn hoạt động. Không xóa ảnh hoặc tệp nghiệp vụ để lấy điểm.

## Core Web Vitals — không được bịa

| Chỉ số | Mục tiêu | Kết quả |
|---|---:|---|
| LCP | ≤2,5 giây | NOT RUN: không có URL điều hướng/Chrome Navigation Timing đủ điều kiện |
| CLS | ≤0,1 | NOT RUN: chưa có đo page-load đáng tin cậy |
| INP | ≤200ms | NOT RUN: thiếu RUM/field data và thao tác người dùng đủ đại diện |
| Lighthouse | — | NOT RUN |

Kiểm thử Chromium dùng `set_content` và tải tài nguyên localhost qua `<base>`; **không** dùng kết quả này để công bố LCP/CLS/INP hoặc Safari thực. Sau khi có domain/Cloudflare, kiểm tra cache headers, waterfall, mobile throttling, Core Web Vitals thực và đo lại trên dữ liệu người dùng phù hợp.
