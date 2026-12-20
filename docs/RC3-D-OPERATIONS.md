# RC3-D — Ảnh từng chiếc, thanh toán và chăm sóc sau bán

Phiên bản `2.0.0-rc.3.d`, nhánh `AI-PRO-INDEPENDENT`. Đây là hướng dẫn cho checkpoint kiểm thử cục bộ, không phải thông báo đã mở bán. Không chuyển tiền thật để chạy bộ thử.

## 1. Cập nhật từ RC3-C

Giữ nguyên ZIP RC3-C và bản sao sổ nghiệp vụ. Làm trên một Google Sheet thử riêng; không phục hồi toàn bộ sổ lên dữ liệu đang kinh doanh. Cài **toàn bộ** tệp `.gs` trong `integrations/`, gồm hai tệp mới `UnitMedia.gs`, `Aftercare.gs`, cùng `TradeIn.gs`, `Business.gs`, `Payments.gs`, `Storage.gs`, `Core.gs`, `Brand.gs`, `Checkout.gs`, tệp điều phối và các module còn lại. Cập nhật cả `Portal.html`, `Admin.html`, `Qr.html`. Tên tệp Apps Script giữ như nguồn, không chép riêng một hàm sửa lỗi.

Lần đầu dùng một sổ mới: dùng quy trình setup và migration đã có. Không chạy công cụ ghi đè schema trên sổ cũ không tương thích. RC3-D lưu thuộc tính ảnh/trao đổi bổ sung trong cột `data` đã có; không đổi tên tab hoặc cấu trúc các cột hiện hành.

Tất cả cờ `leads`, `orders`, `payments`, `policiesApproved`, `liveAcceptance` và `commercialActivation` trong bản nguồn/bản công khai đều tắt. Các ca có giao dịch trong bộ thử chỉ bật cờ trong Google giả lập, không sửa cấu hình kinh doanh thật.

## 2. A12 — bảo toàn nguồn khách

Khách sửa tình trạng máy không được thay `channel`, `utmCampaign`, `parentId`, chủ xử lý, ghi chú riêng, thời điểm tiếp nhận, trạng thái CRM hoặc liên kết đơn. Backend giữ dữ liệu mới nhất trong khóa, chỉ cho thay trường khách được phép chỉnh. Không cần yêu cầu khách gửi lại metadata.

Khi chính chủ cần sửa nguồn khách bị ghi sai: chọn **Sửa nguồn khách có căn cứ** trong quản trị; nhập mã phiếu, revision đang xem, các trường cần chỉnh và lý do. Hồ sơ tăng revision, lưu giá trị trước/sau và người thực hiện. Liên kết cha mới phải tồn tại và không tự trỏ về chính phiếu. Không dùng thao tác này để đổi quyền truy cập, giá, trạng thái hay liên kết đơn.

Phiếu gắn đơn hoặc đã đóng không sửa bằng editor thông thường. Khi báo xung đột, đọc lại hồ sơ; không sửa trực tiếp ô JSON để vượt kiểm tra.

## 3. A13 — kiểm tra thực tế rồi duyệt báo giá

Hệ thống phân biệt: đủ điều kiện, bị từ chối, cần kiểm tra, chưa có giá, dưới ngưỡng. iCloud/MDM/Lock hoặc trường hợp bị quy tắc gốc từ chối không được tạo báo giá giữ giá dương chỉ bằng cách nhập tiền.

Khi khai báo ban đầu khác kết quả kiểm máy thật:

1. Mở **Kiểm tra máy thu cũ**. Nhập mã phiếu và đọc phiên bản hiện tại.
2. Chỉnh đúng các điều kiện đã xác minh; đánh dấu đã kiểm trực tiếp và ghi căn cứ. Không nhập mật khẩu Apple ID, OTP hoặc giấy tờ không cần thiết.
3. Lưu kiểm tra: tạo **một snapshot dự kiến mới và revision mới**, không duyệt giá, không nhận máy vào kho, không tạo nghĩa vụ tiền. Bản cũ vẫn giữ nguyên.
4. Đọc kết quả tính bằng quy tắc hiện hành. Chỉ dùng thao tác **Duyệt báo giá giữ 24 giờ** khi đã duyệt chính sách tương ứng, giá còn hiệu lực và hồ sơ đủ điều kiện.
5. Máy vẫn bị từ chối sau kiểm tra: không được duyệt. Với máy chưa có giá/dưới ngưỡng/cần kiểm tra, mặc định chặn; chỉ cho nhánh thủ công khi chủ shop đã duyệt rõ loại xử lý, phiên bản chính sách, có snapshot kiểm tra thực tế và xác nhận thủ công trong biểu mẫu.

