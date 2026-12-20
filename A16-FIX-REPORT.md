# A16 — LOCAL FIX VERIFIED

Đã tái hiện probe gốc: support.reply chặn nhưng warranty.update lưu CLOSED dù refundDue=1.000.000 và needsResolution=true.
Sau sửa cả hai route từ chối SUPPORT_FINANCIAL_OBLIGATION_OPEN, hồ sơ REQUESTED/revision1 và sổ tiền không đổi.

Guard dùng refreshMoney_ + kiểm Ledger + INTENT chờ đối soát, dưới script lock; dùng lại ở support.reply, warranty.update và applyPlan_ (recovery). Trường needsResolution cũ không phải nguồn duy nhất.
PAYMENT qua legacy khi đã đủ điều kiện đóng còn cần revision; bảo toàn quy trình nhận/trả bảo hành và A08 cho RETURN chưa xác minh. Không tự chuyển ngân hàng, hoàn tiền hoặc xóa Ledger.

50/50 ca mới chạy trực tiếp trên Apps Script qua Sheets giả lập. Bao gồm CLOSED/RESOLVED/REJECTED, hoàn một phần, nhiều khoản, cờ lệch, pending verification, quyền/replay/revision và lỗi từng điểm ghi.
Giới hạn: PREPARED legacy/corrupt có plan đóng PAYMENT khi tiền còn mở bị chặn phục hồi để kiểm tra thủ công. Không tự xóa journal hoặc tự mở lại hồ sơ đã đóng. Đây là fail-closed, không phải sửa dữ liệu cũ tự động.
Google/Sheets thật NOT VERIFIED.
