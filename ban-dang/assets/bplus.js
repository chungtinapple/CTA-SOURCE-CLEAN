/* B+ implemented model-reference storefront. No order, payment or inventory authority. */
(() => {
'use strict';
const models = window.CT_MODELS;
if(!Array.isArray(models)||models.length!==29||new Set(models.map(m=>m.id)).size!==29||!models.every(m=>m.id&&m.name&&Array.isArray(m.capacities)&&m.capacities.length&&Array.isArray(m.colors)&&m.colors.length&&Array.isArray(m.technicalGroups))){window.CT_BOOT_FAIL?.('Dữ liệu model không hợp lệ.');return;}
const params = new URLSearchParams(location.search);
const $ = (s, r=document) => r.querySelector(s);
const $$ = (s, r=document) => [...r.querySelectorAll(s)];
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const normalize = s => String(s).normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/gi,'d').toLowerCase().replace(/(\d+)\s*(gb|tb)\b/g,'$1$2').trim();
const cap = n => n >= 1024 ? `${n / 1024} TB` : `${n} GB`;

// Explicit generation+variant aliases match a model identity, never a substring.
// Leave general search, color, A-number and capacity semantics unchanged.
function parseCatalogSearch(query) {
 const variants = {pm:'Pro Max',promax:'Pro Max',pro:'Pro',plus:'Plus',mini:'mini',e:'e'};
 const identities = [];
 // A known capacity suffix is a boundary even when typed without a space.
 // Optional iPhone prefix permits compact model names, not arbitrary prefixes.
 let text = normalize(query).replace(/(^|\s)(?:iphone\s*)?(\d{1,2})\s*(pro\s*max|pm|pro|plus|mini|e)(?=\s|$|\d+(?:gb|tb)(?=\s|$))/g, (_,lead,generation,alias)=>{
  identities.push({generation:Number(generation),variant:variants[alias.replace(/\s+/g,'')]});
  return lead+' ';
 });
 // An explicit repeated variant is a constraint, not a substring match.
 // Generic queries without a generation+variant keep the prior behavior.
 const extraVariants=[];
 if(identities.length)text=text.replace(/(^|\s)(pro\s*max|pm|pro|plus|mini|e)(?=\s|$)/g,(_,lead,alias)=>{
  extraVariants.push(variants[alias.replace(/\s+/g,'')]);return lead;
 });
 return {identities,extraVariants,tokens:text.split(/\s+/).filter(Boolean)};
}
function matchesCatalogSearch(model,search) {
 if (!search.identities.every(x=>model.generation===x.generation&&model.variant===x.variant)) return false;
 if (!search.extraVariants.every(v=>model.variant===v)) return false;
 const haystack = normalize(`${model.name} ${model.colors.map(c=>c.name+' '+c.english).join(' ')} ${model.marketReferences.map(r=>r.appleModelNumber).join(' ')}`);
 return search.tokens.every(t=>/^(\d+)(gb|tb)$/.test(t)?model.capacities.some(n=>normalize(cap(n))===t):haystack.includes(t));
}
const design='BPLUS';
let currentModel = null, currentColor = 0, currentCapacity = 0, currentCondition = 'used';
const prefix=document.body.dataset.prefix||'';
function detailURL(model){return prefix+model.detailPath;}
function announce(text){const el=$('#toast');if(el){el.textContent=text;el.classList.add('show');clearTimeout(announce.timer);announce.timer=setTimeout(()=>el.classList.remove('show'),4000);}}
async function addInterest(id){const m=models.find(x=>x.id===id);if(!m||!window.CTInterest)return;const ok=await window.CTInterest.add(m.interestId);announce(ok?'Đã lưu model quan tâm. Không tạo đơn hoặc giữ kho.':'Chưa lưu được: kiểm tra giới hạn 8 mẫu và quyền lưu của trình duyệt.');}
function showInterest(){location.href=prefix+'gio-hang.html';}
document.body.dataset.design='BPLUS';
const openers = new Map();
function openDialog(dialog,opener) { if(!dialog.open){openers.set(dialog,opener||document.activeElement);dialog.showModal();} const focus=$('button,input,textarea,a[href]',dialog);focus?.focus(); }
function closeDialog(dialog) { dialog.close();const opener=openers.get(dialog);if(opener?.isConnected)opener.focus(); }
$$('dialog').forEach(d=>{d.addEventListener('cancel',()=>{setTimeout(()=>{const o=openers.get(d);if(o?.isConnected)o.focus();},0);});});
function showConsult(topic) {let opener=document.activeElement;$$('dialog[open]').forEach(d=>{opener=openers.get(d)||opener;d.close();}); let selection=currentModel?`${currentModel.name} · ${cap(currentCapacity)} · ${currentModel.colors[currentColor].name} · ưu tiên ${currentCondition==='new'?'máy mới':'máy đã sử dụng'}`:'';if(topic==='Tư vấn giỏ lựa chọn')selection=(window.CTInterest?.read()||[]).map(id=>models.find(m=>m.interestId===id)?.name||id).join(', ');$('#consult-message').value=`Chào CHUNG TÍN APPLE, tôi muốn ${topic.toLowerCase()}.${selection?'\nLựa chọn quan tâm: '+selection+'.':''}\nNhờ shop xác nhận giá, khả năng cung cấp, ảnh thật, tình trạng máy và điều kiện trước giao dịch.`;openDialog($('#consult-dialog'),opener); }
$('#copy-message').addEventListener('click',async()=>{const area=$('#consult-message');try{if(!navigator.clipboard?.writeText)throw Error('Clipboard unavailable');await navigator.clipboard.writeText(area.value);announce('Đã sao chép nội dung. Không có thông tin nào được gửi đi.');}catch(_){area.focus();area.select();announce('Hãy nhấn Ctrl+C hoặc dùng Sao chép trên thiết bị. Không có dữ liệu được gửi.');}});
document.addEventListener('click',event=>{
 const button=event.target.closest('button');
 if(button?.hasAttribute('data-close-dialog'))closeDialog(button.closest('dialog'));
 if(button?.hasAttribute('data-open-interest'))showInterest();
 if(button?.hasAttribute('data-open-lookup'))openDialog($('#lookup-dialog'));
 if(button?.dataset.addInterest)addInterest(button.dataset.addInterest);

 if(button?.dataset.consult){if(button.dataset.consult.startsWith('Thu cũ đổi')){location.href=prefix+'thu-cu-doi-moi.html';}else{showConsult(button.dataset.consult);}}

});
// Remember only failed reference illustrations in the current document. A reload
// may retry the same URL; no other model or colour is substituted.
const failedReferenceImages=new Set();
function referenceImageKey(src){return new URL(src,document.baseURI).href;}
function referenceImageAvailable(src){return Boolean(src)&&!failedReferenceImages.has(referenceImageKey(src));}
function imageErrorPlaceholder(text,className){const el=document.createElement('span');el.className=className;el.textContent=text;return el;}
document.addEventListener('error',e=>{
 const img=e.target;if(!(img instanceof HTMLImageElement))return;
 img.dataset.loadError='true';img.setAttribute('aria-label','Không tải được ảnh: '+img.alt);
 const cardLink=img.closest('.card-image'),generation=img.closest('.generation-card');
 if(cardLink||generation){const src=img.getAttribute('src');if(src)failedReferenceImages.add(referenceImageKey(src));}
 if(cardLink){const id=cardLink.closest('[data-model]')?.dataset.model,m=models.find(x=>x.id===id);cardLink.replaceChildren(imageErrorPlaceholder((m?m.name+' · ':'')+'Ảnh minh họa chưa tải được. Không thay bằng model khác.','image-placeholder'));}
 else if(generation)img.replaceWith(imageErrorPlaceholder('Ảnh minh họa chưa tải được','generation-image-placeholder'));
},true);
function card(model) {return `<article class="product-card" data-model="${esc(model.id)}"><a class="card-image" href="${detailURL(model)}" aria-label="Xem ${esc(model.name)}">${referenceImageAvailable(model.image)?`<img src="${esc(model.image)}" width="${model.imageWidth}" height="${model.imageHeight}" loading="lazy" alt="Minh họa model ${esc(model.name)}"><span class="image-label">Ảnh minh họa model</span>`:`<span class="image-placeholder">${esc(model.name)}<br>${model.image?'Ảnh minh họa chưa tải được. Không thay bằng model khác.':'Chưa có ảnh minh họa đúng model'}</span>`}</a><span class="model-family">${esc(model.groupLabel.toUpperCase())}</span><h3><a href="${detailURL(model)}">${esc(model.name)}</a></h3><p class="card-spec">${esc(model.screen)}″ ${esc(model.display)} · ${esc(model.chip)}<br>${model.capacities.map(cap).join(' · ')}</p><div class="color-dots" aria-label="${model.colors.length} màu theo model">${model.colors.map(c=>`<span style="--dot:${esc(c.hex)}" title="${esc(c.name)}"></span>`).join('')}</div><p class="quote">Liên hệ báo giá</p><p class="availability">Chưa xác nhận máy thực tế</p><div class="card-bottom"><a class="text-link" href="${detailURL(model)}">Tìm hiểu model →</a><button class="save-model" data-add-interest="${esc(model.id)}" aria-label="Thêm ${esc(model.name)} vào giỏ lựa chọn">♡</button></div></article>`;}
const page=document.body.dataset.page;
if(page==='home'&&/^#(?:sec-wizard|view-wizard|wizard)/.test(location.hash)){location.replace(prefix+'dinh-gia.html'+location.hash);return;}

if(page==='home'){
 $('#generation-grid').innerHTML=[11,12,13,14,15,16,17,'air'].map(g=>{const m=models.find(x=>x.name===(g==='air'?'iPhone Air':`iPhone ${g}`));return `<a class="generation-card" href="${prefix}iphone.html?generation=${g}">${referenceImageAvailable(m.image)?`<img src="${m.image}" width="110" height="92" loading="lazy" alt="Minh họa ${esc(m.name)}">`:'<span class="generation-image-placeholder">'+(m.image?'Ảnh minh họa chưa tải được':'Chưa có ảnh minh họa')+'</span>'}<strong>${esc(m.groupLabel)}</strong><small>${models.filter(x=>x.generation===g).length} model</small></a>`;}).join('');
 $('#featured-grid').innerHTML=['iphone-13','iphone-15-pro','iphone-17','iphone-air'].map(id=>card(models.find(m=>m.id===id))).join('');
}
let applyFilters = ()=>{};
if(page==='catalog'){
 const state={generations:params.get('generations')||'',model:params.get('model')||'',market:params.get('market')||'',generation:params.get('generation')||'',variant:params.get('variant')||'',capacity:'',color:'',condition:params.get('condition')||(['new','used'].includes(params.get('group'))?params.get('group'):''),q:params.get('q')||'',scenario:'loaded',sort:'recent'};
 $('#global-search').value=state.q;
 const colorNames=[...new Set(models.flatMap(m=>m.colors.map(c=>c.name)))].sort((a,b)=>a.localeCompare(b,'vi'));
 function selectField(id,label,options){return `<label for="filter-${id}">${label}<select id="filter-${id}"><option value="">Tất cả</option>${options.map(([v,t])=>`<option value="${esc(v)}">${esc(t)}</option>`).join('')}</select></label>`;}
 $('#filter-fields').innerHTML=selectField('generation','Đời máy',[['air','iPhone Air'],...[17,16,15,14,13,12,11].map(n=>[n,'iPhone '+n])])+selectField('model','Model cụ thể',models.map(m=>[m.id,m.name]))+selectField('variant','Biến thể model',['Standard','mini','Plus','Pro','Pro Max','e','Air'].map(x=>[x,x==='Standard'?'Bản tiêu chuẩn':x]))+selectField('capacity','Dung lượng',[64,128,256,512,1024,2048].map(n=>[n,cap(n)]))+selectField('color','Màu theo hãng',colorNames.map(c=>[c,c]))+selectField('condition','Nhu cầu về máy',[['new','Muốn tìm máy mới'],['used','Muốn tìm máy đã sử dụng']])+selectField('market','Số kiểu máy tham khảo',models.flatMap(m=>m.marketReferences.map(r=>[r.appleModelNumber,r.appleModelNumber+' · '+m.name])));
 for(const key of ['generation','model','variant','capacity','color','condition','market']){$(`#filter-${key}`).value=state[key];$(`#filter-${key}`).addEventListener('change',e=>{state[key]=e.target.value;if(key==='generation')state.generations='';applyFilters();});}
 $('#catalog-chips').innerHTML=[['','Tất cả'],...[['air','iPhone Air'],...[17,16,15,14,13,12,11].map(n=>[n,'iPhone '+n])]].map(([v,t])=>`<button data-generation="${v}" aria-pressed="false">${t}</button>`).join('');
 $$('[data-generation]').forEach(b=>b.addEventListener('click',()=>{state.generations='';state.generation=b.dataset.generation;$('#filter-generation').value=state.generation;applyFilters();}));
 $('#sort').addEventListener('change',e=>{state.sort=e.target.value;applyFilters();});

 $('.search').addEventListener('submit',e=>{e.preventDefault();state.q=$('#global-search').value;state.scenario='loaded';applyFilters();});
 function reset(){for(const k of ['generations','generation','model','variant','capacity','color','condition','market','q'])state[k]='';state.scenario='loaded';$('#global-search').value='';$$('#filter-fields select').forEach(s=>s.value='');applyFilters();}
 $('#reset-filters').addEventListener('click',reset);
 applyFilters=()=>{
  const labels={generations:'Nhóm đời',generation:'Dòng',model:'Model',variant:'Biến thể',capacity:'Dung lượng',color:'Màu',condition:'Nhu cầu',market:'A-number',q:'Tìm kiếm'};
  $('#active-filters').innerHTML=Object.keys(labels).filter(k=>state[k]).map(k=>{
    // Keep the visible label and accessible name identical in meaning.
    const value=k==='model'?(models.find(m=>m.id===state[k])?.name||state[k]):
      k==='condition'?(state[k]==='new'?'máy mới':'máy cũ'):
      k==='capacity'?cap(Number(state[k])):
      k==='generation'?(state[k]==='air'?'iPhone Air':'iPhone '+state[k]):state[k];
    const label=labels[k]+': '+value;
    return `<button data-clear-filter="${k}" aria-label="Xóa ${esc(label)}">${esc(label)} <span aria-hidden="true">×</span></button>`;
  }).join('');
  $$('[data-clear-filter]').forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.clearFilter;state[k]='';if(k==='q')$('#global-search').value='';if($('#filter-'+k))$('#filter-'+k).value='';applyFilters();$('#result-count').focus();}));
  $$('[data-generation]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.generation===String(state.generation))));
  let found=models.filter(m=>(!state.generations||state.generations.split(',').includes(String(m.generation)))&&(!state.model||m.id===state.model)&&(!state.market||m.marketReferences.some(r=>r.appleModelNumber===state.market))&&(!state.generation||String(m.generation)===state.generation)&&(!state.variant||m.variant===state.variant)&&(!state.capacity||m.capacities.includes(Number(state.capacity)))&&(!state.color||m.colors.some(c=>c.name===state.color)));
  const search=parseCatalogSearch(state.q);
  found=found.filter(m=>matchesCatalogSearch(m,search));
  found.sort((a,b)=>state.sort==='name'?a.name.localeCompare(b.name,'vi',{numeric:true}):state.sort==='old'?a.releaseSort-b.releaseSort:b.releaseSort-a.releaseSort);
 
  $('#catalog-notice').textContent=state.condition?`Đang ghi nhận nhu cầu ${state.condition==='new'?'máy mới':'máy đã sử dụng'}. Danh mục model không xác nhận shop có máy thuộc tình trạng này.`:'Đây là danh mục model, không phải danh sách máy đang có sẵn.';
  const loading=state.scenario==='loading',error=state.scenario==='error';
  $('#result-count').textContent=loading?'Đang tải model…':error?'Chưa tải được danh mục':`${found.length} model tham khảo`;
  $('#catalog-grid').hidden=loading||error||!found.length;
  $('#catalog-grid').innerHTML=loading||error?'':found.map(card).join('');
  $('#catalog-state').hidden=!(loading||error||!found.length);
  $('#catalog-state').innerHTML=loading?'<h2>Đang tải danh mục…</h2><p>Danh mục đang được tải. Nếu quá thời gian chờ, trang sẽ thông báo lỗi.</p>':error?'<h2>Chưa tải được danh mục.</h2><p>Không hiển thị trạng thái lỗi thành “hết hàng”.</p><button class="primary" id="retry-catalog">Thử tải lại</button>':'<h2>Chưa tìm thấy model phù hợp.</h2><p>Thử giảm điều kiện lọc hoặc trao đổi nhu cầu với shop.</p><button class="primary" id="empty-reset">Xóa bộ lọc</button>';
  $('#retry-catalog')?.addEventListener('click',()=>location.reload());
  $('#empty-reset')?.addEventListener('click',reset);
 };
 applyFilters();
 const filters=$('#filters'),overlay=$('#filter-overlay');let inertPrevious=[];
 function openFilters(){filters.classList.add('open');filters.setAttribute('role','dialog');filters.setAttribute('aria-modal','true');filters.setAttribute('aria-label','Bộ lọc model iPhone');overlay.hidden=false;inertPrevious=[];[$('.site-header'),$('.preview-bar'),$('.trustline'),$('.catalog-intro'),$('.catalog-chips'),$('.breadcrumb'),$('.catalog-results'),$('.contact-panel'),$('.site-footer')].filter(Boolean).forEach(el=>{inertPrevious.push([el,el.inert]);el.inert=true;});document.body.style.overflowY='hidden';$('#close-filters').focus();}
 function closeFilters(){filters.classList.remove('open');filters.removeAttribute('role');filters.removeAttribute('aria-modal');filters.setAttribute('aria-label','Bộ lọc sản phẩm');overlay.hidden=true;inertPrevious.forEach(([el,v])=>el.inert=v);document.body.style.overflowY='';$('#open-filters').focus();}
 $('#open-filters').addEventListener('click',openFilters);$('#close-filters').addEventListener('click',closeFilters);$('#apply-filters').addEventListener('click',closeFilters);overlay.addEventListener('click',closeFilters);
 filters.addEventListener('keydown',e=>{if(!filters.classList.contains('open'))return;if(e.key==='Escape'){e.preventDefault();closeFilters();}if(e.key==='Tab'){const nodes=$$('button:not(:disabled),select:not(:disabled),a[href]',filters).filter(x=>x.getClientRects().length);const first=nodes[0],last=nodes.at(-1);if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus();}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();}}});
 window.addEventListener('resize',()=>{if(innerWidth>800&&filters.classList.contains('open'))closeFilters();});
}
function oldConditionMarkupUnused(kind){const groups=kind==='used'?[
 ['Ngoại hình','Màn hình, kính, viền, lưng; vết trầy, cấn hoặc móp.'],['Pin & sạc','Dung lượng tối đa, chu kỳ nếu hỗ trợ, kết quả kiểm và tình trạng sạc.'],['Linh kiện','Màn hình, pin, camera, Face ID; lịch sử thay thế và sửa chữa.'],['Nguồn gốc & khóa','Thị trường, khóa mạng, Activation Lock và quản lý thiết bị.'],['Chức năng','Hiển thị, cảm ứng, True Tone, camera, loa, mic, kết nối, SIM, phím, rung, cổng.'],['Bàn giao','Ảnh/video thật, phụ kiện, kết quả kiểm máy và bảo hành tương ứng.']]:[
 ['Hộp & seal','Tình trạng hộp, seal, chứng từ và đối chiếu trước bàn giao.'],['Kích hoạt','Tình trạng kích hoạt cần được xác minh đúng chiếc.'],['Phiên bản & phụ kiện','Thị trường, số kiểu máy, cấu hình và phụ kiện đi kèm.'],['Bảo hành & bàn giao','Bảo hành hãng/shop nếu áp dụng, điều kiện và chứng từ.']];return groups.map(([h,p])=>`<div class="condition-box"><h3>${h}</h3><p>${p}</p><span>Chờ xác minh theo chiếc</span></div>`).join('');}
