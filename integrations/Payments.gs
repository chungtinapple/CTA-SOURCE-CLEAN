/** RC.2 cash ledger: gross bank receipts are NOT the amount eligible to settle an order.
 * All mutations below return one plan for the existing script lock / durable journal.
 * Legacy receipts without allocation evidence are quarantined, never silently approved.
 */
const CT_RELEASE_ = '2.0.0-rc.3.d.business.3';
function ensureCapacity_(sh,n,cols) {
  if(n>50000)fail_('ARCHIVE_REQUIRED');
  if(n>sh.getMaxRows())sh.insertRowsAfter(sh.getMaxRows(),Math.max(100,n-sh.getMaxRows()));
  if(cols>sh.getMaxColumns())sh.insertColumnsAfter(sh.getMaxColumns(),cols-sh.getMaxColumns());
}
/** Public collection amounts describe a usable purchase obligation, not cash suspense. */
function collectionOpen_(o) {
  return ['RESERVED','PROCESSING'].includes(o.status) && !o.holdExpired && !o.returnId &&
    !o.needsResolution && Number.isFinite(Date.parse(o.holdUntil)) && Date.parse(o.holdUntil)>Date.now();
}
function depositRemaining_(o) {
  if (!collectionOpen_(o)) return 0;
  return o.depositTarget==null ? null : Math.max(0,Math.min(o.depositTarget,o.total)-(o.eligibleReceived||0));
}
/** A08: a customer's request is not proof of custody or of an approved return.
 * Legacy receipt/progress evidence remains fail-closed, even if a status was closed
 * without a documented hand-back. Read pending writes from the same journal plan.
 */
function physicalSupportObligation_(o,writes) {
  const cases={};rows_('Bảo_Hành').filter(w=>w.orderId===o.id).forEach(w=>cases[w.id]=w);
  (writes||[]).filter(w=>w.table==='Bảo_Hành' && w.data.orderId===o.id).forEach(w=>cases[w.data.id]=w.data);
  return Object.values(cases).some(w=>{
    if(!['RETURN','WARRANTY'].includes(w.kind))return false;
    if(w.physicalState==='RETURNED_TO_CUSTOMER' && w.returnedToCustomerAt && w.returnedToCustomerBy)return false;
    const physicalStates=['RECEIVED','INSPECTING','PROCESSING','IN_PROGRESS'];
    return !!(w.returnReceivedAt || w.physicallyReceivedAt || w.physicalState==='RECEIVED' ||
      physicalStates.includes(w.status) || (w.history||[]).some(h=>physicalStates.includes(h.status)));
  });
}

/** RC.2.2 A07: close by actual financial/physical obligations, never by refund purpose.
 * Caller holds the script lock. All resulting writes join the same durable transaction.
 * A blocked physical release must not discard an outgoing bank transaction already recorded.
 * RETURN/COMPLETED/SHIPPING are deliberately outside this pre-sale closure workflow.
 */
