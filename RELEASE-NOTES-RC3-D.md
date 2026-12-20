# RELEASE NOTES — 2.0.0-rc.3.d

Nhánh: **AI-PRO-INDEPENDENT**. Nguồn nền duy nhất: CT-RC3-C.zip, SHA-256 `f340646bbe3ca10dfdda4f6eb72dd0fb90e7596c23bccd59762f9bbecf40f871`.

Checkpoint kỹ thuật cục bộ; không phải FINAL, chưa nghiệm thu thương mại. Số kết quả chính thức và dấu vân tay nguồn nằm trong `TEST-RESULTS.json` của cùng gói, không lấy kết quả lịch sử làm nghiệm thu mới.

## Audit 7

**A12 — mất nguồn khách khi sửa phiếu.** Thay hợp nhất toàn bộ đối tượng do leadCreate trả về bằng allowlist trường khách được phép sửa. Bản ghi mới lấy metadata/CRM/quyền/liên kết/lịch sử từ bản hiện hành trong khóa. Metadata thiếu, rỗng, giả mạo không thay nguồn đã lưu. Bổ sung thao tác chủ shop sửa attribution với revision, lý do và nhật ký trước/sau. Phiếu đã liên kết đơn hoặc đã đóng tiếp tục bị chặn sửa.

**A13 — duyệt báo giá mâu thuẫn.** Duyệt giá phải tính lại bằng Core nguyên bản, kiểm điều kiện, phiên bản và thời hạn. Máy bị từ chối không được HELD dương. Chỉnh điều kiện sau kiểm tra thực tế là thao tác owner riêng, có bằng chứng, revision và snapshot mới; không sửa lịch sử. Các lớp cần kiểm tra/chưa có giá/dưới ngưỡng chỉ xử lý thủ công khi có chính sách riêng được chủ shop duyệt và snapshot kiểm tra đủ căn cứ. Cấu hình thủ công mặc định tắt. Duyệt không tự sinh tiền/đơn/kho. Màn khách không hiển thị HELD mâu thuẫn cũ như APPROVED.

Probe A12/A13 nguyên bản được giữ nguyên. A13 dùng fixture `admin()` khẳng định phải thành công; sau sửa nó kết thúc **exit 1 vì TRADE_NOT_ELIGIBLE**. Đây là bằng chứng đường cũ bị từ chối, **không gọi probe đó exit 0/PASS**. Suite mới kiểm riêng từ chối, bất biến snapshot và không tạo nghĩa vụ tiền. Xem `evidence/rc3d/probes/PROBE-RESULTS.json`.

## RC3-D

- Module `UnitMedia.gs`: ảnh từng chiếc, quyền riêng tư, private Drive, PNG đã giới hạn và kiểm CRC/hash, metadata theo allowlist; owner upload/xem/đổi thứ tự/chọn ảnh chính/đổi mô tả/duyệt/thu hồi qua biểu mẫu. Upload có intent bền vững, tên tệp ổn định và chống trùng; revision metadata nằm trong cùng journal/lock hiện có.
- Không xuất ảnh khách/ảnh nội bộ/ảnh chưa duyệt/Drive ID qua catalog. Ảnh thực được đọc lại theo trạng thái, quyền, revision, hash và thời hạn ngắn; sản phẩm về ảnh minh họa khi lỗi/hết hạn. Đổi mô tả/góc chụp yêu cầu duyệt lại. Chỉ chủ shop xác nhận nội dung pixel; không giả vờ dùng AI phát hiện IMEI.
- Module `Aftercare.gs`: tra cứu/lịch sử hỗ trợ và sổ thanh toán theo đúng capability; note công khai tách ghi chú riêng; thu hồi quyền đơn chặn hồ sơ con và replay. Hỗ trợ RETURN/WARRANTY chưa xác minh không tự thành nghĩa vụ vật lý. Tra cứu chứa mã giao nhận/bảo hành khi có dữ liệu.
- Portal: biểu diễn các khoản thực nhận, đủ điều kiện, sai lệch/dư, thu cũ không tiền mặt, hoàn và số dư. QR phải khớp payload chính thức; thời hạn trừ độ trễ, ẩn khi mất hiệu lực; tái kiểm backend khi mở/định kỳ. Khách báo chuyển không ghi nhận tiền.
- Thao tác hỗ trợ/thanh toán chưa xác nhận lưu nguyên request/payload/key/capability. Retry và đọc kết quả dùng đúng key; phản hồi cũ không tự cấp quyền thao tác hiện tại. Admin chỉ bỏ trạng thái pending khi backend có căn cứ chưa tạo journal; lỗi có thể đã chuẩn bị vẫn giữ để phục hồi.
- Giải mã QR gốc chủ shop bằng OpenCV: tĩnh, BIN000000/account00000000000, currency704, CRC A11B, không amount/ref. Tên chủ tài khoản chỉ có trên hình và cấu hình, không trong payload; chưa kiểm ngân hàng thật.

