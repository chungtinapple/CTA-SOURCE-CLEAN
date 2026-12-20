# Sao lưu và phục hồi
## Nguồn website / giá
`python tools/sao-luu.py` tạo SNAP ZIP có SHA-256 từng tệp. Snapshot trước áp dụng giá dùng CSV dựng từ JSON ĐÃ ÁP DỤNG, tránh lưu CSV vừa sửa sai làm bản phục hồi. Dự phòng cứu trạng thái hiện tại được tạo trước restore.
`python tools/cap-nhat-gia.py khoi-phuc --ban "quan-ly/sao-luu/TEN_SNAP.zip"` kiểm CRC, danh sách đường dẫn và hash trước ghi; gõ DONG Y sau xem tên phiên bản. Khôi phục cùng bộ CSV, JSON, HTML, cấu hình, trang máy và sitemap. Không tự thay ban-dang hoặc Google nghiệp vụ.
Chạy dung-trang.py → kiểm-tra.py → dong-goi.py. Kiểm tuổi giá: bản sao cũ hết hạn vẫn hết hạn, không tự gia hạn. Khi giá còn hợp lệ/được chủ shop xác nhận lại, nạp backend-bundle, kích hoạt đúng version rồi đăng bản công khai. Phiên bản frontend/backend lệch sẽ chặn giao dịch.
Xuất bản staging giữ bản trước khi kiểm đầu vào thất bại; đổi thư mục ban-dang bằng rename. Nếu hệ điều hành ngắt lúc chép các tệp nguồn, khôi phục SNAP và kiểm lại. Không quảng cáo mọi ghi tệp nguồn là giao dịch nguyên tử.

## Sheet nghiệp vụ
Tạo thư mục Drive riêng, không chia sẻ công khai; đặt ID thư mục vào Script Properties CT_BACKUP_FOLDER_ID. Sidebar Sao lưu Sheet tạo bản sao có ngày. Chức năng này chưa thử trên Google thật. Luôn kiểm quyền bản sao và mở đọc một hồ sơ thử.
Phục hồi: tắt nghiệp vụ ở backend hiện hành; giữ nguyên workbook đang vận hành làm bằng chứng; mở bản sao vào workbook riêng; đối chiếu đơn, thanh toán và nhật ký phát sinh SAU thời điểm backup. Không dùng restore giá để đè dữ liệu này. Bổ sung các giao dịch còn thiếu có kiểm chứng bởi chủ shop, kiểm tra Health và đối soát ngân hàng. Chưa có công cụ tự động merge hoặc replay giữa hai workbook.
Kiểm mã Apps Script trong bản sao, cài lại từ source khi cần, chạy setup_ để liên kết ID workbook mới, triển khai URL mới và test ẩn danh. Chỉ đổi website sang URL mới khi đã nghiệm thu. Dừng deployment cũ hoặc để mọi cờ tắt. Chưa có test restore Google thật trong bộ bàn giao; đây là bước bắt buộc chủ shop diễn tập.
