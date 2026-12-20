> **Bản hiện hành:** 2.0.0-rc.3.d.business.3. Đọc BUSINESS-INTEGRATION-REPORT.md, RECOVERY-STATE.md và TEST-RESULTS.json ở root trước. Các hướng dẫn dưới đây giữ lịch sử; không lấy kết quả RC3-D1 làm chứng nhận bản mới.

> **Mốc hiện hành: 2.0.0-rc.3.d — AI-PRO-INDEPENDENT.** Đọc `RECOVERY-STATE.md`, `RELEASE-NOTES-RC3-D.md`, `docs/RC3-D-OPERATIONS.md` và checklist duy nhất `docs/RELEASE-GATE.md` trước. Các PDF/báo cáo phiên bản trước trong gói là lịch sử, không phải nghiệm thu RC3-D. Không bật giao dịch thật.

# CHUNG TÍN APPLE — checkpoint RC3-C

**2.0.0-rc.3.c · AI-PRO-INDEPENDENT · không phải FINAL · chưa bật giao dịch thật.**

Đọc `RELEASE-NOTES-RC3-C.md`, `RECOVERY-STATE.md`, `TASK-STATUS.json` và `TEST-RESULTS.json` ở gốc. Hướng dẫn hiện hành cho phiên này: **docs/RC3-C-TRADE-IN.md**. Phải cài đủ `integrations/TradeIn.gs` cùng các module hiện có.

Nguồn tiếp tục duy nhất là CT-RC3-B.zip được chấp nhận, không trộn nhánh. Bản sửa A10 bắt buộc xác nhận preview cho đơn mới; replay hồ sơ cũ vẫn được bảo vệ. Bản sửa A11 trừ độ trễ mạng. Editor thu cũ đã hỗ trợ toàn bộ lựa chọn và lịch sử báo giá, không còn giới hạn chỉ sửa liên hệ.

Chỉ đăng **ban-dang/** lên Cloudflare Pages. Không đăng cả nguồn. Giá, CSV, quy tắc và ảnh gốc được giữ nguyên; không tự gia hạn giá theo ngày bàn giao. Website mặc định tư vấn; Google/Cloudflare/ngân hàng thật chưa nghiệm thu.

```sh
python tools/kiem-tra.py
python tools/dung-trang.py
python tools/dong-goi.py
python tests/run-release.py all --timeout 240
python tools/checkpoint.py --output ../checkpoint.zip
```

Python dùng cho cập nhật; Node/Playwright chỉ phục vụ kiểm thử. Không npm server, VPS, Docker hoặc build trên hosting. Các PDF/README/báo cáo RC cũ là tài liệu lịch sử, không phải kết quả hiện hành. README trước lượt này được giữ tại `docs/history/README-BEFORE-RC3-C.md`. Hướng dẫn cài đặt nền vẫn nằm trong docs nhưng phần mới phải đối chiếu tài liệu RC3-C.

Dừng tại RC3-C; chưa bắt đầu RC3-D, RC3-E, RC.4 hoặc FINAL.