Các cấu hình mới `manualTradeApprovalEnabled=false`, `manualTradePolicyVersion=''`, `manualTradeApprovalTypes=[]` không tự cung cấp một chính sách kinh doanh. Không bật chỉ để làm hết cảnh báo. Loại được hỗ trợ là `UNPRICED`, `BELOW_FLOOR`, `INSPECTION_REQUIRED`; **không có loại cho phép bỏ qua REJECTED**.

Báo giá đã duyệt có căn cứ, số tiền và kết quả tính gốc tách riêng. Khách chỉnh phiếu không thay thế báo giá được duyệt trước đó. Hồ sơ HELD cũ có cờ từ chối/mâu thuẫn hiển thị **cần kiểm tra**, không xóa cờ hoặc sửa lịch sử để hợp thức hóa.

## 4. Chuẩn bị thư mục ảnh riêng tư

Trong tài khoản chủ Google, tạo một thư mục Drive riêng do chính chủ sở hữu, không bật chia sẻ qua liên kết và không thêm người xem/người sửa. Đặt Script Property `CT_UNIT_PHOTO_FOLDER_ID` bằng mã thư mục này. Đây là cấu hình nội bộ, không chép vào `thong-tin.json`, mã công khai hoặc URL khách xem.

Trong nguồn mặc định `unitPhotosEnabled=false`, `unitPhotoPolicyVersion=''`. Để thử trên **sổ thử riêng**, cấu hình chính sách ảnh phù hợp và các quyền riêng tư trước khi bật công bố ảnh. Bật ảnh không đồng nghĩa bật đặt máy/thanh toán. Quyền Google thật, HtmlService, Drive và CORS phải nghiệm thu riêng trước khi dùng với khách.

## 5. Quản lý ảnh bằng điện thoại

Mở **Ảnh từng chiếc**, nhập mã chiếc đã có trong kho rồi đọc danh sách. Chọn tệp trên thiết bị, góc chụp (mặt trước, mặt sau, cạnh viền, camera, trầy xước, khuyết điểm hoặc khác), loại ACTUAL/INTERNAL và mô tả.

Tệp gốc chọn tại trình duyệt: PNG/JPEG/WebP, tối đa 10 MB. Trình duyệt tạo bản PNG giới hạn kích thước/dung lượng. Backend chỉ nhận PNG tối đa 400.000 byte, cạnh tối đa 2.000 px, tối đa 4 triệu pixel, kiểm cấu trúc và CRC từng chunk, loại metadata phụ. Mỗi chiếc tối đa **12 bản ảnh**; bản đã thu hồi vẫn chiếm chỗ để giữ lịch sử. Hệ thống không tự xóa ảnh hoặc mở rộng hạn mức. Không có nhận diện IMEI/giấy tờ tự động trong pixel.

Ảnh mới luôn **DRAFT**. Xem trước đúng tệp trên máy chủ. Trước khi duyệt phải xác nhận cả ba điều: được quyền sử dụng, đã kiểm riêng tư, đây là ảnh thực của đúng chiếc. Kiểm bằng mắt xem có IMEI/serial đầy đủ, thông báo điện thoại, tên/số khách, giấy tờ hay màn hình tài khoản hay không. Nếu có, chỉnh trên thiết bị rồi tải bản khác; không chỉ đánh dấu cho qua. Ảnh INTERNAL không thể được duyệt công khai.

Dùng biểu mẫu để sắp thứ tự/chọn ảnh chính/chỉnh mô tả. Chọn ảnh chính bảo đảm chỉ một ảnh chính trong chiếc. Đổi mô tả hoặc góc ảnh làm mất trạng thái duyệt, cần kiểm lại. Đổi thứ tự/ảnh chính giữ quyền duyệt tệp nhưng cập nhật revision. Không công khai Drive URL/file ID hay người duyệt.

Thu hồi: chọn ảnh, ghi lý do, bấm thu hồi. Lần đọc API mới không trả ảnh đó. Danh mục chỉ nhận metadata ảnh được duyệt; byte ảnh được đọc qua endpoint kiểm lại quyền và hash. Trang chi tiết dùng thời hạn tối đa 30 giây, trừ độ trễ; hết hạn trở về ảnh minh họa. Phiên đang mở có thể còn bản đã nhận trong phần thời hạn còn lại. Không thể vô hiệu hóa ảnh khách đã tải/chụp hoặc bản sao bên ngoài.

