# BUSINESS INTEGRATION — BI05/A18

Bản kỹ thuật `2.0.0-rc.3.d.business.3`, nhánh AI-PRO-INDEPENDENT. Nguồn tiếp tục là CT-BI05-REGRESSION-PRESERVED, không xây dựng lại TECH-FIX. A17 và BI04 dùng đối chiếu, không chép đè toàn bộ lên BI05.

## Kết quả phạm vi lần này
- A18 khôi phục API tra cứu giao dịch Admin và alias capability khách; không thay sổ tiền. 25 ca backend cùng UI thực kiểm tra exact reference/IDs, REVIEW, refund, recovery, quyền và read-only.
- Giữ cả hai protocol thu cũ, lịch sử/snapshot bảo hành, tháng lịch Việt Nam, trả hàng và quyền kho. 118 ca BI04 nguyên ID được phục hồi chạy riêng; khác biệt assertion công khai trong CHECKPOINT-RECONCILIATION-REPORT.
- Cơ chế actual receipt REVIEW A17, A16 đóng support, post-refund inventory, F18–F21, checkout/consent/journal được kiểm lại bằng suite hiện hành trên cùng source.
- 2.866 ca chính và118 supplemental PASS; baseline 2.570 ID được đối chiếu từng ID. 656 ca kiểm toán người dùng cung cấp không được cộng vào kết quả lượt này.
- Giữ187 tệp/181 image assets, công thức, dữ liệu giá và nhận tiền; Design Lock và28 tiêu chí cùng12 yêu cầu dài hạn được giữ nguyên. Giá không được tự gia hạn.

## Điểm an toàn
Không PAID giả; không coi REVIEW là đủ tiền; không QR hợp đồng sai; actual money không mất do snapshot; lookup không allocate/resolve/refund; refund thực không bị mất vì máy chưa đủ READY. Vốn giữ dấu, phí thiếu không thành0, khách chuyển trước không thành vốn tự do. Các cờ thật tắt cả cấu hình sản xuất/backend mặc định; fixture chỉ dùng môi trường test.

## Cách dùng gói
FULL SOURCE chứa backend, công cụ, test và hồ sơ riêng tư: không đưa lên Cloudflare. PUBLIC chỉ ban-dang. WEB-PREVIEW có START-WEB.cmd và server127.0.0.1; không tự cài phần mềm hoặc gọi giao dịch production. Backend thực còn cần thiết lập và nghiệm thu riêng.

## Điều kiện chuyển tiếp
Sẵn sàng để chủ shop kiểm toán cục bộ RC3-E, không phải quyền mở bán. Đọc REMAINING-ISSUES, COMMERCIAL-READINESS-CHECKLIST và RC3-E-HANDOFF. Không RC3-E/RC4 trong lượt này.

Fingerprint: `d9a2c1971e59fd44706687952807aeb20a264db757dacb2e939b015709af9d59`.
