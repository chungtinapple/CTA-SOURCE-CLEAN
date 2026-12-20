# BÁO CÁO NGHIỆM THU KỸ THUẬT — CHUNG TÍN APPLE

## 2.0.0-rc.2 | 02/12/2026

**Kết luận: bàn giao ứng viên có cải tiến và bằng chứng cục bộ; chưa phát hành thương mại, chưa hoàn thành mọi yêu cầu.** Mã nguồn tiếp tục từ checkpoint đã bảo toàn; không quay về RC.1 viết lại dự án.

## 1. Phạm vi và giới hạn bằng chứng
Đã mở nguồn checkpoint và gói kiểm toán độc lập mới; giữ bản gốc. Gói kiểm toán có 5 phép khẳng định và 2 phép quan sát được chạy lại không sửa. Bộ 18 ca thanh toán đã được sửa đúng hợp đồng fixture; bộ lịch sử 63/40/5 không được sửa kỳ vọng hoặc xóa. Các số PASS cũ trong evidence không tự là nghiệm thu bản hiện tại. Chỉ TEST-RESULTS-RC2.json và các tệp được liệt kê trong đó là kết quả hiện hành.

Môi trường: Python/Node/Chromium trong container; Sheets/Drive/Mail giả lập. Hai worker thật chỉ chia sẻ mô hình Sheet/Atomics, không phải hai yêu cầu Google thật. Ảnh giao diện là Chromium chạy HTML/JS thật bằng set_content và tài nguyên cục bộ; mọi yêu cầu ngoài bị chặn. Truy cập localhost thông thường bị chính sách chặn và được ghi BLOCKED. Không sửa/chọc thủng chính sách.

## 2. Sửa nghiệp vụ quan trọng
F18 phân biệt received với eligibleReceived, giữ CASE và lịch sử quyết định; tiền sai không tự cộng đủ. F19 hoàn đủ sau hết hạn giải phóng đúng chiếc, một phần còn giữ, thử lỗi tại 8 vị trí ghi. F20 quản lý mức cọc còn thiếu theo revision, không tạo cọc lần hai. F21 kiểm revision/snapshot tiền/bank/thời hạn và trạng thái hướng dẫn.

Bổ sung P22: tiền dư đến sau khi giao vẫn vào sổ và làm xuất hiện chênh lệch; chủ shop có thể xác nhận hoàn riêng khoản dư có căn cứ, không làm mất giao dịch bán và không đổi SOLD. Ghi nhận tiền không phải lệnh chuyển tiền ngân hàng.

## 3. Giao diện đã thay đổi
Header, hero, thẻ sản phẩm, bộ lọc, trang sản phẩm và chính sách dùng lớp thiết kế chung. Giá và Zalo ở màn đầu chi tiết 390px. Trang chưa bật chỉ hướng liên hệ, không QR/biểu mẫu giả. Sinh lại từ Python giữ cải tiến. Ảnh minh họa được gắn nhãn; không làm mới giá để ảnh đẹp.

Ảnh trước/sau: cùng viewport 390×844 và 1440×1000, cùng bảng giá nguyên trạng, clock thử 02/12/2026 09:00 giờ Việt Nam, cùng cờ giao dịch tắt. Chụp mới cả hai bản trong lượt hiện hành. Giá nhìn trong ảnh là giá bộ dữ liệu thử theo clock, không phải xác nhận giá thị trường.

## 4. Kết quả kiểm thử hiện hành
- Backend gốc RC.1: 51/51; evidence/backend-tests.json.
- Hai worker giữ máy: 2/2; evidence/concurrency-tests.json.
- Định giá đối chiếu độc lập: 35/35; evidence/pricing-tests.json.
- Mạng / phản hồi: 13/13; evidence/network-tests.json.
- CSV / backup / phục hồi nguồn: 20/20; evidence/tools-tests.json.
- Giải mã QR / CRC: 4/4; evidence/qr-tests.json.
- Trình duyệt hồi quy RC.1: 46/46; evidence/browser-tests.json.
- F18–F21 trên fixture hiện hành: 18/18; evidence/rc2-final/payments-final.json.
- Nghiệp vụ RC.2 tích hợp: 26/26; evidence/current/business-integrated.json.
- Hoàn tiền / trả máy / lỗi ghi: 17/17; evidence/current/financial-extra.json.
- Hai worker hoàn tiền: 3/3; evidence/current/refund-concurrency.json.
- Biểu mẫu quản trị thực tế: 18/18; evidence/current/admin-ui.json.
- Giao diện 8 độ rộng: 98/98; evidence/ui/ui-proof.json.
- Mở bản công khai cục bộ: 8/8; evidence/current/public-build-smoke.json.

