#!/usr/bin/env python3
"""Build real static pages; preserve formulas, prices, and the source home application."""
from pathlib import Path
import json,re,sys
from common import ROOT,load,atomic_write,generate_config
from storefront import e,page,footer,contact
from home_layout import apply_home_layout
from product_detail import detail

def build(root=ROOT):
    legacy=root/'tools/mau/legacy-application.mau.html'
    if legacy.is_file():
        s=legacy.read_text(encoding='utf-8')
        for tid,filename in [('gia-hom-nay','gia.json'),('products-data','products.json'),('quy-tac-data','quy-tac.json')]:
            pattern=r'(<script type="application/json" id="'+tid+r'">\s*)(.*?)(\s*</script>)'
            data=json.dumps(load(root/filename),ensure_ascii=False,indent=2).replace('</','<\\/')
            s=re.sub(pattern,lambda m:m[1]+data+m[3],s,count=1,flags=re.S)
        atomic_write(root/'index.html',s)
    c=load(root/'thong-tin.json');generate_config(root);g=load(root/'gia.json');products=load(root/'products.json')['products'];links=[]
    (root/'may').mkdir(exist_ok=True)
    for p in products:
        pid=p['id'];item=g['catalog'][pid];image=f'../images/products/{pid}.webp'
        if not (root/'images/products'/f'{pid}.webp').exists():image='../images/icons/apple-touch-icon.png'
        storage=(re.search(r'(64GB|128GB|256GB|512GB|1TB)',p['name'],re.I) or [None,''])[1]
        desc=f"{p['name']}: xem hình ảnh minh họa, dung lượng, màu và tư vấn thu cũ lên đời cùng Chung Tín Apple."
        body,mobile=detail(root,p,item,g,products,c)
        name='may/'+pid+'.html';atomic_write(root/name,page(c,p['name'],body,'..',desc,p,name,mobile));links.append(name)
    for old in (root/'may').glob('*.html'):
        if str(old.relative_to(root)) not in links:old.unlink()
    defs={
      'dat-hang.html':('Tư vấn & đặt iPhone','order','Chọn đúng chiếc. An tâm trước khi chốt.','Bạn đang quan tâm đến một chiếc iPhone? Nhắn Chung Tín Apple để kiểm tra tình trạng máy, giá bán và cách nhận máy.','Chọn chiếc & đặt máy'),
      'thanh-toan.html':('Hỗ trợ thanh toán','payment','Kiểm tra đúng đơn trước khi chuyển khoản.','Chuẩn bị mã đơn để shop hỗ trợ. Chỉ chuyển tiền theo hướng dẫn còn hiệu lực của đúng đơn hàng; không chuyển chỉ từ ảnh QR được chia sẻ lại.','Tra đơn để thanh toán'),
      'tra-cuu.html':('Tra cứu phiếu & đơn hàng','lookup','Theo dõi yêu cầu của bạn.','Dùng mã hồ sơ cùng mã truy cập riêng được cấp khi gửi yêu cầu. Cần hỗ trợ tìm lại hồ sơ? Nhắn Zalo hoặc gọi trực tiếp cho shop.','Tra cứu hồ sơ'),
      'bao-hanh.html':('Bảo hành & hỗ trợ sau bán','warranty','Shop đồng hành cùng chiếc iPhone của bạn.','Khi cần kiểm tra bảo hành, đổi trả hoặc hỗ trợ sử dụng, hãy chuẩn bị mã đơn hoặc hồ sơ mua máy để shop tiếp nhận và kiểm tra điều kiện áp dụng.','Tra cứu bảo hành')}
    cart_body = """<section class="e3-cart-intro" aria-labelledby="e3-cart-title"><p class="eyebrow">CHUNG TÍN APPLE · DANH SÁCH QUAN TÂM</p><h1 id="e3-cart-title">Giỏ lựa chọn iPhone</h1><p>Đây là danh sách mẫu máy bạn quan tâm, lưu tạm trong phiên trình duyệt. Danh sách không giữ hàng, không có giá xác nhận và không gửi thông tin cá nhân.</p><ol class="e3-steps"><li><strong>01</strong> Chọn mẫu iPhone</li><li><strong>02</strong> Shop kiểm tra đúng chiếc và nguồn</li><li><strong>03</strong> Xác nhận giá, giao nhận và điều khoản</li><li><strong>04</strong> Checkout bảo vệ bằng mã truy cập</li></ol><p id="e3-cart-summary" role="status">Đang tải lựa chọn…</p><p class="e3-order-warning">Chỉ có đơn hợp lệ khi hệ thống phía shop xác nhận và cấp mã đơn. Thông báo chuyển khoản không tự xác nhận đã nhận tiền.</p></section><section class="e3-cart-list" id="e3-cart-items" aria-label="Các mẫu máy đã lưu"></section><p id="e3-cart-feedback" role="status" aria-live="polite"></p><div class="e3-cart-actions"><a class="button" id="e3-cart-checkout" href="https://zalo.example.invalid/0000000000" target="_blank" rel="noopener noreferrer">Nhắn Zalo kiểm tra máy</a><a class="button secondary" href="iphone.html">Xem thêm iPhone</a></div>"""
    atomic_write(root/'gio-hang.html', page(c,'Giỏ lựa chọn iPhone',cart_body,path='gio-hang.html',description='Lưu những mẫu iPhone quan tâm. Giá, nguồn hàng và quyền giữ máy được shop xác nhận trước khi đặt.'))
    links.append('gio-hang.html')
    for name,(title,view,h1,desc,cta) in defs.items():
        body=f'''<section class="intro"><p class="eyebrow">CHUNG TÍN APPLE · HỖ TRỢ</p><h1>{h1}</h1><p class="subtitle">{desc}</p><p id="connection-status" class="notice">Nhắn Zalo để Chung Tín Apple kiểm tra và tư vấn trực tiếp.</p><div class="actions"><a id="portal-link" class="button" data-view="{view}" data-enabled-label="{e(cta)}" href="{e(c['zaloUrl'])}">Chat Zalo ngay</a><a class="button secondary" href="tel:{c['phoneInternational']}">Gọi {c['hotlineDisplay']}</a></div></section><section class="panel"><h2>{'Xác nhận tiền thực nhận' if view=='payment' else 'Thông tin bạn nên chuẩn bị'}</h2><p>{'Quét QR hoặc bấm “Tôi đã chuyển khoản” chỉ là thao tác gửi thông báo. Shop chỉ xác nhận đã thanh toán sau khi đối chiếu tiền thực nhận.' if view=='payment' else 'Mẫu máy bạn quan tâm hoặc mã hồ sơ đã được cấp. Không đăng công khai mã truy cập, số IMEI đầy đủ hay ảnh giấy tờ.'}</p><p>Chung Tín Apple không yêu cầu mật khẩu ngân hàng, mã OTP hoặc mã PIN của bạn.</p></section>'''
        if view=='order':
            body += '<section class="e3-cart-intro" aria-labelledby="e3-guest-title"><h2 id="e3-guest-title">Mua không cần tài khoản</h2><ol class="e3-steps"><li>01 · Chọn đúng chiếc</li><li>02 · Kiểm tra nguồn, giá và phí</li><li>03 · Xác nhận điều khoản và thông tin liên hệ</li><li>04 · Nhận mã đơn bảo mật khi hệ thống xác nhận</li></ol><p>Không cần đăng ký, mật khẩu, OTP hoặc Apple ID. Khi tính năng được phép vận hành, bước nhập thông tin và checkout preview mở qua cổng hồ sơ được bảo vệ. Trang này không tự tạo đơn.</p><a class="button secondary" href="gio-hang.html">Xem giỏ lựa chọn</a></section>'
        if view=='payment':
            body += '<section class="e3-cart-intro" aria-labelledby="e3-payment-title"><h2 id="e3-payment-title">Các trạng thái thanh toán cần phân biệt</h2><ol class="e3-steps"><li>Chờ thanh toán</li><li>Khách báo đã chuyển</li><li>Shop kiểm tra thực nhận</li><li>Đối soát hợp lệ mới đủ điều kiện bàn giao</li></ol><p>Chuyển khoản sai tham chiếu, chuyển thừa hoặc đến muộn phải được xử lý riêng. Không có QR hoặc số tiền chuyển tự động khi chưa có đơn hợp lệ.</p><p>Thanh toán tiền mặt: chủ shop phải xác minh thực nhận và ghi chứng từ; không coi lời khai là xác nhận đã thu tiền.</p></section>'
        atomic_write(root/name,page(c,title,body,description=desc,path=name));links.append(name)
    sections=[('bao-hanh','Bảo hành','Bảo hành được xác nhận theo chiếc máy và hồ sơ giao dịch. Đề nghị shop nêu rõ phạm vi áp dụng, ngày bắt đầu và ngày hết hạn trước khi mua.'),('doi-tra','Đổi trả & hoàn tiền','Liên hệ shop cùng mã đơn và tình trạng máy. Điều kiện tiếp nhận, kiểm tra và khoản hoàn được trao đổi trước khi xử lý; yêu cầu hỗ trợ không đồng nghĩa đã được duyệt đổi trả.'),('giao-nhan','Giao nhận','Thống nhất địa điểm, lịch nhận và mọi khoản phí trước khi xác nhận đơn. Không chuyển tiền theo yêu cầu không rõ mã đơn hoặc người nhận.'),('thu-cu','Thu cũ đổi mới','Giá thu dự kiến được tính theo thông tin bạn cung cấp. Shop kiểm tra máy thực tế, giải thích chênh lệch nếu có và xác nhận tiền bù trước giao dịch. Phiếu dự kiến không tự giữ giá hoặc giữ máy.'),('thanh-toan','Thanh toán','Chỉ chuyển theo hướng dẫn còn hiệu lực của đúng đơn. Kiểm tra người thụ hưởng, số tài khoản, số tiền và nội dung trong ứng dụng ngân hàng. Shop đối chiếu tiền thực nhận rồi mới xác nhận thanh toán.'),('du-lieu','Bảo vệ thông tin của bạn','Tên, số liên hệ và tình trạng máy do bạn chủ động gửi được dùng để xử lý tư vấn hoặc giao dịch. Không cung cấp mật khẩu, OTP, PIN, ảnh giấy tờ hoặc IMEI đầy đủ khi chỉ hỏi giá. Liên hệ shop để đề nghị kiểm tra, chỉnh sửa hoặc xử lý dữ liệu của mình.'),('khieu-nai','Tiếp nhận phản ánh','Gửi mã hồ sơ, nội dung cần hỗ trợ và thời điểm thuận tiện để liên hệ. Cửa hàng kiểm tra thông tin và trao đổi hướng xử lý trực tiếp; không đăng dữ liệu riêng tư trong bình luận công khai.'),('lien-he','Liên hệ hỗ trợ','Hotline / Zalo: '+c['hotlineDisplay']+'. Liên hệ để thống nhất địa điểm và lịch hẹn trước khi đến.')]
    # Approved policy text is optional explicit owner input. Plain text is escaped, never HTML-injected.
    approved=c.get('approvedPolicyText',{}) if c.get('features',{}).get('policiesApproved') else {}
    body='<section class="intro"><p class="eyebrow">THÔNG TIN GIAO DỊCH</p><h1>Rõ thông tin.<br>An tâm lựa chọn.</h1><p class="subtitle">Trước khi giao dịch, shop sẽ trao đổi điều kiện áp dụng cho đúng chiếc máy và nhu cầu của bạn.</p></section><div class="policy-layout"><nav class="policy-toc" aria-label="Nội dung thông tin giao dịch">'+''.join(f'<a href="#{id}">{e(title)}</a>' for id,title,_ in sections)+'</nav><div class="policy-content">'+''.join(f'<section class="panel" id="{id}"><h2>{e(title)}</h2><p>{e(approved.get(id,text))}</p></section>' for id,title,text in sections)+'</div></div>'
    atomic_write(root/'chinh-sach.html',page(c,'Chính sách & thông tin giao dịch',body,path='chinh-sach.html',description='Thông tin mua iPhone, thu cũ, bảo hành, giao nhận, thanh toán và hỗ trợ tại Chung Tín Apple.'));links.append('chinh-sach.html')
    body=f'<section class="intro"><p class="eyebrow">TRAO ĐỔI TRỰC TIẾP</p><h1>Chung Tín Apple<br>luôn sẵn kênh liên hệ.</h1><p class="subtitle">Tìm iPhone, định giá máy cũ hay cần hỗ trợ sau bán? Gửi mẫu máy hoặc mã hồ sơ để shop kiểm tra và tư vấn.</p><div class="actions">{contact(c)}<a class="button secondary" href="tel:{c["phoneInternational"]}">Gọi {c["hotlineDisplay"]}</a></div></section>'
    atomic_write(root/'lien-he.html',page(c,'Liên hệ Chung Tín Apple',body,path='lien-he.html',description='Liên hệ Chung Tín Apple qua hotline 0000 000 000 hoặc Zalo để được tư vấn iPhone và thu cũ đổi mới.'));links.append('lien-he.html')
    atomic_write(root/'404.html',page(c,'Không tìm thấy trang','<section class="intro"><h1>Trang này chưa tìm thấy.</h1><p class="subtitle">Quay lại danh mục iPhone hoặc nhắn shop để được hỗ trợ.</p><div class="actions"><a class="button" href="./index.html">Xem danh mục iPhone</a>'+contact(c,'Hỏi shop',True)+'</div></section>',path='404.html'))
    # E4 static aftercare pages. Apps Script remains the only source of live status and mutations.
    from aftercare_e4 import build as build_aftercare_e4
    links.extend(n for n in build_aftercare_e4(root,c) if n not in links)
    # Home source stays editable; only the shared footer and indexing metadata are generated.
    source=(root/'index.html').read_text();source=re.sub(r'<footer\b[^>]*id="ct-footer"[^>]*>.*?</footer>',lambda _:footer(c),source,count=1,flags=re.S)
    # Attribute order in old source may differ.
    source=re.sub(r'<footer\b[^>]*class="ct-footer-4col"[^>]*>.*?</footer>',lambda _:footer(c),source,count=1,flags=re.S)
    domain=c.get('siteUrl','').rstrip('/');allowed=bool(domain and c.get('publication',{}).get('searchIndexApproved') and c.get('features',{}).get('policiesApproved'))
    source=re.sub(r'<meta name="robots"[^>]*>','<meta name="robots" content="'+('index,follow' if allowed else 'noindex,nofollow')+'">',source,count=1)
    home_title='Chung Tín Apple | iPhone mới, iPhone cũ & Thu cũ đổi mới'
    source=re.sub(r'<meta property="og:title"[^>]*>', '<meta property="og:title" content="'+e(home_title)+'">',source,count=1)
    source=re.sub(r'<meta property="og:url"[^>]*>', '<meta property="og:url" content="'+e(domain+'/index.html')+'">' if domain else '',source,count=1)
    source=re.sub(r'<link rel="canonical"[^>]*>', '<link rel="canonical" href="'+e(domain+'/index.html')+'">' if domain else '',source,count=1)
    source=apply_home_layout(root,source,c)
    atomic_write(root/'index.html',source)
    catalog_source=source.replace('ct-premium e-home','ct-premium e-catalog-page',1)
    catalog_source=re.sub(r'<title>.*?</title>','<title>Danh mục iPhone | Chung Tín Apple</title>',catalog_source,count=1)
    catalog_source=catalog_source.replace('href="#sec-wizard-dinh-gia"','href="index.html#sec-wizard-dinh-gia"')
    catalog_source=catalog_source.replace(domain+'/index.html',domain+'/iphone.html') if domain else catalog_source
    atomic_write(root/'iphone.html',catalog_source)
    links.append('iphone.html')
    atomic_write(root/'robots.txt','User-agent: *\n'+('Allow: /\nSitemap: '+domain+'/sitemap.xml\n' if allowed else 'Disallow: /\n'))
    urls=['index.html']+links
    atomic_write(root/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+(''.join('<url><loc>'+e(domain+'/'+u)+'</loc></url>' for u in urls) if allowed else '')+'</urlset>\n')
    # Keep the policy template identical to its real generator, not a stale customer page.
    atomic_write(root/'tools/mau/chinh-sach.mau.html','<!-- Chính sách được tạo bởi tools/dung-trang.py; nội dung do chủ shop duyệt tại thong-tin.json / approvedPolicyText. -->\n')
    # RC3-E5: conservative SEO and inclusive UI after all generators finish.
    from seo_e5 import apply as apply_seo_e5
    apply_seo_e5(root,c)
    from bplus import build as build_bplus
    links.extend(build_bplus(root,c))
    return links
if __name__=='__main__':
    try:print('Đã tạo',len(build()),'trang. Bảng giá và công thức được giữ nguyên.')
    except Exception as err:print('LỖI TẠO TRANG:',err,file=sys.stderr);sys.exit(1)
