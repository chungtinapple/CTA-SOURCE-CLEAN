# 12 yêu cầu bổ sung chủ shop

Ghi nguyên văn từ yêu cầu lượt khôi phục; không sửa OWNER APPROVAL FINAL. Chỉ ghi nhận định hướng, chưa chọn nhà cung cấp hoặc công nghệ và không lập trình mở rộng BI05.

## OWNER-REQ-01
> Quản lý bằng điện thoại và laptop.

Giai đoạn: RC4-A/RC4-F. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Thao tác cốt lõi Admin đọc/ghi đúng ở 390px và 1366px, giữ quyền chủ shop, không chồng nút; kiểm thử trên thiết bị thật riêng.

## OWNER-REQ-02
> Khách mua hàng không cần tài khoản, nhưng phải bảo vệ quyền tra cứu đơn hàng và thông tin cá nhân.

Giai đoạn: RC3-E3/RC3-E4/RC4-E. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Guest checkout giữ capability không đoán được; kiểm tra truy cập chéo, thu hồi, mất phản hồi; mã đơn/số điện thoại đơn lẻ không cấp quyền.

## OWNER-REQ-03
> Thông báo qua Zalo, email và Dashboard.

Giai đoạn: RC4-A/RC4-D. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Ghi kết quả gửi và trạng thái chưa chắc; không gửi trùng khi retry; chỉ thử sandbox sau duyệt provider, quyền và chi phí.

## OWNER-REQ-04
> Đăng sản phẩm trực tiếp và nhập Excel hàng loạt.

Giai đoạn: RC4-B. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Biểu mẫu và import có preview, validate, quyền duyệt, rollback và nhật ký; giữ danh tính từng chiếc và không sửa giá trái phép.

## OWNER-REQ-05
> Tải ảnh và video sản phẩm.

Giai đoạn: RC4-B/RC4-E. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Quyền riêng tư, dung lượng, MIME/nội dung, thời hạn lưu và thu hồi; ảnh thật gắn đúng chiếc. Video/storage/quota cần duyệt phương án.

## OWNER-REQ-06
> Hỗ trợ tính giá đề xuất và nhập giá thủ công.

Giai đoạn: RC4-B/RC4-C. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Tách giá gợi ý với giá đã duyệt; nguồn, thời hạn, vốn và rủi ro có căn cứ; không thay công thức định giá gốc.

## OWNER-REQ-07
> Tạo đầy đủ phiếu bán hàng, phiếu bàn giao và phiếu bảo hành.

Giai đoạn: RC4-B/RC4-D. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Mã đơn, chiếc, giá, điều khoản snapshot, phiên bản chứng từ và trạng thái thật; không tạo hóa đơn pháp định giả.

## OWNER-REQ-08
> Giao diện quản trị chuyên nghiệp, đầy đủ nhưng dễ sử dụng.

Giai đoạn: RC4-A/RC4-F. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Hành trình một người vận hành bằng biểu mẫu có nhãn, tìm kiếm, filter, trạng thái loading/error và bảo vệ thao tác nguy hiểm.

## OWNER-REQ-09
> Chưa mua tên miền.

Giai đoạn: PRE_RELEASE/RC3-E5. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Giữ domain UNKNOWN và noindex; không tự đăng ký hoặc tạo URL thật giả; canonical chỉ sau xác nhận tên miền.

## OWNER-REQ-10
> AI nghiên cứu và đề xuất chi phí vận hành; chưa được tự mua dịch vụ.

Giai đoạn: RC4-F/PRE_RELEASE. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Nêu nguồn, ngày, quota và chi phí định kỳ/biến đổi; tách đề xuất khỏi quyết định; không gọi hành động mua.

## OWNER-REQ-11
> Tài liệu hướng dẫn chi tiết và video nếu công cụ thực sự hỗ trợ.

Giai đoạn: RC4-F/FINAL. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Hướng dẫn thao tác và phục hồi có ảnh website thực; video chỉ bàn giao khi có tệp phát được, không hứa quay nếu không có công cụ.

## OWNER-REQ-12
> AI phải hỏi chủ shop trước khi thực hiện thay đổi lớn.

Giai đoạn: ALL_FUTURE_PHASES. Trạng thái: OWNER_CONFIRMED_FUNCTIONAL_DIRECTION; NOT_IMPLEMENTED_IN_THIS_BI05.

Nghiệm thu: Thay kiến trúc, dịch vụ, chi phí, phạm vi hoặc cam kết lớn phải có bản đề xuất và xác nhận lưu; sửa lỗi đã giao không suy thành duyệt thay đổi lớn.
