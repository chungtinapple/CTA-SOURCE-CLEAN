# A19 — bản dựng công khai không phụ thuộc thứ tự duyệt tệp

Phiên bản sửa: `2.0.0-rc.3.e2.1`. Ngày kiểm tra hồ sơ: 06/12/2026. Đây là kết quả cục bộ, không phải nghiệm thu Cloudflare.

## Nguyên nhân
`tools/security-finalize.py` dùng biến `event_count` chung cho mọi HTML, nhưng trước đây duyệt `root.rglob('*.html')` không sắp xếp. Nếu thứ tự các trang đổi, ID `data-ct-error` và tệp script được gắn vào mỗi trang đổi. Nội dung HTML đổi kéo theo BUILD-MANIFEST đổi. Không phải mất handler hoặc lỗi Ledger.

## Bằng chứng trước sửa
- Đối chiếu ZIP E2 gốc, SHA-256 `05657644194037312ac43f9c7fc3862f75b94fcfc7225347c197e6f2120edb1d`.
- Trong filesystem môi trường này, chỉ đảo thứ tự tạo tệp không làm rglob thay đổi; bản dựng nguyên trạng khớp 232/232. Không trình bày phép thử đó là đã tái hiện lỗi.
- Harness cung cấp hai thứ tự rglob hợp lệ, chạy code finalizer gốc không sửa, đã tái hiện hai HTML khác nhau. Bản dựng đầy đủ qua page generator và transactional packager gốc, với hook chỉ ở subprocess finalizer, tái hiện đúng ba tệp: `index.html`, `iphone.html`, `BUILD-MANIFEST.json`; 229/232 tệp còn lại khớp.
- Thử nghiệm sitecustomize trước đó không tạo khác biệt trên môi trường này; được lưu như một lượt không tái hiện, không tính là bằng chứng dương tính. Bằng chứng có giá trị là `evidence/rc3e21/a19/before/full-packager/A19-FULL-PACKAGER-BEFORE.json` cùng log và HTML/manifest trước sửa.

Script tái hiện độc lập: `evidence/rc3e21/a19/before/full_order_probe.py ORIGINAL_SOURCE.zip OUTPUT_DIR`. Harness không sửa bất kỳ file production nào của ZIP nguồn. Nó chủ động cung cấp ascending/reverse cho API duyệt tệp, không tuyên bố filesystem thật đã tự chọn hai thứ tự đó.

## Bản vá
Duyệt `sorted(root.rglob('*.html'), key=lambda p: p.relative_to(root).as_posix())`. Định danh ổn định theo đường dẫn tương đối POSIX, không theo tên thư mục giải nén. Chỉ thêm sắp xếp và chú thích; không bỏ handler, không thêm `unsafe-inline` vào `script-src`, không thay parser hay cách xử lý lỗi ảnh.

## Kiểm tra sau sửa
`tests/a19-build.py` có tám ID. Hai cây nguồn độc lập được tạo theo thứ tự tệp tăng/giảm, rồi thực hiện `python tools/dung-trang.py` và `python tools/build-rc2.py`. So sánh TẤT CẢ 235 tài nguyên, bao gồm BUILD-MANIFEST, không ngoại lệ. Đồng thời ép hai thứ tự duyệt đối nghịch, kiểm manifest, bốn handler và liên kết từng trang, CSP, dựng lặp và đối chiếu bản công khai hiện hành.

Ca UI E2.1 kích hoạt sự kiện lỗi trên ảnh thực của trang để kiểm listener không mất. Listener capture chung và listener externalized riêng cùng hoạt động như nguồn cũ; không bỏ một listener để làm số đếm đẹp.

Kết quả cuối nằm trong `REGRESSION-TEST-RESULTS.json`, không dùng lượt kiểm tra checkpoint A19 trước tinh chỉnh làm bằng chứng cho toàn bộ E2.1. Kiểm dựng lại từ ZIP cuối còn được ghi trong CT-RC3-E2.1-VERIFY.json bên ngoài gói để tránh tự tham chiếu hash.
