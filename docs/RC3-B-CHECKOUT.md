> **Lưu ý RC3-C:** Tài liệu bên dưới mô tả mốc RC3-B. Đường tạo đơn mới không có checkoutVersion đã được đóng để sửa A10. Xem `RC3-C-TRADE-IN.md`; không dùng hướng dẫn tương thích legacy bên dưới để tạo đơn công khai mới.

# RC3-B — Chi tiết máy và đặt máy

Phiên bản: 2.0.0-rc.3.b, AI-PRO-INDEPENDENT. Mã nguồn và kiểm thử cục bộ, không phải nghiệm thu Google/Cloudflare thật. Không thay cấu hình giá, ảnh hoặc chính sách để bật thử trên dịch vụ thật.

## Triển khai phần mềm khi chủ shop đã đủ điều kiện nghiệm thu

Cài **tất cả** tệp `.gs` và `.html` trong `integrations/` vào cùng dự án Apps Script, bao gồm tệp mới `Checkout.gs`. Cập nhật ứng viên Web App cùng phiên bản. Giữ các thiết lập dự án, chủ sở hữu, ID Sheet và quyền riêng tư hiện có. Không đưa thư mục integrations, tests, evidence, quan-ly lên hosting. Chỉ đưa `ban-dang/` sau khi kiểm duyệt. Nguồn giao tiếp mua hàng vẫn là HtmlService; POST từ trang tĩnh chỉ đọc catalog, không được dùng để ghi đơn hoặc tự coi `no-cors` là thành công.

Cờ mặc định vẫn tắt. Trước kích hoạt thật cần cấu hình/duyệt `orders`, `policiesApproved`, `liveAcceptance`, `policyVersion`, `holdMinutes`, phương thức nhận `storePickup` hoặc `deliveryFeeVnd` đúng chính sách; tồn mỗi chiếc phải `READY`, `checked=true`, không gắn đơn khác. `payments` và xác minh tài khoản là điều kiện riêng. Chưa duyệt mức cọc thì để `depositVnd=null`; không lấy số 2 triệu hoặc 30 phút trong bộ thử làm chính sách kinh doanh.

## Khách hàng

Trang mẫu phân biệt ảnh minh họa, thông tin niêm yết và chiếc thật. Đổi ảnh màu không giữ máy. Khi nhận được dữ liệu backend hợp lệ và còn thời hạn, khách chọn đúng mã chiếc; sau đó Mua ngay mở cổng đặt máy. Hiệu lực danh sách chiếc trừ cả thời gian chờ phản hồi; không gia hạn dữ liệu chỉ vì vừa nhận được phản hồi muộn. Không có tồn xác minh thì chuyển tư vấn, hoặc đường kiểm tra của shop khi cấu hình thật đã bật nhưng trình duyệt chưa đọc được danh mục.

Trong cổng đặt: chọn chiếc và giao nhận, bấm **Kiểm tra giá & điều kiện**, đọc giá/chiếc/phí/tổng/bảo hành, nhập liên hệ, đồng ý điều kiện và gửi. Không phải tạo tài khoản. Mã đơn chỉ hiện sau backend xác nhận lưu, đọc lại được trạng thái; QR không tự xuất hiện chỉ vì bấm mua. Mã truy cập phải giữ riêng, không gửi công khai hoặc đưa vào URL.

## Giá và chống trùng

`order.preview` chỉ trả bản kiểm tra trong 60 giây, chưa giữ chiếc/chưa tạo đơn. Cache lưu biên nhận đồng ý ngắn hạn, **không phải nguồn giá/tồn cuối**. Backend kiểm tra lại giá chính thức, phiên bản, tồn, chiếc, quyền giữ và chính sách trong cùng cơ chế lock/journal hiện có. Cache bị xóa hoặc hết hạn thì phải xem lại, không tự chấp nhận. Thay giá/phí/phiên bản/thuộc tính chiếc giữa hai bước phải xác nhận lại.

Giao diện mới gửi `checkoutVersion=1`, previewId/fingerprint và phiên bản điều kiện. Các khách tích hợp cũ không gửi checkoutVersion vẫn qua kiểm tra giá/tổng/priceVersion/READY/checked/quyền giữ/cờ nghiệp vụ hiện có; không coi API cũ có cam kết mới về snapshot tình trạng/đồng ý bước preview. Không dùng frontend hay cache để cấp quyền giữ máy.

Trước gửi, cổng lưu **cùng một** idempotency key, capability và nội dung yêu cầu trong `sessionStorage`. Nếu trình duyệt không lưu được thì không gửi đơn. Khi mất phản hồi, chọn kiểm tra/gửi lại yêu cầu đang chờ, không tạo key mới. Tải lại cùng tab khôi phục yêu cầu cũ; backend đối chiếu operation rồi đọc lại trạng thái đơn hiện hành. Không dùng kết quả replay cũ làm bằng chứng quyền giữ còn hiệu lực. Dữ liệu phiên có liên hệ khách: chỉ giữ phục hồi trong phiên, tránh dùng máy công cộng; không gửi analytics. Đóng tab/xóa dữ liệu trình duyệt có thể mất phiên, khách phải giữ mã đơn/mã truy cập đã nhận và liên hệ shop nếu chưa có xác nhận.

Yêu cầu hủy từ khách là hồ sơ hỗ trợ, không tự hủy giao dịch đã có tiền. Chủ shop xử lý hủy đúng quy trình kiểm tiền/đúng chiếc hiện có. Các bước thanh toán/đối soát/hoàn tiền giữ bất biến từ RC3-A.

## Dựng lại và kiểm tra

Chỉnh sửa thiết kế tại `tools/product_detail.py`, `assets/product-detail.css`, `assets/product-detail.js`, `tools/storefront.py` và mã portal/backend, không sửa tay ban-dang. Chạy:

```sh
python3 tools/dung-trang.py
python3 tools/kiem-tra.py
python3 tools/build-rc2.py
python3 tests/run-release.py all
```

Python là công cụ vận hành; Node/Chromium/Playwright chỉ cần để kiểm thử phát triển. Cài dependencies theo `requirements-dev.txt` và yêu cầu Node trong tài liệu kiểm thử. Lệnh archive cần trỏ đến **ban-dang đã giải nén độc lập**:

```sh
python3 tests/run-release.py archive --public-root /duong-dan-doc-lap/CHUNG-TIN-APPLE-2.0/ban-dang
```

## Nghiệm thu thật còn lại

Kiểm khả năng đọc catalog/cors/redirect trên tên miền thật; cổng HtmlService với tài khoản khách; quyền Sheet và Drive; reload cùng tab và phục hồi trên Safari/iPhone thật; hai khách đặt cùng chiếc trên Google; cấu hình chính sách và ảnh chiếc thật. Chỉ chủ shop bật chức năng sau nghiệm thu. Không dùng test giả làm dữ liệu kinh doanh. Không tuyên bố toàn bộ WCAG hoặc hiệu năng mạng thật từ phép thử nội dung cục bộ.
