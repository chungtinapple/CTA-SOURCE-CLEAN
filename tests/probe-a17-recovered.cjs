'use strict';
// Recreated from the owner's two supplied cases; no original A17 probe recovered.
const {fixture,rid}=require('./bi-fixture.cjs');const fs=require('fs');
const out=[];
for(const method of ['CASH','BANK_TRANSFER']){
 const f=fixture(),o=f.create();let intent;
 if(method==='BANK_TRANSFER')intent=f.pub('payment.create',{orderId:o.id,accessKey:o.d.accessKey,purpose:'DEPOSIT'}).data.id;
 const row=f.a.call('get_','Đơn_Hàng',o.id);
 if(method==='CASH')row.revision+=1;else row.policySnapshot.content.fee+=1;
 f.a.call('put_','Đơn_Hàng',row);
 const answer=method==='CASH'?f.raw('business.cash.receive',{id:o.id,amount:200000,reference:'PROBE-CASH',counted:true,receivedFromCustomer:true,purpose:'ADVANCE',evidence:'LOCAL witnessed actual cash received'}):f.raw('payment.confirm',{paymentId:intent,amount:200000,bankRef:'PROBE-BANK',checkedInBank:true,receivedAt:new Date(f.a.clock()).toISOString(),referenceMatches:true});
 const saved=f.a.call('get_','Đơn_Hàng',o.id);out.push({method,answer,receipts:f.a.call('rows_','Thanh_Toán').filter(x=>x.kind==='RECEIPT'),cases:f.a.call('rows_','Thanh_Toán').filter(x=>x.kind==='CASE'),received:saved.received,eligible:saved.eligibleReceived,status:saved.status,paymentStatus:saved.paymentStatus});
}
console.log(JSON.stringify(out,null,2));
