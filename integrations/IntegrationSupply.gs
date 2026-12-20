/** BI02: private source authority and conservative signed liquidity.
 * Verified manual cash is a snapshot, not a live bank integration. New incoming
 * money is NOT credited to this cash baseline. Outgoing money since snapshot is
 * deducted; restricted customer money is never available capital.
 * Named allocations prevent two orders from claiming the same locked budget. */
function biMoney_(v,min,max){if(typeof v!=='number'||!Number.isSafeInteger(v)||v<(min===undefined?0:min)||v>(max||1000000000))fail_('FINANCIAL_DATA_UNKNOWN');return v;}
function biSource_(d,prior,email){
 const s=d.source===undefined?(prior&&prior.source):d.source;if(!s||typeof s!=='object')return null;
 const state=String(s.state||'UNVERIFIED');if(!['REFERENCE','UNVERIFIED','SOURCE_CONFIRMED','SOURCE_HELD','PURCHASING','SHOP_OWNED'].includes(state))fail_('SOURCE_STATE_INVALID');
 const r={state,ownershipVerified:s.ownershipVerified===true,sourceRef:text_(s.sourceRef,120,false),ownershipEvidence:text_(s.ownershipEvidence,1000,false),inspectionEvidence:text_(s.inspectionEvidence,1000,false),remainingSpendVnd:s.remainingSpendVnd===null||s.remainingSpendVnd===undefined?null:biMoney_(s.remainingSpendVnd),allocationId:text_(s.allocationId,100,false),advanceExceptionEvidence:text_(s.advanceExceptionEvidence,1000,false),verifiedBy:email,verifiedAt:now_()};
 if(r.ownershipVerified&&(state!=='SHOP_OWNED'||r.ownershipEvidence.length<8))fail_('OWNERSHIP_EVIDENCE_REQUIRED');
 if(s.sourceHoldUntil){if(!Number.isFinite(Date.parse(s.sourceHoldUntil)))fail_('SOURCE_HOLD_INVALID');r.sourceHoldUntil=s.sourceHoldUntil;}
 return r;
}
function biOwned_(u){return !!(u&&u.source&&u.source.state==='SHOP_OWNED'&&u.source.ownershipVerified===true&&u.source.ownershipEvidence.length>=8&&u.source.inspectionEvidence.length>=8&&u.checked===true&&typeof u.cost==='number');}
function biRequireOwned_(u){if(!biOwned_(u))fail_('OWNERSHIP_OR_INSPECTION_REQUIRED');if(u.source.remainingSpendVnd==null)fail_('FINANCIAL_DATA_UNKNOWN');}
function biOutflows_(){
 const a=rows_('Thanh_Toán').filter(x=>x.kind==='REFUND'&&x.status==='CONFIRMED').map(x=>({id:x.id,amount:x.amount}));
 rows_('Cấu_Hình').filter(x=>x.kind==='SUPPLIER_CASH_EVENT'&&x.direction==='OUT').forEach(x=>a.push({id:x.id,amount:x.amount}));return a;
}
function biRestrictedCustomers_(){
 let amount=0;for(const original of rows_('Đơn_Hàng')){const o=biClone_(original);refreshMoney_(o,[]);
  // Pre-handover funds remain restricted. After handover, protect unallocated
  // funds and the outstanding return obligation, without counting them twice.
  const n=o.completedAt?Math.max(o.unallocatedReceived||0,o.refundDue||0):Math.max(0,o.netReceived||0);
  amount+=biMoney_(n);
 }return amount;
}
function biCapital_(){const ref=get_('Cấu_Hình','bi:capital');return ref&&get_('Cấu_Hình',ref.snapshotId);}
function biCapitalState_(entityId,spend,allocationId){
 const s=biCapital_();if(!s||s.kind!=='CAPITAL_SNAPSHOT'||Date.parse(s.expiresAt)<=Date.now()||s.cashEvidence.length<8)fail_('CAPITAL_UNKNOWN');
 spend=biMoney_(spend);const commits=rows_('Cấu_Hình').filter(x=>x.kind==='CAPITAL_COMMITMENT'&&x.state==='LOCKED');
 const allocations=s.allocations||[];const allocation=allocationId?allocations.find(x=>x.id===allocationId):null;
 if(allocationId&&(!allocation||allocation.entityId!==entityId))fail_('BUDGET_NOT_VERIFIED');
 if(allocation&&commits.some(x=>x.allocationId===allocation.id&&x.entityId!==entityId))fail_('BUDGET_ALREADY_USED');
 if(commits.some(x=>x.entityId===entityId))fail_('CAPITAL_ALREADY_COMMITTED');
 const already=allocation?allocation.amount:0;if(already>spend)fail_('BUDGET_EXCEEDS_NEED');
 const out=biOutflows_().filter(x=>!s.observedOutflowIds.includes(x.id)).reduce((v,x)=>v+biMoney_(x.amount),0);
 const restricted=Math.max(s.restrictedAtCreation,biRestrictedCustomers_());
 // Snapshot refresh includes still locked commitments exactly once; their IDs
 // remain reserved until an owner closes them with evidence, never from a button.
 const committed=commits.reduce((v,x)=>v+biMoney_(x.additionalNeedVnd),0);
 const allocated=allocations.reduce((v,x)=>v+x.amount,0);
 const F=s.cashVnd-out-restricted-s.externalCustomerLiabilityVnd-s.otherObligationsVnd-s.reserveVnd-allocated-committed;
 const N=spend-already,shortfall=Math.max(0,N-F);
 return{snapshotId:s.id,entityId,signedFreeVnd:F,displayAvailableVnd:Math.max(0,F),existingShortfallVnd:Math.max(0,-F),alreadyBudgetedVnd:already,additionalNeedVnd:N,shortfallVnd:shortfall,allocationId:allocationId||'',cashEvidence:s.cashEvidence,expiresAt:s.expiresAt};
}
function biRequireCapital_(entityId,spend,allocationId){const r=biCapitalState_(entityId,spend,allocationId);if(r.signedFreeVnd<0||r.shortfallVnd>0)fail_('CAPITAL_INSUFFICIENT');return r;}
function biReserveCapital_(o,u,writes){
 biRequireOwned_(u);const r=biRequireCapital_(u.id,u.source.remainingSpendVnd,u.source.allocationId);
 if(r.additionalNeedVnd===0&&r.alreadyBudgetedVnd===0){o.capitalReview={snapshotId:r.snapshotId,checkedAt:now_(),additionalNeedVnd:0};return;}
 const id='bi:commit:'+o.id;writes.push({table:'Cấu_Hình',data:{...r,id,kind:'CAPITAL_COMMITMENT',state:'LOCKED',orderId:o.id,createdAt:now_()}});o.capitalCommitmentId=id;
}
function biCapitalPlan_(action,d,email){
 if(action==='business.capital.record'){
  const current=biCapital_();if(d.revision!==(current?current.revision:0))fail_('REVISION_CONFLICT');
  if(d.confirmCashReconciled!==true)fail_('CASH_RECONCILIATION_REQUIRED');
  const expiresAt=String(d.expiresAt||'');if(!Number.isFinite(Date.parse(expiresAt))||Date.parse(expiresAt)<=Date.now()||Date.parse(expiresAt)>Date.now()+86400000)fail_('CAPITAL_EXPIRY_INVALID');
  if(!Array.isArray(d.allocations)||d.allocations.length>40)fail_('BUDGETS_REQUIRED');
  const ids=new Set(),entities=new Set();const allocations=d.allocations.map(x=>{const id=biText_(x.id,80),entityId=biText_(x.entityId,80);if(ids.has(id)||entities.has(entityId))fail_('DUPLICATE_BUDGET');ids.add(id);entities.add(entityId);return{id,entityId,amount:biMoney_(x.amount),evidence:biEvidence_(x.evidence)};});
  // A claimed allocation stays fixed while its transaction is unresolved.
  for(const c of rows_('Cấu_Hình').filter(x=>x.kind==='CAPITAL_COMMITMENT'&&x.state==='LOCKED'&&x.allocationId)){
   const a=allocations.find(x=>x.id===c.allocationId);if(!a||a.entityId!==c.entityId||a.amount!==c.alreadyBudgetedVnd)fail_('LOCKED_BUDGET_CHANGED');}
  const r={id:id_('CAP'),kind:'CAPITAL_SNAPSHOT',revision:(current?current.revision:0)+1,cashVnd:biMoney_(d.cashVnd),externalCustomerLiabilityVnd:biMoney_(d.externalCustomerLiabilityVnd),otherObligationsVnd:biMoney_(d.otherObligationsVnd),reserveVnd:biMoney_(d.reserveVnd),allocations,cashEvidence:biEvidence_(d.evidence),restrictedAtCreation:biRestrictedCustomers_(),observedOutflowIds:biOutflows_().map(x=>x.id),createdAt:now_(),expiresAt,createdBy:email};
  return{writes:[{table:'Cấu_Hình',data:r},{table:'Cấu_Hình',data:{id:'bi:capital',snapshotId:r.id}},auditWrite_('CAPITAL_SNAPSHOT_RECORDED',r.id,email)],result:{id:r.id,revision:r.revision,expiresAt}};
 }
 if(action==='business.capital.release'){
  const c=get_('Cấu_Hình',text_(d.id,100,true));if(!c||c.kind!=='CAPITAL_COMMITMENT'||c.state!=='LOCKED')fail_('CAPITAL_COMMITMENT_NOT_FOUND');
  const o=get_('Đơn_Hàng',c.orderId);if(!o)fail_('ORDER_NOT_FOUND');refreshMoney_(o,[]);
  if(!['CANCELLED','EXPIRED','REFUNDED','RETURNED','COMPLETED'].includes(o.status)||o.needsResolution||o.refundDue>0||(!o.completedAt&&o.netReceived>0))fail_('CAPITAL_OBLIGATION_OPEN');
  if(d.confirmSettled!==true)fail_('CAPITAL_SETTLEMENT_REQUIRED');c.state='RELEASED';c.releasedAt=now_();c.evidence=biEvidence_(d.evidence);c.releasedBy=email;
  // Any release invalidates the cash snapshot: a new reconciliation is needed
  // before its reserved money may fund a different transaction.
  return{writes:[{table:'Cấu_Hình',data:c},{table:'Cấu_Hình',data:{id:'bi:capital',snapshotId:''}},auditWrite_('CAPITAL_COMMITMENT_RELEASED',c.id,email)],result:{id:c.id,state:c.state}};
 }
 if(action==='business.supplierHold.record'){
  const unit=get_('Kho_Chiếc',text_(d.unitId,60,true));if(!unit)fail_('UNIT_NOT_FOUND');
  const type=String(d.type||'');if(!['PAID','REFUNDED','CREDITED','LOST'].includes(type))fail_('SUPPLIER_EVENT_INVALID');
  if(d.confirmActual!==true)fail_('SUPPLIER_EVIDENCE_REQUIRED');
  const ref=biText_(d.reference,100),id='bi:supplier:'+hash_(ref);if(get_('Cấu_Hình',id))fail_('SUPPLIER_REFERENCE_USED');
  const amount=biMoney_(d.amount,1);let parent=null;
  if(type!=='PAID'){parent=get_('Cấu_Hình',text_(d.holdId,120,true));if(!parent||parent.type!=='PAID'||parent.unitId!==unit.id)fail_('SUPPLIER_HOLD_REQUIRED');
   const used=rows_('Cấu_Hình').filter(x=>x.kind==='SUPPLIER_CASH_EVENT'&&x.holdId===parent.id).reduce((v,x)=>v+x.amount,0);if(used+amount>parent.amount)fail_('SUPPLIER_HOLD_EXCEEDED');
  }
  const r={id,kind:'SUPPLIER_CASH_EVENT',type,direction:type==='PAID'?'OUT':type==='REFUNDED'?'IN':'NONCASH',unitId:unit.id,holdId:parent?parent.id:'',amount,reference:ref,evidence:biEvidence_(d.evidence),createdAt:now_(),createdBy:email};
  return{writes:[{table:'Cấu_Hình',data:r},auditWrite_('SUPPLIER_HOLD_'+type,id,email)],result:{id,type,amount}};
 }
 fail_('INVALID_ADMIN_ACTION');
}
function biAdvanceCheck_(u,c){const p=biCheckoutPolicy_(c);if(p.content.advance.exceptionAmount!==null&&c.depositVnd===p.content.advance.exceptionAmount&&(!u.source||!u.source.advanceExceptionEvidence||u.source.advanceExceptionEvidence.length<8))fail_('ADVANCE_EXCEPTION_REQUIRED');}
function biSupplyValidatePlan_(op){
 for(const w of op.writes){if(w.table==='Kho_Chiếc'&&w.data.status==='READY'&&w.data.source)biRequireOwned_(w.data);
  if(w.table==='Cấu_Hình'&&['CAPITAL_SNAPSHOT','SUPPLIER_CASH_EVENT'].includes(w.data.kind)){const old=get_(w.table,w.data.id);if(old&&biDigest_(old)!==biDigest_(w.data))fail_('IMMUTABLE_FINANCIAL_EVIDENCE');}
 }
}
