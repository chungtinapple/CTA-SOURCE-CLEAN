# RC3-C — Thu cũ, phiên bản phiếu và xác nhận mua hàng

Phiên bản `2.0.0-rc.3.c`, nhánh `AI-PRO-INDEPENDENT`. Đây là hướng dẫn của checkpoint RC3-C; các PDF và ghi chú phiên bản trước trong gói chỉ là lịch sử. Các cờ nghiệp vụ thật vẫn tắt. Không triển khai hệ thống thật trong lượt thực thi này.

## Dùng thu cũ và đọc lại phiếu

Từ trang chủ, chọn **Định giá máy cũ**, đi qua các bước chọn mẫu, dung lượng, phiên bản vùng, điều kiện khóa, pin, ngoại hình, linh kiện và lỗi chức năng. Có thể quay lại bằng thanh bước mà không nhập lại. Chọn bán máy cũ hoặc lên đời, rồi chọn mẫu đích có trong dữ liệu. Kết quả tách giá thu dự kiến, trợ giá, giá mẫu đích và khoản bù. Công thức, tỷ lệ và bảng giá không thay đổi trong bản này.

Bước phiếu có xuất PNG, bản in, sao chép và Zalo. Đây không phải hóa đơn hoặc cam kết thu mua. Khi giá hết hạn, liên hệ shop; không đổi ngày bảng giá chỉ để làm nó có vẻ mới. Khi chức năng gửi chưa được duyệt, trang hướng sang tư vấn thay vì báo đã nhận.

Khi hệ thống thử đã đủ cấu hình, nút gửi mở trang giao dịch bằng POST. Khách phải nhận **mã PH** và mã truy cập sau phản hồi xác nhận lưu. Mã thao tác trước đó chưa phải mã hồ sơ đã lưu. Hãy giữ mã truy cập ở nơi riêng, không gửi vào bình luận công khai.

Trên trang tra cứu, nhập mã PH và mã truy cập. Chọn **Chỉnh sửa phiếu**. Editor khôi phục cả mẫu, dung lượng, phiên bản, pin, ngoại hình, linh kiện, khóa, mười lỗi chức năng, máy đích, giao nhận và liên hệ. Chọn **Xem giá dự kiến mới**, kiểm tra kết quả backend rồi lưu. Mỗi lần lưu tạo báo giá mới và tăng phiên bản phiếu; không sửa đè lịch sử.

Lịch sử hiển thị mã báo giá, phiên bản phiếu, thời điểm, phiên bản giá/quy tắc, điều kiện, kết quả, loại, trạng thái và mã trước đó. Có phân trang 20 báo giá. Bản dự kiến hiện tại và bản shop đã duyệt được hiển thị riêng. Duyệt báo giá 24 giờ chỉ có hiệu lực khi chủ shop đã duyệt chính sách tương ứng; bản khách sửa không tự thay thế bản duyệt hoặc làm đổi giá của đơn đã chốt.

## Hai tab và gián đoạn

Mỗi cập nhật có revision đầu vào, key chống trùng, toàn bộ nội dung và mã truy cập. Backend đọc lại phiếu trong khóa. Nếu tab khác hoặc chủ shop đã thay đổi phiên bản, màn hình báo thông tin đã thay đổi; đọc lại trước khi gửi, không ghi đè tự động.

Khi mạng lỗi hoặc mất phản hồi, giữ đúng yêu cầu đang chờ. Dùng **Kiểm tra yêu cầu** trước; nếu chưa ghi và cho phép gửi lại, vẫn dùng key và nội dung cũ. Không coi timeout là chưa lưu. Tải lại trong cùng phiên trình duyệt khôi phục từ sessionStorage. Nếu phiên bị xóa/thiết bị khác không có bản nháp, cần dùng mã PH và mã truy cập đã giữ; không có cơ chế tự khôi phục bí mật bị mất. Bộ nhớ phiên chứa thông tin khách cần thiết: không dùng trên máy công cộng, đóng phiên sau khi dùng.

Nếu đổi lựa chọn ở trang gốc khi một lần gửi chưa biết kết quả, hệ thống không tự tạo thao tác mới. Quay lại yêu cầu cũ, xác định kết quả, sau đó sửa phiếu đã tạo. Với bản lưu rất cũ chỉ còn key mà thiếu nội dung, hệ thống chỉ kiểm tra trạng thái; không đoán nội dung để gửi lại.

## Snapshot và dữ liệu lịch sử

`Báo_Giá` lưu snapshot bất biến. `Leads` giữ liên kết báo giá mới nhất và liên kết báo giá shop duyệt riêng. Trạng thái hiển thị được tính theo thời gian và quan hệ hiện hành; trường `statusAtCreation` là trạng thái lúc phát hành. `EXPIRED` không làm xóa snapshot.

Các trường bổ sung nằm trong JSON của bản ghi, không thêm/xóa cột schema. Dữ liệu cũ có đủ snapshot HELD và chứng cứ phê duyệt nhưng thiếu con trỏ approvedQuoteId được đọc lại từ lịch sử. Không tạo phê duyệt mới; không sửa lịch sử khi tra cứu. Bản cập nhật kế tiếp giữ lại con trỏ này. Phiếu đã đóng, thu hồi quyền hoặc liên kết bất kỳ đơn qua báo giá lịch sử đều không được khách tự sửa thành giao dịch mới.

