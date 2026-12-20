# RC3-E5 — Accessibility (định hướng WCAG 2.2 AA)

**Trạng thái:** `PARTIAL — automated/computed browser checks only`; source fingerprint `2b195114bfd8edab6596a88cd0cf3ba1102dbe2551baabdefb4b7b9bf564cab4`.

- Retest E2.2: **52/52 PASS** (hệ màu/chữ mẫu và hình học desktop/mobile; hồ sơ `evidence/rc3e5/targeted/e22/`).
- E5 mới: **300 PASS**, trong đó có heading, alt, hiện diện stylesheet, overflow/viewport 320–1920px và giao diện focus. Một trường hợp origin thật NOT RUN vì sandbox, không phải PASS.
- CSS bổ sung `:focus-visible`, vùng chạm cho nút/CTA, kích thước phông input ≥16px, skip link khi focus, thông báo động wrap, hỗ trợ `prefers-reduced-motion`; giữ màu text Ink/Burgundy theo Design Lock.
- FAQ sử dụng `<details><summary>` bản địa; từ E4 retest 97/97, accordion có thể mở. Các form nhập mã bí mật vẫn nằm trong Portal theo capability, không thu mã trên website tĩnh.

**Chưa được chứng nhận đạt WCAG 2.2 AA tổng thể.** Cần duyệt thực tế keyboard-only: thứ tự tab, trạng thái dialog/gallery, Escape/return focus; test screen reader VoiceOver/TalkBack, zoom thật 200%, vùng chạm tất cả control, contrast trên toàn bộ trạng thái động, Safari iPhone/Windows, thông báo lỗi theo nhãn.

Những nội dung chưa được đo trực tiếp được giữ là `PARTIAL/NOT RUN`, không tự nâng thành VERIFIED.

## Bổ sung nghiệm thu tự động sau checkpoint

Sáu trường thu cũ vốn chỉ có placeholder trên trang chủ/danh mục đã được bổ sung `aria-label` trong generator `tools/seo_e5.py`; honeypot ẩn được thêm `aria-hidden`. Bài kiểm tra độc lập bằng Chromium set_content ở 7 trang sau sửa có **36 quan sát PASS / 0 FAIL / 0 OBSERVATION**, bao gồm focus-visible thực, phím Tab, mở FAQ bằng Enter, nhãn input không ẩn, lang và không tràn ngang ở 390px. Chứng cứ: `evidence/rc3e5/metadata-audit/ADDITIONAL-A11Y-AUDIT.json`.

Đây là audit tự động bổ sung, **không** đồng nghĩa đạt toàn bộ WCAG 2.2 AA hay đã thử thiết bị thật.
