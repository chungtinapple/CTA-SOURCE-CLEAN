# Luồng dữ liệu và điều kiện kiểm R02B

Bản đồ này dùng đường dẫn từ gốc Full Source R02B. Các số dòng gắn với fingerprint ghi tại [ARCHITECTURE-MAP.md](ARCHITECTURE-MAP.md). Đây là kết quả đọc mã. Những ca kiểm đề cập dưới đây cần thực thi trên bản sao hoặc dữ liệu thử khi được phép.

## 1. Dữ liệu tham khảo, hàng kinh doanh và từng chiếc

| Dữ liệu đầu vào | Chuyển đổi | Đầu ra và giới hạn |
|---|---|---|
| `assets/model-reference.json` | `tools/bplus.py` kiểm 29 ID duy nhất và cặp hash ảnh. `assets/bplus.js` tìm kiếm, lọc và hiển thị theo model. | 29 trang model, 8 nhóm gồm Air riêng. 435 nhóm thông số cần nguồn, ngày và thị trường theo từng trường. `ref_` chỉ dùng tham khảo. |
| `products.json` và `gia.json` | `tools/dung-trang.py` dòng 19–27 sinh trang kinh doanh. `tools/common.py` dòng 50–55 gộp giá, sản phẩm, quy tắc và băm dữ liệu chuẩn hóa. | 10 bản ghi gồm 4 mới, 6 đã qua sử dụng. Phân biệt productId với unitId. Không suy ra tồn kho từ số trang. |
| `Kho_Chiếc` cùng nguồn, ảnh và bundle giá | `integrations/google-apps-script.gs` dòng 127–158 chỉ xuất trường đã lọc. `integrations/UnitMedia.gs` dòng 36–58 và 110–122 ràng buộc ảnh với chiếc. | Chỉ xét ảnh thật được phép của đúng chiếc. Xác minh pin, tình trạng và điều kiện lọc trên cùng chiếc. Không ghép thuộc tính của nhiều máy thành một kết quả. |
| `thong-tin.json`, dữ liệu giá và quy tắc | `tools/common.py` dòng 90–109 sinh cấu hình, bundle nội bộ và metadata. Backend kiểm bundle trong `integrations/google-apps-script.gs` từ dòng 358. | Dữ liệu quản lý, bí mật, giá vốn, IMEI đầy đủ, quyền truy cập, ảnh riêng và sổ giao dịch không được vào Public. Giá hết hạn phải giữ đúng trạng thái. |

Kiểm S01 với `15pm`, `15pro` và dung lượng, màu, bộ lọc thật. Xác nhận cả kết quả âm khi không có biến thể. Đối chiếu `ui-proof::search-390-abbreviation` và `ui-proof::search-1440-abbreviation` trong TRACE. Không khôi phục cách tìm cũ từ NV06.

## 2. Giỏ lựa chọn và lỗi tải danh mục

`assets/shopping-e3.js` dòng 4–46 lấy URL `../products.json` theo địa chỉ script hiện tại. `loadCatalog()` tải lại với `no-store`, kiểm mã HTTP, JSON, danh sách sản phẩm có ID hợp lệ và xung đột ID tham khảo. `sessionStorage` giữ tối đa 8 ID duy nhất dưới khóa `ct-iphone-interest-v1`. Sau ghi phải đọc lại được cùng giá trị. Dòng 73–99 chỉ cho liên kết sang Portal nếu đủ cờ và đúng một bản ghi kinh doanh. Dòng 106–110 kiểm lại lựa chọn trên các trang không có vùng giỏ.

Cảnh báo “Không tải được danh mục để xác minh các lựa chọn cũ.” phát từ nhánh bắt lỗi dòng 108. Nhánh này cũng chạy khi danh sách ban đầu trống. Chưa có kết luận về nguyên nhân trên trình duyệt thật. Sau GATE-INIT, thử trên cùng bản Public có hash đã khóa với trang gốc và trang `may/`, cả phiên trắng và phiên có lựa chọn. Ghi URL thực, origin, header CSP, HTTP, hash phản hồi, cấu trúc JSON, lỗi console và dữ liệu phiên trước/sau đã loại thông tin riêng. So với môi trường render cô lập. Không xóa lựa chọn chỉ vì tải thất bại, không ẩn cảnh báo. Kiểm E5 native bằng điều hướng và tải lại cùng tab.

