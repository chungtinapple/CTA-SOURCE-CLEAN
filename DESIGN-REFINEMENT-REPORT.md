# RC3-E2.1 — tinh chỉnh hình ảnh và trải nghiệm

**LOCAL TESTED / OWNER DESIGN REVIEW PENDING. Font web đồng nhất đa thiết bị còn PARTIAL.** Không đổi thiết kế CT Premium Commerce, logo, màu, slogan hoặc dữ liệu nghiệp vụ. Không bắt đầu E3/E4/E5 hay RC.4.

## Hero
Công cụ tạo ảnh đã báo lỗi, không tạo được ảnh mới. Sản phẩm thực tế là một tệp WEBP tách riêng từ vùng minh họa hai máy, bục champagne, ánh sáng và vải Burgundy trong ảnh đã duyệt. Không dùng toàn bộ ảnh concept làm nền, không nhúng giao diện giả, không có chữ/CTA/giá trong tệp ảnh. Nội dung trái, bốn khối quyền lợi và hai CTA vẫn là HTML tương tác.

Ảnh nằm tại `assets/illustrations/ct-hero-scene.webp`, crop gốc 390×436. Không chỉnh sửa 181 ảnh nguồn, không phóng nội suy để gọi là tài nguyên 2x mới. Khung desktop có thể hiển thị lớn hơn kích thước nguồn; độ nét màn hình retina/lớn cần chủ shop xem. Nhãn “Hình minh họa trang trí” luôn phân biệt với ảnh chiếc thật. Provenance, crop và hash có ở `design/HERO-ASSET-PROVENANCE.json`.

## Desktop, thẻ và danh mục
Header thu gọn khoảng cách; chữ menu và logo giữ phân cấp. Các thẻ giảm khoảng trắng, ảnh `object-fit:contain`, không dùng zoom/cắt ảnh ACTUAL che khuyết điểm. Khối thương hiệu, hậu mãi, thu cũ và footer tinh chỉnh đường viền/khoảng cách theo nền Ivory.

Sidebar desktop, drawer mobile và select gốc được giữ. Nút chọn nhanh dung lượng, nhãn màu và tình trạng được lấy từ option/dữ liệu hiện hành, phát cùng sự kiện `change`. Chọn lại nút đang chọn xóa riêng điều kiện đó. State, URL, xóa toàn bộ, tìm kiếm và engine `CTCatalog` giữ nguyên. Dòng máy vẫn là lựa chọn đơn có chỉ báo ô đánh dấu — không quảng cáo thành chọn đa series. Swatch chỉ minh họa nhãn màu; không xác nhận chiếc có sẵn. Không thêm dung lượng không có dữ liệu chỉ để đủ nút.

## Mobile
Đã kiểm riêng 320, 360, 390, 412 và 430px. Bỏ lớp trang trí CSS chồng lên máy; tách chữ, ảnh, quyền lợi, CTA thành các hàng. 320px dùng quyền lợi hai cột, CTA một cột. Chữ và nút không bị ảnh che; người dùng có thể cần cuộn để đọc trọn banner. Giữ safe-area, focus, Escape, keyboard và reduced-motion. Kiểm tra các trang sản phẩm và zoom kế thừa vẫn được chạy, không chỉ chụp ảnh.

## Typography
Inter và Playfair Display đã được nghiên cứu qua nguồn chính thức; xem `TYPOGRAPHY-REPORT.md`. Không có WOFF2 được đóng gói hoặc tải ngoài lúc mở website. Inter cục bộ/system sans và Georgia/serif là fallback hiện hành. Mẫu A/B dùng đúng font thực tế sẵn có; không gọi serif fallback là Playfair. Mẫu C chỉ rõ Playfair chưa render do thiếu binary. Vì vậy chưa hoàn thành mục tiêu chữ giống hệt trên mọi thiết bị, chưa đo tải/CLS của webfont chưa có.

## Hồi quy đã xử lý
Lượt final-e21-1: 2.977 PASS, 2 FAIL do ảnh trang trí mới nằm trong images/. Toàn bộ hash gốc vẫn đúng nhưng cây ảnh bảo toàn đếm thêm một thành viên. Đã chuyển duy nhất tài nguyên mới sang assets/illustrations; hai assertion gốc giữ nguyên. Xem `RC3-E21-ASSET-LOCATION-FIX.md`. Lượt đó không chứng nhận bản bàn giao.

Một ca UI MỚI lúc đầu kỳ vọng chỉ một listener ảnh, trong khi nguồn vốn có listener capture và listener riêng. Đã sửa ca mới để đối chiếu control một call và ảnh có thêm một call. Không sửa production hoặc bài thử nền để loại bỏ handler. Bằng chứng attempt-1 được giữ. Các file kiểm thử E2 kế thừa nguyên byte; chỉ thêm suite mới.

## Nghiệm thu
Kết quả hồi quy cuối gắn fingerprint nằm ở REGRESSION-TEST-RESULTS.json. Ảnh chụp là HTML/CSS/JavaScript thật, không phải concept. So sánh thẩm mỹ là nhận xét kỹ thuật, chưa có phê duyệt chủ shop. Không tạo điểm giống mẫu, điểm Lighthouse hoặc chứng nhận WCAG toàn bộ.

## Nút màu trùng được phát hiện qua screenshot
Option gốc có value trùng; lớp nút nhanh mới đã phản chiếu cả hai. Chỉ khử trùng exact value ở projection, không sửa select/engine hoặc gom tên gần giống. Đã thêm một ca UI; xem RC3-E21-FILTER-CHIP-FIX.md. Hồi quy cuối final-e21-3 được chạy lại đầy đủ.
