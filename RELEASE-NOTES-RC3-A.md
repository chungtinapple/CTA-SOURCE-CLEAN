# RELEASE NOTES — RC3-A / 2.0.0-rc.3.a

## Phạm vi
A08 + trang chủ/header/điều hướng/danh mục/tìm kiếm/bộ lọc/product card/responsive/bảo toàn dựng lại. Không bắt đầu RC3-B, RC.4 hoặc FINAL. Không sửa giá, công thức, ảnh nguồn hoặc chính sách.

## A08: nguyên nhân và sửa
`reservationClosure_` trước đây coi mọi hồ sơ RETURN/WARRANTY chưa đóng là vật lý. Khách chưa nhận máy cũng có thể gửi support.create, làm giữ kho sau hết hạn.

`physicalSupportObligation_` phân loại theo bằng chứng nhận máy, trạng thái xử lý và lịch sử; không suy từ loại yêu cầu của khách. `supportCreate_` lưu `requestStage`, `requestClassification`, `physicalState=UNVERIFIED_REQUEST` từ backend; bỏ qua dữ liệu tự xác nhận vật lý từ khách. Hồ sơ cũ có lịch sử RECEIVED/INSPECTING/PROCESSING/IN_PROGRESS tiếp tục được chặn an toàn, kể cả người dùng đổi nhãn trạng thái CLOSED nhưng chưa có chứng từ trả máy.

Sau hết hạn và không còn tiền/sai lệch/nghĩa vụ vật lý: EXPIRED, đúng chiếc RESERVED của đơn về READY, xóa giữ chỗ. Khi còn tiền: giữ PAYMENT_REVIEW. Không chạm chiếc khác đơn, SOLD, WARRANTY hoặc UNCHECKED.

RETURN thực tế dùng return.receive và return.restock có kiểm tra, không đi tắt warranty.update. WARRANTY tiếp nhận chỉ sau giao hàng, đúng chiếc, có xác nhận vật lý; ghi WARRANTY. Bàn giao lại cho khách có xác nhận và người thao tác, trở về SOLD, không READY. Không dùng lại hồ sơ đã kết thúc làm chứng từ nhận máy mới, không nhận đồng thời hai hồ sơ giữ cùng chiếc.

Hồ sơ A08 cũ: dùng “Kết thúc giữ máy đã hết hạn và hoàn đủ” hoặc đóng/từ chối yêu cầu chưa phù hợp bằng biểu mẫu hỗ trợ. Backend vẫn kiểm toàn bộ tiền, quyền sở hữu và nghĩa vụ trước khi giải phóng. Không sửa ô kho/đơn trực tiếp, không tạo khoản hoàn giả.

## RC3-A
Header gọn, thanh tìm kiếm, menu mobile có focus trap/Escape, menu desktop không lặp thanh series. Hero hai hành động, ảnh gốc có nhãn minh họa. Thẻ dùng tỷ lệ vuông, giá/nút cùng hàng, xem chi tiết/so sánh/tư vấn, không dùng tag khuyến mãi hay tồn từ dữ liệu minh họa để tuyên bố hàng thật.

Tìm 17pm, 17 promax, 16 pro, có dấu/không dấu, 256gb. Hỗ trợ cách gõ 15plus/512gb nhưng trả rỗng khi danh mục không có mẫu, không tạo sản phẩm mới. Không tự coi mọi máy cũ là “lướt đẹp”. Bộ lọc có series, dòng máy, mới/cũ, dung lượng, màu, pin, tình trạng, giá, tồn xác minh và sắp xếp; xóa từng điều kiện hoặc toàn bộ; chia sẻ/khôi phục lựa chọn. Lọc tồn thật yêu cầu các thuộc tính cùng khớp một chiếc READY trong snapshot còn hiệu lực. Chưa có bằng chứng tồn thì không hiện còn hàng. Giá hết hạn không dùng cho lọc/sắp xếp giá; vẫn có hướng liên hệ.

Template tại tools/mau/home-*.mau.html + tools/home_layout.py được tools/dung-trang.py áp dụng. Asset chung assets/rc3a.css, catalog.js, navigation.js. Trang con nhận header chung, không mở rộng luồng mua RC3-B.

## Kiểm thử và giới hạn
1108 bản ghi PASS: 764 nền, 344 mới. Bao phủ có thể trùng; không phải 1108 hành trình đầu-cuối độc lập. Native HTTP BLOCKED; không PASS giả. Có ảnh trước/sau, 8 độ rộng 360/390/412/768/1024/1366/1440/1920. Chưa chứng nhận WCAG, chưa dùng trình đọc màn hình hoặc thiết bị iPhone thật. Hiệu năng chỉ ghi thời gian render nội dung/tài nguyên cục bộ, không phải điểm Lighthouse/LCP Internet.

**Thay đổi bài kiểm thử công khai:** fixture A07-SAFEGUARD-return-request đổi sang hồ sơ nhận máy thật, giữ assertion; tình huống khách yêu cầu chưa xác minh có ca A08 riêng. Hai kiểm phiên bản build đọc phiên bản nguồn hiện hành thay vì cố định RC.2.2. Bản gốc và ánh xạ 764 ca được giữ, không loại bỏ ca.

## Bằng chứng
TEST-RESULTS.json, docs/BASELINE-764-MAPPING.json, evidence/rc3a/acceptance, probe nguyên bản trước/sau, protected-files.json, ảnh evidence/rc3a/screens và kiểm gói ngoài CT-RC3-A-VERIFY.json. PDF cũ là lịch sử. Chỉ thư mục ban-dang được phép dùng làm bản công khai khi đã đủ điều kiện riêng; không tải FULL SOURCE lên hosting.
