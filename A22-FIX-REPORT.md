# A22 — Native main landmark
Nguồn COMPLETED trước sửa: da0900da550906c5c7c6fe8804a16edd0feb6d4d5c7444653b243ba697c79424. Kiểm thử lại nguyên `tests/accessibility-polish-audit.py`: 334 PASS, 2 FAIL (A11Y-index.html-main, A11Y-iphone.html-main). Bằng chứng `evidence/rc3e_closure/audits/A22-BEFORE-STATIC.json`.

Không kết luận `role="main"` tự thân sai. Sửa `tools/seo_e5.py`: chuyển landmark ẩn của wizard thành div trước khi đổi đúng cặp thẻ bao `app-shell` thành `<main>`; fail closed nếu marker đóng không tồn tại hoặc số main không đúng. Giữ id/class/tabindex, skip link, wizard, layout. Không đổi assertion.

Sau sửa, fingerprint d0491abf4f94024be9bc7208afecd45f37575f53299aa43ed1bbc1546b43b450: static 336/336 PASS trên 28 trang; Chromium cây ARIA đúng một main native, Tab → skip-to-main, Enter → app-shell, không main lồng, wizard tồn tại, 2/2 PASS. A21 12/12 tương tác PASS; build hai lần idempotent. Bằng chứng `audits/A22-AFTER-STATIC.json`, `audits/browser-closure/RESULTS.json`, `audits/A21-INTERACTIONS.json`, `audits/rebuild.json` (cùng thư mục evidence/rc3e_closure). VoiceOver/NVDA và native device còn NOT RUN.
