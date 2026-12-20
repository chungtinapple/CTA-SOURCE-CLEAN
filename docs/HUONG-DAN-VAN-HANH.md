# HƯỚNG DẪN VẬN HÀNH CHUNG TÍN APPLE
## Phiên bản kỹ thuật 2.0.0-rc.2 | 02/12/2026

Đây là ứng viên kỹ thuật đã thử cục bộ, chưa phải hệ thống được duyệt thu tiền thật. Website khách hàng chỉ mang tên CHUNG TÍN APPLE. Giá nguồn vẫn mang thời điểm 01/12/2026; ngày đóng gói không tự xác nhận lại giá.

## 1. Mở đúng tệp, dùng đúng thư mục
Giữ FULL-SOURCE riêng trên máy. PUBLIC-BUILD chứa ban-dang: chỉ thư mục này được đăng Internet. Không tải integrations, quan-ly, tests, evidence hoặc docs lên hosting. Xem checklist duy nhất RELEASE-GATE.md trước mọi lần kích hoạt.

Cập nhật thường ngày chỉ cần Python 3, trình duyệt và quyền Google/Cloudflare. Node, Playwright, OpenCV thuộc bộ kiểm thử dành cho bảo trì, không phải máy chủ của cửa hàng. Chuyển đổi ảnh mới bằng nap-anh.py dùng Pillow tùy chọn; ảnh WebP sẵn trong gói không cần cài thêm.

## 2. Cài Google Sheets và chương trình lần đầu
Tạo Google Sheet mới bằng tài khoản chủ shop. Giữ quyền truy cập Hạn chế. Chọn Tiện ích mở rộng → Apps Script. Tạo sáu tệp chương trình đúng tên: google-apps-script.gs, Brand.gs, Core.gs, Payments.gs, Business.gs, Storage.gs, và ba tệp HTML Admin, Portal, Qr. Dùng đúng các tệp trong integrations, không chép mã từ PDF.

Trong cài đặt dự án, hiển thị appsscript.json rồi chép manifest kèm gói. Manifest có múi giờ Asia/Ho_Chi_Minh và quyền gửi thư MailApp. Khi Google hỏi cấp quyền, đọc kỹ tài khoản và quyền; chỉ cấp cho dự án của bạn.

Chọn hàm setup_ trong danh sách hàm, bấm Chạy bằng chủ sở hữu. Mở lại Sheet: menu CHUNG TÍN APPLE — QUẢN LÝ xuất hiện. Hàm lưu CT_OWNER_EMAIL và CT_SHEET_ID, tạo 13 tab nền và bảo vệ chúng. Không sửa trực tiếp status, orderId, received hoặc cột data. Nếu báo khác cấu trúc, dừng và giữ sổ cũ riêng; không xóa hàng tiêu đề để ép chạy.

## 3. Nâng sổ, thư mục riêng tư và quản trị điện thoại
Tạo hai thư mục Drive chỉ chủ shop có quyền: một chứa sao lưu, một chứa ảnh khách. Trong Thuộc tính tập lệnh, đặt CT_BACKUP_FOLDER_ID và CT_PHOTO_FOLDER_ID bằng mã thư mục tương ứng. Không dán cả đường dẫn vào trường mã.

Mở menu quản lý → Chọn công việc → Xem trước nâng cấp sổ. Kiểm tab sẽ thêm, sau đó xác nhận. Hệ thống lưu sao lưu trước khi bổ sung Ảnh_Riêng, Tác_Vụ, Sự_Kiện, Chống_Trùng_Lưu_Trữ. Tổng 17 tab. Đơn cũ có tiền không tự được phân bổ thành khoản hợp lệ; cần chủ shop đối soát.

Sidebar trên máy tính và trang quản trị đều dùng biểu mẫu, không yêu cầu nhập JSON nghiệp vụ. Để dùng trên điện thoại, tạo một triển khai Web App riêng chỉ tài khoản chủ shop được truy cập, mở đường /exec?view=admin. Giữ triển khai công khai cho khách tách biệt; hàm quản trị vẫn kiểm danh tính Google và mã phiên. Chưa có nghiệm thu danh tính trên tài khoản thật trong gói.

