# RC3-B — 2.0.0-rc.3.b

Nhánh **AI-PRO-INDEPENDENT**, tiếp tục trực tiếp CT-RC3-A.zip. Checkpoint kỹ thuật LOCAL_PASS trong phạm vi A09 + RC3-B. Tổng dự án PARTIAL, không phải FINAL, commercialActivation=false.

## A09

Nguyên nhân: `select()` lọc vật lý theo chiếc rồi `matches()` lại so truy vấn với mẫu niêm yết. Đã tạo phép so sánh trên một bộ dữ liệu chiếc riêng: tên/series/phiên bản/dung lượng theo mẫu chuẩn; pin/màu/tình trạng chỉ từ cùng chiếc READY. Thiếu hoặc chưa xác minh không lấy từ mẫu bù vào. Giữ tìm có dấu/không dấu/viết tắt. Card và chi tiết phân biệt mẫu minh họa với chiếc thực.

Probe A09 nguyên bản có 6/8 ca lỗi trước sửa, 8/8 đạt sau sửa. Bộ bổ sung 64 ca có hai/ba chiếc mâu thuẫn, trạng thái RESERVED/SOLD/READY, thiếu xác minh, quá hạn, query phối hợp và URL. Probe không bị chỉnh sửa và không được cộng lại vào số ca mới.

Kiểm thêm phát hiện thời gian chờ mạng có thể kéo dài hiệu lực snapshot. Hai ca trước sửa đã FAIL và được giữ tại development-history. Bản cuối trừ thời gian vận chuyển một cách bảo thủ; phản hồi đã hết hạn không tạo tuyên bố còn chiếc. Hai ca này thuộc bộ UI 202 ca, không cộng trùng.

## Trang chi tiết và Mua ngay

Template chung sinh toàn bộ trang mẫu; breadcrumb, gallery/ảnh chính/phụ, nhãn minh họa, biến thể có trong dữ liệu gốc, giá/CTA trên mobile, thông tin chiếc và lựa chọn phù hợp, thông tin bảo hành có căn cứ, sản phẩm liên quan. Không tạo thêm máy, thông số, chính sách hoặc tồn kho. Bản công khai giữ chế độ tư vấn mặc định.

Backend thêm `order.preview` (chưa giữ máy) và kiểm lại khi `order.create` có `checkoutVersion=1`: phiên bản giá, quy tắc, điều kiện, mã chiếc/thuộc tính, tồn, giá, tổng và giao nhận. Cache chỉ giữ biên nhận xem trước ngắn hạn, không là nguồn giá/tồn. Giao diện cổng có chọn chiếc → giá/điều kiện → liên hệ/giao nhận → đồng ý → đặt → mã hồ sơ/mã truy cập → trạng thái. Không tạo QR tự động trước đơn hợp lệ.

Trước gửi, lưu đúng một key/capability/nội dung trong sessionStorage; mất phản hồi phải kiểm tra/gửi lại cùng yêu cầu, không thay key. Replay đọc lại đơn hiện hành, không dùng kết quả cũ để xác nhận quyền giữ còn hạn. Tiếp tục lock/journal/idempotency và tài chính hiện có. Giao thức cũ vẫn có kiểm giá/priceVersion/READY/checked/quyền giữ/cờ; không coi đó là giao thức snapshot/đồng ý mới. Chi tiết trong `docs/RC3-B-CHECKOUT.md`.

## Kiểm thử trên nguồn cuối

| Nhóm | Kết quả |
|---|---:|
| Nền RC3-A, gồm 8 ca bản công khai giải nén độc lập | 1108/1108 |
| A09 pure catalog | 64/64 |
| Backend mua/giữ/giá/giao nhận/phục hồi | 56/56 |
| Worker đồng thời thực trong mô hình cục bộ | 5/5 |
| Browser product/checkout/8 độ rộng/tương phản | 202/202 |
| Dựng/cập nhật/phục hồi template | 13/13 |
| Tổng | **1448/1448 LOCAL_PASS** |

340 ca mới. Bộ nguồn 1440 ca, cộng 8 archive. Đây là record của các bộ thử có thể phủ trùng hành vi, không phải 1448 hành trình E2E độc lập. Probe, quét tĩnh, development rerun và kiểm ZIP không tăng tổng. 50 tệp kiểm thử thừa kế: chỉ điều phối run-release được mở rộng và fixture payment-view tổng hợp được sinh lại; không sửa assertion hoặc nguồn fixture cũ. Ánh xạ đầy đủ trong BASELINE-1108-MAPPING.json.

Fingerprint của mã được chạy: `feb253d61429a8aab6be8a88abd805119486175a4962c1809faa864e2e4ae69d`.

## Bảo toàn và dựng

187/187 tệp giá/quy tắc/CSV/ảnh giữ nguyên, gồm 181 tài nguyên ảnh; ct-core.js và Core.gs byte-identical. Giá source không được gia hạn. 224 tệp công khai, 223 hash trong BUILD-MANIFEST. Quét 582 tham chiếu src/href cục bộ: không thiếu; không phát hiện tệp riêng tư theo danh sách cấu trúc/đuôi cấm; không có script thực thi inline mới trong public. Kiểm ZIP/giải nén/rebuild được ghi riêng trong CT-RC3-B-VERIFY.json.

## Giới hạn

Không có nghiệm thu Google, Cloudflare, HTTPS/CORS/redirect, Zalo, ngân hàng hoặc Safari/iPhone thật. Native HTTP navigation bị `ERR_BLOCKED_BY_ADMINISTRATOR`; dùng HTML/JS thật trong Chromium với tài nguyên cục bộ và bộ mô hình Google/transport. Reload dùng adapter phiên rõ ràng, không chứng minh native sessionStorage trên mọi trình duyệt. Đo tương phản các thành phần chính, không chứng nhận toàn bộ WCAG; không có điểm Lighthouse giả.

Các số tiền/chiếc/điều kiện trong test là giả lập, không đưa vào Public Build như dữ liệu kinh doanh. Ảnh trước/sau ở evidence/rc3b/comparison dùng cùng dữ liệu và đồng hồ thử, không thay bảng giá. Các PDF và báo cáo RC cũ trong gói chỉ là lịch sử, không là bằng chứng cho RC3-B.

## Điểm dừng

Dừng tại RC3-B. RC3-C/D/E, RC.4, FINAL chưa bắt đầu. Chỉ vào RC3-C sau khi chủ shop xác nhận tải và giải nén được checkpoint. Chưa bật nhận phiếu/đơn/tiền thật.
