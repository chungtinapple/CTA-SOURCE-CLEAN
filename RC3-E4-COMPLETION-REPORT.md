# RC3-E4 — Completion report / AI-PRO-INDEPENDENT

- Version: `2.0.0-rc.3.e4`. Source fingerprint: `9fc3be40479c3f654d90f68338307d6570d3757188409e62eecf11ce850c9686`.
- Status: `LOCAL_PASS_OWNER_DESIGN_AND_LIVE_ACCEPTANCE_PENDING`; chưa nghiệm thu live/owner design. Commercial flags và `liveVerified` đều `false`.
- Khởi đầu: checkpoint `CT-RC3-E3.1-CHECKPOINT.zip`, kế thừa E3 hợp lệ; không dựng lại website.
- E4: 11 trang khách hàng (tra đơn, bảo hành, tra bảo hành, đổi trả, hỗ trợ, FAQ, giao nhận, thu cũ đổi mới, dữ liệu, giới thiệu, chính sách). Trang hiện hữu giữ đường dẫn hợp lệ; giao diện sáng theo CT Premium Commerce.
- Portal là nguồn sự thật cho mã hồ sơ, capability, trạng thái đơn/hậu mãi; trang công khai không thu mã bí mật, không hiển thị timeline hoặc refund giả. `integrations/` không bị sửa.
- Giao dịch nhiều chiếc chưa được phê duyệt và không được tự bổ sung. Các hướng dẫn đổi trả không tương đương máy đã nhận, tiền đã hoàn hoặc giải phóng tồn kho.
- Bảo hành sáu tháng, đổi lỗi bảy ngày, giao miễn phí theo bán kính và thu cũ là định hướng phụ thuộc phê duyệt/khả năng, không công bố như cam kết vô điều kiện; policy snapshot theo chiếc được giữ nguyên.

## Regression — cùng fingerprint nguồn

- Baseline kết quả: **2.980/2.980 PASS; BI04 118/118 PASS riêng**.
- Full runner: `evidence/rc3e21/rc3e4-fresh-final/REGRESSION-TEST-RESULTS.json` với trạng thái `LOCAL_PASS_OWNER_REVIEW_PENDING`; chính `{'PASS': 2980, 'FAIL': 0, 'SKIP': 0, 'NOT_RUN': 0}`, BI04 bổ sung `{'PASS': 118, 'FAIL': 0, 'SKIP': 0, 'NOT_RUN': 0}`.
- Browser E4: **97/97 PASS**, ảnh chụp thực tế Chromium `evidence/rc3e4/local/screens/`; 11 trang, breakpoints 320/390/1440, trạng thái cổng đang tắt và fixture cổng bật.
- A20 22/22, E3 48/48 và E2.2 52/52 được chạy lại vào `evidence/rc3e4/targeted-fresh/`, không ghi đè file kết quả lịch sử. Bản thử điều hướng HTTP thật A20 có 1 NOT_RUN do sandbox chặn `page.goto(localhost)` trước khi chạy ứng dụng; không coi lượt đó là PASS. Kết quả A20 gốc vẫn nằm tại `A20-FIX-REPORT.md`.
- Bất biến: **187/187** tệp được bảo vệ; **181** ảnh nguồn; **22/22** backend; design lock giữ SHA chuẩn.
- Static checker: PASS; hai lượt public build giống từng hash (**247** tài nguyên được đối chiếu).

## Giới hạn / nghiệm thu chưa hoàn tất

1. Chưa cấu hình domain, Google Apps Script production, Cloudflare HTTPS/CORS/CSP, tài khoản và quota Sheets/Drive.
2. Chưa kiểm chứng đơn hàng thật, quyền truy cập chéo trên backend live, bảo hành, đổi trả, nhận máy vật lý, tiền ngân hàng hoặc hoàn tiền.
3. Chưa chạy thiết bị iOS/Safari thật, Windows thật hoặc phê duyệt thẩm mỹ E4 của chủ shop.
4. Chưa có ảnh hero HD hợp lệ hoặc WOFF2 Playfair đã thẩm định giấy phép; xử lý tại E5 nếu có nguồn.
5. Chính sách và điều kiện pháp lý, vốn, giao hàng, nguồn hàng vẫn chờ owner approval và Live Acceptance.

Không triển khai production, không kích hoạt thương mại, không bắt đầu RC4 hoặc E5 trong lượt này. File chứng cứ định danh trạng thái thực: `REGRESSION-TEST-RESULTS.json` và `CT-RC3-E4-VERIFY.json` bên ngoài ZIP.
