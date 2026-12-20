'use strict';
const assert=require('node:assert/strict');const {fixture,rid}=require('./checkout-fixture-adapter.cjs');
function setup(options={}){
 const f=fixture(options),o=f.create(),p=f.payment(o);
 const raw=(action,data={},key=rid())=>{const nonce=f.a.authorize();try{return f.a.call('adminRpc',action,{...data,requestId:key},nonce);}finally{f.a.user('');}};
 const ok=(action,data={},key)=>{const r=raw(action,data,key);assert.equal(r.ok,true,JSON.stringify(r));return r.data;};
 const read=()=>f.a.call('get_','Đơn_Hàng',o.id),unit=()=>f.a.call('get_','Kho_Chiếc',o.data.unitId);
 const money=(n,extra={})=>ok('payment.confirm',{paymentId:p,amount:n,bankRef:'RC21-IN-'+rid(),receivedAt:new Date(f.a.clock()).toISOString(),checkedInBank:true,referenceMatches:true,...extra});
 const refund=(n,extra={},key)=>ok('refund.confirm',{id:o.id,amount:n,bankRef:'RC21-OUT-'+rid(),checkedInBank:true,note:'LOCAL TEST: statement and recipient verified',...extra},key);
 const sold=()=>{money(21200000);ok('order.fulfill',{id:o.id,status:'COMPLETED',warrantyEnd:'2027-01-01',policy:'LOCAL FIXTURE ONLY'});};
 const returned=(amount=21200000)=>{ok('config.save',{value:{returnsApproved:true,returnPolicyVersion:'LOCAL-RETURN-POLICY'}});const w=f.pub('support.create',{orderId:o.id,accessKey:o.data.accessKey,kind:'RETURN',issue:'LOCAL TEST return'});assert.equal(w.status,'SAVED');return ok('return.receive',{id:o.id,supportId:w.data.id,physicallyReceived:true,refundAmount:amount,inspectionNote:'LOCAL TEST inspected and approved refund'});};
 const restock=()=>raw('return.restock',{id:o.id,checked:true,condition:'LOCAL TEST rechecked',inspectionNote:'LOCAL TEST reinspection complete'});
 return {f,o,p,raw,ok,read,unit,money,refund,sold,returned,restock};
}

module.exports={setup};
