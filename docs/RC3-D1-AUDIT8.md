# RC3-D1 — hướng dẫn cập nhật và xử lý A14–A15

Phiên bản kỹ thuật `2.0.0-rc.3.d1`, nhánh `AI-PRO-INDEPENDENT`.
Chỉ là checkpoint kiểm thử cục bộ; không bật giao dịch thật.

## 1. Cập nhật trên môi trường Google thử của chủ shop

Sao lưu dự án Apps Script và dữ liệu nghiệp vụ hiện có trước khi thay mã. Không nhập fixture kiểm thử vào Sheet kinh doanh. Dùng môi trường thử tách biệt để nghiệm thu, giữ nguyên các cờ nhận phiếu, đơn, thanh toán và phê duyệt chính sách ở `false`.

Thay đồng bộ các module `UnitMedia.gs`, `Aftercare.gs`, `Storage.gs`, `google-apps-script.gs`, `Admin.html`, `Portal.html` và `Payments.gs` từ thư mục `integrations/`. Payments chỉ đổi nhãn phiên bản; không đổi công thức/sổ tiền. Giữ đầy đủ các module còn lại. Không chỉ thay Admin hoặc Portal vì các kiểm soát nằm ở backend.

RC3-D1 không yêu cầu bảng dữ liệu mới: upload intent dùng `Cấu_Hình`, hồ sơ dùng `Bảo_Hành`, tin nhắn vượt vùng cũ dùng `Nhật_Ký_Hệ_Thống`, chống trùng dùng journal hiện có. Không xóa hoặc ghi đè lịch sử cũ để nâng cấp. Các công cụ backup/archive nâng cao vẫn tuân thủ yêu cầu schema của phiên bản trước.

## 2. Ảnh đang tải chiếm một chỗ

Mỗi chiếc tối đa 12 ảnh đã lưu cộng các upload intent chưa hoàn tất. Một thao tác bị mất phản hồi vẫn giữ chỗ, không được thay bằng key mới để vượt giới hạn.

Ví dụ: 11 ảnh đã lưu + 1 intent đang chờ = hết 12 chỗ. Retry đúng ảnh, mô tả và key cũ sẽ hoàn tất chỗ đã giữ; thao tác tải thứ 13 bị chặn trước tạo tệp Drive. Mỗi intent có tên tệp xác định và hash, giúp tìm lại tệp khi Drive đã tạo nhưng phản hồi chưa tới.

Trong quản trị ảnh, xem số đã lưu, chỗ đang chờ và chỗ còn lại. Khi còn ảnh gốc và mã thao tác, ưu tiên thử lại thao tác cũ. Khi chủ shop chủ động bỏ upload chưa hoàn tất, chọn **Hủy tải dở**, nhập lý do rồi xác nhận. Chỉ upload chưa commit được hủy; ảnh đã lưu/đã duyệt không thuộc thao tác này.

Nếu hủy bị gián đoạn, trạng thái `CANCEL_PENDING` vẫn giữ chỗ. Màn hình phục hồi dùng đúng mã và lý do đã được backend lưu; không sinh thao tác khác. Khi hoàn tất, file riêng tư chưa được dùng bởi ảnh nào được đưa vào thùng rác có nhật ký. Đây là thao tác có thể khôi phục trong Drive, **không phải xóa vĩnh viễn**. Không tự phục hồi file trong thùng rác rồi sửa dữ liệu bằng tay; cần đối chiếu đúng intent trước.

Hồ sơ cũ có 12 ảnh đã lưu cộng intent cũ: retry bị chặn; ảnh đã lưu không bị xóa. Chủ shop xử lý intent chưa commit bằng thao tác hủy có kiểm soát. Nếu tệp cũ đã tồn tại trước nâng cấp, hệ thống không giả vờ rằng tổng Drive ban đầu chưa từng vượt 12. Không tạo thêm file, và chỉ dọn tệp chờ khi chủ shop xác nhận. Nếu có nhiều file cùng tên xác định, file bị chia sẻ công khai, hash sai hoặc file đang được ảnh khác sử dụng: dừng an toàn, không tự chọn/xóa file.

Một journal cũ chứa kế hoạch không hợp lệ (ví dụ mục tiêu 13 ảnh hoặc bỏ mất ảnh đã duyệt) bị chặn tại recovery; cần kiểm tra backup/journal trong môi trường riêng, không xóa journal hoặc ép chuyển DONE. Điều kiện này có thể chặn thao tác mới cho tới khi xử lý dữ liệu cũ, nhằm tránh tiếp tục ghi đè sai.

## 3. Hồ sơ hỗ trợ đã đủ 30 tin

Khách vẫn bị giới hạn tổng 30 mục trao đổi theo quy tắc chống spam cũ và rate limit hiện có. Quyền xử lý hợp lệ của chủ shop không còn phụ thuộc giới hạn này.

Chủ shop mở **Phản hồi hỗ trợ**, chọn hồ sơ, bấm **Đọc hồ sơ và trao đổi**, đọc trang mới nhất và bấm đọc trang trước khi cần. Chọn trạng thái phù hợp rồi gửi nội dung khách được xem; ghi chú nội bộ không được trả qua Portal. Chọn **Chỉ phản hồi — giữ nguyên trạng thái** để trao đổi mà không đổi trạng thái, nhất là lúc đã tiếp nhận máy.

