# CT Premium Commerce — đặc tả khóa thiết kế

**OWNER-APPROVAL.FINAL-RECORDED.1 · 2026-12-05 · NỘI BỘ**

**FINAL chỉ hoàn tất ghi nhận quyết định trong phạm vi hiện tại; không có chính sách ACTIVE, quyền công bố thương mại hoặc quyền kích hoạt.**

## 1. Nguồn thiết kế và thứ tự ưu tiên
Ảnh gốc: `design/CT-PREMIUM-COMMERCE-APPROVED-REFERENCE.webp`; hash trong DESIGN-APPROVAL-RECORD.json.
Tên khóa: **CT PREMIUM COMMERCE — LUXURY MINIMAL × MODERN COMMERCE**. Không chọn lại hướng.
Thứ tự: lời xác nhận mới của chủ shop → logo CT01 nguyên bản từ Brand Kit → phong cách/bố cục của ảnh → thông số kỹ thuật đề xuất cần kiểm E1.
Ảnh là bảng concept có màn trang chủ bên trái, danh mục desktop ở góc phải trên, chi tiết mobile ở dưới và ghi chú nhận diện bên phải. Không coi ảnh là màn website đã chạy.

## 2. Token đã chọn và token còn cần triển khai
| Token | Giá trị được chọn | Quy tắc |
|---|---|---|
| Ink | #18191B | Nội dung/giá rõ, C logo gốc |
| Burgundy | #74283D | CTA, thanh trên, T logo gốc |
| Champagne | #C7B38B | Điểm nhấn phụ; không tự đổi logo T trên mọi nền |
| Ivory | #F7F4EE | Nền chính, hero thoáng |
| Primary type | Inter | Nội dung, giá, form, UI; logo outlines giữ nguyên |
| Headline candidate | Playfair Display | Chỉ được phép nghiên cứu; chưa chốt font tiêu đề |
| Slogan | Rõ từng chiếc. Tín từng lời. | Dùng có chọn lọc |

Các mã màu in sẵn ở bảng concept không thay thế bốn mã HEX chủ shop đã ghi. SF Pro xuất hiện trong ảnh không phải font được chọn.
Khoảng cách, radius, shadow, cỡ chữ, grid sẽ chốt dưới dạng tokens ở E1, không coi thông số AI ước lượng là lựa chọn của chủ shop. Điểm khởi đầu kỹ thuật được đề xuất: đơn vị khoảng cách4px, lưới linh hoạt, body16px, nhịp dòng dễ đọc, một shadow nhẹ; không phải quy định thương mại.

## 3. Logo và tài sản
Dùng `brand/logos/horizontal-transparent.svg` hoặc tài sản nguyên bản phù hợp từ CT-BRAND-KIT.zip. Không trace lại logo trong ảnh concept. Không bóp tỉ lệ, đổi outlines hoặc nhúng font để thay wordmark.
Bản nền tối cần kiểm tương phản mà không tự đổi hệ màu gốc; biến thể chỉ dùng khi được duyệt đúng phạm vi.
Ảnh sản phẩm từ bộ181 ảnh gốc và ảnh chiếc đã được duyệt; không lấy máy trong mockup làm chứng cứ tồn hoặc tình trạng.

## 4. Trang chủ / header
Thanh thông tin Burgundy mảnh; chỉ hiển thị thông tin đúng, đã được công bố. Khi chưa đủ điều kiện, dùng hướng dẫn tư vấn không hứa bảo hành/miễn phí đang hiệu lực.
Header nền sáng: CT01, tìm kiếm, điều hướng không trùng. Chỉ danh mục thực sự kinh doanh; iPhone/thu cũ/chính sách/liên hệ/tra cứu hữu ích. Không thêm iPad/Mac/Watch/AirPods từ concept.
Hero nền Ivory, ảnh iPhone lớn, chữ ít, CTA Burgundy. Mobile không đẩy sản phẩm và hành động xuống quá sâu. Nội dung headline phải có căn cứ, không copy khẩu hiệu giá/ưu đãi trong ảnh.
Dải giá trị/khối thu cũ–bảo hành–chăm sóc giữ bố cục, nhưng chỉ công bố cam kết đã đủ gate. Không dùng chân dung minh họa như nhân viên thật.

## 5. Danh mục / product card
Desktop có sidebar lọc; mobile drawer rõ nút mở/đóng, focus trap/Escape/return focus và thông báo số kết quả. Điều kiện vật lý tìm kiếm/lọc phải khớp cùng một chiếc READY còn hiệu lực (A09).
Thẻ đồng đều về tỷ lệ ảnh, vị trí tên/tình trạng/giá/CTA. Tối đa nội dung giúp chọn máy, không giả đánh giá, bán chạy, giảm giá, số lượng, pin hoặc nguồn.
Phân biệt niêm yết mẫu với chiếc thực tế. Giá hết hạn chuyển thông báo rõ, không gia hạn để chụp đẹp. Không đủ căn cứ mua thì CTA tư vấn, vẫn giữ chức năng mua đầy đủ trong mã.

