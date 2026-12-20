# CHUNG TÍN APPLE 2.0 · Hồ sơ tiếp nối R02B

**RC3-E Đợt 2 còn dang dở.** Chủ shop cần điều hành trên điện thoại và laptop. Khách xem máy, yêu cầu tư vấn hoặc định giá, giao dịch khi được phép và tra cứu bằng quyền truy cập riêng. Chủ shop quản lý nguồn hàng, từng chiếc, đơn, tiền, lịch sử chăm sóc và hậu mãi. Phiên AUTO chỉ khởi tạo và bảo toàn. Chờ kiểm toán và chủ shop xác nhận GATE-INIT trước khi sửa mã nghiệp vụ.

## Cách kiểm tra căn cứ

- Mỗi mã viết hoa trong cột căn cứ dẫn tới `sources` của [OWNER-DECISIONS.json](OWNER-DECISIONS.json). `path` tính từ workspace. Dấu `!` chuyển vào thành viên ZIP kế tiếp. SHA-256 là của thành viên cuối. Các đường dẫn mã dưới đây tính từ gốc cây logic `CHUNG-TIN-APPLE-2.0` trong Full Source R02B. `TREE` và `FP` cho biết hash gốc và phạm vi fingerprint.
- [REQUIREMENTS-TRACEABILITY.csv](REQUIREMENTS-TRACEABILITY.csv) giữ nguyên nội dung 12 yêu cầu, 28 khóa thiết kế, 3 tiêu chí bổ sung, 8 dòng BP dự thảo, 52 mục backlog, 5 checkpoint RC3-E mở rộng và 5 yêu cầu cần bảo toàn. Cuối bảng có 21 mục F và 18 dòng UI lịch sử cho 20 nhóm I-B. Hai cặp 02–03 và 11–12 được gộp trong tài liệu gốc. Tổng 152 dòng tài liệu có nội dung giao nhau. Đây là chỉ mục để rà soát từng yêu cầu.
- Trong CSV, tìm mã tài liệu trước `#` rồi tìm `id` trong mảng JSON ghi sau dấu đó. `relatedR02BPath` chỉ nơi đọc mã liên quan. `relatedTraceNamespace` cho một kiểm thử tham khảo để tra trong `TRACE` bằng đúng tên đầy đủ. Tra tiếp `receipt`, `selectedResult` và các cột SHA trong `evidenceArchive`. Ô trống thể hiện chưa ánh xạ. `sourceStatusAtRecording`, `prototypeStatus` và `relatedHistoricalResultOnly` thuộc ba phạm vi lịch sử khác nhau. `currentExecution` chỉ việc chạy lại nghiệp vụ trong phiên khởi tạo. Chưa nghiệm thu các yêu cầu.
- Chạy `python -B -X utf8 03-AUTOMATION/knowledge/check_knowledge.py` từ workspace để so lại hai chỉ mục với ZIP gốc. Công cụ kiểm danh sách SHA, 63 tham chiếu, đoạn phê duyệt theo dòng, 12+28+3 theo ID giữa hồ sơ và prototype, tập 328 còn thiếu và 68 ID riêng. Công cụ đọc các bản khai lịch sử, không chạy test website. Kết quả phục dựng byte, build và bảo toàn hiện tại nằm trong `05-DELIVERY/AUTO-INITIALIZATION`.
- Xem [bản đồ mã](ARCHITECTURE-MAP.md) để chọn điểm kiểm tra và [luồng dữ liệu](DATA-FLOW.md) để xác định điều kiện, quyền và bằng chứng cần thu.

## Nguồn nào có hiệu lực

