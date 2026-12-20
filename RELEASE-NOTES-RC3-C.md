# RELEASE-NOTES — 2.0.0-rc.3.c

Nhánh AI-PRO-INDEPENDENT. Checkpoint RC3-C đạt kiểm thử cục bộ trong phạm vi A10, A11 và thu cũ/editor/lịch sử; chưa phải FINAL, chưa đủ điều kiện giao dịch thương mại.

## A10

Đã tái hiện bằng probe gốc: RC3-B từ chối preview có pin thay đổi nhưng vẫn tạo đơn ở giao thức thiếu checkoutVersion. Bản mới từ chối cả đường tạo mới legacy (`CHECKOUT_VERSION_REQUIRED`), giữ kiểm tra OFFER_CHANGED ở đường hiện hành. Không kết luận probe cũ đã vượt giá hoặc cờ giao dịch. Preview mới phải được hiển thị và khách đồng ý; không thêm version tự động trong production. Old committed/prepared operations vẫn phục hồi/replay an toàn; admin được kiểm quyền và cùng guard.

## A11

Đã tái hiện độ trễ 10 giây làm CTA còn bật ở giây 61. Bản mới tính lease từ serverTime/expiresAt và trừ round trip, kiểm đồng thời đồng hồ đơn điệu và đồng hồ hệ thống. Phản hồi cũ sau đổi chiếc/giao nhận bị bỏ; timer/visibility/reload không gia hạn preview. Probe gốc sau sửa ở giây 61: review/đặt bị tắt và preview ẩn. Backend vẫn kiểm hạn trong khóa.

## Thu cũ, revision và lịch sử

Nâng giao diện từng bước dùng chung, progress và focus; giữ nguyên công thức và dữ liệu. Editor khôi phục toàn bộ lựa chọn, cho xem giá backend rồi ghi revision mới. Tách báo giá dự kiến/đã duyệt/hết hạn/thay thế. Mỗi snapshot có quan hệ trước, phiên bản giá/quy tắc, điều kiện và kết quả. Phiếu linked order/closed/revoked bị chặn sửa. Chủ shop duyệt làm đổi revision để hai tab không ghi đè.

Báo giá shop duyệt không bị thay thế chỉ vì khách sửa; hồ sơ cũ mất con trỏ được đọc lại từ snapshot HELD có căn cứ, không ghi mới phê duyệt. Retry/reload giữ một pending đầy đủ; operation receipt phải còn quyền truy cập và không được coi là trạng thái mới nhất. Không tự tạo thao tác khác khi kết quả còn chưa rõ.

Bỏ cam kết giao nhận/chi trả chưa được duyệt còn sót trong ghi chú phiếu, hiển thị khoản trừ thực đang áp dụng thay vì dễ nhầm với khoản trừ lý thuyết tối đa. PNG/bản in giữ nhận diện và trạng thái dự kiến.

## Kiểm thử và thay đổi fixture công khai

- Nền: 1.448/1.448 (bao gồm 8 ca archive).
- A10: 54/54; A11: 37/37.
- Thu cũ backend: 63/63; concurrency worker: 9/9.
- Portal/editor/history: 125/125; wizard/export: 89/89.
- Build/recovery/checkpoint: 15/15.
- Tổng: 1.840/1.840 LOCAL_PASS, không phải 1.840 hành trình E2E độc lập.

Đóng legacy làm setup các bài tài chính cũ không còn hợp lệ. 16 tệp setup/consumer đã đổi sang preview thật với đồng ý giả lập rõ ràng trước mutation, và runner được mở rộng. Không sửa assertion nghiệp vụ. Tệp fixture thô giữ nguyên để probe A10 vẫn kiểm đường bị từ chối. Có original, unified diff, log trước/sau, exact assertion-call comparison và `BASELINE-1448-MAPPING.json`. Dữ liệu QR test sinh lại không phải assertion bị sửa. Các log FAIL ban đầu là bằng chứng phát triển, không được tính PASS.

Probes A05–A11/F18–F21 chạy lại, không cộng vào tổng. A05–A08 cần fixture tạo mới qua preview; probe giữ nguyên. Phần replay cũ được kiểm bằng dữ liệu thực sinh từ mã RC3-B, không dùng adapter để làm biến mất giao thức cũ.

## Đóng gói và bảo toàn

Thư mục dựng tạm `.ban-dang-751wfbr5` (223 tệp) bị loại khỏi bản làm việc, vẫn giữ nguyên trong đầu vào để đối chiếu. `tools/checkpoint.py` từ chối staging/cache/symlink và kiểm CRC/manifest/hash sau giải nén. Chỉ `ban-dang/` là bản công khai, 225 tệp/224 hash. 187 tệp dữ liệu/quy tắc/CSV/ảnh và 181 ảnh nguồn giữ nguyên; hai tệp công thức byte-identical.

Chi tiết gói cuối ở `CT-RC3-C-VERIFY.json` tải riêng; SHA ZIP ở `SHA256SUMS.txt` tải riêng để tránh tự tham chiếu hash. Manifest trong mỗi ZIP phủ đầy đủ nội dung ngoại trừ chính manifest.

## Giới hạn

Mô hình Sheets, worker và Chromium cục bộ không thay Google thật, quota thật, HTTPS/CORS, Zalo, ngân hàng hoặc Safari/iPhone. Điều hướng native HTTP bị ERR_BLOCKED_BY_ADMINISTRATOR; không vượt chặn. Tương phản và bàn phím chỉ trong các thành phần đã đo, không chứng nhận WCAG. Mất session hoặc mất mã truy cập không thể tự tái tạo bí mật. Các cờ giao dịch và chính sách thật vẫn tắt. Giá kinh doanh trong gói không được tự gia hạn.

Dừng RC3-C. Chưa bắt đầu RC3-D và không làm thay phạm vi các giai đoạn tiếp theo.
