/** Financial integrity and controlled adoption of legacy RC.2 return settlements.
 * No outgoing payment is initiated here. Owner-only actions record bank evidence.
 */
function validateLedgerEntries_(entries){
  const receipts=entries.filter(x=>x.kind==='RECEIPT'),refunds=entries.filter(x=>x.kind==='REFUND'),map={},totals={};
  receipts.forEach(p=>{if(map[p.id])fail_('LEDGER_DUPLICATE_ID');map[p.id]=p;totals[p.id]={amount:0,eligible:0,unknown:false};receiptBalances_(p);});
  for(const f of refunds){
    if(!Array.isArray(f.allocations)||!f.allocations.length)fail_('LEGACY_LEDGER_REVIEW_REQUIRED');
    let sum=0;const seen=new Set();
    for(const a of f.allocations){
      const p=map[a.receiptId];if(!p||p.orderId!==f.orderId||seen.has(a.receiptId))fail_('LEDGER_INCONSISTENT');seen.add(a.receiptId);
      const n=nonnegativeMoney_(a.amount);if(!n)fail_('LEDGER_INCONSISTENT');sum+=n;totals[p.id].amount+=n;
      if(a.eligibleAmount===undefined){totals[p.id].unknown=true;if(f.purpose)fail_('LEDGER_INCONSISTENT');}
      else{
        const e=nonnegativeMoney_(a.eligibleAmount),u=nonnegativeMoney_(a.unallocatedAmount);
        if(e+u!==n||f.purpose==='EXCESS'&&e!==0||f.purpose==='RETURN'&&u!==0)fail_('LEDGER_INCONSISTENT');
        totals[p.id].eligible+=e;
      }
    }
    if(sum!==f.amount||!Number.isSafeInteger(sum))fail_('LEDGER_INCONSISTENT');
  }
  receipts.forEach(p=>{const t=totals[p.id];if(t.amount!==(p.refundedAmount||0)||t.eligible>(p.refundedEligible||0)||!t.unknown&&t.eligible!==(p.refundedEligible||0))fail_('LEDGER_INCONSISTENT');});
  return true;
}
function financialIssues_(order,entries){
  const issues=[],o=JSON.parse(JSON.stringify(order));
  try{
    validateLedgerEntries_(entries);accountingSummary_(o,entries);
    const r=entries.filter(x=>x.kind==='RECEIPT'),f=entries.filter(x=>x.kind==='REFUND'),b=r.map(receiptBalances_);
    const gross=b.reduce((s,x)=>s+x.gross,0),refund=f.reduce((s,x)=>s+x.amount,0),eligible=b.reduce((s,x)=>s+x.eligible,0),unallocated=b.reduce((s,x)=>s+x.unallocated,0),ret=returnBalance_(o,entries);
    if(gross!==(o.received||0)||refund!==(o.refunded||0)||eligible!==(o.eligibleReceived||0))issues.push('ORDER_COUNTER_MISMATCH');
    if(gross-refund!==eligible+unallocated)issues.push('CASH_CONSERVATION');
    const open=entries.filter(x=>x.kind==='CASE'&&x.status==='OPEN');
    for(const c of open){const p=r.find(x=>x.id===c.receiptId);if(!p||c.remaining!==receiptBalances_(p).unallocated)issues.push('CASE_BALANCE:'+c.id);}
    for(const p of r){if(receiptBalances_(p).unallocated>0&&!open.some(c=>c.receiptId===p.id))issues.push('MISSING_REVIEW_CASE:'+p.id);}
    if(o.paymentStatus==='PAID'&&(open.length||unallocated||o.needsResolution||eligible!==o.total))issues.push('UNSAFE_PAID_STATE');
    if(o.status==='PROCESSING'&&(open.length||unallocated||o.needsResolution||eligible!==o.total))issues.push('UNSAFE_PROCESSING_STATE');
    if(ret.legacy)issues.push('LEGACY_RETURN_REVIEW_REQUIRED');
    if(o.returnSettlement&&o.returnRefundDue!==ret.due)issues.push('RETURN_COUNTER_MISMATCH');
  }catch(e){issues.push(e.code||'LEDGER_INCONSISTENT');}
  return [...new Set(issues)];
}
function ledgerPreview_(d){
  const o=get_('Đơn_Hàng',text_(d.id,100,true));if(!o)fail_('NOT_FOUND');
  const entries=ledger_(o,[]),issues=financialIssues_(o,entries),copy=JSON.parse(JSON.stringify(o));
  try{refreshMoney_(copy,[]);}catch(e){}
  return{...publicOrder_(copy),...cashClassification_(copy,entries),...accountingSummary_(copy,entries),issues,entries:entries.filter(x=>['RECEIPT','REFUND','CASE','ADJUSTMENT','ACCOUNTING'].includes(x.kind)).map(x=>({id:x.id,createdAt:x.createdAt,kind:x.kind,decision:x.decision,amount:x.amount,saleValue:x.saleValue,costSnapshot:x.costSnapshot,status:x.status,purpose:x.purpose||'',method:x.method||'BANK_TRANSFER',cashReference:x.cashReference||'',bankRef:x.bankRef||'',eligibleAmount:x.eligibleAmount,refundedAmount:x.refundedAmount,remaining:x.remaining,reasons:x.reasons||[]})),
    note:'Số thực nhận không đồng nghĩa doanh thu. Hoàn trả máy và hoàn tiền dư là hai nghĩa vụ độc lập.'};
}
function legacyReturnPreview_(d){
  const o=get_('Đơn_Hàng',text_(d.id,100,true));if(!o||!o.returnId||o.returnSettlement||!['RETURNED','RETURN_REFUND_PENDING'].includes(o.status))fail_('NOT_LEGACY_RETURN');
  const entries=ledger_(o,[]);validateLedgerEntries_(entries);
  const receipts=entries.filter(x=>x.kind==='RECEIPT');
  if(receipts.some(x=>x.eligibleAmount===undefined))fail_('LEGACY_ALLOCATION_REQUIRED');
  return{id:o.id,legacyTarget:o.refundTarget,received:o.received,refunded:o.refunded||0,
    eligibleRefunded:receipts.reduce((n,x)=>n+(x.refundedEligible||0),0),
    eligibleEver:receipts.reduce((n,x)=>n+x.eligibleAmount,0),
    refunds:entries.filter(x=>x.kind==='REFUND').map(x=>({id:x.id,bankRef:x.bankRef,amount:x.amount,createdAt:x.createdAt})),
    previewHash:hash_(CTCore.canonical({order:o,entries})),
    warning:'Đối chiếu chứng từ trả máy và ngân hàng. Chỉ phân loại số tiền thực sự thuộc nghĩa vụ trả máy; không tính tiền dư đã hoàn vào đó.'};
}
function adoptLegacyReturn_(d,email){
  const p=legacyReturnPreview_(d);if(d.previewHash!==p.previewHash)fail_('PREVIEW_CHANGED');
  if(d.confirm!==true||d.checkedInBank!==true||text_(d.evidence,1000,true).length<16)fail_('RETURN_ADOPTION_EVIDENCE_REQUIRED');
  const approved=CTCore.money(d.approvedAmount,0,1000000000000),items=d.refundClassifications;
  if(!Array.isArray(items)||items.length>100)fail_('INVALID_REFUND_CLASSIFICATION');
  const seen=new Set();let adopted=0;
  for(const x of items){const old=p.refunds.find(f=>f.id===x.refundId);if(!old||seen.has(x.refundId))fail_('INVALID_REFUND_CLASSIFICATION');seen.add(x.refundId);const n=CTCore.money(x.returnAmount,0,1000000000000);if(n>old.amount)fail_('INVALID_REFUND_CLASSIFICATION');adopted+=n;}
  if(!Number.isSafeInteger(adopted)||adopted>approved||adopted>p.eligibleRefunded||approved>p.eligibleEver)fail_('INVALID_REFUND_CLASSIFICATION');
  const backup=backupSnapshot_('RETURN-ADOPT-'+p.previewHash.slice(0,32)),o=get_('Đơn_Hàng',d.id),id=id_('RS'),stamp=now_();
  o.returnSettlement={version:1,id,approvedAmount:approved,adoptedRefunded:adopted,acceptedAt:stamp,legacy:true,approvedBy:email,policyVersion:o.returnPolicyVersion||'',classification:items,originalRefundTarget:o.refundTarget,backupFileId:backup.fileId};
  const adjustment={id:id_('ADJ'),createdAt:stamp,orderId:o.id,kind:'ADJUSTMENT',amount:0,status:'CONFIRMED',decision:'ADOPT_LEGACY_RETURN',approvedBy:email,evidence:text_(d.evidence,1000,true),beforeHash:p.previewHash,returnSettlement:o.returnSettlement};
  const writes=[{table:'Thanh_Toán',data:adjustment}];refreshMoney_(o,writes);
  if(o.status==='RETURN_REFUND_PENDING'&&!o.needsResolution&&o.returnRefundDue===0){o.status='RETURNED';o.closedAt=stamp;}
  writes.push({table:'Đơn_Hàng',data:o},auditWrite_('LEGACY_RETURN_CLASSIFIED',o.id,email));
  return{writes,result:{...publicOrder_(o),backupFileId:backup.fileId}};
}
