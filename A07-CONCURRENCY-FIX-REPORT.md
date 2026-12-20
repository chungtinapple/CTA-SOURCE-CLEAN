# A07 — fixture concurrency stabilized locally

Probe gốc xác nhận thứ tự refund trước -> PREVIEW_REQUIRED; order trước -> UNAVAILABLE. Cả hai bảo toàn tiền và kho.
Giữ ID A07-RACE-refund-vs-new-reservation, không xóa assertion: yêu cầu thiếu preview bắt buộc INVALID với đúng một trong hai mã, không được SAVED. Kiểm một đơn cũ, một refund, READY và không giữ trùng.
Tests/a07-deterministic.cjs dùng worker, SharedArrayBuffer và barrier Atomics; không dùng sleep. Hai thứ tự được điều phối chính xác và đồng thời thực mỗi loại 20 lượt (60 lượt không cộng thành 60 ca độc lập). Có preview hợp lệ sau giải phóng và ba race A16. 7/7 ca đạt.
Bộ 2.513 nền đạt (2.505 nguồn + 8 Public Build). Không nới checkout hay consent. Probe/tests gốc và diff lưu dưới evidence/business-integration/before.
