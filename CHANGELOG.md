# 2.0.0-rc.3.b — A09 & RC3-B

A09 cùng chiếc READY; thêm template chi tiết và luồng preview/đặt/khôi phục; snapshot không kéo dài khi mạng trễ; 1448 ca cục bộ, 1108 nền giữ nguyên. Xem RELEASE-NOTES-RC3-B.md. Live flags vẫn false.

## 2.0.0-rc.3.a — A08 + RC3-A

- Phân biệt yêu cầu support và nghĩa vụ vật lý; bảo vệ nhận/trả bảo hành thực tế và quyền giữ chiếc.
- Header/menu/catalogue/search/filters/cards và template Premium Retail.
- Bảo toàn 764 ca nền có ánh xạ fixture A07; thêm 344 ca, probe nguyên bản, ảnh và kiểm dựng lại.
- Không đổi dữ liệu giá/ảnh/formula, không mở giao dịch. Dừng trước RC3-B.

## 2.0.0-rc.2.2 — AI-PRO-INDEPENDENT

- Sửa A07: kết thúc giữ máy theo nghĩa vụ thực tế, không theo riêng ORDER_CLOSURE.
- Chặn cọc/QR không phù hợp; thêm phát hiện và xử lý owner cho hồ sơ A07 cũ.
- Bảo toàn khoản hoàn đã thực nhận khi trạng thái vật lý cần review; giữ lock/journal/replay.
- Giữ version/branch khi tạo trang; thêm 136 ca, chạy lại 628 ca nền.
- Bản dựng/manifest mới; không mở giao dịch thật; dừng trước RC3-A.

# CHANGELOG — AI Pro independent branch

## 2.0.0-rc.2.1 — Financial safety candidate
- Tách nghĩa vụ hoàn tiền trả máy, tiền dư/sai lệch và kết thúc đơn; phân bổ hoàn theo khoản thu, không mở lại đơn cũ.
- A05/A06: giữ sai lệch khi còn tiền chưa xử lý; cho xử lý tiền đến sau RETURNED; chặn tái nhập kho sai điều kiện/đúng quyền sở hữu chiếc.
- Bổ sung kiểm tra bất biến sổ tiền, cách phân loại hồ sơ trả máy cũ bằng biểu mẫu có bản sao và lịch sử.
- Bản chốt giá trị bán/giá vốn theo đơn; khoản thu dư không thành doanh thu; lợi nhuận sau chi phí chưa có đủ dữ liệu thì không tính.
- Khôi phục 63+40+5 ca lịch sử, giữ mã ca/assertion; lưu mã gốc và bảng ánh xạ.
- Bổ sung 105 ca tài chính, 10 ca worker, 24 ca ghi nhận giá vốn, 22 ca quản trị; chạy lại tổng 628 ca cục bộ.
- Sửa B40: không trả URL ảnh nội bộ từ public unit; chỉ metadata ảnh công khai được duyệt.
- Dựng lại ban-dang và manifest sau hardening; 219 tệp khớp khi dựng lại.
- Chưa nghiệm thu dịch vụ thật; RC3/RC4/FINAL còn trong phạm vi tiếp tục.
