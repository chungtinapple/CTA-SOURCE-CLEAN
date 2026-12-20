'use strict';
// Fresh regression evidence against the real RC.1 fixture and the current backend.
const assert=require('assert'), fs=require('fs'), path=require('path'), crypto=require('crypto');
const {fixture}=require('./fixture-final.cjs');
const results=[]; const key=()=>crypto.randomUUID();
function N(r){if(r&&r.status==='error'||r&&r.ok===false)throw Error(r.code+': '+r.message);return r&&r.status==='ok'?r.data:r;}
function value(x){if(!x)return x;if(x.total!==undefined||x.kind||x.status)return x;return x.value||x.data||x;}
function setup(){
 const f=fixture(),a=f.a,d=f.order(),o=f.create(d),id=o.id;
 function unwrap(r){if(r.ok===false||!['SAVED','ALREADY_SAVED','OK'].includes(r.status))throw Error(r.code||r.message||r.status);return r.data;}
 function pub(action,data,k){return unwrap(f.pub(action,data,k||key()));}
 function adm(action,data,k){a.user('owner@example.invalid');a.authorize();try{const r=a.call('adminRpc',action,{...data,requestId:k||key()},f.nonce);if(!r.ok)throw Error(r.code);return r.data;}finally{a.user('');}}
 function call(name,...args){return a.call(name,...args);}
 function order(){return call('get_','Đơn_Hàng',id);}
 function rows(tab){return call('rows_',tab);}
 function intent(purpose='FULL'){const p=pub('payment.create',{orderId:id,accessKey:d.accessKey,purpose});return pub('payment.get',{paymentId:p.id,accessKey:d.accessKey});}
 function receipt(p,amount,extra={}){return adm('payment.confirm',{paymentId:p.id,amount,receivedAt:new Date(a.clock()).toISOString(),bankRef:'LOCAL-'+key(),checkedInBank:true,referenceMatches:true,...extra});}
 function expire(){a.setClock(a.clock()+2*3600000);a.authorize();a.user('');pub('order.get',{id,accessKey:d.accessKey});}
 return{f,a,id,d,o,call,order,rows,intent,receipt,expire,pub,adm};}
