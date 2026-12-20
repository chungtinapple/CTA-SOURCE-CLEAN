# RC3-E5 — SEO kỹ thuật (local)

**Phiên bản:** 2.0.0-rc.3.e5  
**Source fingerprint:** `2b195114bfd8edab6596a88cd0cf3ba1102dbe2551baabdefb4b7b9bf564cab4`  
**Trạng thái:** `PARTIAL — LOCAL VERIFIED; LIVE INDEXING NOT RUN`.

## Kết quả thực tế

- Trang HTML trong Public: 28; suite E5 đối chiếu title, description, một H1 chính, Open Graph, alt text, robots và giới hạn structured data trên từng trang. E5 toàn bộ **300 PASS / 0 FAIL / 1 NOT_RUN**, bao gồm nhiều nhóm ngoài SEO.
- Cập nhật meta description và `og:title` riêng cho danh mục iPhone, bổ sung `og:locale=vi_VN`, Twitter card, phân cấp H1 trang chủ/danh mục. Trên trang chi tiết: Product schema chỉ mô tả sản phẩm, **không có** Offer / Review / AggregateRating / giá niêm yết giả.
- Breadcrumb hiển thị bằng HTML có ngữ nghĩa; liên kết nội bộ và alt text được kiểm tra trên các trang dựng. Structured `BreadcrumbList` chưa được phát hành vì không có domain hợp lệ, **không** tự suy diễn absolute URL.
- `siteUrl` hiện trống; `robots.txt` là `Disallow: /`; `sitemap.xml` là urlset rỗng, không có URL giả; canonical/og:url không phát sinh khi thiếu domain. Toàn bộ trang giữ `noindex,nofollow`.
- Không có dữ liệu hành chính, thông tin tài chính riêng tư, mã truy cập, mã truy cập hồ sơ, IMEI hay customer-specific URLs được thêm vào sitemap.

## Chỉ dẫn trước khi index

1. Chủ shop mua tên miền và xác minh quyền dùng HTTPS; thiết lập `siteUrl` trong `thong-tin.json` (không tự mua hoặc triển khai).
2. Duyệt chính sách, văn bản công khai, hình ảnh sản phẩm và điều kiện thương mại. Chỉ sau đó mới xem xét `publication.searchIndexApproved`.
3. Kiểm tra canonical/OG URLs và BreadcrumbList dựa trên domain thật, dựng lại `robots.txt` + `sitemap.xml`, kiểm thử sitemap/robots trên Cloudflare; không trộn bản preview vào index.
4. Tự xác minh Search Console và index thực; không suy diễn index từ tệp XML tồn tại.

**Chưa nghiệm thu:** domain, robots.txt live, Search Console, dữ liệu có cấu trúc trên URL production, indexing, BreadcrumbList bằng URL thật.
