# Chuyển tiếp RC3-E — CT PREMIUM COMMERCE

Phạm vi hiện tại: BUSINESS INTEGRATION, không redesign. Nguồn BI05 đã hòa giải BI04 và sửa A18; trạng thái kiểm thử có thẩm quyền tại REGRESSION-TEST-RESULTS.json và VERIFY cuối, không dùng các con số lịch sử trong docs cũ.

## Khóa thiết kế
Ảnh `design/CT-PREMIUM-COMMERCE-APPROVED-REFERENCE.webp`, SHA-256 `002f5e2a32e2d0d094dc2cf46721930f3f1f0fe53bc240fda3e547e549a753fa`. Giữ nguyên byte. Logo CT Monogram 01 tại assets/brand; không dùng logo concept. Palette Ink/Burgundy/Champagne/Ivory theo hồ sơ. Inter cho UI; Playfair Display chưa chốt, chỉ thử sau proof dấu Việt. 28 tiêu chí DESIGN-ACCEPTANCE-CRITERIA.json giữ nguyên (NOT_RUN cho redesign).
Không lấy ảnh nhân viên, pin, tồn, giá, khuyến mãi, bảo hành 12 tháng hoặc giao miễn phí toàn quốc từ concept. Đây không phải screenshot website đã triển khai.