## A10 — đóng đường tạo đơn cũ

Mọi **đơn công khai mới** cần `checkoutVersion=1`, preview hợp lệ, dấu vân tay điều kiện, phiên bản giá/quy tắc/chính sách, tổng tiền, cách nhận và sự đồng ý. Thiếu version trả `CHECKOUT_VERSION_REQUIRED`; version sai không được dùng đường legacy. Đây là thay đổi giao thức có chủ đích.

Tích hợp cũ cần gọi `order.preview`, hiển thị đầy đủ kết quả và xin xác nhận trước `order.create`. Không thêm version hoặc tự đánh dấu đồng ý ở backend để hợp thức hóa một yêu cầu cũ. Preview không giữ máy, có thể mất khi cache bị thu hồi, và phải xem lại khi hết hạn. Khi ghi, backend vẫn đọc lại giá, kho, phí, chính sách trong khóa; cache không cấp quyền bán.

Đơn cũ đã COMMITTED hoặc kế hoạch PREPARED hợp lệ vẫn tra cứu, replay và phục hồi với đúng key/nội dung/quyền cũ. Không tạo đơn thay thế. Quản trị có `order.preview` và `order.create` được kiểm quyền chủ shop/nonce và dùng cùng kiểm tra xác nhận; không có đường quản trị bỏ qua điều kiện mới.

## A11 — hạn hiệu lực thực tế

Trang đặt máy ghi thời điểm bắt đầu RPC bằng đồng hồ đơn điệu và đồng hồ hệ thống. Hạn còn lại không vượt `expiresAt - serverTime`, không vượt 60 giây và đã trừ toàn bộ thời gian chờ phản hồi. Phản hồi quá muộn bị bỏ; đổi chiếc/giao nhận khi đang chờ làm mất hiệu lực phản hồi cũ. Timer và sự kiện quay lại tab vô hiệu hóa CTA/ẩn preview khi hết hạn. Đồng hồ trình duyệt không cho phép giao dịch: backend xác minh thời hạn một lần nữa trước ghi.

## Cài bản cập nhật trên môi trường riêng

1. Giữ checkpoint RC3-B, sao lưu Sheet nghiệp vụ bằng quy trình hiện có; không ghi đè Sheet đang hoạt động để thử.
2. Trong bản Apps Script thử, cập nhật **toàn bộ** tệp `.gs` ở `integrations/`, bao gồm tệp mới **TradeIn.gs**, và `Portal.html`, `Admin.html`, `Qr.html`, manifest Apps Script tương ứng. Đừng chỉ cập nhật Portal hoặc Checkout.
3. Không chạy setup ghi đè dữ liệu cũ. Cấu trúc bản ghi bổ sung JSON tương thích; kiểm tra schema/backup hiện có trước khi nối dữ liệu. Luôn dùng Sheet riêng cho nghiệm thu.
4. Đồng bộ gói giá chính thức; kiểm giá và phiên bản. Mọi giá trong test là giả lập, không nhập thành kho/giá thật.
5. Dựng website bằng Python; chỉ `ban-dang/` được công khai. Không tải nguồn, backend, evidence hoặc tests lên hosting.
6. Kiểm trên Google thử: quyền khách/chủ shop, phiếu mới/sửa, hai tab, duyệt trong khi sửa, mất phản hồi, thu hồi quyền; preview mua hàng hết hạn và giao thức cũ bị từ chối.
7. Kiểm trên HTTPS/điện thoại thật, trình đọc màn hình và khả năng in/lưu ảnh. Các mục này chưa được nghiệm thu ở môi trường cục bộ.
8. Giữ cờ giao dịch tắt cho đến khi chủ shop duyệt chính sách và hoàn tất nghiệm thu phù hợp. Không yêu cầu chuyển tiền thật để thử.

## Lệnh dựng và kiểm thử

```sh
python tools/kiem-tra.py
python tools/dung-trang.py
python tools/dong-goi.py
python tests/run-release.py all --timeout 240
python tools/checkpoint.py --output ../CT-RC3-C.zip
python tools/checkpoint.py --verify ../CT-RC3-C.zip --extract ../kiem-tra-rc3c-moi
python tests/run-release.py archive --public-root ../kiem-tra-rc3c-moi/CHUNG-TIN-APPLE-2.0/ban-dang
```

Thư mục giải nén phải trống/mới. Node, Playwright và các thư viện ở requirements-dev chỉ để kiểm thử, không phải yêu cầu vận hành website. Thiếu môi trường trả lỗi/BLOCKED, không coi là đạt.

## Tiếp tục và giới hạn

Chỉ dùng `TEST-RESULTS.json` tại gốc để xác định bằng chứng hiện hành. JSON/log ở đường dẫn cũ hoặc `development/`, `before/`, `audit-original/` có thể là ca lỗi đã tái hiện, fixture chưa chuyển đổi hoặc kết quả lịch sử; được giữ để kiểm toán, không cộng vào số PASS.

Không tuyên bố giao dịch Google thực, quota/concurrency Google thực, CORS/HTTPS, Cloudflare, Zalo, ngân hàng hay Safari/iPhone vật lý đã xác minh. Kiểm tra tương phản và focus là các thành phần đã đo, không chứng nhận WCAG toàn bộ. Mục tiêu tiếp theo RC3-D chưa bắt đầu và chỉ chuyển sau xác nhận checkpoint đã tải thành công.
