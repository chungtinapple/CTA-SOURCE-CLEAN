'use strict';
/** Contract adapter for the preserved RC.2 historical tests, NOT a production stub.
 * All business calls go through the current publicRpc/adminRpc and real .gs files.
 * Only response names, synthetic inputs and local Google service setup are adapted.
 * No result or expected exception is manufactured here.
 */
const crypto=require('node:crypto'),{fixture:current,make:rawMake,ROOT,core}=require('./checkout-fixture-adapter.cjs');
const installServices=require('./mock-services.cjs');
const rid=()=>crypto.randomBytes(16).toString('hex'),token='c'.repeat(64);
function response(r){return JSON.parse(JSON.stringify({...r,ok:r.ok===undefined?['OK','SAVED','ALREADY_SAVED'].includes(r.status):r.ok,result:r.data,error:r.code||''}));}
function wrap(a,b={},options={}){
 let identity='owner@example.invalid';
 const admin=(action,data={},key=rid())=>{
   const nonce=options.worker?'LOCAL_NONCE':a.authorize();a.user(identity);
   try{return response(a.call('adminRpc',action,{...data,requestId:key},nonce));}finally{a.user('');}
 };
 const pub=(action,data={},key=rid())=>{a.user('');return response(a.call('publicRpc',{action,data,requestId:key}));};
 const f={a,admin,pub,bundle:b,run:(name,...args)=>a.call(name,...args),records:n=>a.call('rows_',n),
  now:()=>a.clock(),advance:ms=>a.setClock(a.clock()+ms),setUser:s=>{identity=s;a.user(s);},
  inject:(n,mode)=>a.fail(n,mode==='after'),clearFailure:()=>a.clearFailure(),db:()=>a.db(),patchDb:fn=>a.patchDb(fn),
  setProps:props=>a.call('props_').setProperties(props),
  mockFolder:(id,attributes={})=>a.patchDb(d=>{d.drive.folders[id]={sharing:'PRIVATE',...attributes};})};
 f.unit=(id,extra={})=>admin('stock.save',{id,productId:'up_15pm_256',storage:'256GB',color:'Titan tự nhiên',battery:'94%',condition:'LOCAL TEST ONLY',status:'READY',checked:true,warrantyPolicy:'LOCAL TEST POLICY',cost:17000000,photos:[],...extra});
 f.order=(unitId)=>pub('order.create',require('./checkout-fixture-adapter.cjs').confirmedInput((action,data)=>{const r=pub(action,data);return {...r,data:r.result};},{customerName:'LOCAL TEST CUSTOMER',customerPhone:'0901234567',privacyConsent:true,accessKey:token,unitId,priceVersion:b.priceVersion,expectedPrice:21200000,expectedTotal:21200000,delivery:'STORE'}));
 f.importBundle=bundle=>{
   const clean={schemaVersion:bundle.schemaVersion,prices:bundle.prices,products:bundle.products,rules:bundle.rules};
   bundle.hash=a.call('hash_',core.canonical(clean));bundle.priceVersion='P-'+bundle.hash.slice(0,16);bundle.ruleVersion='R-'+a.call('hash_',core.canonical(bundle.rules)).slice(0,16);
   const staged=admin('price.stage',{bundle});if(!staged.ok)return staged;return admin('price.activate',{version:bundle.priceVersion});
 };
 return f;
}
function fixture(options={}){const base=current({...options,skipDefaultStock:true});installServices(base.a);return wrap(base.a,base.b);}
function make(options={}){return wrap(rawMake({...options,clock:options.now,shared:options.shared}),{}, {worker:true});}
module.exports={fixture,make,rid,token,ROOT,core};
