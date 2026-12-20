# Hợp đồng giao tiếp RC.2

Public: publicRpc({action,requestId,data}), schemaVersion 2 trong phản hồi; trạng thái SAVED/ALREADY_SAVED/OK hoặc lỗi có code. Mutations chỉ xác nhận khi SAVED/ALREADY_SAVED có id đúng. requestId/capability không thay người sở hữu Google.

Owner: adminRpc(action,data,nonce) → {ok,status,data} hoặc {ok:false,code}. Không dùng {result} của bộ fixture lịch sử.

Public actions: operation.get, catalog, lead.create, lead.update, lead.get, order.create, order.get, order.accept, payment.create, payment.get, payment.notify, warranty.get, support.create, event.record. publicUpload là điểm nhận ảnh riêng, kiểm token/consent/size/type/limits.

Owner thêm: quote.approve, payment.resolve, refund.confirm, return.receive, return.restock, metrics.get, migration.preview/apply, backup.create, restore.preview/create, archive.preview/apply, privacy.preview/apply, tasks.run, trigger.install. Tra định nghĩa trường tại Admin.html và tests/* hiện hành.

Định nghĩa công khai khác Google RPC nội bộ; không công khai nonce/capability/log.
