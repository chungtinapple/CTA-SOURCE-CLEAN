# CHUNG TÍN APPLE — AI PRO INDEPENDENT / RC.2.2

Phiên bản: **2.0.0-rc.2.2**. Phạm vi lượt này: **Financial Safety Hardening — A07**.
Trạng thái: **LOCAL_PASS trong phạm vi đã kiểm thử; chưa nghiệm thu vận hành thật; chưa phải FINAL**.
Ngày tạo: 2026-12-02T21:42:02.484131+07:00. Không bắt đầu RC.3 trong lượt này.

## Nguồn nền và bằng chứng
Tiếp tục từ `RC2.1-CHECKPOINT (2).zip`, SHA-256 `80b821a9738db22946b1e8766a40477122607a2e454ef631829d136b5c83a337`; gói gốc không sửa.
Căn cứ kiểm toán: `CT-RC21-KIEM-TOAN-LAN-3.zip`, SHA-256 `0b28498f015528e025ceb117b85baca5fdd3251aef35041f1667c45fa9e26d5d`.
CRC của hai ZIP đạt. 792/792 hash nguồn, 218/218 hash public build nền hợp lệ.
Bản gốc có 793 tệp. Mã tái hiện độc lập `probe-a07.cjs` được giữ nguyên trong `evidence/rc212/input-audit/audit/`.

## A07 — nguyên nhân và sửa thực tế
Trong RC.2.1, nhánh kết thúc giữ chiếc sau hoàn đủ chỉ chạy khi `purpose === ORDER_CLOSURE`.
Hoàn khoản sai tham chiếu bằng EXCESS đã xóa đúng nghĩa vụ tiền nhưng bỏ sót chuyển trạng thái đơn/kho.
`expireHolds_` chỉ xét đơn RESERVED, nên không sửa lại PAYMENT_REVIEW đã tồn tại; `consistency_` chỉ thấy đơn/kho khớp ID nên báo khỏe. `depositRemaining_` chưa loại bỏ review đã hết quyền giữ.

RC.2.2 dùng `reservationClosure_` căn cứ sổ thu/hoàn và nghĩa vụ còn lại, không đổi mục đích EXCESS thành ORDER_CLOSURE.
Sau hoàn đủ, chỉ đóng đơn hết hạn và giải phóng chiếc RESERVED của chính đơn khi không còn nghĩa vụ, sai lệch, kiểm tra vật lý hoặc dữ liệu mâu thuẫn.
Tiền hoàn đã thực hiện vẫn được ghi nếu việc giải phóng kho bị chặn; hồ sơ có `closureReviewRequired` và health cảnh báo, không tự làm mất chứng từ.
Không đổi SOLD/UNCHECKED/WARRANTY/UNAVAILABLE thành READY; không chạm chiếc của đơn khác; không mở lại đơn đã đóng.
Hoàn EXCESS trước hết hạn được phép nhưng giữ nguyên quyền giữ chiếc hợp lệ. Muốn hủy giao dịch cần thao tác hủy, không dùng loại hoàn để lách trạng thái.
Hoàn khi hủy đơn theo quy trình cũ vẫn giữ nguyên: chủ shop có thể giải phóng chiếc sau hủy trước khi hoàn. Bản sửa A07 không thay đổi chính sách đó; đóng giữ tự động sau hết hạn chỉ xảy ra khi nghĩa vụ đã hết.

Mọi thay đổi thu/hoàn, đơn, kho, khóa chống trùng và nhật ký đều nằm trong cùng cơ chế khóa và kế hoạch ghi bền vững hiện có.
Không có API chuyển tiền thật. `refund.confirm` chỉ ghi nhận khoản chủ shop đã hoàn và kiểm tra bên ngoài.

## Kết quả kịch bản A07 độc lập
Trước sửa: PAYMENT_REVIEW / REFUNDED / RESERVED; netReceived=0, refundDue=0, needsResolution=false; cọc còn hiển thị 2.000.000 VND.
Sau sửa: EXPIRED / REFUNDED / READY; netReceived=0, refundDue=0, needsResolution=false; depositRemaining=0; health không còn báo bỏ sót; không cấp QR mới.
Xem `evidence/rc212/a07-before.json` và `a07-after.json`. Bước hủy thủ công trong probe sau sửa bị từ chối vì đơn đã đóng — đây là hành vi mong đợi, không phải lỗi.

## Xử lý hồ sơ A07 đã có từ RC.2.1
Mở quản trị → Kiểm tra nhất quán. Với cảnh báo EXPIRED_SETTLED_RESERVATION_NOT_CLOSED, đối chiếu sổ tiền và chiếc đang giữ.
Chọn **Kết thúc giữ máy đã hết hạn và hoàn đủ**; nhập mã đơn, căn cứ kiểm tra và đánh dấu xác nhận.
Backend tính lại nghĩa vụ trong khóa. Nếu còn tiền, sai lệch hoặc trạng thái kho không phù hợp, thao tác bị từ chối.
Không nhập một khoản hoàn giả để giải phóng kho. Không sửa trực tiếp ô trạng thái hoặc số dư Google Sheets.
Sau mất phản hồi, giữ nguyên biểu mẫu và thử lại; cùng key không tạo thêm hoàn tiền hoặc ghi trùng.
Nếu có yêu cầu bảo hành/trả máy đang mở, xử lý hồ sơ vật lý có kiểm soát trước; không dùng thao tác đóng giữ này thay việc kiểm tra máy.

