# Bản đồ kiến trúc C03-NEXT-R02B

Đọc theo cây logic `CHUNG-TIN-APPLE-2.0`, fingerprint `d3a2bd62380cb20cf21bd62c1b7979de5c24659fd99c3ab62f689a98ee0cab0e`. Các mục dưới đây mô tả mã nguồn và ranh giới quyền. Dịch vụ thật và các chức năng RC4 còn chờ nghiệm thu. Xem mã tài liệu FP, TREE, PUBLIC, ROUTES, SECURITY, ALLOW và ARCH trong [chỉ mục nguồn](OWNER-DECISIONS.json). ARCH ghi số lượng theo CP5 lịch sử. Số lượng dưới đây theo TREE của R02B.

## Từ mã nguồn tới giao diện

| Thành phần | Vị trí | Vai trò và phụ thuộc |
|---|---|---|
| Dữ liệu nội bộ | `quan-ly/may-ban.csv`, `quan-ly/thu-cu.csv`, `quan-ly/da-ap-dung.json`, `tools/cap-nhat-gia.py` dòng 35–104 | Bản nhập và dấu vết áp dụng. Luồng áp giá có sao lưu và phục hồi riêng. Khởi tạo không chạy lệnh áp giá. |
| Cấu hình và gói nghiệp vụ | `thong-tin.json`, `gia.json`, `products.json`, `quy-tac.json`, `tools/common.py` dòng 29–109 | Kiểm dữ liệu 17e, tạo hash và phiên bản. Ghi `assets/public-config.js` theo danh sách trường được phép, `quan-ly/phat-hanh/backend-bundle.json` nội bộ, `integrations/Brand.gs`, `integrations/Core.gs` và `release.json`. Một lần sinh trang có thể ghi cả backend, cần so cây trước và sau trên bản sao. |
| Sinh trang | `tools/dung-trang.py` dòng 10–85, `tools/mau/legacy-application.mau.html`, `tools/aftercare_e4.py`, `tools/product_detail.py` | Nhúng giá, sản phẩm, quy tắc và dựng các trang cho từng bản ghi kinh doanh, giỏ, hỗ trợ và chính sách. Trình sinh B+ chạy ở cuối. |
| B+ | `tools/bplus.py` dòng 6–83, `tools/mau/bplus/home.html`, `catalog.html`, `product.html` | Chuyển ứng dụng định giá sang `dinh-gia.html`. Tạo `index.html`, `iphone.html`, 29 trang `may/ref-*.html` và `assets/bplus-models.js`. Giữ riêng 10 trang `may/up_*.html`. |
| Mô hình tham khảo | `assets/model-reference.json`, `assets/model-display-map.json`, `assets/asset16-mapping.json`, `assets/bplus.js` dòng 15–50 | Mẫu máy, nhóm, biến thể, ảnh, tìm kiếm, hộp thoại và danh sách quan tâm. Kiểm hash ảnh gốc và bản hiển thị theo cặp. Không gán giá bán, SKU hoặc cứ liệu tồn từ tập model. |
| Danh mục kinh doanh | `assets/catalog.js`, `assets/catalog-state.js`, `assets/product-detail.js`, `assets/shopping-e3.js` | Điều kiện trên đúng chiếc, trạng thái tải, chi tiết, ảnh và giỏ. Chỉ mục quan tâm trên trình duyệt không cấp quyền giữ máy. |
| Bố cục và tài nguyên | `assets/bplus.css`, `assets/typography.css`, `assets/e5-accessibility.css`, `assets/brand/`, `assets/illustrations/`, `assets/typefaces/` | CT01, hero desktop/mobile và ba font WOFF2. Kiểm cả khai báo B+ và CSS kế thừa theo từng trang. Cần chứng minh byte tải và font thực sự vẽ ký tự, gồm dấu tiếng Việt và ký hiệu đồng. |
| Kiểm và đóng gói | `tools/kiem-tra.py` dòng 9–60, `tools/build-rc2.py`, `tools/dong-goi.py` dòng 7–29, `tools/security-finalize.py` | Kiểm hợp lệ trước, sao chép tệp được phép vào thư mục tạm, tách script nội tuyến, ghi header, tính manifest rồi đổi thư mục. Chỉ `ban-dang/` là đầu ra Public dự kiến cho Cloudflare Pages. Chỉ so byte chưa chứng minh an toàn công bố. |

`_headers` ở gốc nguồn và `ban-dang/_headers` có nội dung khác do bước hoàn thiện khi đóng gói. Bản Public đặt `script-src 'self'`, `connect-src 'self'` và còn cho style nội tuyến. Khi đo HTTP cần kiểm header thực đang phục vụ cùng origin, không suy ra từ tệp nguồn hoặc việc mở HTML trực tiếp. Mọi kết nối khác localhost đều nằm ngoài phạm vi thử native hiện tại.

## Backend và phân quyền

Toàn bộ 22 tệp dưới đây nằm trong `integrations/` và thuộc phạm vi bảo toàn. Apps Script dùng chung không gian hàm. Đọc cùng router để xác định ai được gọi và điều kiện ghi. Thư mục `quan-ly/` giữ đầu vào nội bộ. Giao diện chủ shop do Apps Script phục vụ.

