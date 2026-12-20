/* RC3-E presentation enhancements; never grants stock, financial or order authority. */
'use strict';
document.addEventListener('DOMContentLoaded',()=>{
 document.documentElement.classList.add('ct-premium-ready');
 // Progressive enhancement: native fragment fallback remains if JS is absent.
 const skip=document.querySelector('a.ct-skip[href="#app-shell"]');
 const main=document.getElementById('app-shell');
 if(skip&&main)skip.addEventListener('click',event=>{event.preventDefault();main.focus({preventScroll:true});main.scrollIntoView({block:'start'});});
 // Header forms navigate to the same catalog engine. No third-party requests.
 document.addEventListener('click',event=>{const a=event.target.closest('[data-scroll],a[href^="#"]');if(!a)return;const id=a.dataset.scroll||a.getAttribute('href');if(id==='#sec-gia-thu-cu'){const d=document.getElementById('sec-gia-thu-cu-wrap');if(d)d.open=true;}});
 const catalog=document.body.classList.contains('e-catalog-page');
 if(catalog) document.title='Danh mục iPhone | Chung Tín Apple';
});
// E2 drawer layers: read-only controls, restores focus; no transaction commands.
document.addEventListener('DOMContentLoaded',()=>{
 if(!document.body.classList.contains('e-catalog-page'))return;
 const panel=document.getElementById('ct-filter-panel'),tools=document.getElementById('e-catalog-tools');if(!panel||!tools)return;
 const count=document.getElementById('ct-result-count'),sort=document.getElementById('p4-filter-sort');
 if(count)tools.append(count);if(sort)tools.append(sort.closest('.e-filter-field'));
 const active=document.getElementById('ct-active-filters');if(active)document.querySelector('.e-catalog-heading').append(active);
 const backdrop=document.createElement('div');backdrop.className='e-filter-backdrop';backdrop.setAttribute('aria-hidden','true');backdrop.hidden=true;document.body.append(backdrop);
 const summary=panel.querySelector('summary'),mobile=matchMedia('(max-width:767px)');let restore=[];
 function release(){for(const [el,value] of restore)el.inert=value;restore=[];document.body.style.overflow='';backdrop.hidden=true;panel.removeAttribute('role');panel.removeAttribute('aria-modal');}
 function lock(){if(!mobile.matches||!panel.open)return;release();backdrop.hidden=false;document.body.style.overflow='hidden';panel.setAttribute('role','dialog');panel.setAttribute('aria-modal','true');panel.setAttribute('aria-label','Bộ lọc sản phẩm');
  for(const el of document.querySelectorAll('.ct-site-header,.e-info-bar,.e-catalog-heading,.rc3a-series,#sec-may-moi-wrap,#sec-may-cu-hot-wrap,#ct-footer,#p4-compare-section')){restore.push([el,el.inert]);el.inert=true;}
  const focus=panel.querySelector('select');if(focus)focus.focus({preventScroll:true});
 }
 panel.addEventListener('toggle',()=>{if(panel.open&&mobile.matches)lock();else release();});
 backdrop.addEventListener('click',()=>{panel.open=false;release();summary.focus({preventScroll:true});});
 panel.addEventListener('keydown',event=>{if(!mobile.matches||!panel.open)return;if(event.key==='Escape'){event.preventDefault();panel.open=false;release();summary.focus({preventScroll:true});}else if(event.key==='Tab'){const els=[...panel.querySelectorAll('summary,select,button,a[href],input')].filter(e=>!e.disabled&&e.getClientRects().length);const first=els[0],last=els.at(-1);if(event.shiftKey&&document.activeElement===first){event.preventDefault();last.focus();}else if(!event.shiftKey&&document.activeElement===last){event.preventDefault();first.focus();}}});
 function layout(){release();panel.open=!mobile.matches;}
 mobile.addEventListener('change',layout);layout();
 document.addEventListener('click',event=>{const button=event.target.closest('[data-scroll]');if(button&&['#sec-wizard-dinh-gia','#sec-gia-thu-cu'].includes(button.dataset.scroll)){event.preventDefault();event.stopImmediatePropagation();location.assign('index.html'+button.dataset.scroll);}},true);
});
// E2.1 visual filter adapters. Native select values remain the single source of UI
// state; all filtering, A09 same-unit matching and URL rules stay in CTCatalog.
document.addEventListener('DOMContentLoaded',()=>{
 if(!document.body.classList.contains('e-catalog-page'))return;
 const ids=['p4-filter-storage','ct-filter-color','ct-filter-condition'];
 const adapters=[];let scheduled=false;
 let catalogNames=[];try{catalogNames=JSON.parse(document.getElementById('products-data').textContent).products.map(p=>p.name);}catch(_){}
 const knownStorage=new Set(catalogNames.flatMap(n=>n.match(/(?:64|128|256|512)GB|[12]TB/gi)||[]).map(s=>s.toUpperCase()));
 const colorName=value=>{const s=value.toLowerCase();for(const [term,name] of [['tự nhiên','natural'],['sa mạc','desert'],['tím','purple'],['purple','purple'],['sierra','blue'],['xanh','blue'],['đen','black'],['trắng','white'],['hồng','pink'],['đỏ','red'],['cam','orange']])if(s.includes(term))return name;return 'unmapped';};
 for(const id of ids){
  const select=document.getElementById(id);if(!select)continue;
  const group=document.createElement('div');group.className='e21-option-grid';group.setAttribute('role','group');group.setAttribute('aria-label',select.getAttribute('aria-label')+' — lựa chọn nhanh');group.dataset.select=id;
  select.after(group);select.parentElement.classList.add('e21-has-options');select.parentElement.dataset.filter=id;
  if(id==='ct-filter-color'){const note=document.createElement('p');note.className='e21-option-note';note.textContent='Ô màu chỉ để nhận diện nhãn; màu chiếc thật cần được xác minh.';group.after(note);}
  adapters.push({select,group,signature:''});
  group.addEventListener('click',event=>{const b=event.target.closest('button[data-value]');if(!b)return;select.value=select.value===b.dataset.value?'ALL':b.dataset.value;select.dispatchEvent(new Event('change',{bubbles:true}));sync();});
 }
 function sync(){
  scheduled=false;
  for(const a of adapters){
   const seen=new Set();
   const options=[...a.select.options].filter(o=>o.value!=='ALL'&&!o.disabled&&(a.select.id!=='p4-filter-storage'||knownStorage.has(o.value.toUpperCase())||o.value===a.select.value)).filter(o=>{
    // Project duplicate exact option values only once, without mutating the select.
    if(seen.has(o.value))return false;seen.add(o.value);return true;
   });
   // A quick button is only a projection of an existing option, never new data.
   const sig=JSON.stringify(options.map(o=>[o.value,o.textContent]));
   if(sig!==a.signature){a.signature=sig;a.group.replaceChildren();for(const o of options){const b=document.createElement('button');b.type='button';b.className='e21-option';b.dataset.value=o.value;b.setAttribute('aria-label',o.textContent);if(a.select.id==='ct-filter-color'){const dot=document.createElement('span');dot.className='e21-swatch';dot.dataset.color=colorName(o.value);dot.setAttribute('aria-hidden','true');b.append(dot);}b.append(document.createTextNode(o.textContent));a.group.append(b);}}
   a.group.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.value===a.select.value)));
  }
 }
 function schedule(){if(!scheduled){scheduled=true;requestAnimationFrame(sync);}}
 document.addEventListener('change',schedule);document.addEventListener('click',schedule);window.addEventListener('popstate',schedule);
 const observer=new MutationObserver(schedule);
 for(const {select} of adapters)observer.observe(select,{childList:true,subtree:true});
 const active=document.getElementById('ct-active-filters');if(active)observer.observe(active,{childList:true});
 sync();
});