function reservationClosure_(o,writes,actor) {
  const terminal=['CANCELLED','EXPIRED','REFUNDED'].includes(o.status);
  const candidate=terminal || o.status==='PAYMENT_REVIEW' && o.holdExpired===true;
  if (!candidate || o.returnId || o.returnSettlement || o.completedAt) return {closed:false,reasons:['NOT_PRE_SALE_CLOSURE']};
  refreshMoney_(o,writes);
  const reasons=[],all=ledger_(o,writes),unit=(writes||[]).filter(w=>w.table==='Kho_Chiếc'&&w.data.id===o.unitId).map(w=>w.data).pop()||get_('Kho_Chiếc',o.unitId);
  if (o.netReceived!==0 || o.refundDue!==0 || o.unallocatedReceived!==0 || o.eligibleReceived!==0 ||
      o.openCaseCount!==0 || o.needsResolution || o.legacyReturnReview || o.returnRefundDue!==0) reasons.push('FINANCIAL_OBLIGATIONS_OPEN');
  if (!terminal && (!Number.isFinite(Date.parse(o.holdUntil)) || Date.parse(o.holdUntil)>Date.now())) reasons.push('HOLD_NOT_EXPIRED');
  if (financialIssues_(o,all).length) reasons.push('LEDGER_REVIEW_REQUIRED');
  if (all.some(p=>p.kind==='ACCOUNTING' && p.decision==='SALE_COMPLETED')) reasons.push('SALE_ALREADY_RECOGNIZED');
  if (o.warrantyId || biTradeCustodyOpen_(o) || biCustodyOpen_(o) || physicalSupportObligation_(o,writes)) reasons.push('PHYSICAL_REVIEW_REQUIRED');
  // Terminal orders may already have released the unit, which may now belong to a later sale.
  const detached=terminal && unit && unit.orderId!==o.id;
  if (!unit) reasons.push('UNIT_MISSING');
  else if (!detached) {
    if (unit.orderId!==o.id) reasons.push('UNIT_OWNERSHIP_CHANGED');
    if (unit.status!=='RESERVED' || unit.checked!==true) reasons.push('UNIT_PHYSICAL_REVIEW_REQUIRED');
    if (o.businessVersion&&!biOwned_(unit)) reasons.push('OWNERSHIP_OR_INSPECTION_REQUIRED');
    if (unit.holdUntil!==o.holdUntil) reasons.push('HOLD_DATA_MISMATCH');
    if (rows_('Đơn_Hàng').some(x=>x.id!==o.id && x.unitId===o.unitId &&
        ['RESERVED','PROCESSING','SHIPPING','READY_PICKUP','PAYMENT_REVIEW'].includes(x.status))) reasons.push('OTHER_ORDER_CLAIMS_UNIT');
  }
  if (reasons.length) {
    o.closureReviewRequired=reasons.some(r=>r!=='FINANCIAL_OBLIGATIONS_OPEN');o.closureBlockers=[...new Set(reasons)];
    return {closed:false,reasons:o.closureBlockers};
  }
  if (!terminal) o.status='EXPIRED';
  o.closedAt=o.closedAt || now_();o.closureReviewRequired=false;o.closureBlockers=[];
  o.financialClosure={version:1,at:now_(),actor:actor||'SYSTEM',basis:'NO_HOLD_NO_FINANCIAL_OBLIGATIONS',
    received:o.received,refunded:o.refunded,netReceived:o.netReceived,refundDue:o.refundDue,unitReleased:!detached};
  if (!detached) {
    unit.status='READY';unit.orderId='';unit.holdUntil='';
    writes.push({table:'Kho_Chiếc',data:unit});
  }
  writes.push(auditWrite_('RESERVATION_FINANCIALLY_CLOSED',o.id,actor||'SYSTEM'));
  return {closed:true,reasons:[]};
}
/** Owner-only remediation for already persisted A07 records; never sends a bank transfer. */
function closeSettledReservation_(d,email) {
  const o=get_('Đơn_Hàng',text_(d.id,100,true));if(!o)fail_('NOT_FOUND');
  const note=text_(d.note,1000,true);if(d.confirm!==true || note.length<8)fail_('CLOSURE_EVIDENCE_REQUIRED');
  const writes=[],outcome=reservationClosure_(o,writes,email);
  if(!outcome.closed)fail_('RESERVATION_CLOSURE_BLOCKED');
  o.financialClosure.note=note;voidIntents_(o,writes);
  writes.push({table:'Đơn_Hàng',data:o},auditWrite_('OWNER_CLOSED_SETTLED_RESERVATION',o.id,email));
  return {writes,result:publicOrder_(o)};
}

function ledger_(o,writes){const map={};rows_('Thanh_Toán').filter(p=>p.orderId===o.id).forEach(p=>{if(map[p.id])fail_('LEDGER_DUPLICATE_ID');map[p.id]=p;});(writes||[]).filter(w=>w.table==='Thanh_Toán'&&w.data.orderId===o.id).forEach(w=>map[w.data.id]=w.data);return Object.values(map);}
/** Rebuild cash balances from receipts and refunds, never from an order status.
 * RETURN refunds consume eligible sale money; EXCESS refunds consume suspense money.
 * The return obligation is independent of gross refunded cash (A05/A06).
 */
