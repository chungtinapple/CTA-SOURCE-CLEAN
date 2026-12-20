# RC3-D1 — Audit 8 remediation

**2.0.0-rc.3.d1 / AI-PRO-INDEPENDENT / LOCAL_PASS**. Không phải FINAL, không nghiệm thu thương mại.

## A14 — media capacity recovery

Đã tái hiện probe gốc ở hai điểm gián đoạn: nguồn RC3-D lưu 13 ảnh/13 Drive files. Nguyên nhân là nhánh retry PLANNED bỏ điều kiện kiểm giới hạn vốn chỉ chạy khi tạo intent mới.

Bản sửa tính cả intent PLANNED/CANCEL_PENDING chưa commit là chỗ giữ, trong cùng khóa. Kiểm trước tạo file và trước journal commit; journal recovery kiểm kế hoạch không vượt 12 hoặc làm mất ảnh hiện có. Filename/hash xác định, retry cùng key không tạo thao tác mới. Probe sau sửa và kiểm bất biến: 11 upload khác được lưu + 1 pending; retry thành 12 ảnh/12 file, không có ảnh thứ 13.

Cung cấp thao tác chủ shop hủy upload dở, lý do bắt buộc, key/payload bất biến, có intent hủy và journal. Chỉ tệp riêng tư đúng hash không được ảnh nào sử dụng mới vào thùng rác, không xóa vĩnh viễn/không xóa ảnh đã duyệt. Tệp cũ quá số lượng không được tự xử lý âm thầm. Đọc hướng dẫn cho dữ liệu legacy.

## A15 — owner workflow survives full customer history

Probe gốc nguồn cũ: 30 tin, owner bị SUPPORT_HISTORY_LIMIT, hồ sơ REQUESTED. Nguồn mới: CLOSED, revision32; 30 tin cũ giữ nguyên, tin đóng mới ở nhật ký append-only. Dòng thời gian có tổng32 mục gồm sự kiện tạo hồ sơ.

Giữ giới hạn chống spam và rate limit khách. Lịch sử lớn không nhét liên tục vào một ô hoặc journal; phân trang tối đa20 và cursor gắn revision/hồ sơ. Giữ bằng chứng, không ghi đè; archive không bỏ các tin overflow; backup/privacy phạm vi đã cập nhật. Owner vẫn không được đóng nghĩa vụ vật lý hoặc tài chính bằng trao đổi thường.

## Lỗi liên quan được phát hiện bằng trình duyệt

Form status trùng ID với toast status khiến trạng thái chủ shop chọn không được serialize. Đã tái hiện riêng, tách ID, scope đọc trường theo đúng form; thử thực tế owner chọn CLOSED -> backend CLOSED. Nút phân trang ẩn bị CSS ghi đè cũng được sửa; test lỗi trước và sau lưu trong evidence.

## Kết quả thực thi

- Nền giữ nguyên: 2.269/2.269 (2.261 nguồn + 8 từ Public Build giải nén độc lập).
- A14: 45/45; A15:57/57; worker đồng thời:15/15; Admin/Portal tại tám độ rộng:127/127.
- Tổng 2513/2513; không tính probe, kiểm CRC/hash/static hoặc lần chạy lại. Không phải số hành trình độc lập.
- 49 suite nền giữ nguyên ID theo thứ tự; không thay assertion/fixture nghiệp vụ cũ. Runner được mở rộng và fixture QR giả do test sinh lại như trước.
- Probe A05–A15/F18–F21 chạy lại. A13 nguyên bản vẫn exit1 vì fixture đòi approve nhưng backend từ chối TRADE_NOT_ELIGIBLE đúng; ghi SAFE_REJECTION_OBSERVED, không giả exit0.
- Nguồn thử fingerprint `b7e28c116565544ec7217730e9869ee3373c6aa6bdf63e514dbf1942f22156dd`; danh sách hash báo cáo trong TEST-RESULTS.json.

## Cập nhật và giới hạn

Đọc `docs/RC3-D1-AUDIT8.md`. Không cần thêm tab cho D1. Chỉ `ban-dang/` dành hosting; source/tests không công khai.

187 tệp dữ liệu/CSV/ảnh và hai công thức giữ byte; thông tin tài khoản/liên hệ không đổi. Tất cả cờ thật tắt. Không gọi dịch vụ sản xuất. Google/Drive/Cloudflare/HTTPS/CORS/CSP/Zalo/ngân hàng/thiết bị vật lý chưa nghiệm thu. Phân trang giới hạn phản hồi, không cam kết quota vô hạn; history overflow vẫn cần quét bảng.

Dừng và chờ tải RC3-D1, sau đó mới BUSINESS PROFILE & BRAND PROPOSAL. Không phát triển logo/chính sách/RC3-E trong lượt này.
