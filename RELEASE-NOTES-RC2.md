# RELEASE NOTES — 2.0.0-rc.2

Ngày 02/12/2026. **Ứng viên kỹ thuật, chưa nghiệm thu thương mại, không hoàn thành 100%.**

## Nguồn tiếp tục
Khôi phục từ checkpoint SHA-256 d2cfebf77e7e570f47cda9e6b8ca9bd269b4d62eaf910b5e68353bd1c64f9254; không dựng lại từ đầu.

## Thay đổi đã thực hiện
- Nối mô-đun Business/Storage vào router, khóa và journal hiện có; sửa fixture bộ 18 ca hiện hành.
- Giữ F18–F21, thêm hoàn riêng khoản dư đến sau giao máy; hoàn tiền đồng thời và phục hồi gián đoạn.
- Backend phiên bản phiếu, giữ báo giá được duyệt, Drive riêng tư, hàng đợi mail, migration/backup/archive/privacy/đổi trả.
- Quản trị biểu mẫu trên điện thoại, nạp tệp giá thay nhập JSON; lưu lại id thao tác khi mất phản hồi.
- Giao diện chung premium, bộ lọc kết hợp, template sản phẩm/chính sách/hỗ trợ, feature gates thân thiện.
- Đóng gói CSP trong staging trước manifest; script-src không còn unsafe-inline. style-src còn unsafe-inline vì kiểu động.
- Sửa thiếu quyền MailApp trong appsscript.json; chưa xác minh cấp quyền thật.

## Kết quả
- Backend gốc RC.1: 51/51 đạt; evidence/backend-tests.json.
- Hai worker giữ máy: 2/2 đạt; evidence/concurrency-tests.json.
- Định giá đối chiếu độc lập: 35/35 đạt; evidence/pricing-tests.json.
- Mạng / phản hồi: 13/13 đạt; evidence/network-tests.json.
- CSV / backup / phục hồi nguồn: 20/20 đạt; evidence/tools-tests.json.
- Giải mã QR / CRC: 4/4 đạt; evidence/qr-tests.json.
- Trình duyệt hồi quy RC.1: 46/46 đạt; evidence/browser-tests.json.
- F18–F21 trên fixture hiện hành: 18/18 đạt; evidence/rc2-final/payments-final.json.
- Nghiệp vụ RC.2 tích hợp: 26/26 đạt; evidence/current/business-integrated.json.
- Hoàn tiền / trả máy / lỗi ghi: 17/17 đạt; evidence/current/financial-extra.json.
- Hai worker hoàn tiền: 3/3 đạt; evidence/current/refund-concurrency.json.
- Biểu mẫu quản trị thực tế: 18/18 đạt; evidence/current/admin-ui.json.
- Giao diện 8 độ rộng: 98/98 đạt; evidence/ui/ui-proof.json.
- Mở bản công khai cục bộ: 8/8 đạt; evidence/current/public-build-smoke.json.

**Không cộng các kiểm tra lặp trong nhiều suite thành số hành trình độc lập.** 108 ca lịch sử không tương thích fixture (63+40+5) giữ nguyên và ghi BLOCKED_HARNESS; không cộng vào PASS. Native localhost bị ERR_BLOCKED_BY_ADMINISTRATOR.

## Công việc phần mềm còn lại
- Gắn bộ thu sự kiện giao diện có đồng ý và kiểm chứng đầy đủ định nghĩa 10 chỉ số. M01–M04/M08 không được suy ra 0 khi chưa có bộ đo; M06/M07 hiện là chỉ số gần đúng từ hồ sơ được nhập/ liên kết.
- Editor phiếu thu cũ hiện sửa liên hệ/ghi chú; backend hỗ trợ phiên bản tình trạng nhưng chưa có màn chỉnh mọi lựa chọn ngay trên phiếu cũ.
- Hồ sơ ảnh chiếc còn thiếu duyệt công khai và mô tả/ảnh chính theo từng ảnh; không dùng ảnh mẫu để khẳng định ngoại hình chiếc thực tế.
- Bộ test lịch sử payments-rc2 (63), business-rc2 (40), payment-concurrency-rc2 (5) không khớp fixture được phục hồi; phải ánh xạ/tái lập thêm từng ca, không coi đã chạy hết phạm vi tương đương.
- Chưa đánh giá hết tương phản/đọc màn hình/điều hướng bàn phím mọi hộp thoại; chưa có Lighthouse/LCP/INP trên điều kiện mạng thật.
- Ẩn danh lớn hơn 85 ghi phải xử lý theo đợt có kiểm soát; xóa vĩnh viễn thùng rác, bản sao ngoài hệ thống, lịch sử phiên bản Google vẫn cần chủ shop. Migration chỉ từ schema nền RC.1 đã tương thích, không tự chuyển dữ liệu giai đoạn 1 khác cấu trúc.
- Chưa hoàn thành xác nhận pháp lý theo từng điều khoản; không dùng trang hướng dẫn liên hệ thay nghĩa vụ thông tin bắt buộc. Không có dữ liệu tồn, địa chỉ, giờ mở cửa và chính sách thực tế để tự duyệt.

## Việc triển khai thật
Chỉ dùng checklist docs/RELEASE-GATE.md. Google, Cloudflare, Zalo, ngân hàng, Safari/iPhone vật lý, quyền chia sẻ thật và SEO live đều chưa nghiệm thu.

## Kiểm tra dựng lặp cuối
Đã bỏ việc cộng thêm dòng trắng khi đồng bộ JSON nhúng trong tools/common.py. Chạy công cụ tạo trang hai lần giữ nguyên SHA-256 index.html đã thử UI; chạy lại 20 ca công cụ và 8 ca trên PUBLIC-BUILD giải nén. Không sửa giá hoặc công thức.
