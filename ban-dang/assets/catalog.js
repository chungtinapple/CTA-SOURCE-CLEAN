/* RC3-B / A09: read-only catalog selection. Never authorizes prices, stock, or orders. */
(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.CTCatalog=api;})(typeof globalThis==='object'?globalThis:this,function(){
 'use strict';
 const keys=['series','model','group','storage','color','condition','battery','stock','priceRange','sort','searchQuery'];
 const defaults={series:'ALL',model:'ALL',group:'ALL',storage:'ALL',color:'ALL',condition:'ALL',battery:'ALL',stock:'ALL',priceRange:'ALL',sort:'featured',searchQuery:''};
 const enums={series:['ALL','17','16','15','14','13','12','11','OTHER'],model:['ALL','STANDARD','PLUS','PRO','PRO_MAX','MINI','AIR','SE'],group:['ALL','new','used'],storage:['ALL','64GB','128GB','256GB','512GB','1TB','2TB'],battery:['ALL','90','95','100'],stock:['ALL','VERIFIED'],priceRange:['ALL','UNDER_15','FROM_15_22','OVER_22'],sort:['featured','price_asc','price_desc']};
 function normalize(s){return String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[đĐ]/g,'d').toLowerCase().replace(/\bip\s*(?=\d)/g,'iphone ').replace(/(\d+)\s*pm\b/g,'$1 pro max').replace(/promax/g,'pro max').replace(/(\d)(plus|pro|max|gb|tb)/g,'$1 $2').replace(/pin\s*(\d)/g,'pin $1').replace(/\bcu\b/g,'used').replace(/\bmoi\b/g,'new').replace(/[^a-z0-9]+/g,' ').trim().replace(/\s+/g,' ');}
 function battery(value){const m=String(value==null?'':value).match(/(?:^|\D)(100|\d{2})(?:\s*%|$)/);return m?Number(m[1]):null;}
 function verifiedBattery(value){const m=String(value==null?'':value).trim().match(/^(?:pin\s*)?(100|[1-9]?\d)\s*%?\s*\+?$/i);return m?Number(m[1]):null;}
 function model(name){const n=normalize(name);return /\bpro max\b/.test(n)?'PRO_MAX':/\bpro\b/.test(n)?'PRO':/\bplus\b/.test(n)?'PLUS':/\bmini\b/.test(n)?'MINI':/\bair\b/.test(n)?'AIR':/\bse\b/.test(n)?'SE':'STANDARD';}
 function series(name){const m=String(name||'').match(/iPhone\s+(\d+)/i);return m?m[1]:'OTHER';}
 function storage(name){const m=String(name||'').match(/\b(64|128|256|512)\s*GB\b|\b([12])\s*TB\b/i);return m?m[0].replace(/\s/g,'').toUpperCase():'';}
 function matches(item,query){let q=normalize(query),b=q.match(/\bpin (\d{2,3})\b/);if(b){const n=battery(item.battery);if(n==null||n<Number(b[1]))return false;q=q.replace(b[0],'');}const words=normalize([item.name,item.cond,item.color,item.battery,item.group,item.group==='used'?'used':'new'].join(' ')).split(' ');return q.split(' ').filter(Boolean).every(t=>words.includes(t));}

 // Model identity comes from the listing; physical facts ONLY from this unit.
 // No object-spread fallback: absent/unverified facts must stay absent.
 function unitFacts(item,u){
  const fact=(key)=>u[key+'Verified']===false?'':String(u[key]==null?'':u[key]);
  const identity=String(item.name||'').match(/iPhone\s+(?:(?:SE(?:\s*\(\d{4}(?:\/\d{4})?\))?)|(?:\d+(?:\s+(?:Pro Max|Pro|Plus|mini|Air))?))/i);
  return {name:(identity?identity[0]:'')+' '+storage(item.name),group:item.group,
   color:fact('color'),battery:verifiedBattery(fact('battery'))==null?'':fact('battery'),cond:u.conditionVerified===false?'':String(u.condition||u.cond||'')};
 }
 function readyUnit(item,u,options={}){
  if(!u||u.productId!==item.id||u.status!=='READY'||u.checked===false)return false;
  if(options.inventoryFresh===false)return false;
  const now=options.now===undefined?Date.now():options.now;
  for(const v of [options.inventoryExpiresAt,u.verifiedUntil])if(v!==undefined&&(!Number.isFinite(Date.parse(v))||Date.parse(v)<=now))return false;
  return true;
 }
 function matchingUnits(item,state,options={}){
  const s=Object.assign({},defaults,state),units=(options.verifiedUnits||(()=>[]))(item.id);
  if(!Array.isArray(units))return [];
  return units.filter(u=>{
   if(!readyUnit(item,u,options))return false;
   const f=unitFacts(item,u);
   return(s.color==='ALL'||f.color===s.color)&&(s.condition==='ALL'||f.cond===s.condition)&&
    (s.battery==='ALL'||(battery(f.battery)!=null&&battery(f.battery)>=Number(s.battery)))&&matches(f,s.searchQuery);
  });
 }
 function validPrice(item,expired){return !expired&&item.available!==false&&Number.isSafeInteger(item.price)&&item.price>0;}
 function select(items,state,options={}){
  const s=Object.assign({},defaults,state),verified=options.verifiedUnits||(()=>[]),expired=options.expired===true;
  const list=items.filter(item=>{
   if(s.series!=='ALL'&&series(item.name)!==s.series)return false;
   if(s.model!=='ALL'&&model(item.name)!==s.model)return false;
   if(s.group!=='ALL'&&item.group!==s.group)return false;
   if(s.storage!=='ALL'&&storage(item.name)!==s.storage)return false;
   // When verified stock is selected, all physical predicates must match ONE
   // actual unit, not the catalog illustration or separate incompatible units.
   const physical=u=>(s.color==='ALL'||u.color===s.color)&&(s.condition==='ALL'||(u.condition||u.cond)===s.condition)&&(s.battery==='ALL'||(battery(u.battery)!=null&&battery(u.battery)>=Number(s.battery)));
   if(s.stock==='VERIFIED'){if(!matchingUnits(item,s,options).length)return false;}
   else if(!physical(item))return false;
   if(s.priceRange!=='ALL'){
    if(!validPrice(item,expired))return false;
    if(s.priceRange==='UNDER_15'&&item.price>=15000000)return false;
    if(s.priceRange==='FROM_15_22'&&(item.price<15000000||item.price>22000000))return false;
    if(s.priceRange==='OVER_22'&&item.price<=22000000)return false;
   }
   return s.stock==='VERIFIED'||matches(item,s.searchQuery);
  });
  if(['price_asc','price_desc'].includes(s.sort))list.sort((a,b)=>{const pa=validPrice(a,expired),pb=validPrice(b,expired);return pa!==pb?(pa?-1:1):pa?(a.price-b.price)*(s.sort==='price_asc'?1:-1):0;});
  return list;
 }
 function fromQuery(query){const p=new URLSearchParams(query),s={...defaults};keys.forEach(k=>{const v=p.get(k==='searchQuery'?'q':k==='priceRange'?'price':k);if(v==null)return;if(enums[k]){if(enums[k].includes(v))s[k]=v;}else s[k]=v.slice(0,k==='searchQuery'?160:100);});return s;}
 function toQuery(state){const p=new URLSearchParams();keys.forEach(k=>{const v=state[k];if(v!=null&&v!==defaults[k]&&v!=='')p.set(k==='searchQuery'?'q':k==='priceRange'?'price':k,String(v));});return p.toString();}
 return Object.freeze({defaults,keys,normalize,battery,model,series,storage,matches,unitFacts,readyUnit,matchingUnits,validPrice,select,fromQuery,toQuery});
});