Bộ RC.1 171 ca đã đạt (51+2+35+13+20+4+46); 8 smoke bản công khai được ghi riêng, sẽ chạy lại trên bản giải nén cuối. Bộ 35 phép tính là tái lập từ báo cáo và dữ liệu có sẵn, không có manifest lịch sử chứng minh trùng từng ca T04 ban đầu. Không đếm lại 35 so sánh bên trong browser thành 35 ca độc lập bổ sung.

Bộ lịch sử: payments-rc2 0/63, business-rc2 0/40, payment-concurrency-rc2 0/5 do f.unit/f.mockFolder và cấu trúc result khác fixture thực tế. Ghi BLOCKED_HARNESS, giữ nguyên log lỗi; không phải 108 kết luận nghiệp vụ thất bại, cũng không phải 108 ca đã được thay thế tương đương.

## 5. Ma trận F01–F21
- F01 — Xác nhận phiếu đã lưu: LOCAL_PASS. Backend 51; mạng 13; browser 46. Không dùng HTTP 200 làm xác nhận. Google thật chưa nghiệm thu.
- F02 — Chống trùng, phiên bản phiếu: PARTIAL. Business B01–B03; backend; admin UI AU03–04. Backend sửa phiên bản; giao diện sửa liên hệ/ghi chú. Sửa mọi lựa chọn tình trạng ngay trên phiếu còn thiếu.
- F03 — Giá hết hạn: LOCAL_PASS. Backend; browser; UI product-open-tab-price-expiry. Ẩn số quá 48 giờ, kiểm giá máy chủ. Không gia hạn giá nguồn để chụp ảnh.
- F04 — CSV và dữ liệu giá: LOCAL_PASS. Tools 20. Chặn 0/0tr/101tr, dữ liệu thiếu, phục hồi từ 0.
- F05 — Giữ báo giá 24 giờ: LOCAL_PASS_POLICY_OFF. Business B04–B05. Duyệt có căn cứ, bản chốt bất biến, chính sách mặc định tắt.
- F06 — Định giá phía nhận: LOCAL_PASS. Pricing 35; backend; browser. Giữ công thức gốc; kiểm mẫu, dung lượng, phiên bản.
- F07 — Phiếu đủ căn cứ và ảnh: LOCAL_PASS_WITH_LIMITS. Business B12–B17; Portal. Ảnh riêng tư có hạn/type/size/count. Chưa thử Drive thật; chỉ kiểm magic bytes, không phải trình quét virus.
- F08 — Mất phản hồi, phục hồi thao tác: LOCAL_PASS_WITH_LIMITS. Network 13; Business B03; Admin AU03. Lưu key/hash/capability; chưa chứng minh lưu qua reload trên HTTPS/thiết bị thật.
- F09 — Preview, sao lưu, phục hồi: LOCAL_PASS. Tools 20; Business B07–B11. Nguồn và nghiệp vụ tách riêng; phục hồi Sheets sang sổ mới, giao dịch tắt.
- F10 — JSON chậm vẫn có danh mục: LOCAL_PASS. Browser fallback. Dữ liệu nhúng hiển thị ngay, không dùng giá quá hạn chốt đơn.
- F11 — Không báo xanh giả: LOCAL_PASS_WITH_BLOCKERS. Validation logs; native BLOCKED. Giữ 108 ca lịch sử bị lỗi fixture; không cộng vào số đạt.
- F12 — Tìm kiếm và lọc: PARTIAL. Browser; UI combined/search. Kết hợp dòng/loại/dung lượng/màu/pin/giá. Tồn đã xác minh chỉ lấy từ nơi nhận khi được bật; chưa thử Google thật.
- F13 — Ảnh, responsive, tiếp cận: PARTIAL. UI 98; Admin 18; browser fallback. 8 độ rộng, focus, vùng bấm chính. Chưa kiểm đầy đủ tương phản/WCAG/đọc màn hình/iPhone vật lý.
- F14 — Nội dung và chính sách: PARTIAL_OWNER_GATE. Generated pages; config validation. Không tự bịa địa chỉ/phí/bảo hành. Nội dung pháp lý và chính sách thương mại phải duyệt.
- F15 — Quyền riêng tư: PARTIAL. Business B23–B25. Ẩn danh xuyên bản ghi/journal và vô hiệu sao lưu quản lý. Xóa vĩnh viễn thùng rác, bản tải xuống và lịch sử Google cần quy trình chủ shop.
- F16 — Trang sản phẩm tĩnh: LOCAL_PASS. 10 pages; UI; public smoke. Nguồn sinh thống nhất, nội dung trước JS không coi giá số là giá còn hạn; noindex mặc định.
- F17 — Kho chiếc, giữ đơn: LOCAL_PASS. Backend 51; worker 2. Khóa, journal, phục hồi; chưa kiểm đồng thời trên Google thật.
- F18 — Tiền chênh lệch không thành đã trả: LOCAL_PASS. Payments F18-01…05. Tách received/eligibleReceived, CASE riêng, cấm giao khi còn chênh lệch.
- F19 — Hoàn đủ tiền giải phóng đúng kho: LOCAL_PASS. Payments F19; Financial P19; worker refunds 3. Hoàn một phần giữ kho; đủ tiền đóng đúng đơn; không mở chiếc của đơn khác; phục hồi 8 điểm ghi.
- F20 — Không thu cọc lần hai: LOCAL_PASS. Payments F20-01…03. Số cọc còn thiếu theo revision; đủ cọc chỉ thanh toán dư còn lại; dùng lại hướng dẫn còn hiệu lực.
- F21 — QR cũ và tiền đến muộn: LOCAL_PASS. Payments F21-01…06; Financial P22. Kiểm snapshot/revision/bank/expiry. Tiền thật vẫn ghi, QR cũ chuyển kiểm tra. Có hoàn khoản dư sau giao máy.

