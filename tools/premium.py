"""RC3-E shared markup; standard library only. No commercial activation."""
import html,json,re

def esc(v): return html.escape(str(v),quote=True)
PATHS={
 'shield':'<path d="M12 3 3 7v5c0 5 6 9 9 10 3-1 9-5 9-10V7Z"/><path d="m8 12 3 3 5-6"/>',
 'swap':'<path d="M4 7h15l-4-4M20 17H5l4 4M20 7l-1 3M4 17l1-3"/>',
 'check':'<circle cx="12" cy="10" r="7"/><path d="m9 10 2 2 4-4M8 17l-2 5 6-3 6 3-2-5"/>',
 'chat':'<path d="M4 17V9a8 8 0 0 1 16 0v8M4 12H2v6h4v-6ZM20 12h2v6h-4v-6ZM20 18c0 3-4 4-7 4"/>',
 'truck':'<path d="M2 5h12v12H2ZM14 9h4l4 4v4h-8"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>',
 'search':'<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>',
 'bag':'<path d="M5 7h14l2 15H3ZM8 8V5a4 4 0 0 1 8 0v3"/>',
 'user':'<circle cx="12" cy="7" r="4"/><path d="M4 22v-2a8 8 0 0 1 16 0v2Z"/>',
 'heart':'<path d="M12 21 3 12C-3 4 7-2 12 6c5-8 15-2 9 6Z"/>',
 'phone':'<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M10 5h4M11 19h2"/>'}
def icon(name):
 return '<svg class="e-icon" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+PATHS.get(name,PATHS['check'])+'</svg>'
def info_bar():
 return '<div class="e-info-bar"><div>'+''.join('<span>'+icon(i)+t+'</span>' for i,t in [('shield','Thông tin máy minh bạch'),('check','Chính sách rõ ràng'),('swap','Kiểm máy trước thanh toán'),('chat','Tư vấn tận tâm')])+'</div></div>'
def page_header(c,prefix):
 links=[('iphone.html','Tất cả iPhone'),('iphone.html?group=new','iPhone mới'),('iphone.html?group=used','iPhone đã sử dụng'),('index.html#sec-wizard-dinh-gia','Thu cũ đổi mới'),('gio-hang.html','Giỏ lựa chọn'),('bao-hanh.html','Bảo hành'),('chinh-sach.html','Chính sách'),('lien-he.html','Liên hệ')]
 nav=''.join('<a href="'+prefix+u+'">'+t+'</a>' for u,t in links)
 return info_bar()+f'<header class="store-header"><div class="store-header-inner"><a class="store-brand" href="{prefix}index.html"><img class="bi-brand-logo" src="{prefix}assets/brand/logo-horizontal.svg" width="200" height="65" alt="CHUNG TÍN APPLE"><span class="e-brand-slogan">Rõ từng chiếc. Tín từng lời.</span></a><form class="store-search" action="{prefix}iphone.html" method="get" role="search"><input type="search" name="q" aria-label="Tìm iPhone" placeholder="Tìm iPhone, dung lượng, màu…"><button type="submit" aria-label="Tìm sản phẩm">{icon('search')}</button></form><div class="e-header-actions"><a href="{prefix}tra-cuu.html" aria-label="Tra cứu đơn hàng">{icon('user')}<span>Tra cứu đơn</span></a><a href="{esc(c['zaloUrl'])}" aria-label="Tư vấn Zalo, mở trong tab mới" target="_blank" rel="noopener noreferrer">{icon('chat')}<span>Tư vấn Zalo</span></a></div><details class="rc3a-page-menu"><summary aria-label="Menu">☰</summary><nav aria-label="Điều hướng điện thoại">{nav}</nav></details></div><nav class="store-nav e-desktop-nav" aria-label="Điều hướng chính">{nav}</nav></header>'
