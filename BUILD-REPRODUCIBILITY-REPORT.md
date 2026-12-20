# Tái tạo Public Build RC3-E2.1

Hai cây nguồn tạo độc lập theo thứ tự tăng/giảm đã chạy page generator và build. Kết quả cuối của suite a19-build phải có 8 PASS và 235/235 tệp khớp, gồm BUILD-MANIFEST. Không loại bỏ metadata để làm equality đạt. Chi tiết máy đọc nằm ở evidence/rc3e21/a19/current/RESULTS.json và bản report được chốt hash trong REGRESSION-TEST-RESULTS.json.

Lệnh chuẩn: `python tools/dung-trang.py` rồi `python tools/build-rc2.py`. Không cần npm, Node server, Docker hoặc build tại hosting để sử dụng Public Build. Node/Chromium chỉ là công cụ phát triển/kiểm thử.

Sau đóng gói, một bản giải nén Source ZIP độc lập được dựng lại và so mọi hash với Public/Web Preview; kết quả này ghi trong CT-RC3-E2.1-VERIFY.json ngoài gói. Nếu chưa có kết quả ở báo cáo ngoài, không coi đoạn mô tả này là bằng chứng tự chứng nhận.