Ảnh theo chiếc không được tự xuất thành tệp tĩnh trong `ban-dang`; bản dựng mới không có ảnh riêng chưa duyệt. Các ảnh mẫu trong `images/` vẫn nguyên vẹn, luôn có nhãn minh họa. Ảnh test có chữ LOCAL TEST không phải bằng chứng một chiếc đang kinh doanh.

Nếu tải ảnh mất phản hồi: giữ nguyên mã thao tác; chọn lại đúng tệp và metadata rồi thử lại. Hệ thống tìm đúng tệp theo mã ổn định và đọc hash, không sinh bản mới. Không thay ảnh trong khi chưa xác định kết quả. Nếu ảnh/metadata khác, đọc lại danh sách và xử lý lần trước trước khi tạo lần mới.

Bản sao Sheet giữ metadata/file ID, không tự là bản sao toàn bộ byte ảnh Drive. Chủ shop cần bảo vệ thư mục riêng và bản sao phù hợp; quy trình lưu trữ/xóa ảnh hàng loạt và dữ liệu xuyên backup thuộc giai đoạn RC.4, chưa được nghiệm thu ở checkpoint này.

## 6. Thanh toán và QR

Tra đơn bằng **mã đơn + mã truy cập**. Các số tiền gồm giá máy, phí đã chốt, thu cũ, trợ giá, tổng đơn, thực nhận, tiền hợp lệ, tiền sai tham chiếu/đến muộn/dư/chưa phân loại, đã hoàn và nghĩa vụ còn lại. Các nhóm sai lệch loại trừ nhau; không cộng lại với tổng thực nhận để tính doanh thu. Giá trị máy thu cũ không phải tiền mặt. Nút báo chuyển khoản chỉ ghi yêu cầu kiểm tra, không ghi nhận tiền vào ngân hàng.

Chỉ tạo hướng dẫn cọc/đủ tiền/số dư khi backend xác nhận nghĩa vụ còn hiệu lực, đúng revision, đúng tài khoản, đúng quyền giữ, đủ cờ và không còn sai lệch chặn. Hạn cọc và số dư do backend quyết định; không dùng tiền trình duyệt gửi để xác nhận.

Màn thanh toán hiển thị TECHCOMBANK — 00000000000 — CTA DEMO ONLY, số tiền và nội dung theo nghĩa vụ; có nút sao chép từng mục và Zalo0000000000. QR được kiểm lại TLV/CRC/account/amount/reference trước vẽ. Khi trả dữ liệu chậm, trừ độ trễ khỏi hiệu lực; không bắt đầu lại đồng hồ. Quay lại tab/đổi hồ sơ/tra sai quyền/hết hạn phải bỏ QR cũ. Khi đang xem, trang kiểm tra lại với backend theo nhịp 20 giây; lỗi hoặc đổi điều kiện sẽ ẩn QR. Điều kiện máy chủ là quyết định cuối cùng.

QR gốc chủ shop cung cấp được giữ tại `evidence/rc3d/qr/owner-techcombank-original.webp`, **không nằm trong Public Build**. Nó là QR tĩnh không có số tiền hoặc nội dung; BIN000000, tài khoản00000000000, CRC A11B. Tên in trên ảnh không được mã hóa trong payload. Kết quả tại `evidence/rc3d/QR-VERIFICATION.json` không phải chứng nhận của Techcombank.

Ảnh QR đã chụp/tải vẫn có thể quét. Tiền đến muộn theo QR cũ phải vào hồ sơ sai lệch/hoàn có căn cứ, không tự trở thành thanh toán hợp lệ hay mở lại đơn. Chủ shop tự xem tiền thực vào tài khoản, đối chiếu ngân hàng bằng chức năng đã có; hệ thống không đăng nhập ngân hàng, không hỏi OTP/PIN và không chuyển/hoàn tiền thật.

## 7. Tra cứu và hỗ trợ

Tra cứu phiếu/đơn cần đúng mã truy cập ngẫu nhiên, không dùng số điện thoại làm mật khẩu. Đọc được lịch sử báo giá, quyền giữ, số tiền, mã vận chuyển nếu đã có, hồ sơ bảo hành và trao đổi. Danh sách/lịch sử dài chia từng trang20. Không trả giá vốn, lợi nhuận, tokenHash, mã Drive riêng, bankRef hoặc ghi chú chủ shop.

