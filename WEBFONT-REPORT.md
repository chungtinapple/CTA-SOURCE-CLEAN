# WEBFONT-REPORT — RC3-E FINAL POLISHED

**Trạng thái:** PARTIAL / PENDING OWNER AND BINARY-INTEGRATION VERIFICATION.

- `assets/typography.css` vẫn dùng `Inter` với system-ui fallback cho UI và `CT Editorial`/Georgia/Times cho tiêu đề; giữ logo vector. Không có WOFF2 được tự nhận là đã tải hoặc đang hoạt động.
- Kiểm tra hồ sơ giấy phép: **Inter** và **Playfair Display** được phát hành theo SIL Open Font License 1.1; riêng Playfair Display có phạm vi ký tự Vietnamese trong thông tin Google Fonts. Tham khảo chính thức: `https://github.com/rsms/inter`, `https://github.com/google/fonts/blob/main/ofl/playfairdisplay/OFL.txt`, `https://github.com/google/fonts/blob/main/ofl/playfairdisplay/upstream_info.md`.
- Công cụ `tools/install-webfonts.py` có sẵn để kiểm tra định dạng WOFF2, tệp OFL, hash và cài đặt cục bộ sau khi có nguồn được phép phân phối. Không tải hoặc mua dịch vụ/font thay chủ shop.
- Do chưa tích hợp tài nguyên WOFF2 vào Public Build, không tuyên bố có self-hosted font, `document.fonts` webface đã tải, đủ glyph tiếng Việt hay chưa có layout shift.
- Không thêm yêu cầu mạng bên thứ ba (Google Fonts CDN) hoặc thay CSP để bù cho phần còn thiếu.

**Điều kiện để đóng:** Chọn file WOFF2 và OFL rõ nguồn, xác nhận quyền phân phối, kiểm tra glyph dấu Việt và trọng lượng bằng Chromium/Safari, kiểm `font-display`, FOUT/CLS, rồi duyệt thẩm mỹ. Không đưa font binary vào các tệp bàn giao lần này.
