# HERO-ASSET-REPORT — RC3-E FINAL POLISHED

**Trạng thái kỹ thuật:** IMPLEMENTED AND BROWSER LOADED. **Nghiệm thu thẩm mỹ chủ shop:** PENDING.

Nguồn là tác phẩm minh họa tạo riêng bằng công cụ tạo ảnh theo brief của chủ shop vào 2026-12-06, **không phải ảnh chiếc iPhone có thật đang tồn kho**. Không sao chép concept có chữ thành website; hero text, CTA và mọi điều hướng vẫn là HTML. File 390×436 ban đầu không bị ghi đè, không upscale.

| Tài nguyên | Kích thước gốc | Byte | SHA-256 |
|---|---|---:|---|
| Desktop WebP | 1672×941 | 58,738 | `ebdc7a7501f33115646336b7cbe45e231b206be542f366d5d454644b4c85acb0` |
| Mobile WebP | 872×941 | 32,212 | `a8514dd60dcc65ee778fb414cf010202341d552ea0e117c99f331a7d9443936c` |

- HTML `<picture>` chọn nguồn mobile ở `max-width:767px`, desktop từ 768px. Preload khai báo media phù hợp để không tải cả hai nguồn trên một màn hình.
- Chromium render website thật: ở 390px `img.naturalWidth=872`, `img.naturalHeight=941`, `body.scrollWidth=390`; ở 1440px `img.naturalWidth=1672`, `img.naturalHeight=941`, `body.scrollWidth=1440`.
- Ảnh chụp trang sau cải tiến: `evidence/rc3e_polished/hero/hero-after-390.png` và `hero-after-1440.png`. Caption và alt cảnh báo đây là ảnh AI minh họa.
- Bảo toàn 181 ảnh nguồn; không thay đổi tên thương mại, logo, giá hoặc chính sách.

**Giới hạn:** Chưa có phê duyệt thẩm mỹ trên Windows/iPhone vật lý; LCP và CLS chuẩn navigation chưa đo được vì sandbox chặn điều hướng localhost.

Nguồn gốc/hashes/rights notes: `design/HERO-POLISHED-PROVENANCE.json` và `design/generated/ct-hero-polished-original.png`.