Với CONSULT đã giải quyết và không còn nghĩa vụ chặn, chọn Đóng hoặc Từ chối theo kết quả thực tế. Hồ sơ CLOSED/REJECTED/RESOLVED không được tự mở lại bằng tin nhắn. Chủ shop có thể bổ sung giải thích ở cùng trạng thái đóng, nhưng không hồi sinh giao dịch.

Lịch sử cũ nằm nguyên vị trí. Tin nhắn mới dùng vùng inline khi còn nhỏ, sau đó dùng bản ghi append-only `SUPPORT_CORRESPONDENCE`; không xóa tin cũ để dành chỗ. Trang chi tiết trả tối đa 20 mục mỗi lần. Cursor gắn với mã hồ sơ và revision; hồ sơ thay đổi giữa hai trang thì phải đọc lại từ đầu, không trộn lịch sử hai phiên bản hoặc hai khách. Danh sách hồ sơ chỉ trả tóm tắt và số lượng, không tải mọi cuộc trò chuyện.

Trạng thái vật lý phải được xử lý bằng nghiệp vụ nhận máy/kiểm tra/bàn giao thực tế. Nút phản hồi không đóng nghĩa vụ máy đã nhận, không đổi tồn kho, không hoàn tiền. Hồ sơ có khoản cần hoàn hoặc sai lệch chưa xử lý không được đóng bằng phản hồi thông thường. Không sửa các ô trạng thái trực tiếp trong Sheets để bỏ chặn.

## 4. Mất phản hồi và hai thao tác đồng thời

Giữ nguyên yêu cầu đang chờ, key, revision và nội dung. Khi đã lưu nhưng mất phản hồi, thử lại cùng yêu cầu trả kết quả cũ, không thêm tin/ảnh/lần đóng. Khác nội dung cùng key bị từ chối. Hai thao tác cùng revision chỉ một thao tác thắng; thao tác còn lại cần đọc lại trước khi gửi mới. Sau khi quyền khách bị thu hồi, cả lịch sử và replay công khai đều bị chặn.

Đã sửa thêm lỗi giao diện liên quan: ô chọn trạng thái trước đây trùng ID với ô thông báo. RC3-D1 tách ID và đọc trường trong đúng biểu mẫu; giá trị Đóng thực sự được gửi đến backend.

## 5. Sao lưu, archive và quyền riêng tư

Snapshot hiện có bao gồm bản ghi trao đổi mới trong bảng nhật ký. Archive thông thường không xóa `SUPPORT_CORRESPONDENCE`, để trang lịch sử vẫn đọc được. Quy trình preview/ẩn danh đưa các bản ghi này vào phạm vi liên quan và che nội dung công khai/nội bộ.

Đây không phải hoàn thiện toàn bộ RC4-E: sao lưu tải ra ngoài, thùng rác, lịch sử Google và xử lý quyền riêng tư khối lượng lớn vẫn có giới hạn được ghi ở tài liệu trước. Không tuyên bố xóa mọi bản sao. Không xóa sổ tiền để giảm kích thước.

Phân trang giới hạn dữ liệu trả về và kích thước journal, nhưng truy xuất hiện tại vẫn quét bảng nhật ký trong kiến trúc Sheets. Không có cam kết dung lượng/quota hoặc tải đồng thời vô hạn. Cần nghiệm thu với kích thước dữ liệu thực trước bật vận hành.

## 6. Dựng lại và kiểm thử cục bộ

```sh
python3 tools/kiem-tra.py
python3 tools/dung-trang.py
python3 tools/build-rc2.py
python3 tests/run-release.py all --timeout 240
python3 tests/run-release.py archive --public-root /duong-dan/giai-nen-doc-lap/ban-dang
```

Node và Playwright chỉ là công cụ phát triển/kiểm thử, không phải máy chủ vận hành bắt buộc. Thư mục `ban-dang/` là bản công khai; không tải toàn bộ source lên Cloudflare.

## 7. Checklist nghiệm thu thật, chưa thực hiện trong lượt này

- Kiểm quyền chủ shop, folder Drive riêng tư và chia sẻ file trên môi trường thử.
- Tải 11 ảnh thử, gián đoạn một upload, xác minh chỗ giữ, retry và chủ động hủy; kiểm cả file Drive và journal.
- Tạo cuộc trao đổi thử tích lũy 30 tin theo rate limit, đóng bằng biểu mẫu Admin, mở Portal và đọc toàn bộ các trang.
- Thử hai tab, mất phản hồi, thu hồi quyền và hồ sơ có máy đã nhận/tiền cần hoàn; không được bỏ qua nghĩa vụ.
- Kiểm backup/restore riêng, quota, CSP/HTTPS/CORS và thiết bị thật. Không dùng tiền hoặc dữ liệu khách thật.

Chưa nghiệm thu Google/Drive/Cloudflare/Zalo/ngân hàng/thiết bị vật lý. Không bật thương mại chỉ vì kiểm thử cục bộ đạt.

## 8. Điểm dừng

Bàn giao RC3-D1 và dừng. Sau khi chủ shop xác nhận đã tải/giải nén: BUSINESS PROFILE & BRAND PROPOSAL theo `docs/MASTER-AUDIT7-CONTINUATION.txt` và các bổ sung Audit 8. Tối thiểu sáu logo, chính sách, giao nhận, mô phỏng vốn 15 triệu, hồ sơ tập trung và bảng quyết định vẫn chưa bắt đầu. Mọi đề xuất tương lai phải `DRAFT — OWNER APPROVAL REQUIRED`. Chưa chuyển RC3-E, RC.4 hoặc FINAL.