## 4. Triển khai Web App và kết nối website
Trong Apps Script: Triển khai → Bản triển khai mới → Ứng dụng web. Chọn thực thi bằng chủ sở hữu và quyền khách theo tùy chọn tài khoản Google cho phép. Không xuất bản chính Sheet. Sao chép URL kết thúc /exec; không dùng /dev. Khi sửa mã, tạo phiên bản triển khai mới và kiểm đúng phiên bản đang chạy.

Trên máy, mở thư mục nguồn bằng Terminal hoặc PowerShell. Chạy lệnh dưới, thay hai chuỗi giữ chỗ bằng URL thật:
`python tools/thiet-lap.py --url-web "URL_HTTPS_CUA_BAN" --url-apps-script "URL_EXEC_CUA_BAN"`

Chưa có tên miền/Pages thì tạo dự án tĩnh thử với ban-dang hiện có, lấy URL pages.dev rồi cấu hình lại. Không cần thuê VPS hay dựng Node server. Các cờ nhận phiếu, đơn và thanh toán vẫn tắt. Không bật hết cờ chỉ để mất cảnh báo.

## 5. Cập nhật giá và xuất bản
Mở quan-ly/may-ban.csv hoặc thu-cu.csv bằng công cụ bảng tính, lưu CSV UTF-8. Giữ mã sản phẩm duy nhất, đủ các cột. Giá bán hợp lệ 300.000–100.000.000 VND; 0tr và 101tr bị từ chối. Giá thu có quy tắc riêng, ô trống nghĩa là chưa có giá thu, không tự hiểu là giá 0.

`python tools/cap-nhat-gia.py ap-dung --thu`
Xem từng dòng thay đổi. Nếu đúng, chạy:
`python tools/xuat-ban.py`
Lệnh tạo bản ứng viên, sao lưu nguồn, tạo JSON, trang sản phẩm và ban-dang. Đọc kỹ yêu cầu xác nhận; không dùng --yes nếu chưa duyệt thay đổi. Không chạy gia-han chỉ để che bảng giá cũ.

Từ quản trị: Nạp tệp giá do Python xuất → chọn quan-ly/phat-hanh/backend-bundle.json → kiểm mã P-… → Kích hoạt phiên bản giá đã nạp. Đăng ban-dang tương ứng và kiểm lại. Trong giai đoạn hai phía khác phiên bản, giao dịch giá cố định phải bị chặn thay vì chấp nhận giá cũ.

Chỉ sửa giao diện/cấu hình, không sửa giá: `python tools/xuat-ban.py --khong-doi-gia`. Lệnh không đổi thời điểm giá.

## 6. Thêm, ẩn sản phẩm và ảnh
Thêm dòng vào may-ban.csv theo đúng cột: mã duy nhất, tên có dung lượng, nhóm new/used, màu, pin, tình trạng, giá và con_hang. Đặt ảnh WebP tại images/products/<ma>.webp hoặc dùng nap-anh.py với ảnh gốc đã kiểm quyền. Chạy xem trước và xuất bản. Công cụ sinh may/<ma>.html, không sửa riêng HTML sản phẩm.

Ngừng niêm yết: ưu tiên đặt con_hang=khong và ghi nhận lý do ngoài dữ liệu công khai. Danh mục mẫu không tự giữ một chiếc. Khi xóa dòng, phải kiểm liên kết và ảnh sau sinh lại; giữ hồ sơ giao dịch lịch sử trong Sheet. Không xóa đơn cũ chỉ vì không còn bán mẫu máy đó.

Ảnh hiện có là ảnh minh họa. Ảnh chiếc phải loại IMEI đầy đủ, giấy tờ và thông tin khách. Quản trị hỗ trợ danh sách đường ảnh và loại ảnh; bộ duyệt công khai/ảnh chính/mô tả riêng từng ảnh còn chưa đầy đủ. Chưa nên dựa vào đây để công khai thư viện ảnh chiếc mà không rà thủ công.

## 7. Nhập chiếc máy, nhận khách và báo giá
Trong quản trị chọn Nhập / kiểm tra chiếc máy. Nhập mã chiếc riêng, mã danh mục, màu, dung lượng, pin, ngoại hình, sửa chữa, phụ kiện, giá nhập, vị trí và chính sách đã duyệt. Chỉ đánh Sẵn sàng bán sau khi kiểm đúng chiếc. Giá nhập và IMEI không được xuất vào website.

