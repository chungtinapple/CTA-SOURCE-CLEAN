# A21 — MOBILE HEADER CLIPPING: Báo cáo sửa và xác minh trung gian

**Nguồn:** CT-RC3-E-FINAL-SOURCE.zip; SHA-256 `1adf2776e1118f50bf62e0a41b984aa9b9b2a620d922f7260578da84d797d6df`.

## Tái hiện trước sửa

Chromium, HTML/CSS/JS Public Build thật, dùng `set_content` và tải assets cục bộ vì sandbox chặn điều hướng HTTP. Tại viewport 360/375/390px, `body.scrollWidth` lần lượt là **409/409/409px** trên cả `index.html` và `iphone.html`, trong khi `documentElement.scrollWidth` bằng viewport. Ô tìm kiếm và hành động Zalo vượt mép phải. Ở 320/414/430/768px không có tràn. File chi tiết: `evidence/rc3e_polished/a21/A21-BEFORE.json`; ảnh `before/index-*.png` và `before/iphone-*.png`.

## Nguyên nhân

Grid mobile 3 cột dạng `44px 1fr auto` vẫn chịu min-content của các liên kết Giỏ lựa chọn, Tra cứu và Zalo; nhóm hành động không đủ chiều ngang ở 360–390px. CSS `overflow-x:hidden` khiến `documentElement.scrollWidth` không phát hiện toàn bộ lỗi.

## Cách sửa

- Grid dùng `44px minmax(0,1fr) auto`, logo được co giãn có kiểm soát.
- Ba liên kết Giỏ / Tra cứu / Zalo có vùng chạm 44×44px, được giữ cả ở 320px; Giỏ có icon SVG, số lượng và accessible name.
- Ô tìm kiếm chiếm hàng thứ hai, ràng buộc min-width=0, width=100%, không che tràn bằng `overflow-x:hidden` mới.
- Sửa tệp `tools/mau/home-header.mau.html` và `assets/e5-accessibility.css`, dựng lại trang bằng `tools/dung-trang.py` và Public Build bằng `tools/build-rc2.py`.

## Kết quả sau sửa

- Kiểm tra HTML/CSS/JS thực tế trên `index.html`, `iphone.html` tại 320/360/375/390/414/430/768px: body và documentElement không còn tràn ngang.
- Kiểm tra bổ sung CSS layout 28 trang × 11 viewport 320–1920px = **308 PASS, 0 FAIL**. Trên lượt bổ sung này ảnh mạng và JS tắt, do vậy không được đại diện cho kiểm thử tương tác chức năng.
- Lượt chạy tất cả trang với JS/tài nguyên thật bị thời gian môi trường giới hạn: chỉ kết thúc qua viewport 390px (112 ca đầu hiển thị PASS trong log); không đủ để tuyên bố hoàn thành toàn bộ.
- Kiểm tra native same-origin A20 còn NOT RUN do sandbox chặn điều hướng localhost. Kiểm tra tương tác tập trung bằng Chromium với JavaScript thực ở 390px trên `index.html` và `iphone.html`: **12/12 PASS** (vùng bấm, hit-test, menu mở/đóng, focus, nhập tìm kiếm). Chỉ thử DOM click trong sandbox, chưa phải thử pointer/keyboard/Safari iPhone đầy đủ; không thực hiện điều hướng sang origin thật.

## Bất biến và điều kiện còn mở

Không sửa file backend, giá, dữ liệu sản phẩm, formula, ledger, QR, policy snapshot hoặc 181 ảnh nguồn. Không thay thiết kế desktop. Các kiểm thử hồi quy nghiệp vụ trên source *sau sửa* phải chạy mới trước khi phát hành FINAL POLISHED; kết quả 3.499 của E5 cũ chỉ là lịch sử.

**Trạng thái A21 hiện hành: A21_LOCAL_GEOMETRY_AND_FOCUSED_INTERACTION_PASS_NATIVE_ORIGIN_NOT_RUN.** Hồi quy tổng nguồn FINAL POLISHED vẫn phải hoàn tất; A21-FIX checkpoint trước đó có trạng thái cũ đúng tại thời điểm đóng gói.

**Fingerprint FINAL POLISHED có hồi quy mới:** `6dc1a92e87a5335df04946558bfc41405a67816422fe54f7dcdd1494a33333d6`.