## Thay đổi trực tiếp liên quan khác
`tools/common.py` trước đây ghi cứng phiên bản RC.2 khi chạy tạo trang/cập nhật dữ liệu. Nay giữ phiên bản và nhánh đang dùng, không tự bật giao dịch.
`Admin.html` thêm biểu mẫu xử lý hồ sơ cũ và thông báo lỗi tiếng Việt. Không thay đổi thiết kế diện rộng.
`Core.gs`, công thức, bảng giá, các tỷ lệ khấu trừ và 181 tài nguyên ảnh không bị sửa.

## Kiểm thử trên chính nguồn cuối
- Bộ nền: **628/628 LOCAL_PASS** (620 ca + 8 ca trên bản public giải nén độc lập).
- Mới: **136/136 LOCAL_PASS**: 102 tài chính/A07, 10 đồng thời, 18 giao diện A07, 6 dựng/phiên bản.
- Tổng: **764/764 LOCAL_PASS**, 0 FAIL trong các ca trên.
- Giữ nguyên assertion/mã của các bài test cũ; chỉ thay bộ điều phối để thêm nhóm và tách thư mục kết quả hiện hành.
- 108 ca lịch sử tiếp tục đạt (63 thanh toán + 40 nghiệp vụ + 5 đồng thời).
- F18–F21, A05–A06 được kiểm lại qua các suite hiện có và probe gốc A05/A06. Không đổi mục tiêu hoàn trả máy để xử lý A07.
- `A01` chưa có mô tả/probe độc lập đầy đủ trong hai đầu vào để xác nhận riêng mã lỗi; giữ kết quả nền và kiểm quyền/dữ liệu hiện có, không suy diễn một chứng nhận A01 mới.
- A02: manifest public tạo sau hardening; 219 tệp dựng lại khớp. A03: native HTTP vẫn BLOCKED. Tài liệu giới hạn được cập nhật, không gọi content-mode là nghiệm thu HTTPS.

Số ca là bản ghi trong từng suite; phạm vi có thể chồng nhau, không phải 764 hành trình đầu-cuối độc lập. Static/probe bổ sung không cộng thêm vào tổng.
Bằng chứng có hiệu lực: `evidence/rc212/acceptance/validation-all.json`, `validation-archive.json`, `TEST-RESULTS.json`.
Fingerprint nguồn chạy test: `032b32c80f9a76a33173b4ad352e59d32f4056d26bbf5909a9b2b3dd2a89ffcc`.
Bằng chứng RC.1/RC.2/RC.2.1 và các lượt trung gian còn được lưu để đối chiếu; không dùng chúng làm kết quả RC.2.2.

## Lệnh kiểm tra và dựng
Vận hành/xuất bản không cần Node server hoặc npm. Chỉ người kiểm thử cần Node.js, Python và các gói trong `requirements-dev.txt`.
```sh
python3 tests/run-release.py all
python3 tools/dung-trang.py
python3 tools/build-rc2.py
python3 tests/run-release.py archive --public-root /duong-dan-ban-giai-nen/ban-dang
```
Chỉ `ban-dang/` là bản công khai. Không tải FULL SOURCE, backend, tests, evidence, CSV quản lý hoặc tài liệu nội bộ lên hosting.
Nguồn phiên bản và manifest không chứng minh đã triển khai thật.

## Giới hạn và điều kiện chặn
Native HTTP: ERR_BLOCKED_BY_ADMINISTRATOR. Không vượt chặn; trình duyệt dùng nạp nội dung và tài nguyên cục bộ.
Chưa nghiệm thu Google Sheets/Apps Script/Drive thật, Cloudflare, Zalo, QR qua ứng dụng ngân hàng, Safari/iPhone vật lý.
Mock mô hình hóa ghi nguyên một hàng; không mô phỏng mọi lỗi mạng, quota, lịch chạy trigger hay hỏng từng ô trên Google.
Thông tin ngân hàng được giữ theo chủ shop, không xác nhận lại người thụ hưởng với ngân hàng trong lượt này.
Các cờ leads/orders/payments/policiesApproved/liveAcceptance vẫn false; không tự mở khách, đơn hoặc tiền thật.
Các phần RC.3/RC.4/FINAL vẫn giữ trong Master Prompt; không tuyên bố hoàn thành toàn dự án.

## Điểm dừng
Bàn giao RC.2.2 rồi dừng. Chỉ bắt đầu RC3-A sau khi chủ shop xác nhận đã tải, giải nén được CT-RC212.zip và mã nguồn được lưu trên máy của chủ shop.
