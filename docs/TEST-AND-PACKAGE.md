# Kiểm thử và kiểm gói

Vận hành web chỉ cần Python 3 cho các lệnh xuất bản; không yêu cầu Node.js hoặc npm trên hosting.
Bộ test phát triển dùng Node.js 22+, Python, Playwright, Chromium, OpenCV và NumPy:

```sh
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python tests/run_all.py
```

Mặc định trình duyệt chạy content-mode và không gọi dịch vụ thật. Trong môi trường được phép, dùng `python tests/run_all.py --native` để yêu cầu điều hướng localhost thật. Nếu trình duyệt bị chính sách chặn hoặc thiếu môi trường, không xem là đã xác minh. Không sửa chính sách bảo mật để ép bài test đạt.

Các phép thử ghi giá và phục hồi dùng thư mục tạm; backend dùng mô hình Sheet giả. Số liệu tường minh ở evidence. Bộ QR dùng tài khoản chính thức nhưng đơn/số tiền thử; không chuyển tiền theo ảnh thử.

## Kiểm gói bàn giao

```sh
python tools/kiem-tra-goi.py CHUNG-TIN-APPLE-2.0-PUBLIC-BUILD.zip
python tools/kiem-tra-goi.py CHUNG-TIN-APPLE-2.0-FULL-SOURCE.zip
```

Công cụ kiểm đường dẫn, CRC, tệp thừa/thiếu, hash từng tệp và giải nén thử vào nơi tạm. Chọn `--out THU_MUC_MOI` để giữ bản giải nén; thư mục phải chưa tồn tại. Đối chiếu SHA256SUMS.txt nhận cùng gói bằng `sha256sum` trên Linux hoặc `Get-FileHash` trên PowerShell. Manifest chỉ chứng minh nguyên vẹn so với bản được lập, không là chữ ký bảo mật hoặc nghiệm thu dịch vụ thật.

Sau khi chủ shop sửa nguồn, SOURCE-MANIFEST.json lịch sử không tự cập nhật. Không dùng manifest của bàn giao cũ để khẳng định nguồn đã sửa vẫn giống bản cũ. Công cụ dong-goi luôn dựng lại BUILD-MANIFEST cho bản công khai mới.