function conditionMarkup(kind){
 const groups=kind==='used'?[
 ['Ngoại hình',['Màn hình & kính','Sườn, viền & kính lưng','Trầy, cấn, móp','Đánh giá tổng thể']],
 ['Pin & sạc',['Dung lượng pin tối đa','Chu kỳ (nếu model hỗ trợ)','Tình trạng sạc','Kết quả kiểm pin']],
 ['Linh kiện & sửa chữa',['Màn hình, pin, camera','Face ID','Lịch sử thay linh kiện','Lịch sử sửa chữa']],
 ['Nguồn gốc & khóa',['Thị trường / số kiểu máy','Khóa mạng','Activation Lock','Quản lý thiết bị (MDM)']],
 ['Kiểm tra chức năng',['Hiển thị, cảm ứng, True Tone','Face ID, camera','Loa, mic, Wi-Fi, Bluetooth','SIM/eSIM, phím, rung, cổng sạc']],
 ['Bàn giao',['Phụ kiện đi kèm','Ảnh / video thật','Phiếu kiểm máy','Bảo hành áp dụng']]]:[
 ['Hộp & seal',['Tình trạng hộp','Tình trạng seal','Chứng từ nguồn']],
 ['Kích hoạt',['Đã / chưa kích hoạt','Kiểm tra đúng chiếc']],
 ['Phiên bản & phụ kiện',['Dung lượng, màu theo chiếc','Thị trường / số kiểu máy','Phụ kiện đi kèm']],
 ['Bảo hành & bàn giao',['Bảo hành hãng nếu áp dụng','Bảo hành shop nếu áp dụng','Điều kiện bàn giao']]];
 return groups.map(([title,fields])=>`<section class="condition-box"><h3>${title}</h3><ul class="condition-fields">${fields.map(f=>`<li><span>${f}</span><small>Chưa xác minh</small></li>`).join('')}</ul><span>Chỉ cập nhật khi có hồ sơ chiếc máy.</span></section>`).join('');
}
function refreshGallery(){
 if(!currentModel)return;const c=currentModel.colors[currentColor],image=c.image;
 const old=$('.main-image');const placeholder=$('#gallery-placeholder');placeholder.innerHTML='Chưa có ảnh đúng model / màu này.<br>Không thay bằng ảnh của máy khác.';
 old.hidden=!image;placeholder.hidden=Boolean(image);if(image){old.onerror=()=>{old.hidden=true;placeholder.hidden=false;placeholder.textContent='Ảnh chưa tải được. Không thay bằng model khác.';$('#gallery-zoom').disabled=true;};old.src=image;old.alt=`Ảnh minh họa ${currentModel.name} màu ${c.name}; không phải ảnh máy thực tế`;}
 $('#gallery-zoom').disabled=!image; $$('[data-gallery-step]').forEach(b=>b.disabled=currentModel.colors.filter(c=>c.image).length<2);
 old.width=c.width||800;old.height=c.height||600;$('#selected-color').textContent=c.name;$('#gallery-caption').textContent=`${c.name} · ảnh minh họa màu`;
 $$('.color-choice').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.color)===currentColor)));
 $$('[data-thumb]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.thumb)===currentColor)));
 if($('#gallery-dialog').open&&image){$('#zoom-img').src=c.originalImage||image;$('#zoom-img').alt=old.alt;$('#zoom-caption').textContent=c.name+' · ảnh gốc '+(c.originalWidth||c.width||800)+' × '+(c.originalHeight||c.height||600)+' px';$('#zoom-img').style.maxWidth=(c.originalWidth||c.width||800)+'px';}
}
function stepGallery(delta){const available=currentModel.colors.map((c,i)=>c.image?i:null).filter(i=>i!==null);if(!available.length)return;let pos=available.indexOf(currentColor);pos=(pos+delta+available.length)%available.length;currentColor=available[pos];refreshGallery();}
if(page==='product'){
 const id=document.body.dataset.modelId||params.get('model')||'iphone-16-pro';currentModel=models.find(m=>m.id===id);
 if(!currentModel){$('#product-top').innerHTML='<div class="info-panel"><h1>Không tìm thấy model.</h1><p>Không tự thay model khác cho đường dẫn không hợp lệ.</p><a class="button primary" href="'+prefix+'iphone.html">Về danh mục</a></div>';$('.product-body').hidden=true;$('.product-subnav').hidden=true;$('.mobile-contact').hidden=true;}
 else{
 const m=currentModel;currentCapacity=m.capacities.includes(256)?256:m.capacities[0];currentColor=Math.max(0,m.colors.findIndex(c=>c.english==='Natural Titanium'));if(params.get('condition')==='new')currentCondition='new';
 $('#crumb-model').textContent=m.name;$('#mobile-model').textContent=m.name;document.title=`${m.name} · CHUNG TÍN APPLE`;
 $('#product-top').innerHTML=`<div class="product-gallery"><div class="gallery-stage"><span class="gallery-badge">Ảnh minh họa · không phải ảnh chiếc máy</span><img class="main-image" width="800" height="600" alt=""><div class="image-placeholder" id="gallery-placeholder" hidden>Chưa có ảnh đúng model / màu này.<br>Không thay bằng ảnh của máy khác.</div><button class="gallery-zoom" id="gallery-zoom" aria-label="Phóng to ảnh minh họa">⤢</button></div><div class="gallery-thumbs">${m.colors.map((c,i)=>c.image?`<button data-thumb="${i}" aria-pressed="false" aria-label="Xem màu ${esc(c.name)}"><img src="${esc(c.image)}" width="65" height="60" alt="Minh họa ${esc(c.name)}"></button>`:'').join('')}</div><div class="gallery-nav"><button data-gallery-step="-1" aria-label="Ảnh màu trước">←</button><span class="small" id="gallery-caption"></span><button data-gallery-step="1" aria-label="Ảnh màu sau">→</button></div><p class="gallery-note">Vuốt để đổi ảnh màu · Mở ảnh để xem ở kích thước phù hợp.<br>Ảnh thật / video chiếc máy: chưa có dữ liệu được xác nhận.</p></div><div class="pdp-summary"><p class="eyebrow">HIỂU MODEL. XÁC NHẬN ĐÚNG CHIẾC.</p><h1>${esc(m.name)}</h1><p class="lead">Lựa chọn cấu hình bạn quan tâm. Shop xác nhận giá và chiếc phù hợp trước giao dịch.</p><div class="pdp-keyfacts"><span>${m.screen}″ ${m.display}</span><span>${esc(m.chip)}</span><span>${m.connector}</span></div><div class="selection-group"><p class="selection-label">Dung lượng</p><div class="choices">${m.capacities.map(n=>`<button data-capacity="${n}" aria-pressed="${n===currentCapacity}">${cap(n)}</button>`).join('')}</div></div><div class="selection-group"><p class="selection-label">Màu sắc: <span id="selected-color"></span></p><div class="choices">${m.colors.map((c,i)=>`<button class="color-choice" data-color="${i}" aria-pressed="false"><i style="--dot:${esc(c.hex)}" aria-hidden="true"></i>${esc(c.name)}</button>`).join('')}</div></div><div class="selection-group"><p class="selection-label">Nhu cầu của bạn — không phải trạng thái tồn kho</p><div class="choices"><button data-request-condition="used" aria-pressed="${currentCondition==='used'}">Máy đã sử dụng</button><button data-request-condition="new" aria-pressed="${currentCondition==='new'}">Máy mới</button></div></div><p class="market-note">Phiên bản thị trường / SIM: xác nhận bằng số kiểu máy của chiếc thực tế.</p><div class="price-box"><p>Giá bán theo chiếc</p><p class="price">Liên hệ báo giá</p><p>Chưa xác nhận khả năng cung cấp · Chưa có hồ sơ kiểm máy</p></div><div class="pdp-actions"><button class="primary" data-consult="Tư vấn ${esc(m.name)}">Nhận tư vấn & ảnh thật <span aria-hidden="true">↗</span></button><button class="save-model" data-add-interest="${esc(m.id)}" aria-label="Thêm ${esc(m.name)} vào giỏ lựa chọn">♡</button></div><div class="pdp-secondary"><button data-consult="Thu cũ đổi sang ${esc(m.name)}">↔ Trao đổi thu cũ</button><button data-open-interest>♡ Xem giỏ lựa chọn</button></div><p class="safety-note">Danh sách quan tâm không tạo đơn, thu tiền hoặc giữ máy.</p></div>`;

 const price=$('.price-box');$('.pdp-keyfacts').insertAdjacentElement('afterend',price);
 const lead=document.createElement('div');lead.className='pdp-lead';lead.append($('.pdp-summary .eyebrow'),$('.pdp-summary h1'),$('.pdp-summary .lead'),$('.pdp-keyfacts'),price);$('#product-top').prepend(lead);

 const marketNote=$('.market-note');marketNote.insertAdjacentHTML('beforebegin',`<label class="market-select" for="market-reference">Tra cứu phiên bản theo số kiểu máy<select id="market-reference"><option value="">Chưa chọn số kiểu máy</option>${m.marketReferences.map(r=>`<option value="${esc(r.appleModelNumber)}">${esc(r.appleModelNumber)} · ${esc(r.marketCodes)}</option>`).join('')}</select></label>`);
 $('#market-reference').addEventListener('change',e=>{const r=m.marketReferences.find(r=>r.appleModelNumber===e.target.value);marketNote.textContent=r?`${r.appleModelNumber}: ${r.marketCodes}. Tham khảo nhận diện, chưa xác nhận xuất xứ chiếc máy. ${m.id==='iphone-air'?'Chỉ eSIM, không SIM vật lý.':'SIM cần kiểm theo đúng phiên bản.'}`:m.market;});
 marketNote.textContent=m.market;
 if(!m.image && m.officialImageSource){$('.gallery-note').insertAdjacentHTML('afterend',`<a class="external-image-source" href="${esc(m.officialImageSource)}" target="_blank" rel="noopener noreferrer">Xem tài nguyên gốc Apple (cần Internet) ↗</a>`);}
 $$('.color-choice').forEach(b=>b.addEventListener('click',()=>{currentColor=Number(b.dataset.color);refreshGallery();}));
 $$('[data-thumb]').forEach(b=>b.addEventListener('click',()=>{currentColor=Number(b.dataset.thumb);refreshGallery();}));
 $$('[data-capacity]').forEach(b=>b.addEventListener('click',()=>{currentCapacity=Number(b.dataset.capacity);$$('[data-capacity]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));}));
 function changeCondition(kind){currentCondition=kind;$('#condition-grid').innerHTML=conditionMarkup(kind);$$('[data-condition-tab]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.conditionTab===kind)));$$('[data-request-condition]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.requestCondition===kind)));}
 $$('[data-condition-tab]').forEach(b=>b.addEventListener('click',()=>changeCondition(b.dataset.conditionTab)));
 $$('[data-request-condition]').forEach(b=>b.addEventListener('click',()=>changeCondition(b.dataset.requestCondition)));
 changeCondition(currentCondition);
 $('#spec-table').innerHTML=m.technicalGroups.map(g=>`<details class="spec-group" ${['display','chip','rearCamera','battery'].includes(g.id)?'open':''}><summary>${esc(g.label)}</summary><p>${esc(g.value)}</p><a class="source-link" href="${esc(g.source)}" target="_blank" rel="noopener noreferrer">Nguồn: Apple · ${esc(m.referenceRegion)} ↗</a></details>`).join('');
 $('#spec-completeness').textContent='Thông số đã mở rộng theo 15 nhóm. Chi tiết SIM theo mọi A-number, công suất sạc và một số chuẩn kết nối còn chờ chuẩn hóa. Thông tin chiếc máy, giá và tồn kho chưa có.';
 $('#advice-details').innerHTML=`<article><h3>Điểm nổi bật</h3><p>${esc(m.advice.highlight)}</p></article><article><h3>Phù hợp với nhu cầu nào?</h3><p>${esc(m.advice.fit)}</p></article><article><h3>Điểm cần cân nhắc</h3><p>${esc(m.advice.consider)}</p></article><article><h3>Cách chọn dung lượng</h3><p>Cân nhắc ảnh, video, ứng dụng đang dùng và thời gian dự định sử dụng. Dung lượng model không đồng nghĩa shop có sẵn.</p></article>`;
 $('#spec-source').href=m.technicalSource; const specMedia=matchMedia('(max-width:800px)'); const sizeSpecs=()=>{$('#spec-details').open=!specMedia.matches;}; sizeSpecs(); specMedia.addEventListener('change',sizeSpecs);
 $('#model-advice').textContent=`${m.name} có màn hình ${m.screen} inch ${m.display} và chip ${m.chip}. Hãy cân nhắc kích thước khi cầm, dung lượng bạn cần và mức giá được shop xác nhận. Đây là gợi ý lựa chọn theo thông số, không phải đánh giá trải nghiệm hay cam kết chất lượng chiếc máy.`;
 let related=models.filter(x=>x.id!==m.id).sort((a,b)=>((a.generation===m.generation?0:1)-(b.generation===m.generation?0:1))||Math.abs(a.releaseSort-m.releaseSort)-Math.abs(b.releaseSort-m.releaseSort)).slice(0,4);if(m.id!=='iphone-air' && Number(m.generation)>=16 && !related.some(x=>x.id==='iphone-air'))related[3]=models.find(x=>x.id==='iphone-air');
 $('#related-grid').innerHTML=related.map(card).join('');
 $('#related-comparison').innerHTML='<h3>So sánh nhanh thông số tham khảo</h3><table><thead><tr><th>Model</th><th>Màn hình</th><th>Chip</th></tr></thead><tbody>'+[m,...related.slice(0,2)].map(x=>`<tr><td><a href="${detailURL(x)}">${esc(x.name)}</a></td><td>${x.screen}″ ${esc(x.display)}</td><td>${esc(x.chip)}</td></tr>`).join('')+'</tbody></table><p class="small">Không so sánh giá hoặc tình trạng chiếc máy khi chưa có dữ liệu.</p>'; 
 $('#gallery-zoom').addEventListener('click',()=>{const c=m.colors[currentColor];if(!c.image)return;$('#zoom-img').src=c.originalImage||c.image;$('#zoom-img').alt=`Ảnh minh họa ${m.name} màu ${c.name}`;$('#zoom-caption').textContent=c.name+' · ảnh gốc '+(c.originalWidth||c.width||800)+' × '+(c.originalHeight||c.height||600)+' px';$('#zoom-img').style.maxWidth=(c.originalWidth||c.width||800)+'px';openDialog($('#gallery-dialog'));});
 $$('[data-gallery-step]').forEach(b=>b.addEventListener('click',()=>stepGallery(Number(b.dataset.galleryStep))));
 $('#gallery-dialog').addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){e.preventDefault();stepGallery(-1);}if(e.key==='ArrowRight'){e.preventDefault();stepGallery(1);}});
 let startX=0;$('.gallery-stage').addEventListener('touchstart',e=>{startX=e.changedTouches[0].clientX;},{passive:true});$('.gallery-stage').addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-startX;if(Math.abs(d)>45)stepGallery(d<0?1:-1);},{passive:true});
 refreshGallery();
 }
}
// DOM-ready marker is a rendering assertion only, never a production readiness flag.
const menu=$('#menu-toggle'),nav=$('#primary-nav');
if(menu&&nav){
 const mobileNav=window.matchMedia('(max-width: 800px)');
 function closeMenu(restoreFocus=false){nav.classList.remove('open');menu.setAttribute('aria-expanded','false');nav.inert=mobileNav.matches;if(restoreFocus&&mobileNav.matches)menu.focus();}
 function openMenu(){if(!mobileNav.matches)return;nav.inert=false;nav.classList.add('open');menu.setAttribute('aria-expanded','true');$('a[href],button:not(:disabled)',nav)?.focus();}
 function syncMenu(){const wasInside=nav.contains(document.activeElement);closeMenu(mobileNav.matches&&wasInside);}
 syncMenu();mobileNav.addEventListener('change',syncMenu);
 menu.addEventListener('click',()=>nav.classList.contains('open')?closeMenu(true):openMenu());
 function escapeMenu(e){if(e.key==='Escape'&&mobileNav.matches&&nav.classList.contains('open')){e.preventDefault();closeMenu(true);}}
 nav.addEventListener('keydown',escapeMenu);menu.addEventListener('keydown',escapeMenu);
}
const mobileContact=$('.mobile-contact');if(mobileContact&&window.visualViewport){const update=()=>mobileContact.classList.toggle('keyboard-open',visualViewport.height<innerHeight*.65);visualViewport.addEventListener('resize',update);}
document.body.dataset.bplusInitialized=page;
document.documentElement.dataset.previewReady='true';window.CT_BOOT_DONE?.();
})();