function nonnegativeMoney_(n){if(!Number.isSafeInteger(n)||n<0)fail_('LEDGER_INCONSISTENT');return n;}
function receiptBalances_(p){
  const gross=nonnegativeMoney_(p.amount),refunded=nonnegativeMoney_(p.refundedAmount||0),
    allocated=nonnegativeMoney_(p.eligibleAmount||0),refundedEligible=nonnegativeMoney_(p.refundedEligible||0);
  if(!gross||refunded>gross||allocated>gross||refundedEligible>allocated||refundedEligible>refunded)fail_('LEDGER_INCONSISTENT');
  const eligible=allocated-refundedEligible,net=gross-refunded;
  if(eligible>net)fail_('LEDGER_INCONSISTENT');
  return{gross,refunded,eligible,unallocated:net-eligible,net};
}
function returnBalance_(o,all){
  if(!o.returnId)return{target:0,refunded:0,due:0,legacy:false};
  const obligation=o.returnSettlement;
  if(!obligation||obligation.version!==1)return{target:null,refunded:null,due:null,legacy:true};
  const target=nonnegativeMoney_(obligation.approvedAmount),base=nonnegativeMoney_(obligation.adoptedRefunded||0);
  const paid=base+all.filter(p=>p.kind==='REFUND'&&p.purpose==='RETURN'&&p.returnSettlementId===obligation.id).reduce((n,p)=>n+nonnegativeMoney_(p.amount),0);
  nonnegativeMoney_(paid);if(paid>target)fail_('RETURN_LEDGER_INCONSISTENT');
  return{target,refunded:paid,due:target-paid,legacy:false};
}
function refreshMoney_(o,writes){
  const all=ledger_(o,writes);validateLedgerEntries_(all);const receipts=all.filter(p=>p.kind==='RECEIPT'),refunds=all.filter(p=>p.kind==='REFUND');
  const balances=receipts.map(receiptBalances_);
  o.received=nonnegativeMoney_(balances.reduce((s,p)=>s+p.gross,0));
  o.refunded=nonnegativeMoney_(refunds.reduce((s,p)=>s+nonnegativeMoney_(p.amount),0));
  if(o.refunded!==balances.reduce((s,p)=>s+p.refunded,0)||o.refunded>o.received)fail_('LEDGER_INCONSISTENT');
  o.netReceived=o.received-o.refunded;
  o.eligibleReceived=nonnegativeMoney_(balances.reduce((s,p)=>s+p.eligible,0));
  o.unallocatedReceived=nonnegativeMoney_(balances.reduce((s,p)=>s+p.unallocated,0));
  const unknown=receipts.some(p=>p.eligibleAmount===undefined&&(p.refundedAmount||0)<p.amount),
    cases=all.filter(p=>p.kind==='CASE'&&p.status==='OPEN'),ret=returnBalance_(o,all);
  o.openCaseCount=cases.length;o.returnRefundTarget=ret.target;o.returnRefunded=ret.refunded;o.returnRefundDue=ret.due;
  o.legacyReturnReview=ret.legacy;
  const disputed=unknown||cases.length>0||o.unallocatedReceived>0||o.eligibleReceived>o.total||ret.legacy;
  o.needsResolution=!!(disputed||(o.holdExpired&&o.netReceived>0));
  o.unresolvedBalance=Math.max(o.unallocatedReceived,cases.reduce((n,p)=>n+nonnegativeMoney_(p.remaining||0),0));o.cashReview=cashClassification_(o,all);
  const closure=['CANCELLED','EXPIRED','REFUNDED'].includes(o.status)||(o.status==='PAYMENT_REVIEW'&&o.holdExpired);
  o.refundDue=ret.legacy?null:closure?o.netReceived:ret.due+o.unallocatedReceived;
  if(disputed)o.paymentStatus='MISMATCH';
  else if(o.received>0&&o.netReceived===0)o.paymentStatus='REFUNDED';
  else if(ret.due>0||closure&&o.netReceived>0)o.paymentStatus='REFUND_PENDING';
  else if(o.returnId)o.paymentStatus=o.refunded>0?'PARTIALLY_REFUNDED':CTCore.paymentStatus(o.total,o.eligibleReceived,false);
  else o.paymentStatus=CTCore.paymentStatus(o.total,o.eligibleReceived,false);
  if(o.needsResolution&&o.status==='PROCESSING'){o.resumeStatus='PROCESSING';o.status='PAYMENT_REVIEW';}
  return o;
}
function intentProblems_(p,o,at){
  const reasons=[],u=get_('Kho_Chiếc',o.unitId);
  if(!['UNPAID','PENDING_VERIFICATION'].includes(p.status))reasons.push('INTENT_REPLACED_OR_USED');
  if(p.revision!==o.revision||o.acceptedRevision!==o.revision)reasons.push('REVISION_CHANGED');
  if(p.purpose==='DEPOSIT'&&p.depositRevision!==o.depositRevision)reasons.push('DEPOSIT_REVISION_CHANGED');
  if(p.receivedAtCreation!==o.received||p.eligibleAtCreation!==(o.eligibleReceived||0)||p.remainingAtCreation!==o.total-(o.eligibleReceived||0))reasons.push('BALANCE_CHANGED');
  if(p.bankHash!==bankHash_()||!p.bank||p.bank.version!==CT_BRAND_.bank.version||o.bankVersion!==p.bank.version)reasons.push('BANK_VERSION_CHANGED');
  if(!Number.isFinite(Date.parse(p.expiresAt))||Date.parse(p.expiresAt)<=Date.now()||Date.parse(at)>=Date.parse(p.expiresAt)||Date.parse(at)<Date.parse(p.createdAt))reasons.push('INTENT_EXPIRED_OR_BAD_TIME');
  if(!['RESERVED','PROCESSING'].includes(o.status)||(o.status==='RESERVED'&&Date.parse(o.holdUntil)<=Date.now())||!u||u.orderId!==o.id||u.status!=='RESERVED')reasons.push('HOLD_NOT_VALID');
  return reasons;
}
function voidIntents_(o,writes,except){rows_('Thanh_Toán').filter(p=>p.orderId===o.id&&p.kind==='INTENT'&&p.id!==except&&['UNPAID','PENDING_VERIFICATION'].includes(p.status)).forEach(p=>{p.status='VOID';p.voidedAt=now_();p.voidReason='BALANCE_OR_INSTRUCTION_CHANGED';writes.push({table:'Thanh_Toán',data:p});});}
function payable_(o,c){
  if(o.businessVersion){biRequire_(c);biVerifyContract_(o);}
  if(!c.payments||!c.liveAcceptance||!c.policiesApproved||c.bankVerifiedHash!==bankHash_())fail_('PAYMENT_DISABLED');
  if(!['RESERVED','PROCESSING'].includes(o.status)||o.holdExpired||!Number.isFinite(Date.parse(o.holdUntil))||Date.parse(o.holdUntil)<=Date.now())fail_('ORDER_NOT_PAYABLE');
  const u=get_('Kho_Chiếc',o.unitId);if(!u||u.orderId!==o.id||u.status!=='RESERVED')fail_('INCONSISTENT_STOCK');
  if(o.acceptedRevision!==o.revision)fail_('ACCEPT_OFFER_REQUIRED');
  const prior=!!o.needsResolution;refreshMoney_(o,[]);if(prior||o.needsResolution||o.paymentLedgerVersion!==2)fail_('PAYMENT_REVIEW_REQUIRED');
  if(o.eligibleReceived>=o.total)fail_('ALREADY_PAID');if(o.bankVersion!==CT_BRAND_.bank.version)fail_('BANK_VERSION_CHANGED');
}
function paymentCreate_(d,c){
  const o=capability_(get_('Đơn_Hàng',d.orderId),d.accessKey);payable_(o,c);
  const purpose=text_(d.purpose,20,true);if(purpose!=='DEPOSIT'&&biInspectionNeeded_(o)&&!biInspectionAccepted_(o))fail_('CUSTOMER_INSPECTION_REQUIRED');if(!['FULL','DEPOSIT','BALANCE','UPGRADE'].includes(purpose))fail_('INVALID_PAYMENT_KIND');
  if(purpose==='UPGRADE'&&!o.inspectionId)fail_('TRADE_NOT_CONFIRMED');const remainder=o.total-o.eligibleReceived,amount=purpose==='DEPOSIT'?depositRemaining_(o):remainder;
  if(purpose==='DEPOSIT'&&amount===null)fail_('DEPOSIT_NOT_APPROVED');if(purpose==='DEPOSIT'&&amount===0)fail_('DEPOSIT_ALREADY_PAID');CTCore.money(amount,1);
  const same=rows_('Thanh_Toán').find(p=>p.orderId===o.id&&p.kind==='INTENT'&&p.purpose===purpose&&p.amount===amount&&!intentProblems_(p,o,now_()).length);
  if(same)return{writes:[],result:{id:same.id,orderId:o.id,reused:true}};
  const writes=[];voidIntents_(o,writes);const id=id_('TT'),ref='CTAPPLE '+o.id.replace(/-/g,'').slice(0,14)+' '+id.replace(/-/g,'').slice(-12);
  const p={id,createdAt:now_(),orderId:o.id,kind:'INTENT',purpose,amount,status:'UNPAID',reference:ref,bank:JSON.parse(JSON.stringify(CT_BRAND_.bank)),bankHash:bankHash_(),revision:o.revision,receivedAtCreation:o.received,eligibleAtCreation:o.eligibleReceived,remainingAtCreation:remainder,depositRevision:o.depositRevision,tokenHash:o.tokenHash,expiresAt:o.holdUntil};
  writes.push({table:'Thanh_Toán',data:p},auditWrite_('PAYMENT_INTENT_CREATED',id));return{writes,result:{id,orderId:o.id}};
}
function paymentView_(d,c){const p=capability_(get_('Thanh_Toán',d.paymentId),d.accessKey);if(p.kind!=='INTENT')fail_('NOT_FOUND_OR_FORBIDDEN');const o=capability_(get_('Đơn_Hàng',p.orderId),d.accessKey);payable_(o,c);if(intentProblems_(p,o,now_()).length)fail_('PAYMENT_INTENT_STALE');return{id:p.id,order:publicOrder_(o),amount:p.amount,purpose:p.purpose,bank:p.bank,reference:p.reference,status:p.status,qrPayload:CTCore.vietqr(p.bank,p.amount,p.reference),expiresAt:p.expiresAt};}
function notifyPayment_(d,c){
  const p=capability_(get_('Thanh_Toán',d.paymentId),d.accessKey),o=capability_(get_('Đơn_Hàng',p.orderId),d.accessKey);if(p.kind!=='INTENT')fail_('INVALID_PAYMENT');
  p.notifiedAt=now_();const valid=!intentProblems_(p,o,now_()).length&&!o.needsResolution;if(valid)p.status='PENDING_VERIFICATION';if(valid&&o.received===0&&o.paymentStatus==='UNPAID')o.paymentStatus='PENDING_VERIFICATION';
  return{writes:[{table:'Thanh_Toán',data:p},{table:'Đơn_Hàng',data:o},auditWrite_('CUSTOMER_REPORTED_TRANSFER',o.id)],result:{id:p.id,orderId:o.id,status:valid?'PENDING_VERIFICATION':'MISMATCH',received:o.received}};
}
function confirmMoney_(d,email){
  const p=get_('Thanh_Toán',d.paymentId);if(!p||p.kind!=='INTENT')fail_('NOT_FOUND');const o=get_('Đơn_Hàng',p.orderId);if(!o||d.checkedInBank!==true)fail_('BANK_CHECK_REQUIRED');
  const writes=[],stamp=now_(),amount=CTCore.money(d.amount,1,1000000000000),ref=text_(d.bankRef,120,true),receivedAt=text_(d.receivedAt,40,true);
  if(!Number.isFinite(Date.parse(receivedAt))||Date.parse(receivedAt)>Date.now()+300000)fail_('INVALID_RECEIVED_TIME');
  const h=hash_(CT_BRAND_.bank.account+':'+ref.toUpperCase()),key='BANK-'+h;if(get_('Thanh_Toán',key)||get_('Thanh_Toán','REFUND-'+h))fail_('DUPLICATE_BANK_REFERENCE');
  refreshMoney_(o,[]);const reasons=intentProblems_(p,o,receivedAt);
  const contractProblem=biContractProblem_(o);if(contractProblem)reasons.push(contractProblem);
  if(o.businessVersion){
    const c=cfg_();if(!c.payments||!biEnabled_(c))reasons.push('COLLECTION_DISABLED');
    if(p.purpose!=='DEPOSIT'&&biInspectionNeeded_(o)&&!biInspectionAccepted_(o))reasons.push('INSPECTION_NOT_ACCEPTED');
  }
if(d.referenceMatches!==true)reasons.push('REFERENCE_MISMATCH');if(amount>p.amount||amount>o.total-o.eligibleReceived)reasons.push('OVERPAYMENT');if(o.paymentLedgerVersion!==2)reasons.push('LEGACY_ALLOCATION_REQUIRED');
  const receipt={id:key,createdAt:stamp,orderId:o.id,paymentId:p.id,kind:'RECEIPT',amount,status:'CONFIRMED',bankRef:ref,confirmedBy:email,receivedAt,reconciliation:reasons.length?'REVIEW':'ELIGIBLE',eligibleAmount:reasons.length?0:amount,refundedAmount:0,refundedEligible:0,reasons,bankVersion:p.bank.version,note:text_(d.note,500,false)};
  writes.push({table:'Thanh_Toán',data:receipt});if(reasons.length)writes.push({table:'Thanh_Toán',data:{id:'CASE-'+h,createdAt:stamp,orderId:o.id,receiptId:key,kind:'CASE',status:'OPEN',amount,remaining:amount,reasons,history:[]}});
  p.status='SETTLED';p.settledAt=stamp;writes.push({table:'Thanh_Toán',data:p});voidIntents_(o,writes,p.id);refreshMoney_(o,writes);if(!o.needsResolution&&o.paymentStatus==='PAID'&&o.status==='RESERVED')o.status='PROCESSING';
  writes.push({table:'Đơn_Hàng',data:o},auditWrite_('BANK_RECEIPT_RECORDED',o.id,email));return{writes,result:publicOrder_(o)};
}
function resolveMoney_(d,email){
  const issue=get_('Thanh_Toán',text_(d.caseId,100,true));if(!issue||issue.kind!=='CASE'||issue.status!=='OPEN')fail_('RESOLUTION_NOT_OPEN');
  const p=get_('Thanh_Toán',issue.receiptId),o=get_('Đơn_Hàng',issue.orderId),u=o&&get_('Kho_Chiếc',o.unitId);if(!p||!o||(p.method==='CASH'?d.cashVerified!==true:d.checkedInBank!==true))fail_(p&&p.method==='CASH'?'CASH_CHECK_REQUIRED':'BANK_CHECK_REQUIRED');
  if(o.businessVersion){biVerifyContract_(o);if(biInspectionNeeded_(o)&&!biInspectionAccepted_(o)&&d.amount>Math.max(0,(o.depositTarget==null?0:Math.min(o.depositTarget,o.total))-(o.eligibleReceived||0)))fail_('CUSTOMER_INSPECTION_REQUIRED');}
  const evidence=text_(d.evidence,1000,true),note=text_(d.note,1000,true);if(evidence.length<8)fail_('RESOLUTION_EVIDENCE_REQUIRED');
  if(!['RESERVED','PROCESSING','PAYMENT_REVIEW'].includes(o.status)||o.holdExpired||Date.parse(o.holdUntil)<=Date.now()||!u||u.orderId!==o.id||u.status!=='RESERVED'||o.acceptedRevision!==o.revision)fail_('REFUND_OR_RENEW_REVIEW_REQUIRED');
  refreshMoney_(o,[]);const available=p.amount-(p.refundedAmount||0)-(p.eligibleAmount||0)+(p.refundedEligible||0),amount=CTCore.money(d.amount,1,1000000000000);if(amount>available||amount>o.total-o.eligibleReceived)fail_('ALLOCATION_TOO_LARGE');
  p.eligibleAmount=(p.eligibleAmount||0)+amount;p.reconciliation=amount===available?'ELIGIBLE':'REVIEW';issue.remaining=available-amount;issue.history.push({at:now_(),actor:email,decision:'APPLY',amount,evidence,note,revision:o.revision});if(amount===available){issue.status='RESOLVED';issue.resolvedAt=now_();}
  const writes=[{table:'Thanh_Toán',data:p},{table:'Thanh_Toán',data:issue}];voidIntents_(o,writes);refreshMoney_(o,writes);if(!o.needsResolution){o.status=o.eligibleReceived===o.total?'PROCESSING':'RESERVED';refreshMoney_(o,writes);}
  writes.push({table:'Đơn_Hàng',data:o},auditWrite_('PAYMENT_DISCREPANCY_RESOLVED',issue.id,email));return{writes,result:publicOrder_(o)};
}
/** Owner records an outgoing bank transaction already performed outside this system.
 * AUTO is backward-compatible input selection, not an automatic bank transfer.
 * An explicit purpose is required by the admin UI when both obligations are outstanding.
 */