## 3. Thu cũ và trạng thái trên thiết bị

`tools/mau/legacy-application.mau.html` là nguồn định giá. `dinh-gia.html` là kết quả sinh. `createTradeStorageV5` dòng 6265–6465 giữ draft, ticket, marker và bản lưu trước/sau. `capture()` đọc hai lần để phát hiện trạng thái thay đổi. Dòng 6470–6477 nối `localStorage` với Web Locks. Kiểm quyền ghi độc nhất, snapshot cũ, marker dang dở, chuyển tab, đóng tab giữ quyền và phục hồi có xác minh bản lưu. Giữ dữ liệu bất thường để rà soát.

`commitTradeState` từ dòng 6796 và `resetTradeDraft` từ dòng 6859 phân biệt sự kiện đã ghi dữ liệu với việc đồng bộ URL. Khi URL chưa đồng bộ, giữ `URL_SYNC_REQUIRED`, không cấp ticket hoặc ghi giao dịch mới chỉ để hết cảnh báo. Đối chiếu hồ sơ R5, PD và từng ID trong R4. Không nhầm journal trên thiết bị với journal tiền và đơn ở Sheets.

Khi đủ quyền giao dịch, bản khai chuyển sang Portal để xem lại. `integrations/TradeIn.gs` dòng 18–77 kiểm dữ liệu, quyền và revision, trả lựa chọn, preview, lịch sử. `integrations/Business.gs` dòng 32–103 quản lý sửa phiếu, kiểm máy và duyệt báo giá. Giữ báo giá đã duyệt, giá dự kiến và giá cuối tách biệt. Máy thu cũ có giá trị đối ứng riêng, chưa phải tiền mặt.

## 4. Quyền và giao dịch

Trong phần này, đường dẫn `.gs` nằm dưới `integrations/`.

1. **Ranh giới truy cập.** `google-apps-script.gs` dòng 295–313 trả Portal hoặc Admin. POST chuyển tiếp chỉ mở trang xem lại hoặc xử lý các yêu cầu đọc cho phép. Portal dùng `publicRpc` với danh sách hành động cho phép, kiểm dữ liệu, mã yêu cầu và quyền trên hồ sơ. Các dòng 59–65, 113–117, 357 và 560–564 kiểm tài khoản đang đăng nhập, quyền hồ sơ hoặc nonce tùy điểm vào. Không ghi token vào URL, log hoặc hồ sơ bàn giao.
2. **Điều kiện.** `defaultConfig_` ở dòng 54–57 giữ `leads`, `orders`, `payments`, `policiesApproved`, `liveAcceptance`, `COD` và `commercialActivation` đều false. Kiểm cả cấu hình nguồn, Public, backend và bản phục hồi. `IntegrationPolicy.gs` kiểm thêm điều kiện về pháp lý, nhà cung cấp, tài chính, chính sách, kỹ thuật và nghiệm thu thật.
3. **Xem trước.** `Checkout.gs` dòng 5–48 kiểm chiếc READY, đã kiểm, thuộc sở hữu hợp lệ, chưa gắn đơn, điều kiện nguồn, vốn, giá và phí. Preview có thời hạn theo giới hạn sớm nhất của các điều kiện áp dụng, `reserved=false`. Chủ shop cũng phải tuân thủ yêu cầu preview. `IntegrationDelivery.gs` dòng 3–34 giữ báo giá giao theo chiếc và thời hạn.
4. **Tạo và giữ đơn.** `google-apps-script.gs` dòng 176–205 kiểm lại phiên bản, xác nhận, chiếc, giá và tổng. Kế hoạch ghi gắn báo phí, vốn và hợp đồng. Đơn và máy chuyển RESERVED trong cùng kế hoạch. Chấp nhận báo giá mới cần đúng revision và hợp đồng. Hết hạn giữ đi qua `expireHolds_` và kiểm nghĩa vụ tiền.
5. **Thứ tự ghi.** `locked_` dòng 109–112 lấy ScriptLock, xử lý khôi phục rồi hết hạn giữ trước mỗi thao tác trong khóa. `tx_` dòng 86–94 kiểm khóa yêu cầu và hash. Cùng khóa khác nội dung bị từ chối. Lần ghi mới lưu kế hoạch PREPARED trong Yêu_Cầu_Xử_Lý trước khi áp dụng. `applyPlan_` dòng 69–80 kiểm điều kiện, ghi, flush, đọc lại, rồi ghi COMMITTED. `recover_` dòng 81–85 xử lý bản ghi dở. Không suy ra Sheets có giao dịch nguyên tử cho mọi loại lỗi. Ngay cả yêu cầu đọc đi qua `locked_` cũng có thể kích hoạt xử lý công việc dở. Tránh gọi endpoint thật.

