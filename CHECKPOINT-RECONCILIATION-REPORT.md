# BI04 → BI05: đối chiếu hành vi, không thay thế toàn bộ checkpoint

Nguồn làm việc: CT-BI05-REGRESSION-PRESERVED.zip. BI04 chỉ dùng làm nguồn đối chiếu và phục hồi chức năng bị mất. Không hạ cấp Payments, Ledger hoặc cơ chế review/refund của BI05.

## Các khác biệt đã xử lý

1. **A18**: phục hồi `business.payment.lookup`, module `IntegrationPayments.gs`, biểu mẫu Admin và alias capability `payment.history`. Read-only đối với bảng nghiệp vụ; không phân bổ, hoàn, sửa snapshot hoặc cấp QR. `payment.history.get` vẫn giữ nguyên hợp đồng hiện hành.
2. **Tiền nhận REVIEW**: giữ A17 của BI05. Nhánh tra cứu không gọi lại validation tạo đơn để che mất tiền đã ghi. Snapshot sai không được hợp thức hóa. Đơn công khai được phép trả bản an toàn khi revision/bản ghi bất biến lệch, các giá trị hợp đồng phải null và không có CTA/QR; sai nội dung/hash vẫn chuyển lịch sử tài chính capability.
3. **Thu cũ BI04**: phục hồi protocol authorization/review/receive/return và chuyển quyền sở hữu sau bàn giao. Có module compatibility riêng `IntegrationLegacyAftercare.gs`, không tạo sổ tiền thứ hai. Cấu hình legacy và cờ hiện hành phải cùng cho phép; không dùng legacy để vượt cờ tắt. Lead được liên kết đúng đơn; một quyền thu không được dùng lại. Khi hủy trong lúc giữ máy khách, không giải phóng chiếc đang bán trước khi trả lại máy khách thực tế.
4. **Thu cũ BI05**: giữ protocol assessment/prepare/apply hiện hành. Bổ sung kiểm một máy thu cũ không bị liên kết hai đơn, lead đã liên kết không sửa, kiểm hash báo giá khi áp dụng, không được bỏ khoản thu đã ràng buộc bằng requote.
5. **Bảo hành**: giữ snapshot của đúng đơn, fixedEnd lịch sử và trường hiện hành. Tính tháng lịch theo múi giờ Việt Nam, chặn ngày khách tự đặt. `2026-12-01T17:00:00Z` là ngày 02/12 tại Việt Nam; sáu tháng kết thúc 02/06/2027, không phải 01/06. Kẹp cuối tháng đúng năm nhuận. Không có phạm vi đủ điều kiện thì INFORMATION_ONLY, không quảng cáo 6 tháng đang có hiệu lực.
6. **Đổi trả/kho**: giữ snapshot toàn bộ điều khoản trả hàng, cập nhật bằng chứng kiểm lại khi chủ shop thật sự thực hiện restock. Giữ cơ chế BI05 ghi nhận hoàn tiền thực tế nhưng chặn giải phóng sai chiếc/không thuộc sở hữu/chưa kiểm.
7. **Portal UNKNOWN**: giá hợp đồng null/undefined không định dạng thành 0; tiền Ledger bằng 0 vẫn là 0. Không redesign.

## Đối chiếu từng ca

`evidence/reconciliation/CHECKPOINT-TEST-MAPPING.json` chứa toàn bộ 118 ID BI04: 59 A17, 8 A17 concurrency, 46 nghiệp vụ và 5 concurrency. Mỗi bản ghi có ID cũ/mới, suite, nguồn tiền điều kiện/helper, câu lệnh và assertion gốc, bất biến, thay đổi hợp lệ, trạng thái kiểm tra thành phần. Không kết luận hai case tương đương chỉ từ tên hoặc số lượng.

Cả bốn suite gốc được giữ tại `evidence/reconciliation/bi04-original/`. Bản chạy tương ứng là `tests/reconciled-bi04-*`. Các log/test output cũ và mới đều giữ. 118 ca này chạy riêng, báo kết quả supplemental, không cộng vào tổng chính để làm tăng số PASS vì có phủ trùng với suite BI05.

### Thay đổi assertion có căn cứ

- Bốn tình huống A17 (CASH/BANK × revision/record drift): BI04 yêu cầu order.get từ chối; BI05 có hợp đồng trả safe projection đã sửa. Thay bằng kiểm OK, POLICY_REVIEW_REQUIRED, payment disabled, total null và actual received=200000. Không cho phép lấy giá/QR sai. Các trường hợp fee/hash/missing/policy sai vẫn kiểm từ chối.
- Hai mã lỗi BI04 được đối chiếu sang từ vựng hiện hành: WARRANTY_CONTRACT_MISMATCH và OWNERSHIP_OR_INSPECTION_REQUIRED. Giữ điều kiện từ chối và kiểm dữ liệu kho.
- Một ca BI05 bảo hành đổi kỳ vọng từ 2027-06-01 sang 2027-06-02 vì căn cứ ngày Việt Nam; bản gốc và diff giữ riêng. Không đổi thời gian fixture để làm PASS.
- Filename/helper/output path sửa để hai phiên bản suite cùng chạy, không đè báo cáo nhau. Không sửa assertion 2.513 ca nền trong lượt hòa giải này.

## Kiểm thử nền bị hụt trong báo cáo cũ

Báo cáo cũ chỉ có 2.347 inherited, không phải tất cả 2.513. Hai suite dừng sớm: product-checkout-ui-rc3b ghi 39/202 (thiếu 163), A11 ghi 34/37 (thiếu 3). Tổng thiếu 166. Registry mới trích 2.513 ID trực tiếp từ ZIP RC3-D1 và 57 ID TECH-FIX từ bằng chứng nguồn. Runner mới báo NOT_RUN cho ID không xuất hiện, không dùng tổng số để thay đối chiếu ID.

## Bằng chứng và giới hạn

Các suite thành phần đã chạy trước checkpoint có log ở evidence/reconciliation. Kết luận hồi quy toàn bộ chỉ căn cứ báo cáo mới `REGRESSION-TEST-RESULTS.json` và source fingerprint cuối. Kiểm thử là Google giả lập, worker cục bộ, Chromium; không nghiệm thu Google/Cloudflare/ngân hàng/thiết bị thật. Không bật giao dịch.
