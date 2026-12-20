# A20-FIX-REPORT — RC3-E3.1

- Nguồn gốc: `CT-RC3-E3-SOURCE.zip`, SHA-256 `545b99fd497bcb57db7eaa4c42751b0ba8fce7161cfd269681204ff060d8c36c`.
- Ngày kiểm tra: 2026-12-06T12:41:38.172492+07:00. Nhánh AI-PRO-INDEPENDENT. Mọi cờ thương mại vẫn tắt.
- **Trước sửa:** thử chín ID hợp lệ, `add()` trả `true` cho ID thứ chín nhưng `clean().slice(0,8)` bỏ ID đó. Bằng chứng `evidence/rc3e31/A20-BEFORE.json`.
- **Sau sửa:** `CTInterest.add()` trả Promise<boolean>, xác minh ID qua `products.json` thực trước khi ghi, kiểm danh sách đầy, ghi + đọc lại sessionStorage trước khi báo thành công; `aria-pressed` và bộ đếm phản ánh danh sách thật. Khi storage bị chặn/ghi thất bại hoặc fetch lỗi, không báo đã lưu. Giới hạn tám mẫu không thay đổi.
- Xử lý mẫu trùng; xóa rồi thêm; lọc ID sai định dạng/không thuộc catalog; kiểm danh sách khi qua trang; fallback Zalo. Mọi đơn/máy READY/checkout preview/consent/ledger tiếp tục tại Portal và backend, không tạo giỏ giao dịch mới.
- **Kiểm thử mới:** `tests/rc3e31-a20.py`: 22 PASS, 0 FAIL, 0 SKIP; bằng chứng `evidence/rc3e31/A20-TEST-RESULTS.json`.
- **Hồi quy E3:** 48 PASS, 0 FAIL; đã giữ nguyên assertion nghiệp vụ và đổi harness set_content về sessionStorage giả lập vì opaque origin không cho phép native storage. Bản gốc được bảo tồn tại `evidence/rc3e31/rc3e3-shopping-original.py`.
- **Lượt kiểm tra đầu:** một assertion trong chính bài test có lỗi do dự đoán danh sách chín phần tử sau thao tác xóa; đã sửa kỳ vọng còn tám ID, không nới kiểm tra sản phẩm. Lưu kết quả thất bại ở `A20-TEST-ATTEMPT-1.json`.
- Các kiểm thử cục bộ khác: A09 64/64, checkout RC3-B 56/56, wizard RC3-C 89/89, E2.2 52/52. Không coi đây là nghiệm thu Google/Safari/iPhone thật hoặc toàn bộ 3.080 ca mới.
- `sessionStorage` không chứa số điện thoại, mã truy cập, thông tin giao dịch, giá hay IMEI. Lỗi storage không được ngụy trang thành quyền giữ máy.
- **Hạn chế:** trình duyệt Chromium bị hạn chế điều hướng top-level tới localhost trong môi trường này; việc đi qua trang được mô phỏng cùng origin bằng dữ liệu sessionStorage. Thử điều hướng thật trên Windows/Safari thuộc Live Acceptance/E5.
