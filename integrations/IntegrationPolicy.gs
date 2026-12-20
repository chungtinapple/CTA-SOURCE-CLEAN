/** BUSINESS INTEGRATION. Owner-only records, same lock and durable journal.
 * Directions are not executable contracts. No default policy is published/active.
 * This module does not implement legal review or perform any external transaction. */
const CT_BI_VERSION_='BUSINESS-INTEGRATION-3';
const CT_BI_GATES_=['legal','supplier','financial','policy','technical','live'];
function biClone_(x){return JSON.parse(JSON.stringify(x));}
function biDigest_(x){return hash_(CTCore.canonical(x));}
function biText_(v,max){if(typeof v!=='string')fail_('BUSINESS_EVIDENCE_REQUIRED');const s=text_(v,max||1000,true);if(s.length<3||/^(unknown|n\/a|null|tbd|chưa biết|chưa xác nhận)$/i.test(s))fail_('BUSINESS_EVIDENCE_REQUIRED');return s;}
function biEvidence_(v){const s=biText_(v,1000);if(s.length<8)fail_('BUSINESS_EVIDENCE_REQUIRED');return s;}
function biGates_(){return get_('Cấu_Hình','bi:readiness');}
function biGatesReady_(){const r=biGates_();return !!r&&CT_BI_GATES_.every(k=>r.gates[k]===true&&typeof r.evidence[k]==='string'&&r.evidence[k].length>=8);}
function biPolicy_(){const p=get_('Cấu_Hình','bi:activePolicy');return p&&get_('Cấu_Hình',p.policyId);}
function biPolicyReady_(p){return !!p&&p.kind==='POLICY_VERSION'&&p.contentHash===biDigest_(p.content)&&p.approvalStatus==='APPROVED'&&p.missingConditions.length===0&&Date.parse(p.effectiveAt)<=Date.now()&&(!p.expiresAt||Date.parse(p.expiresAt)>Date.now());}
function biEnabled_(c){return c.commercialActivation===true&&biGatesReady_()&&biPolicyReady_(biPolicy_());}
function biRequire_(c){if(!biEnabled_(c))fail_('BUSINESS_NOT_READY');}
function biNormalizeTerms_(t){
 if(!t||typeof t!=='object'||Array.isArray(t))fail_('POLICY_CONTENT_REQUIRED');
 const result={};for(const k of ['reservation','cancellation','refund','returns','privacy','payment','delivery'])result[k]=biText_(t[k],1600);
 const w=t.warranty;if(!w||typeof w!=='object')fail_('WARRANTY_SCOPE_REQUIRED');
 result.warranty={manufacturer:biText_(w.manufacturer,1000),supplier:biText_(w.supplier,1000),shop:biText_(w.shop,1600),mandatoryRights:biText_(w.mandatoryRights,1000),shopMonths:w.shopMonths==null?null:CTCore.money(w.shopMonths,0,36),capabilityConfirmed:w.capabilityConfirmed===true,manualEndDate:w.manualEndDate===true&&w.capabilityConfirmed===true};
 if(w.fixedEnd){if(!/^\d{4}-\d{2}-\d{2}$/.test(w.fixedEnd)||!Number.isFinite(Date.parse(w.fixedEnd))||new Date(w.fixedEnd).toISOString().slice(0,10)!==w.fixedEnd||w.capabilityConfirmed!==true)fail_('WARRANTY_CAPABILITY_REQUIRED');result.warranty.fixedEnd=w.fixedEnd;}
 if(result.warranty.shopMonths>0&&!result.warranty.capabilityConfirmed)fail_('WARRANTY_CAPABILITY_REQUIRED');
 if(!Array.isArray(t.paymentMethods)||!t.paymentMethods.length||t.paymentMethods.some(x=>!['CASH','BANK_TRANSFER'].includes(x)))fail_('PAYMENT_METHOD_NOT_APPROVED');
 result.paymentMethods=[...new Set(t.paymentMethods)];
 if(!t.advance||t.advance.legalNature!=='ADVANCE'||t.advance.autoForfeit!==false)fail_('ADVANCE_NATURE_REQUIRED');
 result.advance={legalNature:'ADVANCE',autoForfeit:false,allowedAmounts:(t.advance.allowedAmounts||[]).map(x=>CTCore.money(x,0,100000000)),exceptionAmount:t.advance.exceptionAmount==null?null:CTCore.money(t.advance.exceptionAmount,1,100000000)};
 if(!result.advance.allowedAmounts.length||result.advance.allowedAmounts.length>5)fail_('ADVANCE_POLICY_REQUIRED');
 result.inspectBeforePayment=t.inspectBeforePayment===true;
 return result;
}
function biPolicyPlan_(action,d,email){
 if(action==='business.readiness.save'){
  const prev=biGates_();if(d.revision!==(prev?prev.revision:0))fail_('REVISION_CONFLICT');
  const gates={},evidence={};CT_BI_GATES_.forEach(k=>{gates[k]=d.gates&&d.gates[k]===true;evidence[k]=gates[k]?biEvidence_((d.evidence||{})[k]):'';});
  const r={id:'bi:readiness',kind:'BUSINESS_READINESS',revision:(prev?prev.revision:0)+1,gates,evidence,updatedAt:now_(),updatedBy:email};
  return{writes:[{table:'Cấu_Hình',data:r},auditWrite_('BUSINESS_READINESS_RECORDED',r.id,email)],result:{id:r.id,revision:r.revision,gates}};
 }
 if(action==='business.policy.stage'){
  const version=biText_(d.version,80);if(!/^[A-Za-z0-9_.-]+$/.test(version))fail_('POLICY_VERSION_INVALID');
  const approvalStatus=String(d.approvalStatus||'PENDING');if(!['OWNER_SELECTED','APPROVED','APPROVED_WITH_CONDITIONS','PENDING_SUPPLIER','PENDING_FINANCIAL_EVIDENCE','PENDING_LEGAL_VERIFICATION','PENDING_TECHNICAL_ACCEPTANCE','PENDING'].includes(approvalStatus))fail_('POLICY_APPROVAL_INVALID');
  const content=biNormalizeTerms_(d.content),effectiveAt=String(d.effectiveAt||''),expiresAt=String(d.expiresAt||'');
  if(!Number.isFinite(Date.parse(effectiveAt))||expiresAt&&(!Number.isFinite(Date.parse(expiresAt))||Date.parse(expiresAt)<=Date.parse(effectiveAt)))fail_('POLICY_EFFECTIVE_TIME_REQUIRED');
  if(!Array.isArray(d.missingConditions)||d.missingConditions.length>20)fail_('POLICY_CONDITIONS_REQUIRED');
  const r={id:'bi:policy:'+version,kind:'POLICY_VERSION',code:biText_(d.code||'CT-SALE',80),version,content,contentHash:biDigest_(content),approvalStatus,publicationStatus:'NOT_PUBLISHED',activationStatus:'INACTIVE',sourceDecision:biText_(d.sourceDecision,300),scope:biText_(d.scope,300),evidence:biEvidence_(d.evidence),effectiveAt,expiresAt,missingConditions:d.missingConditions.map(x=>biText_(x,300)),createdAt:now_(),createdBy:email};
  if(get_('Cấu_Hình',r.id))fail_('POLICY_VERSION_IMMUTABLE');
  return{writes:[{table:'Cấu_Hình',data:r},auditWrite_('POLICY_VERSION_STAGED',r.id,email)],result:{id:r.id,version,contentHash:r.contentHash,approvalStatus}};
 }
 if(action==='business.policy.activate'){
  const p=get_('Cấu_Hình',text_(d.id,120,true));if(!biPolicyReady_(p)||!biGatesReady_()||d.confirm!==true)fail_('POLICY_NOT_READY');
  const r={id:'bi:activePolicy',policyId:p.id,activatedAt:now_(),activatedBy:email,evidence:biEvidence_(d.evidence)};
  return{writes:[{table:'Cấu_Hình',data:r},auditWrite_('POLICY_ACTIVATION_RECORDED',p.id,email)],result:{id:p.id,version:p.version}};
 }
 fail_('INVALID_ADMIN_ACTION');
}
function biPolicyStamp_(c){const p=biPolicy_();return biEnabled_(c)?biDigest_({id:p.id,hash:p.contentHash,readinessRevision:biGates_().revision}):'NOT_READY';}
function biCheckoutPolicy_(c){biRequire_(c);const p=biPolicy_();if(c.depositVnd!==null&&!p.content.advance.allowedAmounts.includes(c.depositVnd))fail_('ADVANCE_POLICY_MISMATCH');return p;}
function biContract_(o,u,c){
 const p=biCheckoutPolicy_(c),content={version:1,orderId:o.id,revision:o.revision,unit:safeUnitSnapshot_(o.unitSnapshot),price:o.price,fee:o.fee,total:o.total,tradeCredit:o.tradeCredit||0,subsidy:o.subsidy||0,tradeAssessment:o.tradeAssessmentId?{id:o.tradeAssessmentId,hash:o.tradeAssessmentHash}:null,advance:{amount:o.depositTarget,legalNature:'ADVANCE',autoForfeit:false},holdUntil:o.holdUntil,delivery:o.delivery,deliveryQuote:o.deliveryQuote||null,paymentMethod:o.paymentMethod||'BANK_TRANSFER',policy:{id:p.id,version:p.version,content:biClone_(p.content),contentHash:p.contentHash},consent:{privacy:true,terms:o.acceptedRevision===o.revision,confirmedAt:o.acceptedRevision===o.revision?now_():null},confirmedAt:now_()};
 return{content,hash:biDigest_(content)};
}
function biAttachContract_(o,u,c,writes){
 const snap=biContract_(o,u,c);o.businessVersion=CT_BI_VERSION_;o.policySnapshot=snap;o.contractId='bi:contract:'+o.id+':'+o.revision;
 writes.push({table:'Cấu_Hình',data:{id:o.contractId,kind:'ORDER_CONTRACT',createdAt:now_(),orderId:o.id,revision:o.revision,snapshot:snap}});return snap;
}
/** Financial recording and read-only projection must not lose verified money when
 * a contract is damaged. Only the exact contract error is quarantined; storage
 * faults still propagate. No mutation or automatic repair of the contract here. */