## 6. Chi tiết mobile
Tên máy, ảnh, giá/trạng thái, tình trạng đã xác minh và CTA dễ tiếp cận. Chọn mẫu/dung lượng/màu không tự chứng minh có chiếc. Ảnh thật và minh họa có nhãn.
Thanh mua/Zalo tôn trọng safe-area, có khoảng chừa nội dung; không che thông báo lỗi/QR. Không ép khách tạo tài khoản nếu capability hiện có đáp ứng.
Phụ kiện theo từng chiếc: máy trần là mặc định chủ shop chọn, không đưa hộp/cáp miễn phí từ ảnh vào giao dịch.

## 7. Trade-in, checkout và hậu mãi
Giữ Core/TradeIn/Checkout/Payments, revision và lịch sử đã được thử. UI không là nơi cấp quyền mua/giữ/thu tiền.
Giỏ hàng là ý định chọn, không quyền giữ hoặc tiền đã trả; hàng duy nhất phải xác nhận lại trong backend với lock/preview/hạn.
Hiển thị tổng tiền gồm phí được khách xác nhận, bản chất trả trước và snapshot chính sách. Không QR khi tổng còn UNKNOWN. Không mặc định mất cọc.
Chuẩn bị lịch/mang máy/chờ kiểm khác hoàn tất giao. Cash/bank sau kiểm phải đối soát thật trước PAID/handover; không đổi quy tắc tiền để khớp mockup.
Tra cứu dùng capability; không lộ dữ liệu chỉ với mã dễ đoán. Giữ A08 và nghĩa vụ tiền/vật lý khi đóng hỗ trợ; A16 còn mở.

## 8. Trạng thái và khả năng truy cập
Phải có loading, empty, error, unavailable, expired, unverified, pending reconciliation. Không đổi unknown/timeout thành success.
Nhãn tiếng Việt dễ hiểu, focus nhìn rõ, semantic controls, hỗ trợ bàn phím, reduced motion. Mục tiêu vùng bấm chính44×44 theo Master Prompt; không tự tuyên bố chứng nhận WCAG.
Kiểm tám độ rộng 360/390/412/768/1024/1366/1440/1920. Sidebar/drawer/CTA thích ứng không làm mất nội dung; không tràn ngang ngoài cuộn chủ đích.

## 9. Quy tắc typography cần thử sau
Inter chính đã chọn. Playfair Display chỉ thử ở hero/H1/section title, không dùng giá/form mặc định.
Bộ chuỗi tiếng Việt: “CHUNG TÍN APPLE”, “Rõ từng chiếc. Tín từng lời.”, “Thu cũ đổi mới”, “Bảo hành & hậu mãi”, “Nguyễn Thị Hương”, “Ắ Ằ Ẳ Ẵ Ặ Ấ Ầ Ẩ Ẫ Ậ Ế Ề Ể Ễ Ệ Ố Ồ Ổ Ỗ Ộ Ớ Ờ Ở Ỡ Ợ Ứ Ừ Ử Ữ Ự”.
E1 phải kiểm font thật, dấu tổ hợp, bold/italic, xuống dòng, font fallback và tải chậm; trình mẫu cho chủ shop trước chốt headline. Lượt này không có thử font hoặc font file bàn giao.

## 10. Không sao chép từ ảnh
Không nhập: bảo hành12 tháng, miễn phí toàn quốc, hỗ trợ24/7, trợ giá5 triệu, giá và giảm% minh họa, ảnh người như nhân viên thật, badge bán chạy không có dữ liệu, pin100% cho máy chưa xác minh, danh mục chưa kinh doanh.
Bảo hành6 tháng/đổi lỗi7 ngày/miễn phí<10km là lựa chọn có điều kiện trong hồ sơ, không được dùng ảnh để bỏ gate.
Ảnh gốc chứa các ví dụ này phải giữ riêng nội bộ; không đưa nguyên ảnh vào banner production.

## 11. Bảo toàn và nghiệm thu
Thay đổi phải nằm trong template/nguồn sinh trang/CSS/JS/Python, không chỉ ban-dang. Không đổi181 ảnh/187 tệp, giá/quy tắc/công thức để tạo bằng chứng.
Mỗi E1–E5 có checkpoint, test mới/hồi quy trong phạm vi, ảnh website thật 390/1440 tối thiểu; kiểm8độ rộng; CRC/hash/build tái lập.
Chỉ hoàn thành khi bằng chứng thực hiện; không lấy hash mockup hoặc tài liệu spec làm chứng nhận website.
