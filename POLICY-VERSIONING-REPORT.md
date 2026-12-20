# Phiên bản chính sách và snapshot

business.policy.stage tạo bản bất biến (hash nội dung, sourceDecision, scope, effectiveAt, missingConditions, approvalStatus, evidence). activate yêu cầu APPROVED + mọi điều kiện hết + readiness, không lấy APPROVED_WITH_CONDITIONS làm ACTIVE. commercialActivation riêng. Dữ liệu OWNER APPROVAL chỉ định hướng, không được tự stage thành ACTIVE.

Checkout tạo hợp đồng gắn đúng unit, tổng, phí, tiền trả trước/legalNature ADVANCE, holdUntil, phương thức, bản policy nội dung, consent và thời điểm. Lưu ORDER_CONTRACT và policySnapshot trong same WAL/lock. Thay policy mới không sửa bản cũ. order.requote hợp lệ tạo revision+snapshot mới, yêu cầu khách xác nhận lại, không thay acceptedRevision tự động.

Legacy thiếu businessVersion không bị gán chính sách mới; cần quy trình riêng rà soát trước giao. Business order bị hỏng snapshot không được sửa im lặng. A17 bảo toàn fact tiền nhưng không cho contract sai phân bổ/QR/giao; history fallback chỉ đọc số tiền theo capability, giữ điều khoản không hợp lệ ở trạng thái kiểm tra.

Bảo hành chỉ theo snapshot giao dịch và capability được duyệt, tháng lịch tính tại bàn giao; không lấy config hôm nay giảm quyền lợi đơn cũ. Term chưa có thì không công bố6tháng bằng mã. Nội dung policy phải do chủ shop đưa bằng chứng và kiểm pháp lý trước live.
