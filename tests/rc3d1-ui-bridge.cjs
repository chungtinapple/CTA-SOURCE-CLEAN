'use strict';
/** Exact GAS modules; synthetic Sheet/Drive only; no network or user account. */
const readline=require('readline'),{mediaFixture,owner,lead,hold,approved,upload,rid,png,noRate}=require('./rc3d-helpers.cjs');
let f;
function reset(options={}){f=mediaFixture();if(options.disabled)owner(f,'config.save',{value:{leads:false,orders:false,payments:false,liveAcceptance:false,unitPhotosEnabled:false}});return{clock:f.a.clock(),brand:f.a.ctx.CT_BRAND_||JSON.parse(require('fs').readFileSync('thong-tin.json')),draft:f.lead(),nonce:f.nonce};}
function go(x){if(x.action==='__fail'){f.a.fail(x.point,x.after);return{ok:true};}if(x.action==='__clearFailure'){f.a.clearFailure();return{ok:true};}
 if(x.action==='__pendingMedia'){const key=rid();f.a.fail(2,true);const interrupted=upload(f,{},key);f.a.clearFailure();return{key,interrupted,state:f.a.call('get_','Cấu_Hình','media-upload:MD-'+f.a.call('hash_',key).slice(0,32))};}
 if(x.action==='__seedFullSupport'){const o=f.create(),w=f.pub('support.create',{orderId:o.id,accessKey:o.data.accessKey,kind:'CONSULT',issue:'LOCAL history capacity test'}).data;for(let i=0;i<30;i++){noRate(f);const r=f.pub('support.message',{id:w.id,accessKey:o.data.accessKey,revision:i+1,message:'LOCAL customer '+i});if(r.status!=='SAVED')throw Error(JSON.stringify(r));}return{o,id:w.id,record:f.a.call('get_','Bảo_Hành',w.id)};}
 if(x.action==='__reset')return reset(x.options);noRate(f);
 if(x.action==='__public')return f.pub(x.request.action,x.request.data,x.request.requestId);
 if(x.action==='__admin')return owner(f,x.name,x.data,x.data?.requestId||rid());
 if(x.action==='__upload'){f.a.user('owner@example.invalid');try{return f.a.call('adminUnitPhotoUpload',x.payload,f.nonce);}finally{f.a.user('');}}
 if(x.action==='__seedLead'){const data=f.lead(x.data||{}),key=rid(),response=f.pub('lead.create',data,key);return{data,key,response};}
 if(x.action==='__seedOrder'){const o=f.create();if(x.payment){o.paymentId=f.payment(o);if(x.amount)f.receipt(o.paymentId,x.amount,{referenceMatches:x.referenceMatches!==false});}return{...o,current:f.pub('order.get',{id:o.id,accessKey:o.data.accessKey}).data};}
 if(x.action==='__seedMedia')return approved(f,x.data||{});
 if(x.action==='__unapprovedMedia')return upload(f,x.data||{});
 if(x.action==='__approve'){hold(f);return owner(f,'quote.approve',x.data);}
 if(x.action==='__config')return owner(f,'config.save',{value:x.data});
 if(x.action==='__receipt')return f.receipt(x.id,x.amount,x.data||{});
 if(x.action==='__advance'){f.a.setClock(f.a.clock()+x.ms);f.a.authorize();f.a.user('');return{clock:f.a.clock()};}
 if(x.action==='__patch'){const r=f.a.call('get_',x.table,x.id);Object.assign(r,x.data);f.a.call('put_',x.table,r);return{ok:true};}
 if(x.action==='__snapshot')return{leads:f.a.call('rows_','Leads'),quotes:f.a.call('rows_','Báo_Giá'),orders:f.a.call('rows_','Đơn_Hàng'),units:f.a.call('rows_','Kho_Chiếc'),support:f.a.call('rows_','Bảo_Hành'),payments:f.a.call('rows_','Thanh_Toán'),drive:f.a.db().drive};
 throw Error('Unknown local test action');}
reset();const input=readline.createInterface({input:process.stdin});input.on('line',line=>{try{console.log(JSON.stringify(go(JSON.parse(line))));}catch(e){console.log(JSON.stringify({bridgeError:e.stack}));}});
