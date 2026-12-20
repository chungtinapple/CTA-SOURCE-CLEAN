# RC3-E mở rộng — năm checkpoint

**OWNER-APPROVAL.FINAL-RECORDED.1 · 2026-12-05 · NỘI BỘ**

**FINAL chỉ hoàn tất ghi nhận quyết định trong phạm vi hiện tại; không có chính sách ACTIVE, quyền công bố thương mại hoặc quyền kích hoạt.**

## Điều kiện bắt đầu
Chủ shop xác nhận checkpoint FINAL → sửa A16 → ổn định A07 concurrency → hồi quy → BUSINESS INTEGRATION → CT-RC3-D-BUSINESS.zip được nghiệm thu. Không lập trình ở lượt hồ sơ này.
Lựa chọn phong cách không thay điều kiện pháp lý, tiền, quyền và live acceptance. Giữ full commerce và One-Man Business, không hạ xuống website danh thiếp.
## RC3-E1 — Design System và trang chủ
**Phạm vi:** Design tokens, typography, màu sắc, component system, header, footer, hero, trang chủ, điều hướng desktop/mobile.

**Nguồn tiếp tục:** Nguồn template/CSS/JS/Python hiện có; không chỉ chỉnh ban-dang.

**Điều kiện nghiệm thu:** Chốt tokens theo màu chủ shop; logo01 nguyên bản; Inter; Playfair chỉ sau mẫu dấu Việt và phê duyệt. Header/hero sát bố cục ảnh, không nhập nội dung thương mại giả.

**Bàn giao dự kiến:** `RC3-E1.zip`, mã nguồn đủ tiếp tục, `ban-dang`, test/evidence, manifest, trạng thái/giới hạn; xác nhận tải trước bước kế. Chưa tạo gói này trong lượt hiện tại.

## RC3-E2 — Danh mục và chi tiết iPhone
**Phạm vi:** Catalog, tìm kiếm, bộ lọc, so sánh, product card, chi tiết từng chiếc, thư viện ảnh, tình trạng, giá, pin, phụ kiện, nguồn công khai.

**Nguồn tiếp tục:** Nguồn sinh trang và assets catalog/product; ảnh từng chiếc/API đã có.

**Điều kiện nghiệm thu:** Bảo toàn A09 cùng chiếc READY, hạn dữ liệu; sidebar desktop/drawer mobile; ảnh mẫu/ảnh thật tách; không fake badges/stock/price.

**Bàn giao dự kiến:** `RC3-E2.zip`, mã nguồn đủ tiếp tục, `ban-dang`, test/evidence, manifest, trạng thái/giới hạn; xác nhận tải trước bước kế. Chưa tạo gói này trong lượt hiện tại.

## RC3-E3 — Thu cũ và mua hàng
**Phạm vi:** Trade-in từng bước, báo giá, giỏ hàng, checkout, thanh toán, phí giao, xác nhận chính sách, đối soát, mobile-first.

**Nguồn tiếp tục:** Giữ Core/TradeIn/Checkout/Portal/Payments, lock/journal/idempotency/recovery; bổ sung đúng khoảng cách đã xác định.

**Điều kiện nghiệm thu:** Giỏ không giữ kho/không cấp quyền; preview backend mới xác nhận; điều khoản snapshot; phí UNKNOWN chặn; kiểm máy→trả tiền→đối soát→bàn giao; không PAID giả.

**Bàn giao dự kiến:** `RC3-E3.zip`, mã nguồn đủ tiếp tục, `ban-dang`, test/evidence, manifest, trạng thái/giới hạn; xác nhận tải trước bước kế. Chưa tạo gói này trong lượt hiện tại.

## RC3-E4 — Tra cứu và hậu mãi
**Phạm vi:** Tra cứu đơn, bảo hành, đổi trả, hoàn tiền, hỗ trợ, FAQ, chính sách, liên hệ.

**Nguồn tiếp tục:** Portal/Aftercare/trang chính sách và nội dung theo config đã duyệt.

**Điều kiện nghiệm thu:** Giữ capability, thu hồi quyền, không truy cập chéo; hỗ trợ chưa xác minh không tạo nghĩa vụ vật lý; chưa đủ năng lực không công bố6 tháng đang hiệu lực.

**Bàn giao dự kiến:** `RC3-E4.zip`, mã nguồn đủ tiếp tục, `ban-dang`, test/evidence, manifest, trạng thái/giới hạn; xác nhận tải trước bước kế. Chưa tạo gói này trong lượt hiện tại.

## RC3-E5 — Nghiệm thu tổng thể
**Phạm vi:** Responsive, accessibility, SEO, performance, Core Web Vitals, reduced motion, loading/empty/error/unavailable, chức năng/hồi quy, ảnh website thật, so tham chiếu.

**Nguồn tiếp tục:** Bộ kiểm thử/trình duyệt/build có sẵn; đo và lưu môi trường/bằng chứng.

**Điều kiện nghiệm thu:** 8 độ rộng; thực chứng trước/sau; không mockup thay website; source→build giữ UI; production và dịch vụ thật tách trạng thái.

**Bàn giao dự kiến:** `RC3-E5.zip`, mã nguồn đủ tiếp tục, `ban-dang`, test/evidence, manifest, trạng thái/giới hạn; xác nhận tải trước bước kế. Chưa tạo gói này trong lượt hiện tại.
## Kiểm thử bảo toàn xuyên năm checkpoint
Không bỏ tìm kiếm/so sánh, trade-in, báo giá/revision, checkout preview, phí theo đơn, payment ledger, hỗ trợ, bảo hành, ảnh riêng tư, chính sách, SEO hoặc yêu cầu I-B cũ.
Giữ bộ kiểm thử kỹ thuật nền2.513 như yêu cầu bảo toàn, không dùng log cũ làm kết quả mới. Ca mới và kết quả thực tế báo riêng. A16/A07 vẫn OPEN ở thời điểm lập kế hoạch.
E5 phải đo performance/Core Web Vitals theo môi trường và phương pháp ghi rõ, không tự tạo điểm. Tách lab/thiết bị thật/dữ liệu thực tế; không có dữ liệu thực tế thì ghi NOT VERIFIED, không giả field metrics.
Đối chiếu ảnh reference gốc về bố cục, không pixel-match dữ liệu giả. Bảo toàn RC4-A đến RC4-F và bước FINAL→Live Acceptance→quyết định kích hoạt riêng.