function biContractProblem_(o,writes){
 if(!o.businessVersion)return '';
 try{biVerifyContract_(o,writes);return '';}catch(e){if(e.code==='POLICY_SNAPSHOT_INVALID')return e.code;throw e;}
}
function biVerifyContract_(o,writes){
 if(!o.businessVersion)return false;
 const s=o.policySnapshot,r=(writes||[]).filter(x=>x.table==='Cấu_Hình'&&x.data.id===o.contractId).map(x=>x.data).pop()||get_('Cấu_Hình',o.contractId),v=s&&s.content;
 if(!v||!v.policy||!v.policy.content||!v.consent||!v.advance||!v.unit||!v.policy.content.advance||!r||!r.snapshot||
    s.hash!==biDigest_(v)||v.orderId!==o.id||v.revision!==o.revision||
    v.total!==o.total||v.fee!==o.fee||v.price!==o.price||
    v.tradeCredit!==(o.tradeCredit||0)||v.subsidy!==(o.subsidy||0)||v.advance.amount!==o.depositTarget||
    v.unit.id!==o.unitId||v.unit.productId!==o.productId||r.kind!=='ORDER_CONTRACT'||r.orderId!==o.id||r.revision!==o.revision||
    v.policy.contentHash!==biDigest_(v.policy.content)||
    biDigest_(r.snapshot)!==biDigest_(s))fail_('POLICY_SNAPSHOT_INVALID');
 return true;
}
function biContractView_(o,writes){
 if(!o.businessVersion)return{status:'LEGACY_REVIEW_REQUIRED',snapshot:null};
 if(biContractProblem_(o,writes))return{status:'POLICY_REVIEW_REQUIRED',snapshot:null,terms:null};
 const s=o.policySnapshot;
 return{status:'SNAPSHOT_RECORDED',hash:s.hash,version:s.content.policy.version,terms:biClone_(s.content.policy.content),consent:{...biClone_(s.content.consent),terms:o.acceptedRevision===o.revision,confirmedAt:o.acceptedAt||s.content.consent.confirmedAt}};
}
function biValidatePlan_(op){
 for(const w of op.writes){
  if(w.table==='Thanh_Toán'&&w.data.kind==='RECEIPT'){
   const old=get_('Thanh_Toán',w.data.id);
   if((w.data.eligibleAmount||0)>(old&&old.eligibleAmount||0)){
    const order=op.writes.filter(x=>x.table==='Đơn_Hàng'&&x.data.id===w.data.orderId).map(x=>x.data).pop()||get_('Đơn_Hàng',w.data.orderId);
    if(order&&order.businessVersion)biVerifyContract_(order,op.writes);
   }
  }
  if(w.table==='Cấu_Hình'&&['POLICY_VERSION','ORDER_CONTRACT'].includes(w.data.kind)){
   const prior=get_(w.table,w.data.id);if(prior&&biDigest_(prior)!==biDigest_(w.data))fail_('IMMUTABLE_POLICY_RECORD');
   if(w.data.kind==='ORDER_CONTRACT'&&w.data.snapshot.hash!==biDigest_(w.data.snapshot.content))fail_('POLICY_SNAPSHOT_INVALID');
  }
  if(w.table==='Đơn_Hàng'){
   const prior=get_(w.table,w.data.id);if(prior&&prior.businessVersion&&(!w.data.businessVersion||prior.policySnapshot&&!w.data.policySnapshot))fail_('POLICY_SNAPSHOT_REQUIRED');
   if(prior&&prior.businessVersion&&prior.revision===w.data.revision&&biDigest_(prior.policySnapshot)!==biDigest_(w.data.policySnapshot))fail_('IMMUTABLE_ORDER_TERMS');
  }
 }
}
