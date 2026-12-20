/** Owner-only read model for the SAME ledger. No parallel cash store.
 * Both immutable receipt IDs and exact transaction references can be traced,
 * including cash, stale intents and quarantined REVIEW amounts. */
function biPaymentLookup_(d){
 let record=null;
 if(d.id){record=get_('Thanh_Toán',text_(d.id,120,true));}
 else{
  if(!['CASH','BANK_TRANSFER'].includes(d.method))fail_('PAYMENT_LOOKUP_METHOD_REQUIRED');
  const ref=biText_(d.reference,120).toUpperCase();
  const candidates=rows_('Thanh_Toán').filter(x=>x.kind==='RECEIPT'&&(x.method||'BANK_TRANSFER')===d.method&&String(d.method==='CASH'?x.cashReference:x.bankRef).toUpperCase()===ref);
  if(candidates.length!==1)fail_('PAYMENT_NOT_FOUND_OR_AMBIGUOUS');record=candidates[0];
 }
 if(!record||!['INTENT','RECEIPT','CASE','REFUND'].includes(record.kind))fail_('PAYMENT_NOT_FOUND');
 const stored=get_('Đơn_Hàng',record.orderId);if(!stored)fail_('ORDER_NOT_FOUND');
 const order=biClone_(stored); // projected only; never persist from a read route
 const all=ledger_(order,[]);refreshMoney_(order,[]);
 const receipts=all.filter(x=>x.kind==='RECEIPT'&&(record.kind==='INTENT'?x.paymentId===record.id:record.kind==='CASE'?x.id===record.receiptId:record.kind==='REFUND'?(record.allocations||[]).some(a=>a.receiptId===x.id):x.id===record.id));
 return{id:record.id,kind:record.kind,order:publicOrder_(order),receipts:receipts.map(x=>({id:x.id,paymentId:x.paymentId||null,method:x.method||'BANK_TRANSFER',amount:x.amount,reconciliation:x.reconciliation,eligibleAmount:x.eligibleAmount||0,refundedAmount:x.refundedAmount||0,reference:x.method==='CASH'?x.cashReference:x.bankRef,reasons:x.reasons||[],cases:all.filter(c=>c.kind==='CASE'&&c.receiptId===x.id).map(c=>({id:c.id,status:c.status,remaining:c.remaining,history:c.history||[]}))})),nextAction:biContractProblem_(order)?'REVIEW_CONTRACT_OR_RECORD_ACTUAL_REFUND':'RECONCILE_OR_RECORD_ACTUAL_REFUND'};
}


/** BI04 customer contract retained as a capability-protected alias. No QR,
 * administrative evidence or bank reference is returned by either history API. */
function biPaymentHistory_(d){
 const view=paymentHistoryView_({id:d.orderId||d.id,accessKey:d.accessKey});
 const receipts=ledger_(capability_(get_('Đơn_Hàng',view.id),d.accessKey),[]).filter(x=>x.kind==='RECEIPT');
 return{id:view.id,orderId:view.id,received:view.received,refunded:view.refunded,netReceived:view.netReceived,
 eligibleReceived:view.eligibleReceived,unallocatedReceived:view.unallocatedReceived,needsResolution:view.needsResolution,
 refundDue:view.refundDue,contractStatus:view.terms.status==='POLICY_REVIEW_REQUIRED'?'REVIEW_REQUIRED':view.terms.status==='LEGACY_REVIEW_REQUIRED'?'LEGACY_REVIEW_REQUIRED':'VERIFIED',
 canRequestPayment:false,receipts:receipts.map(x=>({id:x.id,amount:x.amount,method:x.method||'BANK_TRANSFER',receivedAt:x.receivedAt,reconciliation:x.reconciliation,eligibleAmount:x.eligibleAmount||0,refundedAmount:x.refundedAmount||0}))};
}