## RC3-E1 — Design System và trang chủ
- Trang: index, chính sách, liên hệ, header/footer, template sản phẩm.
- Nguồn: thong-tin.json/public-config.json, assets/brand, tools/mau; không đọc business/*.json từ trình duyệt.
- Component: header/search/mobile menu, hero, section, badge, button, focus. Contract chỉ hiển thị nhận diện công khai, không tạo địa chỉ/giờ/nhân viên mới.
- Chặn: feature flags và noindex giữ mặc định; giá hết hạn => liên hệ; không hiển thị nhãn sản phẩm bán chạy thiếu dữ liệu.
- Nghiệm thu: DESIGN-REF/TOKENS/TYPE/HEADER/HERO cùng I-B 20 nhóm; dựng lại giữ UI; tám viewport và bàn phím. Font tiêu đề chưa được chủ shop duyệt riêng.

## RC3-E2 — Danh mục và chi tiết iPhone
- API: catalog, unit.photos.get, unit.photo.get. Dữ liệu từng chiếc chỉ READY+owned+checked, một chiếc thỏa toàn bộ truy vấn vật lý (A09).
- Component: product-card, filter drawer/sidebar, so sánh, gallery thật vs minh họa, giá/hạn, accessories từng chiếc.
- Không dùng frontend search cấp quyền mua. Dữ liệu hết hạn/thiếu/không quyền => unavailable hoặc tư vấn; không lộ source/cost/IMEI/evidence.
- Nghiệm thu: A08/A09, 181 ảnh, không ghép thuộc tính khác chiếc, không tràn ngang, responsive/loading/empty/error, cập nhật CSV không mất template.

## RC3-E3 — Thu cũ, mua hàng và thanh toán
- API hiện có: lead.options/preview/create/update/history; order.preview/create/accept; delivery.quote.get; payment.create/get/notify/history.get.
- Owner chuẩn bị business.delivery.quote + business.capital.record, stock.save với quyền sở hữu; thông tin phí chưa biết không là 0. QR lấy backend, không lấy giá client.
- Admin nghiệp vụ: business.inspection.update (PREPARING, IN_TRANSIT, AWAITING_INSPECTION, ACCEPTED, REFUSED, RETURN_CHECKED); business.cash.receive; payment.confirm/resolve; refund.confirm; order.fulfill.
- Luồng: giữ -> chuẩn bị/mang đi -> kiểm -> đồng ý -> trả tiền mặt/chuyển khoản -> đối soát -> bàn giao. Mang máy đi chưa SOLD và không PAID giả. Từ chối giữ nghĩa vụ, kiểm lại máy trước giải phóng.
- A17: tiền nhận có thẩm quyền vẫn lưu REVIEW khi contract sai; no QR/không phân bổ khi chưa đủ điều kiện. order.get lỗi snapshot có thể fallback payment.history.get qua capability; financial-only view không chứa điều khoản sai hoặc bankRef.
- Trade-in: business.trade.prepare -> order.requote tạo revision/snapshot mới -> order.accept -> business.trade.receive xác nhận nhận/chuyển quyền thực -> handover khi đủ tiền. credit không phải CASH. business.trade.return trước giao có hồ sơ trả máy riêng.
- Component: per-order quote token, consent snapshot, trạng thái REVIEW, pending retry cùng requestId, cash nhận bởi owner; không gọi public owner routes. Giỏ hàng nhiều chiếc chưa được giả lập như backend đa chiếc: hệ thống hiện đơn một chiếc; UX giỏ/luồng nhiều lựa chọn thuộc RC3-E3 và phải có phạm vi riêng.
- Kiểm: A10/A11, A17, F18–F21, BI01–05, lost response, no double allocation/reservation. Google HtmlService/live transport chưa nghiệm thu.

## RC3-E4 — Tra cứu và hậu mãi
- API: order.get/payment.history.get, support.create/get/list/message, order.activity, warranty.get; owner support.reply/warranty.update, return.receive/restock, business.inventory.recheck.
- Bảo hành đóng băng theo đơn, chỉ tháng lịch đã có capability; không biến mục tiêu 6 tháng thành ACTIVE. Biên nhận bảo hành có điều khoản gốc; hỗ trợ 7–10 ngày chỉ là cấu hình, không gửi tin thật.
- Tách REQUESTED và nhận máy vật lý. PAYMENTS còn nghĩa vụ không đóng qua legacy A16. Hoàn tiền không đưa mọi máy về READY. Trả một phần, tiền dư, trả máy sau giao khác hủy trước giao.
- Component: timeline phân trang, financial-only warning, xác nhận hai chiều, form quyền dữ liệu/return/warranty; không yêu cầu Apple ID/OTP.
- Kiểm: A05–A08/A12–A17, lost response, quyền chéo/thu hồi, immutable history; trang policy chỉ nội dung đã đủ quyền công bố.

## RC3-E5 — Responsive/SEO/performance/accessibility
- Tám viewport: 360/390/412/768/1024/1366/1440/1920. Screenshot HTML/JS thật, không dùng concept.
- Canonical/domain chỉ khi mua và xác nhận; hiện chưa có tên miền, giữ noindex.
- Kiểm CSP/CORS thực, reduced motion, focus/keyboard, label, contrast, vùng bấm, Core Web Vitals trên môi trường được phép. Không tự tạo điểm Lighthouse hoặc gọi Chromium là Safari thật.
- Build phải tái lập; preserve dữ liệu; kiểm full regression và 28 tiêu chí. Chỉ nhận chuyển RC3-E khi checkpoint BI cuối được kiểm toán, không coi handoff là đã triển khai giao diện.

## Yêu cầu dài hạn và phần chưa triển khai
Đọc OWNER-REQUIREMENTS-ADDENDUM.json: đủ OWNER-REQ-01…12, các tiêu chí riêng; chưa triển khai video/Excel import/email/Zalo provider/chi phí/địa chỉ/tên miền mới. RC4-A CRM/admin; B giá/nguồn/kho/nhập; C tài chính/KPI/vay; D notifications/aftercare; E privacy/backup; F acceptance và guide. Giữ nguyên toàn bộ I-B và requirements 62 bản ghi trong business/INTEGRATION-REQUIREMENTS.json.

## Cờ và dữ liệu thật
leads/orders/payments/COD/policiesApproved/liveAcceptance/commercialActivation/tradeInEnabled mặc định false. Cấu hình test riêng không là approval production. Không triển khai lên Google/Cloudflare, không chuyển tiền hoặc gửi tin. Source fingerprint/log cùng phiên bản phải được VERIFY cuối đối chiếu.


## API đã phục hồi và điều kiện dữ liệu cuối
- Owner `business.payment.lookup`: `{id}` cho RECEIPT/CASE/INTENT/REFUND, hoặc `{method:"CASH"|"BANK_TRANSFER", reference}` đúng toàn tham chiếu. Kết quả id/kind/order/receipts/nextAction. Admin auth+nonce và lock hiện hành; không ghi Ledger, không thực hiện refund/resolve. Form Admin là read, không đợi journal mutation.
- Customer `payment.history.get`: `{id,accessKey}`; alias BI04 `payment.history`: `{orderId,accessKey}`. Alias giữ receivedAt từ sự kiện nhận tiền, không thay bằng createdAt. Không trả reference ngân hàng/evidence hoặc token; không QR.
- Các giá hợp đồng null/không xác minh hiển thị “Chưa xác minh”, tuyệt đối không 0. Tiền actual=0 vẫn hiển thị 0. Với revision/record drift order.get có thể trả safe projection; snapshot content/hash sai dùng financial-only fallback.
- Legacy trade `business.aftercare.configure`, `business.trade.review`, `business.trade.receive`, `business.trade.return` được tương thích cùng protocol `business.trade.prepare` hiện hành. Không trộn authorizationId và assessmentId; giữ liên kết lead/đơn và nhận/trả vật lý.
- Bảo hành theo tháng lịch Việt Nam +07, kẹp cuối tháng; giữ fixedEnd cũ theo snapshot. Không dùng ngày UTC hoặc ngày client để thay hợp đồng. Không có thời hạn đủ điều kiện => INFORMATION_ONLY.

## Triển khai thử backend về sau
Thư mục integrations phải được cập nhật đồng bộ toàn bộ module .gs/.html, gồm IntegrationPayments.gs và IntegrationLegacyAftercare.gs mới; không chỉ thay một file rồi cho rằng route đã tồn tại. Không deploy thật trong checkpoint này.

## Nghiệm thu đã làm và chưa làm
Đọc TEST-RESULTS.json và BASELINE-2570-MAPPING.json. Bản công khai 228 tài nguyên là UI hiện hành, không phải concept RC3-E. Website tĩnh có launcher localhost trong WEB-PREVIEW. Python HTTP thực đã kiểm; Chromium native goto bị chặn, content-mode HTML/JS thật dùng tài nguyên localhost. Không dùng screenshot concept làm chứng cứ.

Giữ đủ 28 tiêu chí thiết kế, 12 OWNER-REQ và I-B. Không triển khai các yêu cầu dài hạn vào BI05 chỉ để đổi trạng thái. Chủ shop kiểm toán checkpoint này trước khi chuyển RC3-E1.
