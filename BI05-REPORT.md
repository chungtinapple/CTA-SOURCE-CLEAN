# BI05 — nghiệm thu cục bộ nguồn sau hòa giải A18

Phiên bản 2.0.0-rc.3.d.business.3. Source fingerprint `d9a2c1971e59fd44706687952807aeb20a264db757dacb2e939b015709af9d59`.

2.866 ca chính PASS: 2.513 RC3-D1, 50 A16, 7 A07/A16 deterministic và 296 ca BI/A18. Trong phần BI có 245 ca đã tồn tại trong nguồn đầu vào, thêm 25 A18,16 bảo toàn hòa giải và10 UI. Không cộng 118 ca BI04 chạy đối chiếu bổ sung vào tổng chính. Không cộng lượt concurrency lặp, static/doc/package checks.

Bộ cuối chạy từ tests/run-bi05-final.py --attempt final-2 --timeout 300, lưu từng suite ngay khi xong. 72 suite thực thi gồm68 chính và4 supplemental. Baseline đầy đủ2570 ID, không thiếu/skip/fail. Các suite browser/build/Public Build và A07 deterministic đều chạy. Nguồn không đổi trong toàn lượt cuối.

Mốc final-1 cũ2864 PASS không được dùng để chứng nhận alias thời gian sau sửa; final-2 chạy lại toàn bộ. Lỗi đóng gói trực tiếp khi raw test đang thay tệp đã được ghi; không bàn giao ZIP dở. Mốc R2 được đóng từ nguồn bất biến và log hoàn tất.

Public Build dùng cờ false, không nguồn nội bộ. Các bước đóng gói/giải nén/build reproducibility được báo ngoài số test phần mềm. Handoff RC3-E chỉ tài liệu, không redesign hoặc live acceptance.