function confirmRefund_(d,email){
  const o=get_('Đơn_Hàng',d.id);
  const allowed=['RESERVED','PROCESSING','COMPLETED','SHIPPING','READY_PICKUP','CANCELLED','EXPIRED','REFUNDED','PAYMENT_REVIEW','RETURN_REFUND_PENDING','RETURNED'];
  const method=d.method||'BANK_TRANSFER';if(!['CASH','BANK_TRANSFER'].includes(method))fail_('REFUND_METHOD_INVALID');
  if(!o||!allowed.includes(o.status)||(method==='CASH'?d.cashHandedBack!==true||d.recipientConfirmed!==true||!d.evidence:d.checkedInBank!==true))fail_('REFUND_NOT_ALLOWED');
  if(method==='CASH')biEvidence_(d.evidence);
  refreshMoney_(o,[]);
  if(o.legacyReturnReview)fail_('LEGACY_RETURN_REVIEW_REQUIRED');
  const continuingSale=['PROCESSING','COMPLETED','SHIPPING','READY_PICKUP'].includes(o.status)||
    o.status==='PAYMENT_REVIEW'&&!o.holdExpired&&o.resumeStatus==='PROCESSING';
  let purpose=text_(d.purpose||'AUTO',30,true);
  if(purpose==='AUTO')purpose=o.returnId?(o.returnRefundDue>0?'RETURN':'EXCESS'):continuingSale||o.status==='RESERVED'?'EXCESS':'ORDER_CLOSURE';
  if(!['RETURN','EXCESS','ORDER_CLOSURE'].includes(purpose))fail_('INVALID_REFUND_PURPOSE');
  const amount=CTCore.money(d.amount,1,1000000000000),ref=text_(method==='CASH'?d.reference:d.bankRef,120,true),stamp=now_(),note=text_(d.note,1000,false);
  if(continuingSale&&(o.eligibleReceived!==o.total||note.length<8))fail_('EXCESS_REFUND_EVIDENCE_REQUIRED');
  if(purpose==='RETURN'&&(!o.returnId||o.returnRefundDue<=0))fail_('RETURN_REFUND_NOT_DUE');
  if(purpose==='ORDER_CLOSURE'&&(o.returnId||continuingSale||o.status==='RESERVED'||o.status==='PAYMENT_REVIEW'&&!o.holdExpired))fail_('REFUND_PURPOSE_NOT_ALLOWED');
  const limit=purpose==='RETURN'?o.returnRefundDue:purpose==='EXCESS'?o.unallocatedReceived:o.netReceived;
  if(amount>limit||amount>o.netReceived)fail_('REFUND_TOO_LARGE');
  const h=hash_((method==='CASH'?'CASH':CT_BRAND_.bank.account)+':'+ref.toUpperCase()),key=(method==='CASH'?'CASHREFUND-':'REFUND-')+h;
  if(get_('Thanh_Toán',key)||get_('Thanh_Toán',(method==='CASH'?'CASH-':'BANK-')+h))fail_(method==='CASH'?'DUPLICATE_CASH_REFERENCE':'DUPLICATE_BANK_REFERENCE');
  const writes=[],allocations=[],all=ledger_(o,[]);let left=amount;
  const receipts=all.filter(p=>p.kind==='RECEIPT').sort((a,b)=>(a.eligibleAmount||0)-(b.eligibleAmount||0)||a.createdAt.localeCompare(b.createdAt)||a.id.localeCompare(b.id));
  for(const p of receipts){
    if(!left)break;
    const balance=receiptBalances_(p),available=purpose==='RETURN'?balance.eligible:purpose==='EXCESS'?balance.unallocated:balance.net,n=Math.min(available,left);
    if(!n)continue;
    const eligibleRefund=purpose==='RETURN'?n:purpose==='EXCESS'?0:Math.max(0,n-balance.unallocated),disputedRefund=n-eligibleRefund;
    p.refundedAmount=balance.refunded+n;p.refundedEligible=(p.refundedEligible||0)+eligibleRefund;left-=n;
    allocations.push({receiptId:p.id,amount:n,eligibleAmount:eligibleRefund,unallocatedAmount:disputedRefund});
    writes.push({table:'Thanh_Toán',data:p});
    const issues=all.filter(c=>c.kind==='CASE'&&c.receiptId===p.id&&c.status==='OPEN');
    if(issues.length>1)fail_('LEDGER_INCONSISTENT');
    if(issues.length&&disputedRefund){
      const issue=issues[0];issue.remaining=receiptBalances_(p).unallocated;
      if(!issue.remaining){issue.status='REFUNDED';issue.resolvedAt=stamp;}
      issue.history=issue.history||[];issue.history.push({at:stamp,actor:email,decision:'REFUND',refundId:key,amount:disputedRefund,evidence:ref,note});
      writes.push({table:'Thanh_Toán',data:issue});
    }
  }
  if(left)fail_('LEDGER_INCONSISTENT');
  writes.push({table:'Thanh_Toán',data:{id:key,createdAt:stamp,orderId:o.id,kind:'REFUND',amount,status:'CONFIRMED',purpose,
    returnSettlementId:purpose==='RETURN'?o.returnSettlement.id:'',method,bankRef:method==='CASH'?'':ref,cashReference:method==='CASH'?ref:'',evidence:method==='CASH'?d.evidence:'',confirmedBy:email,receivedAt:stamp,allocations,note}});
  refreshMoney_(o,writes);
  // Never erase a discrepancy to force a business transition (A05).
  if(o.status==='RETURN_REFUND_PENDING'&&!o.needsResolution&&o.returnRefundDue===0){o.status='RETURNED';o.closedAt=stamp;}
  const closure=reservationClosure_(o,writes,email);
  if(!closure.closed && o.status==='PAYMENT_REVIEW'&&!o.needsResolution&&!o.holdExpired&&
      o.resumeStatus==='PROCESSING'&&o.eligibleReceived===o.total){o.status='PROCESSING';}
  // A07: EXCESS can finish an expired pre-sale reservation, but never a return/restock.
  // Terminal sales/returns stay terminal after late money. Physical uncertainty keeps a review.
  refreshMoney_(o,writes);voidIntents_(o,writes);
  writes.push({table:'Đơn_Hàng',data:o},auditWrite_('REFUND_RECORDED',o.id,email));
  return{writes,result:publicOrder_(o)};
}

/** Read-only cash history remains available to the order capability when terms
 * are invalid. No bank details, evidence, administrative notes or QR are exposed. */
function paymentHistoryView_(d){
 const o=capability_(get_('Đơn_Hàng',text_(d.id,100,true)),d.accessKey);refreshMoney_(o,[]);
 const view=publicOrder_(o);view.canRequestPayment=false;view.canRequestBalance=false;
 if(biContractProblem_(o)){view.price=null;view.fee=null;view.total=null;view.remaining=null;view.depositRemaining=null;}
 view.paymentHistory=ledger_(o,[]).filter(x=>['RECEIPT','REFUND'].includes(x.kind)).map(x=>({id:x.id,kind:x.kind,method:x.method||'BANK_TRANSFER',amount:x.amount,createdAt:x.createdAt,reconciliation:x.reconciliation||'',eligibleAmount:x.eligibleAmount||0,refundedAmount:x.refundedAmount||0}));
 return view;
}