| Vấn đề | Cách xử lý | Căn cứ |
|---|---|---|
| Nhánh và nguồn | Chỉ `AI-PRO-INDEPENDENT`, checkpoint `C03-NEXT-R02B`, fingerprint `d3a2bd62380cb20cf21bd62c1b7979de5c24659fd99c3ab62f689a98ee0cab0e`. Các lệnh bắt đầu lại từ RC.2, CP5 hoặc bản FINAL cũ đã hết phạm vi. Giữ yêu cầu an toàn và mục tiêu sản phẩm của Master Prompt. | V3 phần II, III, XVII · MASTER · FP · STATUS |
| Nhánh khác | Tách RC.2.2 do chủ shop tự phát triển. CTA-02 là Fanpage, có kế hoạch, câu chữ và hệ mã quyết định riêng. Không nhập dữ liệu, khẩu hiệu hoặc lệnh từ đó vào website. | MASTER mục A · FAN mục 1 |
| Recovery V2 và CP5 | Recovery đã đóng. CP5 chỉ cung cấp đúng ba font ở sáu vị trí trong R02B và phục vụ đối chiếu. Không áp lại các delta lịch sử. | RECOVERY · ROAD · BPLUS · FONTS |
| NV04 và các ứng viên | NV04 là mốc nghiệp vụ tích hợp PD. C02 và C03 di trú test. C03 từng lỗi tìm kiếm viết tắt. R02B có thay đổi runtime và test, gồm `assets/bplus.js`. Bảo toàn S01/S02, chỉ sửa nếu có tái hiện mới sau cổng. Hai tệp catalog chỉ có ở C04, một tệp portal/admin chỉ có ở R02B theo bảng so sánh. Không chép C04 hoặc adapter khác fingerprint lên cây này. | NV04 · DIFF04 · NV04IA · NV05IA · NV06 · NV06IA · DELTA · C04 |
| Phê duyệt B+ | A01–A05 là mã phạm vi thiết kế. RESUME cho phép triển khai và tinh chỉnh giới hạn. PREVIEW và BPCHECK ghi trạng thái tại thời điểm trình mẫu. Giữ hướng B+ theo V3. Không suy đoán A06–A08 hoặc coi cả BP-01…08 đã duyệt riêng. Khi nghiệm thu E1 cần đối chiếu chính xác vị trí CTA chính sách và Zalo với hero khám phá, tư vấn. | BPLUS · RESUME · PREVIEW · BPDRAFT · BPCHECK · ORDER |
| Ngoại lệ bảo toàn | PD01 giữ đúng CSS Admin 360px. PD02 xử lý 17e 128GB cùng PD03-R5-R2 theo phê duyệt nguyên khối. Giữ giá 256/512 và dấu thời gian lịch sử. Nhãn `PENDING` ở từng mục kế thừa trong PD không đảo quyết định có điều kiện cấp trên. Chỉ chấp nhận đúng 9 tệp trực tiếp và đầu ra sinh hợp lệ, cộng Admin đã khóa riêng. Đối chiếu 10 cặp hash ở `patchControl.exactFiles`. Mọi thay đổi mới ngoài phạm vi cần chủ shop duyệt. | PD06 · PD · R5 · SAFETY · EXCEPTIONS |
| Bản ghi cũ | `openTasks` A16/A07 trong backlog phản ánh thời điểm lập. `scopeNote` ghi đã kế thừa sửa TECH-FIX, vẫn phải kiểm hồi quy trên ứng viên cuối. `LEGACY` chỉ dành cho Audit8 RC3-D1. | BACKLOG · LEGACY · TRACE |
| Số liệu khác nhau | IA6 là ảnh chụp sáu ZIP trước khi đủ bằng chứng. IA riêng ghi thiếu CP5 khi kiểm, 7.105/7.111 byte nguồn, clone 465/469 Public. Chủ shop báo đủ sau khôi phục. Xem riêng kết quả AUTO hiện tại. Số tệp trong fingerprint là 652, cây logic 7.111, payload 8.493, Public 469 bao gồm manifest. | IA6 · IA · TREE · FP · PUBLIC · FONTS |

## Giữ đúng nhận diện và cam kết

**CT Monogram 01** giữ đường nét vector. CT Premium Commerce B+ dùng phong cách Luxury Minimal × Modern Commerce. Ink `#18191B`, Burgundy `#74283D`, Champagne `#C7B38B` làm điểm nhấn và Ivory `#F7F4EE`. Giữ hero HD desktop/mobile và câu “Rõ từng chiếc. Tín từng lời.” ở vị trí phù hợp. Inter cho giao diện. Hồ sơ FA-02 từng xem Playfair là ứng viên. B+ và V3 nay yêu cầu bảo toàn cả Playfair đứng, nghiêng và kiểm glyph Việt thật. Ảnh trình bày chỉ hướng dẫn bố cục. Không lấy giá, cam kết, vốn hoặc chính sách từ ảnh. 16 ảnh bổ sung vẫn chờ quyền thương mại. Xem FA, REF, LOCK, PREVIEW, ASSET16 và PD06.

