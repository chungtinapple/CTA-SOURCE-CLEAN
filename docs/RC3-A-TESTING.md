# Kiểm thử RC3-A

`python tests/run-release.py all` chạy kiểm tĩnh và 1100 ca trên nguồn cuối. `python tests/run-release.py archive --public-root <ban-dang đã giải nén riêng>` chạy 8 ca còn lại. Các kết quả mới ở evidence/rc3a/acceptance, có fingerprint nguồn và SHA kết quả. Giữ Python3, Node, Playwright/Chromium, thư viện trong requirements-dev.txt cho máy kiểm thử; không cần các công cụ kiểm thử trên hosting.

Các ca mới: a08.cjs 91; a08-concurrency.cjs 10; catalog-rc3a.cjs 45; catalog-ui-rc3a.py 182; rebuild-rc3a.py 16. Hai worker Node dùng sổ giả và khóa chung, không phải Google thật. Chèn lỗi trước/sau từng điểm ghi có journal và retry cùng khóa.

Probe A08 gốc: `node tests/reference/audit-a08.cjs "$PWD/tests/financial-fixture.cjs"`. Probe A07/A05/A06 gốc nằm trong evidence/rc212/input-audit/audit/ và nhận đường dẫn fixture qua tham số. Probe không được cộng vào 1108.

Bộ rebuild tạo bản sao tạm, thay CSV/ảnh thử, chạy áp dụng → tạo trang → đóng gói → khôi phục. Không thay giá/tuổi dữ liệu/ảnh của nguồn bàn giao. Thông tin công khai vẫn cần chủ shop duyệt và nghiệm thu.

Bộ trình duyệt thử HTTP thông thường một lần; nếu bị chính sách chặn, ghi BLOCKED. Các case DOM dùng set_content và tài nguyên localhost được phép, chặn các yêu cầu ra ngoài. Không giả lập thành kết quả HTTPS, CORS, lưu trữ phiên thật, Zalo hay ngân hàng. Bằng chứng sau nâng cấp thuộc nguồn RC3-A; ảnh trước thuộc RC.2.2 tại cùng giờ thử và viewport.