## 5. Vốn, thanh toán và hậu mãi

- **Vốn.** `IntegrationSupply.gs` dòng 30–53 đối chiếu snapshot vốn và hạn dùng, nghĩa vụ, khoản hạn chế, quỹ, ngân sách và cam kết đã khóa. F là vốn tự do có dấu. N là phần cần chi thêm sau trừ ngân sách đúng đối tượng. Thiếu hụt bằng `max(0, N − F)`. Không cắt F âm trước đánh giá. Không dùng một khoản ngân sách cho hai đơn. Tiền khách, hàng tồn, COD chưa về và dự kiến vay chưa nhận không phải vốn tự do. FINANCE và CAPITAL là căn cứ chính sách.
- **Tiền.** `Payments.gs` dòng 90–137 tính lại sổ với `Ledger.gs`, tách đã nhận, đã hoàn, còn giữ, đủ điều kiện, chưa phân bổ và số cần hoàn khi trả máy. Dòng 160–267 tách tạo yêu cầu, khách báo đã chuyển, xác nhận thực nhận, xử lý sai lệch và hoàn. Ảnh chụp và QR không cấp PAID. `IntegrationPayments.gs` tra cứu chính sổ này. Giữ kiểm trùng, tiền đến muộn và dư kể cả khi đơn đã kết thúc.
- **Ghi nhận.** `Accounting.gs` dòng 5–37 lưu sự kiện bán, giá vốn tại thời điểm bán và đảo giao dịch khi nhận lại. Tách giá trị máy thu cũ với khoản khách trả. Thiếu giá vốn hoặc chi phí thì giữ kết quả chưa đủ dữ liệu. Mục tiêu lãi góp P01 chưa phải số lãi thực tế. RC4-C cần đối chiếu Target L của D.2 với P01 theo ROAD trước khi đề xuất công thức.
- **Hậu mãi.** `IntegrationAftercare.gs` kiểm chính sách tại thời điểm bán và quyền giữ máy. `Aftercare.gs` dòng 83–109 kiểm quyền truy cập và nghĩa vụ tiền trước khi đóng hồ sơ. `Business.gs` dòng 132–139 kiểm nhận và tái nhập. Giữ trạng thái kiểm máy, quyền sở hữu, trách nhiệm bảo hành và nghĩa vụ tiền riêng biệt.
- **Chẩn đoán còn mở.** Đối chiếu IA với `tests/gas-mock.cjs` dòng 13–17, 33–34 và `tests/bi-legacy-fixture.cjs` dòng 27–28. Hai namespace cần lưu đáp ứng từng worker, thời gian chờ khóa, đơn, kho, vốn và journal trước/sau là `bi-concurrency::BI02-RACE-two-units-one-capital-pool` và `checkout-concurrency-rc3b::RC3B-RACE-two-buyers-one-READY-unit`. Lỗi đọc snapshot mock chưa chứng minh nguyên nhân hai FAIL lịch sử.

## 6. Sao lưu và phục hồi

`Storage.gs` dòng 4–51 kiểm quyền Drive, snapshot, schema, dấu vết ẩn danh và preview trước khi tạo sổ riêng. Cấu hình trong sổ phục hồi tắt giao dịch, ghi theo lô và đọc đối chiếu. Dòng 52–90 quản lý lưu trữ, quyền riêng tư và tác vụ. Phải kiểm dữ liệu thiếu, lệnh lặp, nghĩa vụ tiền và phát sinh sau thời điểm sao lưu trên dữ liệu thử. Không ghi đè sổ sống. Checkpoint mã nguồn và bản sao dữ liệu nghiệp vụ là hai phạm vi phục hồi khác nhau.
