# An toàn RC.2


Public build chỉ dùng allowlist; script nội tuyến/handler tĩnh được tách trước khi băm manifest. CSP script-src không unsafe-inline; style-src còn cần unsafe-inline cho CSS động. Header thực tế của Cloudflare chưa được kiểm. Công cụ quét không phải chứng nhận không thể có bí mật.

Chủ sở hữu Google vẫn có thể sửa Sheet/mã; bảo vệ bảng không chống tài khoản chủ shop bị chiếm. Journal không biến Sheets thành cơ sở dữ liệu ACID. Phục hồi giả lập chưa mô tả mọi lỗi từng ô của Google. Rate limit không ngăn tuyệt đối lạm dụng quota.



Ẩn danh có quy trình xuyên journal và vô hiệu hóa backup quản lý; không cam kết xóa mọi bản sao ngoài hệ thống. Mail chỉ gửi mã hồ sơ, không nội dung khách. Ảnh Drive cần owner/private; hạn 1–90 ngày, tối đa 2 MiB và 6 ảnh. Không quét virus; không tải tài liệu tùy ý.

adminRpc kiểm ActiveUser owner + nonce, không dùng EffectiveUser làm quyền cho người gọi công khai. ScriptLock và journaling bao nghiệp vụ, trigger chỉ hỗ trợ. Mã ngân hàng chỉ từ Brand.gs; không nhận tài khoản tùy ý từ trình duyệt.
