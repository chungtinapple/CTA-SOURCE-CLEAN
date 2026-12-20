"""RC3-E4 customer aftercare/policy pages (static, gated, no backend mutation).
The Apps Script Portal remains the sole authority for status, warranty and support.
No personal data or access tokens are collected by these public HTML pages.
"""
from pathlib import Path
from common import atomic_write
from storefront import e,page

PAGES=('tra-cuu.html','bao-hanh.html','tra-cuu-bao-hanh.html','doi-tra.html',
       'ho-tro.html','faq.html','giao-nhan.html','thu-cu-doi-moi.html',
       'bao-ve-du-lieu.html','gioi-thieu.html','chinh-sach.html')

def intro(kicker,title,subtitle):
 return '<section class="e4-hero"><p class="e4-eyebrow">'+e(kicker)+'</p><h1>'+title+'</h1><p class="e4-subtitle">'+e(subtitle)+'</p></section>'

def panel(title,body,ident='',extra=''):
 return '<section class="e4-panel '+extra+'"'+(' id="'+ident+'"' if ident else '')+'><h2>'+e(title)+'</h2>'+body+'</section>'

def portal(view='lookup',text='Mở cổng tra cứu bảo mật',c=None):
 return '<div class="e4-connect"><p id="connection-status" class="e4-note" role="status">Chức năng tra cứu trực tuyến đang chờ nghiệm thu. Liên hệ shop để được hỗ trợ.</p><div class="e4-actions"><a class="button" id="portal-link" data-view="'+e(view)+'" data-enabled-label="'+e(text)+'" href="'+e(c['zaloUrl'])+'">Nhắn Zalo hỗ trợ</a><a class="button secondary" href="tel:'+e(c['phoneInternational'])+'">Gọi '+e(c['hotlineDisplay'])+'</a></div></div>'

def link(href,text,secondary=True):return '<a class="button'+(' secondary' if secondary else '')+'" href="'+e(href)+'">'+e(text)+'</a>'

def safe_note():
 return '<p class="e4-privacy">Không nhập hoặc gửi mã truy cập trên trang công khai, trong bình luận hay qua liên kết không xác minh. Không cung cấp OTP, mật khẩu ngân hàng, mã PIN hoặc Apple ID.</p>'

def steps(items,kind='Quy trình hướng dẫn'):
 return '<ol class="e4-steps" aria-label="'+e(kind)+'">'+''.join('<li><span class="e4-step-number">'+str(i).zfill(2)+'</span><span>'+e(item)+'</span></li>' for i,item in enumerate(items,1))+'</ol>'

def notice(text):return '<p class="e4-note">'+e(text)+'</p>'

def qa(items):
 return '<div class="e4-faq">'+''.join('<details><summary>'+e(q)+'</summary><p>'+e(a)+'</p></details>' for q,a in items)+'</div>'