## Hồi quy và vấn đề phát hiện trong lượt

Không sửa assertion/fixture nghiệp vụ cũ. `tests/run-release.py` bổ sung bảy suite mới và đích lưu bằng chứng; `tests/fixtures/payment-view.json` là tệp giả lập do suite backend sinh sẵn theo cơ chế cũ.

Lượt toàn bộ đầu tiên ghi **2240 đạt / 21 lỗi**: 20 ca A08 phục hồi bảo hành và 1 ca đồng thời kỳ vọng một dòng lịch sử cho một hành động vật lý. Bản RC3-D đang sửa đã thêm sự kiện tạo yêu cầu vào cùng mảng này, làm thay đổi hợp đồng lịch sử. Đã sửa nguồn: tạo yêu cầu giữ `createdAt` + audit riêng, mảng lịch sử tiếp tục một dòng cho mỗi hành động; timeline khách dựng thêm mốc tạo từ dữ liệu đã lưu. Không xóa lịch sử cũ, không đổi assertion, không giảm kiểm soát vật lý. Lượt lỗi và kết quả sửa giữ tại `evidence/rc3d/attempts/`.

Một số thử mới ban đầu lỗi ở lớp chuẩn bị nonce/dữ liệu giá thiếu hoặc gọi sai tên trường paymentId; đã sửa đúng fixture mới, giữ log lỗi. Thử UI phát hiện tiêu đề mã hỗ trợ tràn chiều ngang trên mobile; nguồn CSS đã sửa. Không cộng các lần chạy lại/probe vào tổng suite.

## Giới hạn cần biết

- Chưa có quyền hoặc bằng chứng nghiệm thu Google Sheets/Apps Script/Drive/Cloudflare/HTTPS/CORS/CSP thật/Zalo/ngân hàng/Safari/iPhone/Android vật lý. Chromium content mode và mock không thay thế triển khai thật.
- Ảnh private tối đa12 bản/chiếc (kể cả thu hồi), 400.000 byte PNG/bản. Không tự xóa/ẩn danh xuyên Google version history, bản sao hoặc tệp đã tải. Việc phân phối ảnh đã bị thu hồi ngừng ở lần kiểm mới; bản đã nhận/chụp/cache có thể còn. Bản sao Sheet không bao gồm byte ảnh Drive.
- Support có mã trong Portal gắn với đơn và capability của đơn; tư vấn trước đơn/khách không có mã dùng Zalo/hotline, không giả nhận yêu cầu qua biểu mẫu chưa có căn cứ. Tối đa30 mục trao đổi/hồ sơ; phân trang20. Dashboard danh sách cũ còn giới hạn200 hồ sơ; mở rộng vận hành ở RC.4.
- Chính sách, logo, địa chỉ, giờ tư vấn, phí, mức cọc và thời hạn bảo hành chưa được chủ shop duyệt không tự công bố. Không chuẩn bị thương hiệu/chính sách thay cho việc bàn giao checkpoint này.
- Kiểm tương phản/bàn phím theo thành phần và viewport đã thử, không chứng nhận WCAG toàn bộ. Không có điểm Lighthouse hoặc nghiệm thu trình duyệt vật lý trong lượt này.

Giữ mọi cờ thương mại false. Sau khi tải và giải nén checkpoint, bước tiếp theo theo Master mới là **BUSINESS PROFILE & BRAND PROPOSAL**, không tự sang RC3-E/RC.4/FINAL.