## 6. Ma trận I-B
- 01. Phong cách cửa hàng: ĐÃ TRIỂN KHAI / THỬ CỤC BỘ. storefront.css, screenshot home.
- 02–03. Tên thương hiệu / ngôn ngữ khách hàng: ĐÃ KIỂM MẪU TRANG CHÍNH. UI copy checks; chưa chứng nhận quét mọi trạng thái lỗi.
- 04. Chức năng chưa bật: ĐÃ TRIỂN KHAI / THỬ CỤC BỘ. Trang hỗ trợ không biểu mẫu/QR; backend fail closed.
- 05. Header / điều hướng: ĐÃ TRIỂN KHAI / THỬ CỤC BỘ. Không menu trùng, series cuộn có chủ đích.
- 06. Màn đầu trang chủ: ĐÃ TRIỂN KHAI / THỬ CỤC BỘ. Hai hành động chính, hero gọn, danh mục ngay sau bộ lọc.
- 07. Thẻ sản phẩm: ĐÃ TRIỂN KHAI / THỬ CỤC BỘ. Lưới đồng đều, ảnh tỷ lệ cố định, CTA thống nhất.
- 08. Chi tiết sản phẩm: ĐÃ TRIỂN KHAI / THỬ CỤC BỘ. 390px có giá / tư vấn trong màn đầu.
- 09. Ảnh từng chiếc: MỘT PHẦN. Có photos/photoKind; thiếu bộ quản lý đầy đủ ảnh chính, mô tả từng ảnh và duyệt công khai riêng.
- 10. Tìm kiếm / bộ lọc: ĐÃ THỬ CỤC BỘ, LIVE CHƯA XÁC MINH. Lọc kết hợp; tồn thật phụ thuộc endpoint và thời hạn snapshot.
- 11–12. Chính sách / footer: ĐÃ TRIỂN KHAI, CHỜ CHỦ SHOP DUYỆT. Không suy ra pháp nhân từ người thụ hưởng.
- 13. Định giá / phiếu: ĐÃ GIỮ VÀ THỬ HỒI QUY. Công thức không đổi; còn cần thử in/tải ảnh trên điện thoại thật.
- 14. Thanh toán: ĐÃ THỬ MÔ PHỎNG. QR thật từ dữ liệu thử, không mở tiền thật.
- 15. SEO: MỘT PHẦN / TẮT INDEX. Title/meta riêng; domain/chính sách chưa duyệt.
- 16. Design tokens: ĐÃ TRIỂN KHAI. CSS chung + templates; không đưa framework.
- 17. Responsive / accessibility: MỘT PHẦN. 8 viewport; chưa chứng nhận WCAG, Lighthouse hoặc Safari.
- 18. Không mất UI khi sinh lại: ĐÃ THỬ CỤC BỘ. dung-trang → dong-goi → public smoke.
- 19. Ảnh trước/sau: ĐÃ CÓ. 6 trước + ít nhất 6 sau cùng clock/dữ liệu/viewport.
- 20. Nghiệm thu toàn bộ I-B: CHƯA ĐÓNG TOÀN BỘ. Các giới hạn 09/15/17 và mọi trạng thái động còn mở.