function rejected(fn){let yes=false;try{fn();}catch(e){yes=true;}assert(yes,'Operation must be rejected');}
function T(id,fn){try{fn();results.push({id,status:'PASS'});}catch(e){results.push({id,status:'FAIL',error:String(e.stack||e)});}}
T('F18-01-unmatched-receipt-is-not-eligible',()=>{const x=setup(),p=x.intent();x.receipt(p,2000000,{referenceMatches:false});const o=x.order();assert.equal(o.received,2000000);assert.equal(Number(o.eligibleReceived||0),0);assert(o.needsResolution);assert.notEqual(o.paymentStatus,'PAID');});
T('F18-02-followup-receipt-cannot-bypass-dispute',()=>{const x=setup(),p=x.intent();x.receipt(p,2000000,{referenceMatches:false});try{x.intent('BALANCE');}catch(e){}x.receipt(p,19200000);const o=x.order();assert.equal(o.received,21200000);assert(o.needsResolution);assert.notEqual(o.paymentStatus,'PAID');assert.notEqual(o.status,'PROCESSING');rejected(()=>x.adm('order.fulfill',{id:x.id,checkedInPerson:true}));});
T('F18-03-dispute-has-separate-record',()=>{const x=setup(),p=x.intent();x.receipt(p,2000000,{referenceMatches:false});assert(x.rows('Thanh_Toán').some(r=>r.kind==='CASE'&&r.orderId===x.id));});
T('F18-04-new-intent-blocked-until-resolution',()=>{const x=setup(),p=x.intent();x.receipt(p,2000000,{referenceMatches:false});rejected(()=>x.intent('BALANCE'));});
T('F18-05-claimed-transfer-never-confirms-cash',()=>{const x=setup(),p=x.intent(),i=p.payment||p;x.pub('payment.notify',{paymentId:i.id,orderId:x.id,accessKey:x.d.accessKey});const o=x.order();assert.equal(Number(o.received||0),0);assert.notEqual(o.paymentStatus,'PAID');});
T('F19-01-full-refund-after-expiry-releases-owned-unit',()=>{const x=setup(),p=x.intent('DEPOSIT');x.receipt(p,2000000);x.expire();assert.equal(x.order().status,'PAYMENT_REVIEW');x.adm('refund.confirm',{id:x.id,amount:2000000,bankRef:'REF-'+key(),checkedInBank:true});const o=x.order(),u=value(x.call('get_','Kho_Chiếc',o.unitId));assert.equal(o.paymentStatus,'REFUNDED');assert.notEqual(u.status,'RESERVED');assert(!u.orderId||u.orderId!==x.id);});
T('F19-02-partial-refund-keeps-hold-and-ledger',()=>{const x=setup(),p=x.intent('DEPOSIT');x.receipt(p,2000000);x.expire();x.adm('refund.confirm',{id:x.id,amount:500000,bankRef:'REF-'+key(),checkedInBank:true});const o=x.order(),u=value(x.call('get_','Kho_Chiếc',o.unitId));assert.equal(o.refunded,500000);assert.equal(u.status,'RESERVED');assert.equal(u.orderId,x.id);assert(x.rows('Thanh_Toán').some(r=>r.kind==='REFUND'));});
T('F19-03-second-refund-completes-expired-order',()=>{const x=setup(),p=x.intent('DEPOSIT');x.receipt(p,2000000);x.expire();for(const amount of [500000,1500000])x.adm('refund.confirm',{id:x.id,amount,bankRef:'REF-'+key(),checkedInBank:true});const o=x.order();assert.equal(o.refunded,2000000);assert.equal(o.paymentStatus,'REFUNDED');assert.notEqual(value(x.call('get_','Kho_Chiếc',o.unitId)).status,'RESERVED');});
T('F19-04-over-refund-is-rejected',()=>{const x=setup(),p=x.intent('DEPOSIT');x.receipt(p,2000000);rejected(()=>x.adm('refund.confirm',{id:x.id,amount:2000001,bankRef:'OVER-'+key(),checkedInBank:true}));assert.equal(Number(x.order().refunded||0),0);});
T('F20-01-fully-funded-deposit-cannot-charge-again',()=>{const x=setup(),p=x.intent('DEPOSIT');x.receipt(p,2000000);let r=null;try{r=x.intent('DEPOSIT');}catch(e){}assert(!r||r.depositAlreadyCovered||!(r.payment||r).amount,'Backend must not request a second full deposit');assert.equal(x.order().received,2000000);});
T('F20-02-balance-after-deposit-is-correct',()=>{const x=setup(),p=x.intent('DEPOSIT');x.receipt(p,2000000);const q=x.intent('BALANCE');assert.equal((q.payment||q).amount,19200000);});
T('F20-03-repeated-live-intent-is-not-duplicated',()=>{const x=setup(),p=x.intent('FULL'),q=x.intent('FULL');assert.equal((p.payment||p).id,(q.payment||q).id);});
T('F21-01-old-intent-after-partial-receipt-needs-review',()=>{const x=setup(),p=x.intent();x.receipt(p,2000000);x.receipt(p,19200000);const o=x.order();assert.equal(o.received,21200000);assert(o.needsResolution);assert.notEqual(o.paymentStatus,'PAID');});
T('F21-02-fresh-balance-intent-can-complete-clean-order',()=>{const x=setup(),p=x.intent('DEPOSIT');x.receipt(p,2000000);const q=x.intent('BALANCE');x.receipt(q,19200000);const o=x.order();assert.equal(o.paymentStatus,'PAID');assert.equal(o.eligibleReceived,21200000);assert(!o.needsResolution);});
T('F21-03-expired-intent-preserves-late-cash-for-review',()=>{const x=setup(),p=x.intent();x.expire();x.receipt(p,21200000);const o=x.order();assert.equal(o.received,21200000);assert(o.needsResolution);assert.notEqual(o.paymentStatus,'PAID');});
T('F21-04-duplicate-bank-reference-cannot-double-count',()=>{const x=setup(),p=x.intent('DEPOSIT'),bankRef='BANK-'+key();x.receipt(p,2000000,{bankRef});const before=x.order().received;rejected(()=>x.receipt(p,2000000,{bankRef}));assert.equal(x.order().received,before);});
T('F21-05-invalid-bank-confirmation-is-rejected',()=>{const x=setup(),p=x.intent();rejected(()=>x.receipt(p,21200000,{checkedInBank:false}));assert.equal(Number(x.order().received||0),0);});
T('F21-06-zero-and-negative-receipts-rejected',()=>{const x=setup(),p=x.intent();for(const amount of [0,-1])rejected(()=>x.receipt(p,amount));assert.equal(Number(x.order().received||0),0);});
const out={suite:'Financial regression, current-source integration',environment:'Local Google Sheets mock; no live services',passed:results.filter(x=>x.status==='PASS').length,failed:results.filter(x=>x.status==='FAIL').length,tests:results};
fs.mkdirSync(path.join(__dirname,'../evidence/rc2-final'),{recursive:true});fs.writeFileSync(path.join(__dirname,'../evidence/rc2-final/payments-final.json'),JSON.stringify(out,null,2));console.log(JSON.stringify(out,null,2));process.exitCode=out.failed?1:0;
