'use strict';
const {fixture,rid,token,A,core}=require('./bi-fixture.cjs');
function setup(mode='CASH',options={}){
 const f=fixture(options),o=f.create();let pid=null;
 if(mode==='BANK_TRANSFER'){const p=f.pub('payment.create',{orderId:o.id,accessKey:o.d.accessKey,purpose:'DEPOSIT'});A.equal(p.status,'SAVED');pid=p.data.id;}
 const read=()=>f.a.call('get_','Đơn_Hàng',o.id),ledger=()=>f.a.call('rows_','Thanh_Toán').filter(x=>x.orderId===o.id);
 const data=mode==='CASH'?{id:o.id,amount:200000,reference:'LOCAL-A17-'+rid(),counted:true,receivedFromCustomer:true,evidence:'LOCAL TEST actual counted cash evidence',purpose:'ADVANCE'}:{paymentId:pid,amount:200000,bankRef:'LOCAL-A17-'+rid(),receivedAt:new Date(f.a.clock()).toISOString(),checkedInBank:true,referenceMatches:true};
 const action=mode==='CASH'?'business.cash.receive':'payment.confirm';
 const receive=(extra={},key)=>f.raw(action,{...data,...extra},key);
 const corrupt=kind=>{const r=read();if(kind==='revision')r.revision++;else if(kind==='fee')r.policySnapshot.content.fee++;else if(kind==='hash')r.policySnapshot.hash='BAD-HASH';else if(kind==='missing'){delete r.policySnapshot;}else if(kind==='policy')r.policySnapshot.content.policy.content.payment='LOCAL unauthorized change';else if(kind==='record'){const c=f.a.call('get_','Cấu_Hình',r.contractId);c.snapshot.content.fee++;f.a.call('put_','Cấu_Hình',c);return;}f.a.call('put_','Đơn_Hàng',r);};
 const refund=(amount=200000,extra={},key)=>f.raw('refund.confirm',{id:o.id,amount,purpose:'EXCESS',checkedInBank:true,bankRef:'LOCAL-REFUND-'+rid(),note:'LOCAL refund bank reconciliation evidence',...extra},key);
 function assertReview(amount=200000){const r=read(),receipts=ledger().filter(x=>x.kind==='RECEIPT');A.equal(r.received,amount);A.equal(r.eligibleReceived,0);A.equal(r.paymentStatus,'MISMATCH');A.notEqual(r.status,'PROCESSING');A.notEqual(r.status,'COMPLETED');A.equal(receipts.reduce((s,x)=>s+x.amount,0),amount);for(const x of receipts){A.equal(x.reconciliation,'REVIEW');A.equal(x.eligibleAmount,0);}A.equal(ledger().filter(x=>x.kind==='CASE'&&x.status==='OPEN').length,receipts.length);}
 return{f,o,pid,mode,read,ledger,data,action,receive,corrupt,refund,assertReview};
}
module.exports={setup,rid,token,A,core};
