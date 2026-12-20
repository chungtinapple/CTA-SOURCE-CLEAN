# Kiểm dữ liệu công khai RC3-E2.1

Báo cáo máy đọc: `PUBLIC-DATA-AUDIT.json`.

Bản công khai chứa 235 tài nguyên. Kiểm allowlist build, đường dẫn/loại tệp, các chuỗi riêng tư đã xác định, tham chiếu HTML/CSS, ID trùng và inline handler. Không đưa integrations, tests, evidence, design, quan-ly, CSV nội bộ, bảng tính, backup, source map hoặc font binary vào ban-dang.

Ảnh Design Lock không được công khai toàn bộ; chỉ crop trang trí đã chỉ rõ provenance nằm trong assets/illustrations. Public và Web Preview không chứa hồ sơ chủ shop. Source ZIP có tài liệu nội bộ: không tải toàn bộ source lên hosting.

Các cờ leads, orders, payments, policiesApproved, liveAcceptance, COD, commercialActivation đều false. Endpoint/URL site vẫn trống theo cấu hình gốc. Không tự gia hạn giá. Công thức giá, tài khoản Techcombank và backend giữ nguyên byte.

`script-src` không có unsafe-inline; không có thuộc tính onerror/onclick còn trong HTML phát hành. Style policy được giữ nguyên, không nhầm việc style-src vốn cho inline với nới script-src.

Đây là kiểm tra có phạm vi cộng các suite an toàn kế thừa, không chứng minh tuyệt đối mọi đường rò rỉ dữ liệu. Không nghiệm thu quyền Google, HTTPS/CORS/CSP hosting, CDN hoặc live data.
