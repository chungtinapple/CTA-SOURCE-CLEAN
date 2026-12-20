'use strict';
// Audit: customer support request before delivery must not indefinitely retain an unpaid expired hold.
const {setup}=require(process.argv[2]);
const x=setup();
const before={order:x.read().status,stock:x.unit().status,received:x.read().received};
const support=x.f.pub('support.create',{orderId:x.o.id,accessKey:x.o.data.accessKey,kind:'RETURN',issue:'LOCAL audit: return request before receipt of goods'});
if(support.status!=='SAVED')throw Error(JSON.stringify(support));
x.f.a.setClock(x.f.a.clock()+31*60000);
const view=x.f.pub('order.get',{id:x.o.id,accessKey:x.o.data.accessKey});
const after=x.read();const stock=x.unit();const health=x.ok('health');
const result={case:'A08-candidate-pre-sale-support-blocks-unpaid-expiry',before,support:{status:support.status,kind:'RETURN'},viewStatus:view.status,after:{order:after.status,stock:stock.status,received:after.received,netReceived:after.netReceived,refundDue:after.refundDue,needsResolution:after.needsResolution,closureReviewRequired:after.closureReviewRequired,closureBlockers:after.closureBlockers},health};
result.expected='A non-delivered, unpaid expired reservation must not be indefinitely retained solely by an unverified customer request for return.';
result.auditResult=stock.status==='READY'&&after.status==='EXPIRED'?'PASS':'FAIL';
if(after.status==='PAYMENT_REVIEW'){
 const close=x.raw('order.closeSettled',{id:x.o.id,confirm:true,note:'LOCAL no money received and no goods delivered'});
 result.ownerClose={ok:close.ok,code:close.code};
 const cancel=x.raw('order.cancel',{id:x.o.id,note:'LOCAL no money or goods exchanged'});result.ownerCancel={ok:cancel.ok,code:cancel.code,order:x.read().status,stock:x.unit().status};
}
console.log(JSON.stringify(result,null,2));