def page_footer(c,prefix):
 return f'<footer id="ct-footer" class="store-footer"><div class="store-footer-inner"><div class="e-footer-brand"><img src="{prefix}assets/brand/logo-horizontal.svg" width="210" height="69" alt="CHUNG TÍN APPLE"><p class="e-footer-slogan">Rõ từng chiếc. Tín từng lời.</p><p>iPhone mới, iPhone đã qua sử dụng và thu cũ đổi mới. Trao đổi trực tiếp cùng chủ shop để chọn máy phù hợp.</p></div><div><h2 class="e-footer-title">Khám phá iPhone</h2><div class="footer-links"><a href="{prefix}iphone.html">Tất cả iPhone</a><a href="{prefix}iphone.html?group=new">iPhone mới</a><a href="{prefix}iphone.html?group=used">iPhone đã qua sử dụng</a><a href="{prefix}index.html#sec-wizard-dinh-gia">Định giá máy cũ</a></div></div><div><h2 class="e-footer-title">Chính sách & hỗ trợ</h2><div class="footer-links"><a href="{prefix}chinh-sach.html#bao-hanh">Bảo hành</a><a href="{prefix}doi-tra.html">Đổi trả & hoàn tiền</a><a href="{prefix}tra-cuu-bao-hanh.html">Tra cứu bảo hành</a><a href="{prefix}faq.html">Câu hỏi thường gặp</a><a href="{prefix}chinh-sach.html#giao-nhan">Giao nhận</a><a href="{prefix}tra-cuu.html">Tra cứu hồ sơ</a></div></div><div><h2 class="e-footer-title">Trao đổi với shop</h2><div class="footer-links"><a href="tel:{esc(c['phoneInternational'])}">{esc(c['hotlineDisplay'])}</a><a href="{esc(c['zaloUrl'])}" aria-label="Tư vấn Zalo, mở trong tab mới" target="_blank" rel="noopener noreferrer">Tư vấn Zalo</a><a href="https://social.example.invalid/@cta-demo" target="_blank" rel="noopener noreferrer">TikTok @cta-demo</a><a href="{prefix}lien-he.html">Liên hệ & hẹn xem máy</a></div></div></div><div class="e-footer-bottom"><span>CHUNG TÍN APPLE · Rõ thông tin, an tâm lựa chọn.</span><span>Giá, chiếc máy và chính sách được xác nhận trước giao dịch.</span></div></footer>'