Phiếu mới / CRM → Xem danh sách → Chọn hồ sơ. Chọn giai đoạn, ghi chú, lý do không chốt và mã đơn liên kết nếu có. Thời điểm liên hệ đầu tiên được giữ, không thay mỗi lần sửa. Không có dữ liệu thì bảng chỉ số hiển thị chưa đủ dữ liệu, không giả doanh thu.

Báo giá 24 giờ mặc định tắt. Chỉ bật khi chính sách được chủ shop duyệt: quoteHoldEnabled, quoteHoldHours=24 và mã chính sách. Chọn Duyệt giữ báo giá, nhập phiên bản phiếu hiện tại, khoảng giá và căn cứ kiểm máy. Bản chốt được lưu bất biến; phiếu dự kiến không tự thành cam kết.

## 8. Đặt máy và chốt tiền bù
Khách được giữ chiếc chỉ khi backend xác nhận giá, tồn, chính sách và trả mã đơn. Hai khách không cùng giữ hợp lệ một chiếc. Giữ máy có thời hạn do chủ shop duyệt, không có mức mặc định được coi là chính sách thật.

Với thu cũ: chủ shop kiểm máy cũ, nhập giá thu, trợ giá, phí và mã kiểm định ở Chốt thu cũ và tiền bù. Khách phải đồng ý revision mới trước QR tiền bù. Không dùng giá thu dự kiến như tiền đã có.

Khách cần giữ cả mã hồ sơ và mã truy cập riêng. Mã đơn đơn thuần không cho xem dữ liệu. Nếu mất phản hồi, dùng kiểm tra thao tác đang chờ hoặc thử lại cùng nội dung; không tạo đơn mới để thử xem tiền đã nhận chưa.

## 9. Xác nhận TECHCOMBANK
Thông tin đúng: TECHCOMBANK — 00000000000 — CTA DEMO ONLY. Hotline/Zalo 0000000000. Không nhập mật khẩu, PIN hoặc OTP vào website.

Trước mở thanh toán: chọn Xem QR kiểm thông tin, quét bằng ứng dụng ngân hàng để đối chiếu người nhận, tài khoản, số tiền và nội dung. QR kiểm tra không phải lệnh chuyển thật. Chỉ xác nhận đã kiểm QR sau khi quan sát kết quả trên ứng dụng.

Khi tiền đến: mở ứng dụng ngân hàng, kiểm đúng tài khoản thực nhận; vào Xác nhận tiền thực nhận. Điền mã hướng dẫn TT-…, số tiền, mã giao dịch ngân hàng duy nhất và thời điểm nhận. Tích Đã kiểm tra tiền trong ngân hàng; chỉ tích Nội dung khớp nếu thật sự khớp. Bấm thực hiện, đọc số tiền thực nhận, tiền hợp lệ và trạng thái đơn.

Quét QR hoặc nút Tôi đã chuyển khoản KHÔNG xác nhận PAID. Cọc đã đủ không tạo cọc lần hai; chỉ dùng hướng dẫn số dư còn lại. Không tái sử dụng QR cũ sau khi số dư thay đổi.

## 10. Chênh lệch, hết hạn, hoàn tiền và giao máy
Sai mã, QR cũ, tiền muộn hoặc thừa được ghi đầy đủ nhưng tách khỏi khoản đủ điều kiện thanh toán. Không giao khi còn MISMATCH. Chọn hồ sơ CASE-… ở Thanh toán, dùng Xử lý khoản tiền chênh lệch với căn cứ và số tiền phân bổ. Đơn hết hạn/mất quyền giữ chiếc không được phục hồi bán tự động từ tiền đến muộn; xử lý hoàn hoặc tạo giao dịch mới được kiểm soát.

Hoàn tiền là thao tác ngân hàng do chủ shop thực hiện ngoài website. Sau đó chọn Xác nhận đã hoàn tiền, ghi mã giao dịch hoàn và căn cứ. Hoàn một phần của đơn hết hạn vẫn giữ chiếc thuộc đơn; hoàn đủ giải phóng đúng chiếc. Không giải phóng chiếc đã thuộc đơn khác.

Khoản dư đến sau khi giao máy có thể hoàn riêng nếu tiền hợp lệ của giao dịch bán vẫn đủ. Hoàn dư không đảo trạng thái SOLD và không hoàn nhầm phần tiền mua máy. Với trả lại chính chiếc đã bán, phải dùng quy trình đổi trả, không dùng hoàn dư.

