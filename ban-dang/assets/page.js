/* Customer page behavior. Static pages never record business transactions. */
(function(){'use strict';const c=window.CT_PUBLIC;if(!c)return;
 // A new commercial operation and access to an existing case have different gates.
 // Portal/backend enforce capability for every protected read/write.
 const endpointOK=()=>typeof c.leadEndpoint==='string'&&/^https:\/\/script\.google\.com\/macros\/s\/[A-Za-z0-9_-]+\/exec$/.test(c.leadEndpoint);
 const ready=()=>Boolean(endpointOK()&&c.features?.liveAcceptance===true);
 const commercial=(feature)=>Boolean(ready()&&c.features?.policiesApproved===true&&c.features?.commercialActivation===true&&c.features?.[feature]===true);
 const aftercare=()=>ready(); // Historical obligations must survive closing new sales.
 document.querySelectorAll('[data-customer-feature]').forEach(el=>{el.hidden=!commercial(el.dataset.customerFeature);});
 const link=document.getElementById('portal-link'),status=document.getElementById('connection-status');
 if(link){const view=link.dataset.view||'lookup';
  const enabled=view==='order'?commercial('orders'):view==='payment'?commercial('payments'):(view==='warranty'||view==='lookup')?aftercare():false;
  if(enabled){const url=new URL(c.leadEndpoint);url.searchParams.set('view',view);
   // Only a catalog model ID, never an order ID, access key or customer data.
   const id=new URLSearchParams(location.search).get('productId');
   if(view==='order'&&id&&/^[a-z0-9_]{2,70}$/.test(id))url.searchParams.set('productId',id);
   link.href=url.href;link.textContent=link.dataset.enabledLabel||'Mở Portal bảo mật';
   if(status)status.textContent=view==='order'?'Chọn chiếc READY và xem điều kiện trước khi tạo đơn.':view==='payment'?'Tra cứu đơn hợp lệ trước khi nhận hướng dẫn thanh toán mới.':'Tra cứu hồ sơ bằng mã và capability riêng, không nhập mã tại website công khai.';
  }else{
   link.href=c.zaloUrl||'https://zalo.example.invalid/0000000000';link.textContent='Chat Zalo ngay';
   if(status)status.textContent=view==='order'||view==='payment'?'Chưa mở giao dịch mới trực tuyến. Hồ sơ cũ vẫn có thể được hỗ trợ qua mục Tra cứu hoặc Zalo.':'Chức năng trực tuyến đang chờ nghiệm thu. Nhắn Zalo để được hỗ trợ.';
  }
  link.target='_blank';link.rel='noopener noreferrer';
 }
 const price=document.getElementById('catalog-price'),mobile=document.getElementById('mobile-price');
 function checkPrice(){if(!price||price.dataset.managed==='detail')return;const age=CTCore.freshness(price.dataset.updated),valid=['FRESH','WARN'].includes(age)&&price.dataset.available==='true';price.textContent=valid?Number(price.dataset.value).toLocaleString('vi-VN')+' ₫':'Liên hệ báo giá';if(mobile)mobile.textContent=price.textContent;const n=document.getElementById('price-note');if(n)n.textContent=age==='WARN'?'Giá tham khảo cần kiểm tra lại. Shop xác nhận trước giao dịch.':valid?'Giá tham khảo; shop kiểm tra chiếc thực tế trước khi xác nhận.':'Liên hệ shop để nhận giá mới nhất.';}
 checkPrice();setInterval(checkPrice,60000);document.addEventListener('visibilitychange',checkPrice);window.addEventListener('focus',checkPrice);window.addEventListener('pageshow',checkPrice);
 const copy=document.getElementById('copy-product'),feedback=document.getElementById('feedback');
 if(copy&&!document.querySelector('[data-detail-root]'))copy.addEventListener('click',async()=>{const text='Xin chào CHUNG TÍN APPLE!\nTôi quan tâm '+copy.dataset.name+'\nMàu trong danh mục: '+copy.dataset.color+'\nGiá tham khảo: '+(price?price.textContent:'Liên hệ báo giá')+'\nNhờ shop kiểm tra chiếc thực tế và tư vấn giúp tôi.';try{await navigator.clipboard.writeText(text);feedback.textContent='Đã sao chép. Mở Zalo, dán và gửi để shop nhận được yêu cầu.';}catch(err){feedback.replaceChildren();const label=document.createElement('label');label.textContent='Chọn và sao chép nội dung dưới đây để gửi Zalo';const t=document.createElement('textarea');t.value=text;t.readOnly=true;t.rows=6;t.style.width='100%';label.append(t);feedback.append(label);t.select();}});
 const failedImageUrls=window.ctFailedImages||(window.ctFailedImages=new Set());
 function failImage(img){const url=img.currentSrc||img.src;if(url)failedImageUrls.add(url);img.hidden=true;const wrap=img.closest('.product-image-wrap,.related-card')||img.parentElement;if(wrap&&!wrap.querySelector('.image-unavailable')){const p=document.createElement('span');p.className='image-unavailable';p.textContent='Nhắn shop để xem ảnh máy';p.style.cssText='display:block;padding:20px;color:#58424d;font-size:13px';wrap.append(p);}}
 document.querySelectorAll('img:not(#detail-main-image)').forEach(img=>{if(failedImageUrls.has(img.src)){img.removeAttribute('src');failImage(img);}else{img.addEventListener('error',()=>failImage(img),{once:true});if(img.complete&&!img.naturalWidth)failImage(img);}});
})();