def build(root,c):
 root=Path(root)
 pages={}
 pages['tra-cuu.html']=(
 'Tra cứu đơn hàng & hồ sơ',
 intro('TRA CỨU RIÊNG TƯ','Theo dõi hồ sơ <em>đúng quyền truy cập.</em>',
 'Mã hồ sơ và mã truy cập riêng cần được kiểm tra tại cổng an toàn. Mã đơn hoặc số điện thoại riêng lẻ không cấp quyền xem dữ liệu.')+
 '<div class="e4-grid e4-grid-two">'+
 panel('Chuẩn bị trước khi tra cứu','<p>Giữ mã hồ sơ và mã truy cập được cấp khi hệ thống xác nhận. Tại cổng bảo mật, chọn loại hồ sơ phù hợp rồi nhập hai mã.</p>'+safe_note())+
 panel('Trạng thái lấy từ hệ thống','<p>Đơn có thể ở giai đoạn chờ xác nhận, đang xử lý, giao nhận, kiểm máy, thanh toán, đối soát, cần rà soát, hoàn tất hoặc hủy. Chỉ cổng tra cứu mới phản ánh trạng thái của <strong>đúng hồ sơ</strong>.</p><p>Không suy trạng thái từ hình minh họa hoặc lịch sử chat.</p>')+'</div>'+portal('lookup','Tra cứu hồ sơ trên Portal',c)+
 panel('Không có mã hoặc không truy cập được','<p>Liên hệ trực tiếp để kiểm tra quyền truy cập hoặc khôi phục hướng dẫn. Shop không công khai hồ sơ chỉ dựa trên tên, số điện thoại hay mã đơn có thể đoán.</p>')+
 '<nav class="e4-related" aria-label="Hỗ trợ liên quan">'+link('tra-cuu-bao-hanh.html','Tra cứu bảo hành')+link('ho-tro.html','Hỗ trợ sau bán')+'</nav>',
 'Kiểm tra mã hồ sơ và mã truy cập riêng qua Portal; không công khai dữ liệu khách hàng.')
 pages['bao-hanh.html']=(
 'Bảo hành & hậu mãi',
 intro('ĐỒNG HÀNH SAU BÁN','Bảo hành rõ điều kiện. <em>Hỗ trợ có hồ sơ.</em>',
 'Thông tin bảo hành áp dụng theo đúng chiếc máy, chứng từ và phiên bản chính sách được xác nhận tại thời điểm giao dịch.')+
 notice('Định hướng bảo hành 6 tháng và ưu tiên đổi lỗi trong 7 ngày chỉ áp dụng khi điều kiện, khả năng thực hiện và hồ sơ giao dịch thực tế đã được xác nhận; không phải cam kết chung cho mọi máy.')+
 '<div class="e4-grid e4-grid-two">'+
 panel('Nội dung cần xác minh','<ul><li>Mã chiếc, tình trạng máy và phạm vi bảo hành đã ghi trong hồ sơ.</li><li>Ngày bắt đầu, ngày kết thúc, điều kiện loại trừ hoặc giới hạn.</li><li>Chính sách snapshot tại thời điểm mua, không tự thay đổi theo thông báo mới.</li></ul>')+
 panel('Khi máy gặp vấn đề','<ul><li>Ghi lại triệu chứng và thời điểm phát sinh.</li><li>Liên hệ shop cùng mã hồ sơ để được hướng dẫn kiểm tra.</li><li>Chỉ gửi hoặc bàn giao máy sau khi thống nhất địa điểm, phương thức và biên nhận.</li></ul>')+'</div>'+portal('warranty','Tra bảo hành trên Portal',c)+
 panel('Tiếp nhận và xử lý','<p>Yêu cầu được ghi nhận khác với kết quả thẩm định. Trạng thái tiếp nhận, kiểm tra và kết quả xử lý cần được cập nhật từ hồ sơ thực, không hiển thị tiến độ giả định.</p><p>Không gửi đầy đủ IMEI, giấy tờ cá nhân hoặc ảnh dữ liệu riêng tư qua nơi công khai.</p>')+
 '<nav class="e4-related">'+link('tra-cuu-bao-hanh.html','Cách tra mã bảo hành')+link('doi-tra.html','Điều kiện đổi trả')+link('chinh-sach.html#bao-hanh','Đọc thông tin chính sách')+'</nav>',
 'Thông tin bảo hành, thời hạn và phạm vi theo từng chiếc; trạng thái thật qua Portal.')
 pages['tra-cuu-bao-hanh.html']=(
 'Tra cứu bảo hành',
 intro('TRA CỨU BẢO HÀNH','Kiểm tra chiếc máy <em>qua hồ sơ riêng tư.</em>',
 'Tra cứu quyền lợi, thời hạn và tiến độ hỗ trợ bằng mã hồ sơ kèm mã truy cập. Không tra cứu chỉ bằng IMEI hay số điện thoại.')+
 '<div class="e4-grid e4-grid-two">'+
 panel('Hướng dẫn sử dụng','<p>Mở Portal, chọn “Bảo hành / hỗ trợ” và nhập mã hồ sơ cùng mã truy cập. Nếu cần mở từ đơn hàng, chọn “Đơn hàng”, xem thông tin chiếc máy và yêu cầu sau bán liên quan.</p>'+safe_note())+
 panel('Thông tin hệ thống có thể hiển thị','<p>Đúng mã chiếc, trạng thái hồ sơ, phạm vi áp dụng và ngày hết hạn nếu đã được ghi nhận; thông tin xử lý thực tế chỉ xuất hiện khi backend có dữ liệu được phép xem.</p><p>Không có kết quả không đồng nghĩa máy đã hết bảo hành.</p>')+'</div>'+portal('warranty','Mở tra cứu bảo hành bảo mật',c)+
 '<nav class="e4-related">'+link('bao-hanh.html','Chính sách & hậu mãi')+link('ho-tro.html','Yêu cầu hỗ trợ')+'</nav>',
 'Tra cứu bảo hành bằng capability bảo mật tại Portal; không công bố tình trạng máy giả.')
 pages['doi-tra.html']=(
 'Đổi trả, hoàn tiền & tiếp nhận',
 intro('ĐỔI TRẢ MINH BẠCH','Gửi yêu cầu. <em>Kiểm tra trước khi kết luận.</em>',
 'Yêu cầu đổi trả chỉ bắt đầu quá trình xem xét. Việc nhận lại máy, chấp thuận đổi trả và hoàn tiền là những bước riêng biệt.')+
 notice('Không có đổi trả, hoàn tiền hoặc giải phóng tồn kho tự động chỉ vì khách đã gửi yêu cầu. Mọi điều kiện phụ thuộc hồ sơ mua và chính sách tại thời điểm giao dịch.')+
 panel('Quy trình hỗ trợ',steps([
 'Ghi mã đơn, vấn đề và lý do đề nghị đổi trả.',
 'Shop xem hồ sơ, điều kiện và hướng dẫn cách bàn giao an toàn.',
 'Đối chiếu máy, tình trạng thực và biên nhận khi đã nhận vật lý.',
 'Xác định phương án theo chính sách snapshot, kiểm tra nghĩa vụ tài chính.',
 'Thông báo kết quả; trạng thái hoàn tiền chỉ xác nhận khi có bằng chứng đối soát.'
 ],'Các bước hướng dẫn, không phải timeline hồ sơ thực'))+
 '<div class="e4-grid e4-grid-two">'+panel('Hồ sơ cần chuẩn bị','<p>Mã đơn và mã truy cập, triệu chứng và ảnh phù hợp sau khi bảo vệ thông tin cá nhân. Không cần công khai IMEI đầy đủ hoặc giấy tờ không liên quan.</p>')+
 panel('Điều kiện áp dụng','<p>Shop đối chiếu điều khoản tại thời điểm chốt đơn, tình trạng chiếc, bàn giao thực tế và nghĩa vụ hoàn trả. Quyền lợi không được suy từ một thông báo khuyến mãi chưa được duyệt.</p>')+'</div>'+portal('warranty','Gửi yêu cầu đổi trả qua hồ sơ',c)+
 '<nav class="e4-related">'+link('ho-tro.html','Cần hỗ trợ?')+link('chinh-sach.html#doi-tra','Đọc điều kiện đổi trả')+'</nav>',
 'Quy trình tiếp nhận đổi trả và hoàn tiền; không tự ghi nhận nhận máy hay đã hoàn tiền.')
 pages['ho-tro.html']=(
 'Trung tâm hỗ trợ khách hàng',
 intro('HỖ TRỢ SAU BÁN','Có vấn đề cần giải quyết? <em>Shop tiếp nhận rõ ràng.</em>',
 'Trao đổi trực tiếp cùng chủ shop và quản lý các yêu cầu hỗ trợ gắn với đúng hồ sơ, không cần tạo tài khoản.')+
 '<div class="e4-grid e4-grid-three">'+
 panel('Bảo hành','<p>Triệu chứng, tình trạng chiếc và phạm vi theo hồ sơ mua.</p>'+link('tra-cuu-bao-hanh.html','Tra cứu bảo hành'))+
 panel('Giao nhận & thanh toán','<p>Kiểm tra thông tin giao nhận, tiền thực nhận và đối soát theo đơn.</p>'+link('tra-cuu.html','Tra cứu đơn'))+
 panel('Đổi trả & khiếu nại','<p>Gửi yêu cầu có mã hồ sơ; xác nhận tiếp nhận không đồng nghĩa chấp thuận.</p>'+link('doi-tra.html','Xem hướng dẫn đổi trả'))+'</div>'+portal('warranty','Mở hồ sơ hỗ trợ qua Portal',c)+
 panel('Cách trao đổi an toàn','<p>Khi cổng được nghiệm thu, bạn có thể xem yêu cầu, trạng thái phản hồi và nhắn thêm bằng mã truy cập riêng. Nếu chưa kết nối dịch vụ, liên hệ Zalo hoặc điện thoại để được hỗ trợ trực tiếp.</p>'+safe_note())+
 '<nav class="e4-related">'+link('faq.html','Câu hỏi thường gặp')+link('bao-ve-du-lieu.html','Bảo vệ thông tin')+'</nav>',
 'Hỗ trợ bảo hành, giao nhận, thanh toán và đổi trả an toàn, gắn với hồ sơ khách.')
 pages['faq.html']=(
 'Câu hỏi thường gặp',
 intro('CÂU HỎI THƯỜNG GẶP','Giải đáp trước và <em>sau khi mua iPhone.</em>',
 'Các câu trả lời mô tả quy trình dự kiến; điều kiện chính thức phải được xác nhận cho từng chiếc và hồ sơ giao dịch.')+
 qa([
 ('Tôi có cần tạo tài khoản để mua hoặc tra cứu không?','Không. Khi hệ thống được kích hoạt, khách thực hiện bằng mã hồ sơ và mã truy cập riêng. Mã đơn hoặc điện thoại riêng lẻ không đủ. Chính sách và khả năng vận hành thực tế sẽ được xác nhận trước khi giao dịch.'),
 ('Giỏ lựa chọn có giữ iPhone cho tôi không?','Không. Giỏ chỉ lưu tối đa tám mẫu quan tâm trong phiên duyệt web. Shop xác minh đúng chiếc, trạng thái READY, giá và điều kiện trước khi giao dịch.'),
 ('Giá trên website là giá đã chốt?','Giá và bảng giá tham khảo có thời hạn. Giá theo đúng chiếc, tình trạng, chi phí giao nhận và chính sách phải được xác nhận tại cổng hồ sơ trước khi chốt.'),
 ('Ảnh sản phẩm có phải ảnh chiếc máy sẽ nhận?','Ảnh minh họa không phải ảnh thực của chiếc bán. Ảnh chiếc chỉ được công khai khi đã được xác minh và duyệt quyền sử dụng.'),
 ('Tôi có được kiểm máy trước khi thanh toán?','Đó là định hướng phục vụ; shop xác nhận điểm giao, cách kiểm, thời điểm thanh toán và điều kiện áp dụng cho từng giao dịch.'),
 ('Bảo hành có luôn là 6 tháng và đổi lỗi trong 7 ngày?','Không mặc định. Đây là định hướng chủ shop; chỉ điều khoản được phê duyệt và lưu trong hồ sơ của đúng chiếc mới là căn cứ áp dụng.'),
 ('Shop có giao hàng miễn phí toàn quốc?','Không có cam kết miễn phí toàn quốc. Mục tiêu miễn phí dưới 10 km có điều kiện; xa hơn cần báo phí từ dịch vụ phù hợp trước khi xác nhận.'),
 ('Thu cũ đổi mới có được báo giá ngay không?','Phiếu định giá là dự kiến theo khai báo. Shop phải kiểm máy, xác minh quyền sở hữu và chốt điều kiện trước giao dịch.'),
 ('Báo đã chuyển khoản có được coi là thanh toán xong?','Không. Cần đối soát tiền thực nhận và đúng tham chiếu. Không chuyển khoản chỉ theo hình QR hoặc tin nhắn cũ.'),
 ('Làm sao xem tiến độ bảo hành hoặc hoàn tiền?','Dùng mã hồ sơ với mã truy cập tại Portal khi dịch vụ đã được nghiệm thu. Không có timeline cố định hoặc trạng thái hoàn tiền giả.'),
 ('Tôi có thể đến showroom không?','Shop hoạt động theo mô hình online. Vui lòng liên hệ để thống nhất địa điểm, thời gian và khả năng kiểm máy thực tế; không có địa chỉ showroom được công bố mặc định.'),
 ])+panel('Chưa tìm được câu trả lời?','<p>Liên hệ trực tiếp để được làm rõ thông tin mà không cần gửi mã OTP, mật khẩu hay giấy tờ không cần thiết.</p>')+
 '<nav class="e4-related">'+link('ho-tro.html','Trung tâm hỗ trợ')+link('chinh-sach.html','Thông tin giao dịch')+'</nav>',
 'Hỏi đáp về mua iPhone, bảo hành, tra cứu, thu cũ, giao nhận và bảo vệ thông tin.')
 pages['giao-nhan.html']=(
 'Giao nhận & kiểm máy',
 intro('GIAO NHẬN','Thống nhất trước. <em>Kiểm tra rõ từng chiếc.</em>',
 'Shop kinh doanh online; hình thức, địa điểm, thời gian và chi phí giao máy phải được trao đổi và xác nhận cho từng đơn.')+
 '<div class="e4-grid e4-grid-two">'+
 panel('Giao trực tiếp','<p>Ưu tiên giao trực tiếp khi lịch và tuyến đường phù hợp. Định hướng miễn phí trong phạm vi dưới 10 km chỉ áp dụng khi điều kiện cụ thể đã được duyệt. Trên 10 km tham khảo phí thực tế và báo trước.</p>')+
 panel('Giao qua dịch vụ','<p>Giao liên tỉnh qua đơn vị phù hợp nếu được hỗ trợ; điều kiện đồng kiểm, COD, trách nhiệm hư hỏng và vận chuyển phải được xác nhận. COD hiện chưa kích hoạt.</p>')+'</div>'+panel('Trước và khi nhận máy',steps(['Shop báo đúng chiếc, tình trạng, giá và phí.', 'Hai bên thống nhất thời gian, địa điểm và khả năng kiểm máy.', 'Đối chiếu mã chiếc, thông tin bàn giao và điều khoản.', 'Thanh toán theo phương thức được chấp thuận và xác nhận tiền thực nhận.']))+
 notice('Trang hướng dẫn này không xác nhận shop đang có máy sẵn, không công bố showroom hoặc địa chỉ giao cố định.')+
 '<nav class="e4-related">'+link('tra-cuu.html','Tra cứu đơn')+link('thanh-toan.html','Hướng dẫn thanh toán')+'</nav>',
 'Thông tin giao nhận, phí, kiểm máy và điều kiện giao liên tỉnh theo đơn thực.')
 pages['thu-cu-doi-moi.html']=(
 'Thu cũ đổi mới',
 intro('THU CŨ ĐỔI MỚI','Báo giá dự kiến. <em>Chốt sau kiểm máy.</em>',
 'Giá dự kiến dựa trên thông tin khách tự khai báo và thời hạn bảng giá. Báo giá cuối cùng chỉ hình thành khi đủ xác minh.')+
 panel('Quy trình kiểm tra',steps(['Chọn dòng máy và dung lượng.', 'Khai báo ngoại hình, linh kiện, lỗi và tình trạng.', 'Nhận kết quả giá dự kiến theo quy tắc hiện hành.', 'Chọn chiếc muốn lên đời, nếu có, và xem chênh lệch tham khảo.', 'Shop kiểm tra máy thực, xác minh quyền sở hữu và chốt điều kiện.', 'Xác nhận giá, các khoản bù, giao nhận và chứng từ phù hợp.']))+
 '<div class="e4-grid e4-grid-two">'+panel('Cần chuẩn bị','<p>Mô tả trung thực tình trạng máy, lỗi, linh kiện thay và quyền sở hữu. Không cần gửi ảnh giấy tờ không cần thiết.</p>')+
 panel('Điều kiện quan trọng','<p>Giá dự kiến không phải cam kết thu lại, không giữ giá vô thời hạn, không giữ chiếc máy mới và không xác nhận đã nhận máy cũ.</p>')+'</div>'+link('index.html#sec-wizard-dinh-gia','Mở công cụ định giá trên trang chủ',False)+
 '<nav class="e4-related">'+link('faq.html','Giải đáp thu cũ')+link('tra-cuu.html','Tra cứu phiếu thu cũ')+'</nav>',
 'Hướng dẫn thu cũ đổi mới với giá dự kiến, kiểm tra máy và xác minh quyền sở hữu.')
 pages['bao-ve-du-lieu.html']=(
 'Bảo vệ dữ liệu cá nhân',
 intro('QUYỀN RIÊNG TƯ','Minh bạch thông tin. <em>Tôn trọng quyền riêng tư.</em>',
 'Chỉ cung cấp những thông tin cần thiết để liên hệ, xử lý hồ sơ và giao dịch khi hệ thống có đủ điều kiện vận hành.')+
 '<div class="e4-grid e4-grid-two">'+panel('Thông tin cần thiết','<p>Khi tạo giao dịch hợp lệ, cổng hồ sơ có thể cần tên liên hệ, số điện thoại, thông tin đơn và nội dung yêu cầu. Danh sách mẫu iPhone quan tâm trên website chỉ lưu ID mẫu trong sessionStorage.</p>')+
 panel('Bảo vệ mã truy cập','<p>Mã truy cập riêng là khóa để tra cứu; không chia sẻ công khai và không nhập vào trang hoặc đường dẫn không đúng. Cổng backend kiểm tra cả mã hồ sơ, mã bí mật và quyền dữ liệu.</p>')+
 panel('Chỉnh sửa hoặc phản ánh','<p>Liên hệ trực tiếp để đề nghị kiểm tra, điều chỉnh hoặc xử lý thông tin đã cung cấp. Phương án và thời hạn xử lý thực tế phụ thuộc căn cứ pháp lý và năng lực lưu trữ được nghiệm thu.</p>')+
 panel('Không yêu cầu thông tin nhạy cảm','<p>Không yêu cầu OTP, mật khẩu ngân hàng, Apple ID hay giấy tờ cá nhân không cần thiết khi chỉ tư vấn giá. Không đăng công khai IMEI đầy đủ hoặc ảnh chứa thông tin riêng tư.</p>')+'</div>'+notice('Đây là thông tin hướng dẫn trước kích hoạt. Nội dung chính sách dữ liệu chính thức phải được phê duyệt riêng trước khi xử lý giao dịch thực.')+
 '<nav class="e4-related">'+link('lien-he.html','Liên hệ shop')+link('chinh-sach.html','Chính sách giao dịch')+'</nav>',
 'Thông tin về bảo vệ dữ liệu, mã tra cứu và quyền riêng tư, không phải chính sách pháp lý đã phê duyệt.')
 pages['gioi-thieu.html']=(
 'Giới thiệu Chung Tín Apple',
 intro('VỀ CHUNG TÍN APPLE','Rõ từng chiếc. <em>Tín từng lời.</em>',
 'Chung Tín Apple định hướng kinh doanh iPhone online, trao đổi trực tiếp với khách về nhu cầu, nguồn hàng, tình trạng máy và điều kiện giao dịch.')+
 '<div class="e4-grid e4-grid-three">'+panel('Tư vấn trực tiếp','<p>Trao đổi cùng chủ shop để chọn mẫu iPhone phù hợp nhu cầu sử dụng và ngân sách.</p>')+
 panel('Thông tin minh bạch','<p>Ảnh minh họa được phân biệt với ảnh chiếc thật; tình trạng và khả năng giao máy phải được xác minh.</p>')+
 panel('Hậu mãi có trách nhiệm','<p>Điều kiện giao nhận, bảo hành và hỗ trợ cần được xác nhận trong hồ sơ đúng chiếc.</p>')+'</div>'+notice('Shop đang ở giai đoạn chuẩn bị hệ thống. Không công bố showroom, đội ngũ nhân viên, đánh giá khách hàng hoặc hàng tồn kho giả.')+
 '<nav class="e4-related">'+link('iphone.html','Khám phá iPhone')+link('lien-he.html','Liên hệ Chung Tín Apple')+'</nav>',
 'Giới thiệu mô hình kinh doanh iPhone online và giá trị minh bạch của Chung Tín Apple.')
 # The existing policy fragment links and owner-approved placeholders must remain valid.
 policies=[
 ('bao-hanh','Bảo hành','Thời hạn, phạm vi, loại trừ và điều kiện được xác nhận theo từng chiếc và policy snapshot tại thời điểm mua. Định hướng sáu tháng và ưu tiên đổi lỗi bảy ngày chưa phải cam kết chung.', 'bao-hanh.html'),
 ('doi-tra','Đổi trả & hoàn tiền','Tiếp nhận yêu cầu, kiểm tra điều kiện, xác minh bàn giao máy và đối soát nghĩa vụ tài chính là các bước riêng. Chỉ ghi hoàn tiền khi có bằng chứng thực nhận/chi trả phù hợp.', 'doi-tra.html'),
 ('giao-nhan','Giao nhận','Shop hoạt động online. Phạm vi giao trực tiếp, phí, kiểm máy và phương thức liên tỉnh được báo trước từng đơn. Không mặc định miễn phí toàn quốc hoặc COD.', 'giao-nhan.html'),
 ('thanh-toan','Thanh toán','Chỉ chuyển tiền theo hướng dẫn hiệu lực của đơn hợp lệ, kiểm tra người thụ hưởng trong ứng dụng ngân hàng; khách báo chuyển khoản chưa đồng nghĩa shop đã thu tiền.', 'thanh-toan.html'),
 ('thu-cu','Thu cũ đổi mới','Giá thu dự kiến theo khai báo, có thời hạn. Phải kiểm máy, đối chiếu quyền sở hữu, chiếc muốn lên đời và các khoản bù trước khi xác nhận.', 'thu-cu-doi-moi.html'),
 ('du-lieu','Bảo vệ dữ liệu','Chỉ yêu cầu dữ liệu cần thiết, dùng capability cho tra cứu và không chia sẻ mã truy cập, OTP hay ảnh giấy tờ không cần thiết. Chính sách chính thức chờ phê duyệt.', 'bao-ve-du-lieu.html'),
 ('khieu-nai','Tiếp nhận phản ánh','Có thể liên hệ trực tiếp hoặc gửi yêu cầu hỗ trợ trong Portal khi đã được nghiệm thu. Không công khai dữ liệu riêng tư trong bình luận.', 'ho-tro.html'),
 ('lien-he','Liên hệ hỗ trợ','Hotline và Zalo chính thức do chủ shop xác nhận. Liên hệ để thống nhất lịch và địa điểm trước khi kiểm máy.', 'lien-he.html')]
 toc='<nav class="e4-policy-toc" aria-label="Các mục chính sách">'+''.join('<a href="#'+id+'">'+e(t)+'</a>' for id,t,_,_ in policies)+'</nav>'
 # When the owner has formally approved policy text, preserve their exact authoritative wording.
 approved=c.get('approvedPolicyText',{}) if c.get('features',{}).get('policiesApproved') else {}
 content=''.join(panel(t,'<p>'+e(str(approved.get(id,desc)))+'</p><a class="e4-text-link" href="'+e(path)+'">Đọc hướng dẫn chi tiết →</a>',id) for id,t,desc,path in policies)
 pages['chinh-sach.html']=(
 'Chính sách & thông tin giao dịch',
 intro('THÔNG TIN GIAO DỊCH','Rõ điều kiện. <em>An tâm quyết định.</em>',
 'Thông tin dưới đây mang tính hướng dẫn trước kích hoạt, không thay thế các điều khoản được chủ shop phê duyệt và lưu vào hồ sơ từng giao dịch.')+
 notice('Chưa bật giao dịch thực; các điều kiện bảo hành, giao hàng, thanh toán và đổi trả chưa được công bố như cam kết vô điều kiện.')+
 '<div class="e4-policy-layout">'+toc+'<div class="e4-policy-content">'+content+'</div></div>'+safe_note()+
 '<nav class="e4-related">'+link('faq.html','Câu hỏi thường gặp')+link('ho-tro.html','Liên hệ hỗ trợ')+'</nav>',
 'Thông tin chính sách bảo hành, đổi trả, giao nhận, thanh toán, thu cũ và bảo vệ dữ liệu đang chờ phê duyệt.')
 # Persist from the generator; no manual modification of ban-dang/.
 for name,(title,body,desc) in pages.items():
  html=page(c,title,body,path=name,description=desc)
  html=html.replace('</head>','<link rel="stylesheet" href="./assets/aftercare-e4.css"></head>',1)
  atomic_write(root/name,html)
 return list(pages)