| Tệp | Chức năng cần bảo toàn |
|---|---|
| `appsscript.json`, `google-apps-script.gs` | Cấu hình, schema, quyền, giới hạn, truy cập Sheet, khóa, journal, khôi phục, publicRpc và adminRpc. Dòng 217–288 xử lý khách, 295–313 điều hướng, 357 và 560 trở đi kiểm phiên quản trị. |
| `Admin.html`, `Portal.html`, `Qr.html` | Quản trị chủ shop, trang giao dịch/tra cứu khách và QR. Giữ nguyên CSS PD01 ở 360px. Mã QR không xác nhận đã nhận tiền. |
| `Brand.gs`, `Core.gs` | Dữ liệu thương hiệu do build sinh, tính giá, chuẩn hóa dữ liệu, trạng thái thanh toán, VietQR. `Core.gs` và `assets/ct-core.js` có cùng hash trong TREE. |
| `TradeIn.gs`, `Business.gs` | Phiếu, lựa chọn, báo giá theo phiên bản, lịch sử, kiểm máy, duyệt, nguồn khách, thông báo, chỉ số, trả máy và xét tái nhập. |
| `Checkout.gs` | Điều kiện giao, preview có thời hạn, phiên bản giá và xác nhận điều khoản. |
| `IntegrationPolicy.gs` | Sáu nhóm điều kiện kỹ thuật của nghiệp vụ, snapshot chính sách và hợp đồng theo giao dịch, xác minh trước khi áp dụng kế hoạch ghi. |
| `IntegrationSupply.gs` | Nguồn từng chiếc, sở hữu, khoản chi, vốn tự do có dấu và ngân sách khóa. |
| `IntegrationDelivery.gs` | Báo phí theo chiếc, vận chuyển, kiểm và biên nhận tiền mặt. Chưa kết nối hãng thật. |
| `Payments.gs`, `Ledger.gs` | Yêu cầu trả tiền, đối soát, số thực nhận và hợp lệ, sai lệch, nghĩa vụ hoàn, kiểm sổ và xử lý hồ sơ kế thừa. |
| `IntegrationPayments.gs`, `Accounting.gs` | Tra cứu trên sổ chung, phân loại dòng tiền, sự kiện ghi nhận bán và đảo giao dịch trả hàng. |
| `Aftercare.gs`, `IntegrationAftercare.gs`, `IntegrationLegacyAftercare.gs` | Hồ sơ hỗ trợ có phân quyền và kiểm nghĩa vụ trước đóng, bảo hành theo hợp đồng gốc, quyền nhận máy thu cũ, kiểm bàn giao và tương thích BI04. |
| `UnitMedia.gs` | Kiểm và xử lý ảnh của từng chiếc, lượt tải đang dở, duyệt, thu hồi, dữ liệu được phép hiển thị. Không suy ra hỗ trợ video RC4. |
| `Storage.gs` | Kiểm quyền riêng tư Drive, lưu bản sao, di trú, tạo sổ phục hồi riêng, lưu trữ, ẩn danh, tác vụ và tải tệp. |

`google-apps-script.gs` dòng 8–23 mô tả 13 bảng chính, gồm Leads, Báo_Giá, Kho_Chiếc, Đơn_Hàng, Thanh_Toán, Bảo_Hành, Bảng_Giá, Quy_Tắc, Bị_Chặn, Nhật_Ký_Hệ_Thống, Yêu_Cầu_Xử_Lý, Cấu_Hình và Tổng_Quan. `Business.gs` dòng 4–13 thêm Ảnh_Riêng, Tác_Vụ, Sự_Kiện và Chống_Trùng_Lưu_Trữ sau khi kiểm schema. Các bản ghi vốn và chính sách dùng `kind` trong Cấu_Hình. Cần kiểm độc lập trên sổ thử khi được duyệt.

## Vùng kiểm thử và bảo toàn

TREE liệt kê 164 tệp `tests/` và 5.731 tệp `evidence/` trong cây logic. Chúng gồm cả fixture và lịch sử. Số ID kiểm thử phải đếm từ TRACE theo namespace. `tests/gas-mock.cjs` mô phỏng Apps Script cho Node. `tests/bi-workers.cjs` và các suite cạnh tranh kiểm quyền giữ, vốn và journal. `tests/a25-heading-fonts.py` đến `tests/a31-preservation.py` bao quát font, origin, trạng thái danh mục, cấu trúc, tương phản, ảnh và bảo toàn. Kiểm mô phỏng không thay kiểm Windows, Safari, thiết bị thật hoặc dịch vụ thật.

Mọi chỉnh sửa sau này cần giữ ba lớp kiểm riêng. Kiểm đủ cây logic theo TREE, fingerprint theo FP và Public theo PUBLIC. Đối chiếu thêm các nhóm bảo vệ 187 tệp, 181 ảnh, 22 backend, 16 ảnh bổ sung và 10 ngoại lệ/đường dẫn đã duyệt. Các nhóm có thể giao nhau. So trực tiếp hash trước và sau của từng tệp, kể cả kết quả sinh tự động.