## 7. An toàn và nền tảng
Public build chỉ dùng allowlist; script nội tuyến/handler tĩnh được tách trước khi băm manifest. CSP script-src không unsafe-inline; style-src còn cần unsafe-inline cho CSS động. Header thực tế của Cloudflare chưa được kiểm. Công cụ quét không phải chứng nhận không thể có bí mật.

Chủ sở hữu Google vẫn có thể sửa Sheet/mã; bảo vệ bảng không chống tài khoản chủ shop bị chiếm. Journal không biến Sheets thành cơ sở dữ liệu ACID. Phục hồi giả lập chưa mô tả mọi lỗi từng ô của Google. Rate limit không ngăn tuyệt đối lạm dụng quota.

## 8. Hiệu năng và accessibility
Đã ghi thời gian nạp nội dung và số tài nguyên cục bộ tại evidence/ui/ui-proof.json. Đây không phải LCP/INP/Lighthouse hoặc đo mạng người dùng. Không tạo điểm hiệu năng. Kiểm tràn ngang ở 8 độ rộng đạt; chưa đủ bằng chứng kết luận toàn website đạt WCAG 2.2 AA, toàn bộ nút 44px, Safari/iPhone hoặc trình đọc màn hình.

## 9. Công việc phần mềm còn lại
- Gắn bộ thu sự kiện giao diện có đồng ý và kiểm chứng đầy đủ định nghĩa 10 chỉ số. M01–M04/M08 không được suy ra 0 khi chưa có bộ đo; M06/M07 hiện là chỉ số gần đúng từ hồ sơ được nhập/ liên kết.
- Editor phiếu thu cũ hiện sửa liên hệ/ghi chú; backend hỗ trợ phiên bản tình trạng nhưng chưa có màn chỉnh mọi lựa chọn ngay trên phiếu cũ.
- Hồ sơ ảnh chiếc còn thiếu duyệt công khai và mô tả/ảnh chính theo từng ảnh; không dùng ảnh mẫu để khẳng định ngoại hình chiếc thực tế.
- Bộ test lịch sử payments-rc2 (63), business-rc2 (40), payment-concurrency-rc2 (5) không khớp fixture được phục hồi; phải ánh xạ/tái lập thêm từng ca, không coi đã chạy hết phạm vi tương đương.
- Chưa đánh giá hết tương phản/đọc màn hình/điều hướng bàn phím mọi hộp thoại; chưa có Lighthouse/LCP/INP trên điều kiện mạng thật.
- Ẩn danh lớn hơn 85 ghi phải xử lý theo đợt có kiểm soát; xóa vĩnh viễn thùng rác, bản sao ngoài hệ thống, lịch sử phiên bản Google vẫn cần chủ shop. Migration chỉ từ schema nền RC.1 đã tương thích, không tự chuyển dữ liệu giai đoạn 1 khác cấu trúc.
- Chưa hoàn thành xác nhận pháp lý theo từng điều khoản; không dùng trang hướng dẫn liên hệ thay nghĩa vụ thông tin bắt buộc. Không có dữ liệu tồn, địa chỉ, giờ mở cửa và chính sách thực tế để tự duyệt.

## 10. Điều kiện triển khai thật
Xem checklist duy nhất docs/RELEASE-GATE.md. Mọi mục hiện chưa có ký nghiệm thu thật. Không bật thu tiền vì thấy test xanh. Thông tin ngân hàng đúng theo chủ shop cung cấp nhưng chủ shop vẫn phải quét QR bằng app ngân hàng để đối chiếu.

## 11. Đóng gói và toàn vẹn
Hai ZIP được kiểm CRC, giải nén sang thư mục độc lập, kiểm manifest và SHA-256 từng tệp; ban-dang trong FULL phải khớp PUBLIC. Kết quả cuối đọc ở KIEM-TRA-BAN-GIAO-RC2.json; SHA256SUMS.txt kiểm các tệp bàn giao. PDF không chứng nhận dịch vụ thật.
