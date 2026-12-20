# A17 — tiền thực nhận và điều kiện phân bổ

Bản A17/log 39 ca của phiên gián đoạn: NOT RECOVERED. Tiếp tục từ BI03 đúng hash; không viết lại BI01–BI03. Probe phục dựng `tests/probe-a17-recovered.cjs` tái hiện cả tiền mặt và ngân hàng: POLICY_SNAPSHOT_INVALID, 0 receipt.

Tiền mặt bị chặn tại biVerifyContract_; ngân hàng bị chặn khi dựng publicOrder_ trước WAL. Sửa tách contract integrity khỏi projection tài chính. Receipt có quyền, số tiền, xác nhận chứng từ và reference vẫn được ghi qua WAL/lock hiện có; hợp đồng sai => REVIEW, eligibleAmount=0, CASE mở. Không sửa snapshot, không PAID hoặc bàn giao, không mở lại đơn hết hạn.

Read `order.get` vẫn từ chối điều khoản hỏng; `payment.history.get` xác thực capability của đơn cung cấp tình trạng tiền không QR/ghi chú nội bộ, không đưa điều khoản hỏng thành chính sách hợp lệ. Portal fallback chỉ khi POLICY_SNAPSHOT_INVALID. Chủ shop dùng ledger.preview, payment.resolve hoặc refund.confirm. Phân bổ có guard hợp đồng; hoàn tiền có bằng chứng được lưu nhưng không sửa điều khoản.

Validation WAL không cho gỡ snapshot còn tồn tại; cho bảo toàn snapshot đã thiếu từ trước khi ghi tài chính, không hợp thức hóa. Tăng eligibleAmount vẫn xác minh hợp đồng, kể cả recovery. Cấu trúc ledger được giữ nguyên, không tạo ledger song song.

48 ca route/state/replay/quyền/lỗi ghi và 8 ca worker đồng thời chạy bằng mã thực + mô hình GAS cục bộ. Không phải 39 ca lịch sử đã khôi phục; không phải nghiệm thu Google/bank. BI01 28 ca được giữ nguyên assertion.
