/* RC3-B: presentation only. A verified display is not a purchase authorization.
 * Real reservation and final prices are re-read by Apps Script under its lock. */
(function(){'use strict';
 const node=document.getElementById('product-detail-data');if(!node)return;
 const D=JSON.parse(node.textContent),P=D.product,C=window.CT_PUBLIC,$=id=>document.getElementById(id);
 const cash=v=>Number(v).toLocaleString('vi-VN')+' ₫',failed=window.ctFailedImages||(window.ctFailedImages=new Set());
 let photoIndex=0;
 let snapshot=null,deadline=0,chosen=null,gallery=D.gallery,loading=false,generation=0,mediaEpoch=0,mediaDeadline=0,mediaWallDeadline=0;
 const enabled=()=>Boolean(C?.features?.orders&&C.features.liveAcceptance&&C.features.policiesApproved&&C.features.commercialActivation&&/^https:\/\/script\.google\.com\/macros\/s\/[A-Za-z0-9_-]+\/exec$/.test(C.leadEndpoint||''));
 const units=()=>snapshot&&performance.now()<deadline?snapshot.units.filter(u=>u.productId===P.id&&u.status==='READY'&&u.checked!==false):[];
 function safeImage(path){return typeof path==='string'&&/^images\/[A-Za-z0-9_\/-]+\.(webp|avif|png|jpe?g)$/i.test(path)&&!path.includes('..');}
 function safeMedia(photo){return photo?.controlled===true&&photo.kind==='ACTUAL'&&typeof photo.src==='string'&&photo.src.length<=560022&&/^data:image\/png;base64,[A-Za-z0-9+/]+={0,2}$/.test(photo.src);}
 function showPhoto(i){
  const photo=gallery[i];if(!photo)return;photoIndex=i;
  for(const id of ['detail-prev','detail-next'])if($(id))$(id).disabled=gallery.length<2;const img=$('detail-main-image'),url=safeMedia(photo)?photo.src:safeImage(photo.src)?new URL('../'+photo.src,document.baseURI).href:'';
  img.dataset.photoKind=photo.kind==='ACTUAL'?'ACTUAL':'ILLUSTRATION';img.hidden=false;img.style.display='';$('detail-image-fallback').hidden=true;
  img.alt=photo.label+' — '+(photo.kind==='ACTUAL'?'ảnh chiếc '+(chosen?.id||''):'ảnh minh họa');
  $('detail-photo-caption').textContent=photo.kind==='ACTUAL'?'Ảnh chiếc '+chosen.id+' được shop duyệt công khai.':'Ảnh minh họa màu/mẫu máy, không xác nhận tồn hoặc ngoại hình chiếc thật.';
  if(!url||failed.has(url)){img.removeAttribute('src');img.hidden=true;$('detail-image-fallback').hidden=false;}
  else img.src=url;
  document.querySelectorAll('#detail-thumbnails button').forEach((b,j)=>b.setAttribute('aria-pressed',String(j===i)));
 }
 function drawGallery(list){
  if($('detail-zoom-dialog')?.open)$('detail-zoom-dialog').close();
  gallery=list;$('detail-thumbnails').replaceChildren();
  list.forEach((p,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',p.label);b.title=p.label;b.className='detail-thumb';
   if(safeImage(p.src)||safeMedia(p)){const img=document.createElement('img');img.src=safeMedia(p)?p.src:'../'+p.src;img.alt='';img.width=56;img.height=56;img.loading='lazy';img.onerror=()=>{failed.add(img.src);img.remove();b.textContent='Ảnh '+(i+1);};b.append(img);}
   else b.textContent='Ảnh '+(i+1);
   b.onclick=()=>showPhoto(i);$('detail-thumbnails').append(b);
  });showPhoto(0);
 }
 // Gallery-only interactions; controlled photos close on expiry or media change.
 const zoom=$('detail-zoom-dialog');
 const stepPhoto=delta=>showPhoto((photoIndex+delta+gallery.length)%gallery.length);
 if($('detail-prev'))$('detail-prev').onclick=()=>stepPhoto(-1);
 if($('detail-next'))$('detail-next').onclick=()=>stepPhoto(1);
 if($('detail-zoom'))$('detail-zoom').onclick=()=>{const im=$('detail-main-image');if(!zoom||im.hidden||!im.getAttribute('src'))return;$('detail-zoom-image').src=im.src;$('detail-zoom-image').alt=im.alt;$('detail-zoom-caption').textContent=$('detail-photo-caption').textContent;zoom.showModal();};
 if($('detail-zoom-close'))$('detail-zoom-close').onclick=()=>zoom.close();
 if(zoom){zoom.addEventListener('close',()=>{$('detail-zoom-image').removeAttribute('src');$('detail-zoom').focus({preventScroll:true});});zoom.addEventListener('click',e=>{if(e.target===zoom){const r=zoom.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)zoom.close();}});}
 const frame=$('detail-main-image').closest('.product-image-wrap');
 if(frame){frame.addEventListener('keydown',e=>{if(e.target!==frame)return;if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();stepPhoto(e.key==='ArrowRight'?1:-1);}});let touch=null;frame.addEventListener('touchstart',e=>{touch=e.touches.length===1?{x:e.touches[0].clientX,y:e.touches[0].clientY}:null;},{passive:true});frame.addEventListener('touchend',e=>{if(!touch)return;const p=e.changedTouches[0],dx=p.clientX-touch.x,dy=p.clientY-touch.y;touch=null;if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.5)stepPhoto(dx<0?1:-1);},{passive:true});}
 $('detail-main-image').addEventListener('error',e=>{failed.add(e.target.src);e.target.hidden=true;$('detail-image-fallback').hidden=false;});
 function portalLink(unit){const u=new URL(C.leadEndpoint);u.searchParams.set('view','order');u.searchParams.set('productId',P.id);if(unit)u.searchParams.set('unitId',unit.id);return u.href;}
 function action(){
  const buy=$('detail-buy'),mobile=$('detail-mobile-buy');let href=C.zaloUrl,label='Tư vấn chọn máy';
  if(enabled()&&chosen&&units().some(u=>u.id===chosen.id)&&snapshot.ordersEnabled){href=portalLink(chosen);label='Mua ngay';}
  else if(enabled()&&!snapshot){href=portalLink();label='Kiểm tra chiếc & đặt máy';}
  for(const el of [buy,mobile]){el.href=href;el.textContent=label;}
 }
 function paintPrice(){
  if(!node.isConnected)return;
  const fresh=['FRESH','WARN'].includes(CTCore.freshness(D.updatedAt));
  const real=chosen&&units().some(u=>u.id===chosen.id)&&Number.isSafeInteger(chosen.price)&&chosen.price>0;
  const value=real?cash(chosen.price):fresh&&D.available?cash(D.price):'Liên hệ báo giá';
  $('catalog-price').textContent=value;$('mobile-price').textContent=value;
  $('detail-price-label').textContent=real?'Giá của chiếc '+chosen.id:'Giá tham khảo mẫu';
  $('detail-mobile-label').textContent=real?'Giá chiếc đã chọn':'Giá tham khảo';
  $('price-note').textContent=real?'Shop kiểm tra lại giá và quyền giữ chiếc tại bước xác nhận đặt máy.':fresh?'Giá theo mẫu niêm yết; không thay thế xác nhận đúng chiếc.':'Liên hệ shop để nhận giá mới nhất.';
  action();
 }
 function line(label,value){const div=document.createElement('div'),a=document.createElement('span'),b=document.createElement('strong');a.textContent=label;b.textContent=value||'Chưa xác minh';div.append(a,b);$('detail-unit-info').append(div);}
 function choose(){
  mediaEpoch++;mediaDeadline=0;mediaWallDeadline=0;chosen=units().find(u=>u.id===$('detail-unit').value)||null;$('detail-unit-info').replaceChildren();
  if(chosen){const u=chosen;line('Mã chiếc',u.id);line('Màu chiếc',u.colorVerified===false?'Chưa xác minh':u.color);line('Dung lượng',u.storage);line('Tình trạng',u.conditionVerified===false?'Chưa xác minh':u.condition);line('Pin',u.batteryVerified===false?'Chưa xác minh':u.battery);line('Sửa chữa',u.repairs||'Chưa có thông tin');line('Phụ kiện',u.accessories||'Xác nhận trước giao');line('Bảo hành',u.warrantyPolicy);
   const photos=(u.photoAssets||[]).filter(p=>safeImage(p.path)&&['ACTUAL','ILLUSTRATION'].includes(p.kind)).map(p=>({src:p.path,label:p.description||'Ảnh chiếc '+u.id,kind:p.kind}));
   drawGallery(photos.length?photos:D.gallery);if((u.photoAssets||[]).some(p=>p.source==='CONTROLLED_MEDIA'))loadActualPhotos(u);
  }else drawGallery(D.gallery);
  paintPrice();
 }

 async function mediaRequest(action,data){const started=performance.now(),wall=Date.now(),requestId=crypto.randomUUID(),r=await CTNet.json(C.leadEndpoint,{method:'POST',headers:{'Content-Type':'text/plain;charset=UTF-8'},body:JSON.stringify({schemaVersion:2,action,requestId,data})},10000);
  if(r?.schemaVersion!==2||r.requestId!==requestId||r.status!=='OK'||!r.data)throw Error('UNCONFIRMED');const ttl=Math.min(30000,Date.parse(r.data.validUntil)-Date.parse(r.serverTime)),elapsed=Math.max(0,performance.now()-started,Date.now()-wall),left=ttl-elapsed;if(!Number.isFinite(left)||left<=0)throw Error('EXPIRED');return{data:r.data,mono:performance.now()+left,wall:Date.now()+left};}
 async function loadActualPhotos(unit){const epoch=++mediaEpoch;try{
  const list=await mediaRequest('unit.photos.get',{unitId:unit.id});if(epoch!==mediaEpoch||chosen?.id!==unit.id)return;const photos=[];
  for(const p of list.data.photos||[]){const r=await mediaRequest('unit.photo.get',{unitId:unit.id,photoId:p.id,revision:p.revision});if(epoch!==mediaEpoch||chosen?.id!==unit.id)return;
   const x=r.data;if(x.id!==p.id||x.unitId!==unit.id||x.revision!==p.revision||x.mime!=='image/png'||typeof x.base64!=='string'||x.base64.length>560000||!/^[A-Za-z0-9+/]+={0,2}$/.test(x.base64))throw Error('INVALID_IMAGE');
   mediaDeadline=mediaDeadline?Math.min(mediaDeadline,r.mono):r.mono;mediaWallDeadline=mediaWallDeadline?Math.min(mediaWallDeadline,r.wall):r.wall;
   if(performance.now()>=mediaDeadline||Date.now()>=mediaWallDeadline)throw Error('EXPIRED');photos.push({src:'data:image/png;base64,'+x.base64,label:x.description||'Ảnh chiếc '+unit.id,kind:'ACTUAL',controlled:true});
  }
  if(epoch===mediaEpoch&&chosen?.id===unit.id&&photos.length)drawGallery(photos);
 }catch(e){if(epoch===mediaEpoch&&chosen?.id===unit.id){mediaDeadline=0;mediaWallDeadline=0;drawGallery(D.gallery);$('detail-photo-caption').textContent='Ảnh minh họa. Chưa kiểm tra được quyền xem ảnh chiếc; nhắn shop để được hỗ trợ.';}}}
 function filterUnits(){
  const old=$('detail-unit').value;
  const matches=units().filter(u=>($('detail-color').value==='ALL'||u.colorVerified!==false&&u.color===$('detail-color').value)&&($('detail-condition').value==='ALL'||u.conditionVerified!==false&&u.condition===$('detail-condition').value));
  $('detail-unit').replaceChildren(new Option(matches.length?'Chọn chiếc cụ thể':'Không có chiếc khớp điều kiện',''));
  matches.forEach(u=>$('detail-unit').append(new Option(u.id+' · '+u.color+' · '+(u.batteryVerified===false?'Pin chưa xác minh':u.battery||'Pin chưa xác minh')+' · '+u.condition,u.id)));
  if(matches.some(u=>u.id===old))$('detail-unit').value=old;choose();
 }
 function renderInventory(){
  if(!node.isConnected)return;
  const list=units();$('detail-inventory').hidden=!list.length;
  $('detail-stock-status').textContent=list.length?list.length+' chiếc vừa được xác minh. Chọn chiếc để xem thông tin thực tế.':snapshot?'Chưa có chiếc READY đã xác minh phù hợp. Nhắn shop để chọn phương án khác.':'Chưa xác minh chiếc sẵn bán. Nhắn shop để kiểm tra máy phù hợp.';
  // READY is an internal state, not customer copy.
  $('detail-stock-status').textContent=$('detail-stock-status').textContent.replace('READY ','sẵn bán ');
  for(const [id,key,label] of [['detail-color','color','Tất cả màu'],['detail-condition','condition','Tất cả tình trạng']]){
   const old=$(id).value;$(id).replaceChildren(new Option(label,'ALL'));[...new Set(list.filter(u=>u[key+'Verified']!==false).map(u=>u[key]).filter(Boolean))].forEach(v=>$(id).append(new Option(v,v)));
   if([...$(id).options].some(o=>o.value===old))$(id).value=old;
  }
  filterUnits();
 }
 async function refresh(){
  if(!enabled()||loading)return;loading=true;$('detail-refresh').disabled=true;const requestGeneration=++generation;
  snapshot=null;deadline=0;chosen=null;renderInventory();$('detail-stock-status').textContent='Đang kiểm tra chiếc và giá với shop…';
  try{
   const requestedAt=performance.now(),requestId=crypto.randomUUID(),r=await CTNet.json(C.leadEndpoint,{method:'POST',headers:{'Content-Type':'text/plain;charset=UTF-8'},body:JSON.stringify({schemaVersion:2,action:'catalog',requestId,data:{}})},10000);
   if(requestGeneration!==generation||!node.isConnected)return;
   if(!r||r.schemaVersion!==2||r.requestId!==requestId||r.status!=='OK'||!Array.isArray(r.data?.units)||r.data.priceVersion!==C.priceVersion)throw Error('UNCONFIRMED');
   const ttl=Math.min(60000,Date.parse(r.data.validUntil)-Date.parse(r.serverTime));if(!Number.isFinite(ttl)||ttl<=0)throw Error('EXPIRED');
   const expires=requestedAt+ttl;if(performance.now()>=expires)throw Error('EXPIRED');
   snapshot=r.data;deadline=expires;renderInventory();
   const requested=new URLSearchParams(location.search).get('unitId');if(requested&&units().some(u=>u.id===requested)){$('detail-unit').value=requested;choose();}
  }catch(e){if(!node.isConnected)return;snapshot=null;deadline=0;chosen=null;renderInventory();$('detail-stock-status').textContent='Chưa kiểm tra được chiếc trên trang này. Mở bước kiểm tra của shop hoặc nhắn Zalo; chưa có máy được giữ.';}
  finally{loading=false;if(node.isConnected){$('detail-refresh').disabled=false;paintPrice();}}
 }
 $('detail-illustration').onchange=()=>{mediaEpoch++;mediaDeadline=0;mediaWallDeadline=0;drawGallery(D.gallery);showPhoto(Number($('detail-illustration').value));};
 $('detail-variant').onchange=()=>{const v=D.variants.find(x=>x.id===$('detail-variant').value);if(v&&v.id!==P.id)location.assign(encodeURIComponent(v.id)+'.html');};
 $('detail-color').onchange=filterUnits;$('detail-condition').onchange=filterUnits;$('detail-unit').onchange=choose;$('detail-refresh').onclick=refresh;
 $('copy-product').onclick=async()=>{const text='Xin chào CHUNG TÍN APPLE!\nTôi quan tâm '+P.name+'\n'+(chosen?'Mã chiếc: '+chosen.id+'\nMàu: '+chosen.color+'\nPin: '+(chosen.batteryVerified===false?'Chưa xác minh':chosen.battery)+'\nTình trạng: '+chosen.condition:'Màu trong danh mục: '+P.color+' (chưa chọn chiếc thực tế)')+'\nGiá tham khảo: '+$('catalog-price').textContent+'\nNhờ shop kiểm tra và tư vấn giúp tôi.';
  try{await navigator.clipboard.writeText(text);$('feedback').textContent='Đã sao chép. Mở Zalo, dán và gửi để shop nhận được yêu cầu.';}catch(e){$('feedback').replaceChildren();const label=document.createElement('label');label.textContent='Sao chép nội dung tư vấn';const area=document.createElement('textarea');area.value=text;area.rows=6;area.readOnly=true;label.append(area);$('feedback').append(label);area.select();}};
 function tick(){if(mediaDeadline&&(performance.now()>=mediaDeadline||Date.now()>=mediaWallDeadline)){mediaEpoch++;mediaDeadline=0;mediaWallDeadline=0;drawGallery(D.gallery);$('detail-photo-caption').textContent='Ảnh minh họa. Chọn lại chiếc để kiểm tra ảnh được phép xem hiện tại.';}if(!node.isConnected){clearInterval(tickTimer);return;}if(snapshot&&performance.now()>=deadline){snapshot=null;chosen=null;renderInventory();$('detail-stock-status').textContent='Danh sách chiếc cần kiểm tra lại. Chưa xác nhận còn hàng.';}paintPrice();}
 document.addEventListener('visibilitychange',()=>{if(!document.hidden){mediaEpoch++;mediaDeadline=0;mediaWallDeadline=0;drawGallery(D.gallery);deadline=0;tick();}});window.addEventListener('pageshow',tick);window.addEventListener('focus',tick);const tickTimer=setInterval(tick,1000);
 drawGallery(D.gallery);paintPrice();$('detail-refresh').hidden=!enabled();if(enabled())refresh();
 window.CTProductDetail=Object.freeze({refresh,units});
})();
