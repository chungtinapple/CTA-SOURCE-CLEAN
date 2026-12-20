/* E3.1 / A20 — public shortlist only; no personal data, prices, payment,
   stock reservation or order authority. Actual transactions belong to Portal. */
(function(){'use strict';
const KEY='ct-iphone-interest-v1', LIMIT=8, cfg=window.CT_PUBLIC||{};
const catalogURL=new URL('../products.json',document.currentScript.src);
let catalog=null, catalogRequest=null;
const idOK=x=>typeof x==='string'&&/^[a-z0-9_]{2,70}$/.test(x);
const clean=a=>Array.isArray(a)?[...new Set(a.filter(idOK))].slice(0,LIMIT):[];
function notice(s){const el=document.getElementById('e3-cart-feedback')||document.getElementById('toast');if(el){el.textContent=s;el.classList.add('show');}}
function read(){
 try {const raw=sessionStorage.getItem(KEY);const list=clean(JSON.parse(raw||'[]'));
  return catalog?list.filter(id=>catalog.has(id)):list;
 } catch(e){return [];}
}
function write(list){
 const value=JSON.stringify(clean(list));
 try{
  sessionStorage.setItem(KEY,value);
  // setItem may appear to succeed in embedded/private browsing but fail to persist.
  if(sessionStorage.getItem(KEY)!==value)return false;
  return true;
 }catch(e){return false;}
}
async function loadCatalog(){
 if(catalog)return catalog;
 if(!catalogRequest){catalogRequest=(async()=>{
  const response=await fetch(catalogURL.href,{cache:'no-store'});
  if(!response.ok)throw Error('CATALOG_UNAVAILABLE');
  const data=await response.json();
  if(!Array.isArray(data.products))throw Error('CATALOG_INVALID');
  const found=new Map();
  for(const p of data.products){if(p&&idOK(p.id))found.set(p.id,p);}
  if(!found.size)throw Error('CATALOG_EMPTY');
  // Reference models have no commercial productId and cannot reach checkout.
  const refs=window.CT_MODELS;
  if(Array.isArray(refs)&&refs.length===29&&new Set(refs.map(m=>m.id)).size===29){
   for(const m of refs){if(!/^iphone-[a-z0-9-]+$/.test(m.id||'')||typeof m.name!=='string')continue;
    const id='ref_'+m.id.replace(/-/g,'_');if(found.has(id))throw Error('REFERENCE_ID_COLLISION');
    found.set(id,{id,name:m.name,kind:'MODEL_REFERENCE',modelId:m.id,group:'reference'});
   }
  }

  catalog=found;return found;
 })().catch(e=>{catalogRequest=null;throw e;});}
 return catalogRequest;
}
function syncUI(){
 const items=read();document.querySelectorAll('[data-cart-count]').forEach(el=>el.textContent=String(items.length));
 document.querySelectorAll('a.e3-header-cart').forEach(a=>a.setAttribute('aria-label','Giỏ lựa chọn '+items.length+' iPhone'));
 document.querySelectorAll('[data-save-interest]').forEach(btn=>btn.setAttribute('aria-pressed',String(items.includes(btn.dataset.saveInterest))));
}
async function add(id){
 if(!idOK(id)){notice('Mẫu máy không hợp lệ. Vui lòng chọn từ danh mục.');syncUI();return false;}
 let products;
 try{products=await loadCatalog();}catch(e){notice('Chưa xác minh được danh mục iPhone. Không lưu mẫu máy; vui lòng thử lại.');syncUI();return false;}
 if(!products.has(id)){notice('Mẫu máy không còn trong danh mục. Không lưu lựa chọn này.');syncUI();return false;}
 const items=read();
 if(items.includes(id)){notice('Mẫu này đã có trong danh sách quan tâm. Chưa có chiếc nào được giữ chỗ.');syncUI();return true;}
 if(items.length>=LIMIT){notice('Danh sách đã đủ 8 mẫu. Hãy xóa một mẫu trước khi thêm mẫu khác. Chưa lưu lựa chọn mới.');syncUI();return false;}
 if(!write([...items,id])||!read().includes(id)){
  notice('Trình duyệt không lưu được lựa chọn. Chưa thêm mẫu mới; vui lòng thử lại hoặc liên hệ Zalo.');syncUI();return false;
 }
 notice('Đã lưu mẫu máy quan tâm trong phiên hiện tại. Chưa tạo đơn, chưa giữ chiếc hoặc thanh toán.');syncUI();return true;
}
async function remove(id){
 const existing=read();if(!existing.includes(id))return false;
 if(!write(existing.filter(x=>x!==id))||read().includes(id)){
  notice('Chưa xóa được lựa chọn vì trình duyệt không lưu thay đổi.');syncUI();return false;
 }
 notice('Đã xóa mẫu máy khỏi danh sách quan tâm.');syncUI();await renderCart();return true;
}
function safeText(p){return [p.name||'',p.kind==='MODEL_REFERENCE'?'Model tham khảo':p.group==='new'?'Máy mới':'Máy đã qua sử dụng'].filter(Boolean).join(' · ');}
function configurePortal(selected){
 const portal=document.getElementById('e3-cart-checkout');if(!portal)return;
 const enabled=Boolean(cfg.features?.orders&&cfg.features?.liveAcceptance&&cfg.features?.policiesApproved&&cfg.features?.commercialActivation&&/^https:\/\/script\.google\.com\/macros\/s\/[A-Za-z0-9_-]+\/exec$/.test(cfg.leadEndpoint||''));
 // Multi-selection is informational only: never attempt multi-item checkout.
 if(enabled&&selected.length===1&&catalog?.get(selected[0])?.kind!=='MODEL_REFERENCE'){const url=new URL(cfg.leadEndpoint);url.searchParams.set('view','order');url.searchParams.set('productId',selected[0]);portal.href=url.href;portal.textContent='Kiểm tra chiếc & đặt máy qua hồ sơ an toàn';}
 else{portal.href=cfg.zaloUrl||'https://zalo.example.invalid/0000000000';portal.textContent=selected.length>1?'Nhắn Zalo tư vấn từng chiếc':'Nhắn Zalo kiểm tra máy';}
 portal.rel='noopener noreferrer';portal.target='_blank';
}
async function renderCart(){
 const target=document.getElementById('e3-cart-items');if(!target)return;
 let products;
 try{products=await loadCatalog();}catch(e){target.replaceChildren();const p=document.createElement('p');p.textContent='Chưa tải được danh mục máy. Danh sách quan tâm chưa được xác minh; vui lòng thử tải lại hoặc hỏi shop.';target.append(p);notice('Lỗi tải products.json: không xác nhận lựa chọn hoặc tạo đơn.');configurePortal([]);return;}
 // Clean stale/deleted IDs only after obtaining authoritative public catalog.
 let raw=[];try{raw=clean(JSON.parse(sessionStorage.getItem(KEY)||'[]'));}catch(e){}
 const selected=raw.filter(id=>products.has(id));
 if(selected.length!==raw.length&&!write(selected))notice('Không cập nhật được danh sách cũ trên trình duyệt.');
 syncUI();target.replaceChildren();
 const label=document.getElementById('e3-cart-summary');
 if(label)label.textContent=selected.length?'Bạn đã lưu '+selected.length+' mẫu iPhone để tham khảo. Đây không phải hàng đã giữ.':'Chưa có mẫu iPhone nào trong danh sách.';
 if(!selected.length){const p=document.createElement('p');p.textContent='Chưa có mẫu iPhone nào trong danh sách. Chọn một mẫu để shop tư vấn.';target.append(p);configurePortal([]);return;}
 for(const id of selected){const product=products.get(id),article=document.createElement('article');article.className='e3-interest-item';
  const link=document.createElement('a');link.href=product.kind==='MODEL_REFERENCE'?'may/ref-'+product.modelId+'.html':'may/'+encodeURIComponent(id)+'.html';link.textContent=safeText(product);
  const state=document.createElement('p');state.textContent='Giá, nguồn, pin và tình trạng chiếc: cần xác minh. Không tự giữ hàng.';
  const del=document.createElement('button');del.type='button';del.textContent='Xóa khỏi danh sách';del.setAttribute('aria-label','Xóa khỏi danh sách: '+product.name);del.addEventListener('click',()=>{void remove(id);});
  article.append(link,state,del);target.append(article);
 }
 configurePortal(selected);
}
document.addEventListener('click',e=>{
 const button=e.target.closest('[data-save-interest]');if(!button||button.disabled)return;
 e.preventDefault();button.disabled=true;
 void add(button.dataset.saveInterest).finally(()=>{button.disabled=false;syncUI();});
});
function init(){syncUI();void renderCart();
 // Detail pages also validate persisted items; do not carry defunct IDs to cart.
 if(!document.getElementById('e3-cart-items'))void loadCatalog().then(()=>{const items=read();try{const raw=clean(JSON.parse(sessionStorage.getItem(KEY)||'[]'));if(raw.length!==items.length)write(items);}catch(e){}syncUI();}).catch(()=>{notice('Không tải được danh mục để xác minh các lựa chọn cũ.');});
}
if(document.body)init();else document.addEventListener('DOMContentLoaded',init,{once:true});
window.CTInterest=Object.freeze({add,remove,read,renderCart,loadCatalog});
})();