| Quyết định đã ghi | Giới hạn còn hiệu lực | Căn cứ |
|---|---|---|
| STR-A, ưu tiên nhập theo nhu cầu đã xác nhận | Nguồn bên ngoài phải xác minh quyền sở hữu, tình trạng, chứng từ và vốn trước khi có thể bán. Không mở rộng tồn tự động. | APPROVAL · FA-05 · SUPPLY |
| P01, P06 | Mục tiêu 500.000 đồng là lãi góp sau chi phí trực tiếp và dự phòng bảo hành phù hợp. Quỹ mong muốn 2 triệu chưa chứng minh đủ. Chỉ ghi vay đã đồng ý và thực nhận. Chi phí và vốn chưa biết giữ UNKNOWN. | FA-06 · FA-11 · FINANCE · CAPITAL |
| P02, P03 | Trả trước ưu tiên 200.000 đồng, 300.000 cần căn cứ và thông báo trước. Cấn vào giá. Ưu tiên hoàn trước bàn giao, kể cả đã nhập hàng. Điều khoản, hạn giữ từng chiếc và rà soát pháp lý còn chờ. Tiền giữ kho của shop theo dõi riêng. | FA-07 · FA-08 · POLICY · RETURNS |
| P04, P07 | Mục tiêu bảo hành 6 tháng lịch và ưu tiên đổi lỗi 7 ngày còn chờ phạm vi, linh kiện, năng lực và quỹ. Đổi tự nguyện qua kiểm và định giá. Không tự nhận thu cũ khi chưa đủ vốn, sức chịu tồn hoặc đầu ra xác nhận. | FA-09 · FA-12 · WARRANTY · TRADE |
| P05, P08 | Dưới 10 km khách được miễn phí theo nguyên tắc. Từ đúng 10 km cần báo giá tham chiếu GrabExpress khi xác nhận. Mốc công cộng, chi phí và năng lực giao còn chờ. Không thêm phí sau đồng ý. COD tắt, chưa duyệt hạn mức và năng lực hãng. | FA-10 · FA-13 · DELIVERY |

FA-01…14 trong bảng được tra qua `finalRecorded` và đoạn nguyên văn tương ứng tại VERBATIM. Các nguyên tắc trên chưa tạo chính sách thương mại có hiệu lực. Danh sách 17 điều kiện G01…G17 của hồ sơ thương mại nằm ở GATES. Giữ riêng với các cổng nghiệm thu kỹ thuật V3. Còn chờ bằng chứng pháp lý, dữ kiện chi phí, quyền ảnh, nguồn hàng, phạm vi bảo hành, điều khoản, dịch vụ và thiết bị thật. Lựa chọn nhà cung cấp, domain, nơi lưu video, ngân sách, công nghệ bổ sung và thiết kế Admin chi tiết vẫn cần quyết định đúng thẩm quyền. Xem PENDING, OWNER12, ALLOW, LIVE.

## Phạm vi cần theo dõi sau GATE-INIT

1. `TRACE` có 3.618 ID lịch sử R02B, lần chọn cuối 3.290 PASS, 328 NOT_RUN, 0 FAIL. `UNRUN` gồm Catalog UI 182, Catalog Detail 41, Browser 38, E2.1 UI 29, Homepage 26, Checkout 11, E5 native 1. Tra từng assertion và kiểm khóa nguồn trước, trong, sau suite. Không cộng các lượt adapter vào tập này.
2. `R4` là 68 ID ánh xạ lịch sử C03, còn thiếu kiểm chứng Storage Engine V5. 268 ca R5 bổ sung được đếm riêng. A31 giữ raw 16 PASS và 2 FAIL cùng chứng minh ngoại lệ riêng. A25–A30, font render, CSP, hai tab, accessibility, hiệu năng và thiết bị còn mở. Xem IA, NV06, LIVE.
3. `R02B-FULL-IA-01` đã tái hiện trên mock. Chưa có bằng chứng kết luận nguyên nhân hai FAIL concurrency trước đó. Giữ cả các lần retry. Thông báo tải giỏ cần kiểm bằng HTTP localhost đúng origin. 435 nhóm thông số thuộc 29 model cần kiểm chứng nguồn Apple từng giá trị. Xem IA và DATA-FLOW.
4. Chỉ sau phê duyệt khởi tạo mới đi tiếp Đợt 2. Khóa một ứng viên chung cho Full Source, Public, Preview, ảnh render và bằng chứng. Dừng để kiểm toán độc lập Đợt 3 và chờ chủ shop nghiệm thu. RC4-A…F, FINAL BUILD, LIVE ACCEPTANCE và quyết định mở bán có cổng riêng. Không chạy lệnh trong hồ sơ lịch sử chỉ vì chúng có mặt trong ZIP.
