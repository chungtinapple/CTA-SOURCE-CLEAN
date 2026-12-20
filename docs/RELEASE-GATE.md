# CHECKLIST THIẾT LẬP DUY NHẤT — RC3-D (CHƯA KÍCH HOẠT)

Chưa mục nào được đánh dấu đã nghiệm thu dịch vụ thật. Ghi ngày, người xác nhận và vị trí bằng chứng bên cạnh từng ô.

- [ ] **S01 — Tài khoản và tệp.** Chủ shop giữ quyền sở hữu Sheet, Apps Script, Drive và Cloudflare; không chia sẻ Sheet công khai. Dùng sổ thử riêng trước.

- [ ] **S02 — Cài đúng mã.** Chép tất cả tệp .gs hiện có (bao gồm Checkout.gs, TradeIn.gs, UnitMedia.gs và Aftercare.gs) và 3 tệp .html hiện hành, cùng appsscript.json; chạy setup_; kiểm menu quản lý, 13 tab nền và quyền bảo vệ. Không ghi đè sổ giai đoạn 1 khác schema.

- [ ] **S03 — Nâng sổ / sao lưu.** Tạo thư mục Drive riêng tư; khai CT_BACKUP_FOLDER_ID. Xem trước nâng cấp, xác nhận, kiểm tệp sao lưu và 17 tab. Thử phục hồi sang sổ riêng.

- [ ] **S04 — Web App công khai.** Triển khai dưới chủ sở hữu, truy cập khách theo tùy chọn Google cho phép; thử cửa sổ ẩn danh. Đường quản trị phải từ tài khoản chủ shop / triển khai riêng chỉ chủ shop.

- [ ] **S05 — Thông tin thương mại.** Điền pháp nhân/địa chỉ/tên miền/hồ sơ kinh doanh khi có căn cứ; chuyên môn xác nhận nghĩa vụ thông tin công khai. Duyệt bảo hành/đổi trả/thu cũ/giữ máy/cọc/giao nhận/bảo vệ dữ liệu.

- [ ] **S06 — Giá và kho thực.** Duyệt giá thật, cập nhật CSV, xem trước, xuất gói, nạp và kích hoạt đúng priceVersion. Nhập từng chiếc đã kiểm tra; không dùng đơn/máy TEST.

- [ ] **S07 — Website.** Thiết lập URL HTTPS và /exec; dựng và kéo riêng ban-dang lên Pages. Kiểm _headers/CSP, ảnh/link, noindex, HTTPS và đường dẫn trang sản phẩm.

- [ ] **S08 — Nhận phiếu.** Trên sổ thử: gửi thành công, bấm đôi, mất phản hồi, kiểm lại; chỉ một phiếu, đúng mã/capability. Kiểm hết hạn giá và giữ dữ liệu khi lỗi.

- [ ] **S09 — Giữ máy / đơn.** Kiểm preview/điều kiện thay đổi, mất phản hồi/reload trên cổng HtmlService. Hai phiên giữ chiếc cuối: một thành công; hết hạn/hủy giải phóng đúng chiếc. Kiểm journal/đơn/kho sau sự cố.

- [ ] **S10 — Ngân hàng.** Quét QR kiểm tra bằng ứng dụng ngân hàng, KHÔNG chuyển tiền chỉ để thử. Đối chiếu TECHCOMBANK, 00000000000, CTA DEMO ONLY, số tiền và nội dung.

- [ ] **S11 — Đối soát / hoàn / giao.** Diễn tập hồ sơ thử: thiếu, thừa, sai mã, QR cũ, tiền muộn, hoàn một phần/toàn bộ, khoản dư sau giao, đổi trả. Không đánh PAID từ nút khách.

- [ ] **S12 — Ảnh / email / dữ liệu.** Cấp quyền tối thiểu, chọn hạn lưu; gửi ảnh thử và xác nhận không công khai. Thử mail/quota, lỗi không mất phiếu; kiểm tác vụ chờ, thùng rác, bản sao tải xuống.

- [ ] **S13 — Thiết bị và kích hoạt.** Thử Chrome/Safari trên điện thoại thật, bàn phím/QR/sao chép/tải/in. Chỉ bật từng cờ sau khi mục liên quan đạt; giữ thanh toán tắt khi còn điều kiện chặn.

- [ ] **S14 — Theo dõi sau đăng.** Chủ shop chịu trách nhiệm đọc phiếu hằng ngày, đối chiếu tiền/kho, sao lưu và cảnh báo giá/quota. Dừng nghiệp vụ ngay nếu sai tiền, mất phiếu hoặc bất nhất.
## Bổ sung RC3-D — vẫn OWNER_ACTION_REQUIRED

- [ ] **D01 — Ảnh từng chiếc.** Thư mục `CT_UNIT_PHOTO_FOLDER_ID` do chủ sở hữu, không chia sẻ; upload, xem trước, duyệt đúng file/hash/chiếc, thu hồi, sửa mô tả mất duyệt, đọc API không lộ Drive URL. Kiểm trên điện thoại thật, giới hạn dung lượng và quota.
- [ ] **D02 — Nguồn khách và báo giá.** Sửa phiếu giữ channel/UTM/CRM; rejected không duyệt dương. Xác minh trực tiếp tạo revision mới có bằng chứng; chính sách xử lý thủ công mặc định tắt.
- [ ] **D03 — QR và tra cứu.** Phân biệt QR gốc tĩnh với QR theo nghĩa vụ. Không cấp QR khi chưa đủ điều kiện. Kiểm độ trễ/hết hạn/thu hồi quyền, sai hồ sơ và cache; quét bằng ngân hàng không thay cho đối soát tiền.
- [ ] **D04 — Hỗ trợ.** Tạo yêu cầu không xác nhận nhận máy/đổi trả/hoàn tiền; publicNote khác internalNote. Thử mất phản hồi/reload cùng key, thu hồi quyền đơn chặn hồ sơ con, đóng trao đổi không xóa nghĩa vụ vật lý.

Tài liệu thao tác cụ thể: `docs/RC3-D-OPERATIONS.md`. Việc giải mã QR cục bộ không đánh dấu S10 hoàn thành. Chính sách chưa duyệt không được công bố hoặc kích hoạt; bước nghiên cứu thương hiệu/chính sách chỉ bắt đầu sau khi chủ shop xác nhận tải được RC3-D.
