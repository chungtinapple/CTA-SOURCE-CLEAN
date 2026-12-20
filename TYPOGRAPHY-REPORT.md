# Typography RC3-E2.1

**Trạng thái: tinh chỉnh bố cục đã thực hiện; font web đồng nhất đa thiết bị CHƯA HOÀN TẤT. Font tiêu đề chờ chủ shop nghiệm thu.**

## Nguồn được kiểm tra ngày 06/12/2026

- Inter — nhà phát hành: https://rsms.me/inter/ ; giấy phép https://raw.githubusercontent.com/rsms/inter/master/LICENSE.txt . SIL Open Font License 1.1 cho phép dùng và phân phối theo điều kiện, trong đó giữ thông báo bản quyền/giấy phép; không bán riêng font.
- Playfair Display — giấy phép: https://raw.githubusercontent.com/google/fonts/main/ofl/playfairdisplay/OFL.txt ; metadata https://raw.githubusercontent.com/google/fonts/main/ofl/playfairdisplay/METADATA.pb . Có subset Vietnamese, kiểu thường và nghiêng, weight 400–900; tên dành riêng Playfair Display cần được tôn trọng khi sửa font.
- Đặc tả CSS Fonts: https://www.w3.org/TR/css-fonts-4/ — font-display và các override metric. Bản tiêu chuẩn được đọc là Working Draft, không coi mọi tính năng đã nghiệm thu trên mọi trình duyệt.

## Kết quả thực tế

Inter Regular cài sẵn trong môi trường có đủ 111 codepoint kiểm tra (chữ tiếng Việt, dấu kết hợp, ký hiệu đồng). Đây không phải xác minh mọi phép shaping hoặc mọi bản Inter khác. Không sao chép hoặc đóng gói tệp font trong các ZIP bàn giao.

Tải tài nguyên font ngoài thất bại do DNS/download của môi trường. Không có binary Playfair để kiểm, chưa đo được dung lượng WOFF2 chính thức. Không bịa kích thước hoặc hiển thị mẫu fallback rồi gọi là Playfair.

`design/TYPOGRAPHY-OPTIONS.html` và ảnh render trình A (serif fallback hiện hành) / B (Inter sans cục bộ). C — Playfair chỉ được ghi là chờ tài nguyên, chưa chốt. Tất cả ảnh website bàn giao dùng đúng CSS/font có thể chạy của bản hiện tại, không thay ngầm font chỉ để chụp đẹp.

## Chuẩn bị same-origin khi có tài nguyên hợp lệ

Công cụ tùy chọn `tools/install-webfonts.py` nhận WOFF2 từ máy chủ shop và văn bản giấy phép, mặc định chỉ xem trước. Không tự tải, mua, triển khai hoặc bật tính năng. Tham số `--apply` ghi vào `assets/typefaces` và cập nhật `assets/typography.css`; sau đó cần build và kiểm lại trên bản sao. Cần Inter variable đúng trục weight; Playfair phải có cả thường và nghiêng. Kiểm header WOFF2 không thay thế xác minh tác giả/giấy phép, tên font, glyph và shaping.

Ví dụ dùng trên bản sao sau khi có file hợp lệ:

```text
python tools/install-webfonts.py --inter PATH_TO_INTER_VARIABLE.woff2 --inter-license PATH_TO_INTER_OFL.txt
```

Thêm `--playfair`, `--playfair-italic`, `--playfair-license` để thử tiêu đề; chỉ thêm `--apply` khi đã kiểm giấy phép và đồng ý thử trên bản sao. Công cụ không thay chữ vector logo hoặc quyết định phê duyệt.

## CSP, fallback và layout shift

Bản mặc định không có URL font ngoài, không có file font thiếu bị gọi 404; `script-src` vẫn không cho unsafe-inline. Font nội bộ khi được cài dùng origin của website, không cần mở domain font khác. `font-display:swap` trong công cụ cài là phương án thử, không cam kết CLS=0. Cần đo trước/sau tải chậm và offline trên thiết bị thật. Bản chưa cài font dùng Inter local, system sans và Georgia/serif; sự nhất quán hình dạng giữa các hệ điều hành còn là giới hạn. Không tuyên bố đã đạt typography đồng nhất trên mọi thiết bị.