def home_extras(root,source,c):
 products=json.loads((root/'products.json').read_text())['products']
 featured=[p for p in products if p.get('group')=='used'][:4]
 cards=''.join(f'<a class="e-featured-card" href="may/{esc(p["id"])}.html"><img src="images/products/{esc(p["id"])}.webp" width="400" height="300" loading="lazy" alt="{esc(p["name"])} — ảnh minh họa"><span>{esc(re.sub(r"\s*\([^)]*\)","",p["name"]))}</span><small>Khám phá máy <b aria-hidden="true">↗</b></small></a>' for p in featured)
 featured_html='<section class="e-featured e-home-only" id="e-featured"><div class="e-section-heading"><div><p class="e-kicker">TÌM CHIẾC IPHONE PHÙ HỢP</p><h2>iPhone nổi bật tại <span>CHUNG TÍN APPLE</span></h2></div><a href="iphone.html">Xem tất cả iPhone →</a></div><div class="e-featured-grid">'+cards+'</div><p class="e-section-note">Lựa chọn từ danh mục · Ảnh minh họa · Chưa xác nhận chiếc sẵn bán.</p></section>'
 old=r'<!-- E1:featured:start -->.*?<!-- E1:featured:end -->'
 chunk='<!-- E1:featured:start -->'+featured_html+'<!-- E1:featured:end -->\n'
 if re.search(old,source,re.S): source=re.sub(old+r'\s*',lambda m:chunk,source,count=1,flags=re.S)
 else: source=source.replace('<!-- RC3A:catalog:start -->',chunk+'<!-- RC3A:catalog:start -->',1)
 editorial='<section class="e-editorial e-home-only"><div class="e-brand-band"><h2>Vì sao chọn<br>CHUNG TÍN APPLE?</h2><div>'+icon('heart')+'<strong>Uy tín từ tâm</strong><span>Trao đổi trực tiếp cùng chủ shop</span></div><div>'+icon('shield')+'<strong>Minh bạch</strong><span>Tình trạng, giá và điều kiện rõ ràng</span></div><div>'+icon('chat')+'<strong>Trách nhiệm sau bán</strong><span>Giữ hồ sơ để tiếp nhận hỗ trợ</span></div></div><div class="e-service-cards"><a href="#sec-wizard-dinh-gia">'+icon('swap')+'<h3>Thu cũ đổi mới</h3><p>Ước tính theo tình trạng. Giá chốt sau khi kiểm tra máy và xác nhận điều kiện.</p><b>Định giá máy cũ →</b></a><a href="chinh-sach.html#bao-hanh">'+icon('shield')+'<h3>Bảo hành & hậu mãi</h3><p>Đọc rõ phạm vi áp dụng cho từng chiếc trước khi quyết định giao dịch.</p><b>Xem thông tin →</b></a><a href="'+esc(c['zaloUrl'])+'" target="_blank" rel="noopener noreferrer">'+icon('chat')+'<h3>Tư vấn chọn máy</h3><p>Cùng chủ shop tìm iPhone phù hợp nhu cầu sử dụng và ngân sách của bạn.</p><b>Nhắn Zalo →</b></a></div></section>'
 chunk='<!-- E1:editorial:start -->'+editorial+'<!-- E1:editorial:end -->\n'
 pat=r'<!-- E1:editorial:start -->.*?<!-- E1:editorial:end -->\s*'
 if re.search(pat,source,re.S): source=re.sub(pat,lambda m:chunk,source,count=1,flags=re.S)
 else: source=source.replace('<section class="ct-wizard-showcase',chunk+'<section class="ct-wizard-showcase',1)
 faq='<section class="e-faq e-home-only"><div><p class="e-kicker">CÙNG BẠN CHỌN MÁY</p><h2>Rõ thông tin.<br>An tâm lựa chọn.</h2><p>Cần hỏi kỹ hơn? Trao đổi trực tiếp với chủ shop.</p><a class="e-btn" href="'+esc(c['zaloUrl'])+'" target="_blank" rel="noopener noreferrer">Tư vấn qua Zalo</a></div><div>'+''.join('<details><summary>'+q+'</summary><p>'+a+'</p></details>' for q,a in [('Ảnh sản phẩm có phải ảnh chiếc máy đang bán?','Ảnh mẫu được ghi rõ là ảnh minh họa. Ảnh từng chiếc chỉ hiển thị khi đã được xác minh và được phép công khai.'),('Tôi có thể kiểm tra máy trước khi thanh toán?','Shop và bạn thống nhất đúng chiếc, lịch hẹn và điều kiện kiểm tra trước khi giao dịch. Không chuyển tiền chỉ dựa vào ảnh minh họa.'),('Bảo hành áp dụng như thế nào?','Phạm vi và thời hạn cần được xác nhận cho đúng chiếc trong hồ sơ giao dịch. Các đề xuất chưa đủ điều kiện không tự trở thành cam kết.'),('Giá thu cũ trên website đã là giá chốt chưa?','Đó là giá dự kiến theo thông tin khai báo và thời hạn bảng giá. Shop kiểm máy, đối chiếu quyền sở hữu và xác nhận lại trước giao dịch.')])+'</div></section>'
 chunk='<!-- E1:faq:start -->'+faq+'<!-- E1:faq:end -->\n'
 pat=r'<!-- E1:faq:start -->.*?<!-- E1:faq:end -->\s*'
 if re.search(pat,source,re.S): source=re.sub(pat,lambda m:chunk,source,count=1,flags=re.S)
 else: source=source.replace('<footer id="ct-footer"',chunk+'<footer id="ct-footer"',1)
 return source
