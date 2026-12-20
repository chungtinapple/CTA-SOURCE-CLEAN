# Nút chọn màu bị lặp — khắc phục trong E2.1

Kiểm tra screenshot thực tế phát hiện 12 nút màu cho 6 giá trị. Probe trước sửa tại evidence/rc3e21/filter-chip-fix/before.json xác nhận select gốc có hai option cùng value cho mỗi màu; lớp nút chọn nhanh mới đã phản chiếu cả hai. Không phải hai chiếc khác nhau hoặc số lượng tồn kho.

Đã khử trùng exact value trong lớp projection premium.js, giữ nguyên select, option, CTCatalog, dữ liệu nguồn và URL. Không hợp nhất giá trị khác nhau theo nhãn gần giống; không tạo alias. Thêm một ca UI kiểm sáu nút riêng, 12 option gốc vẫn nguyên và state ALL; các ca click/toggle/URL/clear tiếp tục kiểm hành vi.

Lượt final-e21-2 đã bị thay thế để sửa trước nghiệm thu, giữ mọi log đã chạy; không tính lượt đó làm kết quả bản cuối. Chạy lại toàn bộ trên nguồn cuối ở final-e21-3.