Chỉ giao/hoàn thành khi tiền hợp lệ đúng tổng và không còn chênh lệch. Khi Hoàn thành, nhập ngày hết hạn và nội dung bảo hành đã duyệt. Bản in đơn/phiếu không thay hóa đơn điện tử.

## 11. Bảo hành, đổi trả, ảnh và email
Tra bảo hành bằng mã hồ sơ và mã truy cập. Chủ shop cập nhật tiến độ và ghi chú ở quản trị. Đổi trả cần chính sách đã duyệt: nhận đúng chiếc thực tế, ghi kiểm tra, mức hoàn, hoàn tiền theo quy trình và kiểm lại trước tái nhập kho. Máy nhận lại bắt đầu ở Chưa kiểm tra, không tự có thể bán.

Ảnh khách chỉ bật sau cấu hình hạn lưu, dung lượng và số lượng: tối đa 2 MiB/ảnh, tối đa 6 ảnh/phiếu, hạn lưu do chủ shop chọn trong 1–90 ngày. Giao diện nén ảnh và loại metadata thông thường; thư mục phải riêng tư. Không yêu cầu ảnh giấy tờ để hỏi giá.

Thông báo email chỉ gửi sau lưu phiếu/đơn. Điền email chủ shop, bật notifications, cấp quyền gửi thư và cài lịch tác vụ. Nếu email không rõ đã gửi hay chưa, trạng thái UNKNOWN_DELIVERY không tự gửi lặp. Đọc Sheet để không bỏ khách. Hết hạn mức không được hiểu là phiếu bị mất.

## 12. Sao lưu, phục hồi, lưu trữ và dữ liệu khách
Nguồn website: chạy `python tools/sao-luu.py`. Phục hồi có xem trước và kiểm hash bằng `python tools/cap-nhat-gia.py khoi-phuc --ban "DUONG_DAN_SNAP.zip"`. Thao tác này không ghi đè đơn/tiền trên Sheet.

Nghiệp vụ: quản trị → Sao lưu nghiệp vụ riêng tư. Giữ mã tệp. Xem trước phục hồi bằng mã tệp, đọc kiểm tra nhất quán, xác nhận tạo sổ RIÊNG. Sổ đang chạy không bị thay. Cờ giao dịch trên sổ phục hồi bị tắt. So đơn/kho/tiền, cài mã vào sổ mới và nghiệm thu trước khi chuyển CT_SHEET_ID; không chuyển chỉ vì tạo được tệp.

Archive chỉ chuyển nhật ký cũ đủ điều kiện sang bản riêng tư, giữ khóa chống trùng và giữ sổ tiền. Xem trước theo ngày, xác nhận từng đợt. Không tự xóa chứng từ giao dịch để giảm số hàng.

Ẩn danh khách: xác minh yêu cầu, nhập mã phiếu và căn cứ, xem trước các bản ghi/bản sao, xác nhận. Giao dịch đang vướng tiền phải giải quyết trước. Hệ thống thu hồi mã truy cập, ẩn dữ liệu trong journal và vô hiệu sao lưu quản lý. Chủ shop vẫn phải xử lý thùng rác vĩnh viễn, bản sao đã tải, email và lịch sử phiên bản theo chính sách được duyệt. Không chỉ xóa một ô điện thoại trong Leads.

## 13. Lỗi thường gặp và cách dừng an toàn
Không đọc được xác nhận: giữ nguyên biểu mẫu, kiểm thao tác chờ và mã hồ sơ, không tuyên bố thất bại nghĩa là chưa lưu. Giá hết hạn: duyệt lại giá thật, không đổi ngày để qua kiểm tra. Phiên quản trị hết hạn: mở lại từ Sheet/tài khoản chủ shop. Lệch phiên bản: so mã P-… của backend-bundle và release.json. Hết quota: để yêu cầu chưa xác nhận, chuyển tư vấn qua Zalo, kiểm nhật ký.

Khi sai tiền, kho không khớp hoặc nghi lộ dữ liệu: tắt cờ backend liên quan trước; sau đó tắt frontend bằng `python tools/kich-hoat.py --tat-tat-ca`, dựng và đăng lại. Giữ log, không sửa thủ công received/status để xóa cảnh báo.

Gói này còn công việc phần mềm trong RELEASE-NOTES-RC2.md, không chỉ thiếu tài khoản triển khai. Không bật nhận phiếu/đơn/tiền thật trước khi các điều kiện tương ứng được giải quyết.