Khách chọn tư vấn, giao nhận, thanh toán, hủy, đổi trả, bảo hành, khiếu nại hoặc quyền riêng tư. Mỗi yêu cầu có mã, trạng thái, revision, lịch sử công khai, bước tiếp theo. Khách gửi thêm thông tin; chủ shop trả lời bằng biểu mẫu **Phản hồi yêu cầu khách** và tách rõ ghi chú gửi khách với ghi chú nội bộ. Lịch sử tối đa30 mục/hồ sơ; khi chạm giới hạn, hướng dẫn liên hệ thay vì ghi đè lịch sử.

Yêu cầu RETURN/WARRANTY trước giao chưa phải nghĩa vụ nhận lại/kiểm tra vật lý. Nó không tự giữ kho, hoàn tiền, xác nhận giao hoặc nhận máy. Hồ sơ đã thật sự nhận máy phải dùng đúng quy trình vật lý hiện có, không dùng nút đóng trao đổi để bỏ qua. Quyền của đơn bị thu hồi đồng thời chặn tra và replay hồ sơ con. Hồ sơ đóng chỉ đọc, không tự mở lại khi khách gửi tin.

Nếu mất phản hồi: dùng **Kiểm tra thao tác chưa xác nhận**, giữ nguyên key/nội dung/mã truy cập trong phiên. Trang hỏi kết quả rồi đọc trạng thái hiện tại, không lấy phản hồi cũ làm quyền giao dịch mới. Chỉ lỗi được backend xác nhận chưa có nhật ký chuẩn bị mới cho sửa yêu cầu; lỗi không rõ kết quả giữ PENDING. Phiên bị xóa thì cần mã hồ sơ/mã truy cập đã lưu hoặc chủ shop hỗ trợ, không thể tự tái tạo bí mật.

## 8. Kiểm thử và dựng lại

Công cụ Python3 là yêu cầu vận hành xuất bản. Node, OpenCV và Playwright/Chromium chỉ dùng phát triển/kiểm thử, không phải máy chủ phải thuê.

```sh
python3 tools/dung-trang.py
python3 tools/build-rc2.py
python3 tests/run-release.py all --timeout 240
python3 tools/checkpoint.py --output ../CT-RC3-D.zip
python3 tools/checkpoint.py --verify ../CT-RC3-D.zip --extract ../kiem-tra-rc3d
```

Sau giải nén, so `ban-dang` rồi chạy kiểm tra archive theo hướng dẫn trong RECOVERY-STATE. Không sửa `ban-dang` thay cho template. Chỉ đưa `ban-dang/` lên Cloudflare Pages sau khi đủ điều kiện; không tải FULL SOURCE lên hosting.

Bộ thử dùng mô hình Sheet/Drive/Lock và HTML/JS thật trong Chromium. Không thể thay bằng chứng CORS/HTTPS/GAS thật hoặc Safari/iPhone vật lý. `ERR_BLOCKED_BY_ADMINISTRATOR` của môi trường được ghi BLOCKED, không bỏ bảo mật để vượt chặn. Ảnh chụp thanh toán đã che QR để tránh bị dùng nhầm.

## 9. Checklist thực tế trước khi bật bất kỳ giao dịch nào

Trên môi trường thử riêng, chủ shop xác minh quyền owner, các tab/schema, module mới, thư mục ảnh riêng/nonce, cấu hình giá, policy flags, RPC qua HtmlService, catalog/photo API từ Pages, CSP/CORS/HTTPS, hai yêu cầu đồng thời, mất phản hồi, backup và phục hồi. Kiểm QR bằng ứng dụng ngân hàng mà không chuyển tiền: đúng ngân hàng, số tài khoản, người thụ hưởng, số tiền, nội dung. Kiểm trên điện thoại thực, Safari, quyền sao chép/chọn ảnh và tải lại.

Chỉ phê duyệt từng tính năng sau khi có chính sách/nguồn hàng/thông tin kinh doanh phù hợp. RC3-D không tự tạo địa chỉ, giờ tư vấn, thời hạn bảo hành, phí, mức cọc hoặc logo chính thức. Các quyết định đó nằm ở BUSINESS PROFILE & BRAND PROPOSAL sau khi checkpoint này được tải thành công.
