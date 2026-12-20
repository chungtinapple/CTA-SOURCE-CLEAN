/** Restored BI04 API compatibility; ownerAuth + same tx/lock, same ledger.
 * No commercial defaults enabled. Modern assessments remain supported. */
/** BI04. Aftercare terms are frozen per sale. New trade-in authority is not
 * a cash receipt and never takes possession based on an estimate alone. */
function biAftercare_(){return get_('Cấu_Hình','bi:aftercare')||{revision:0,tradeInEnabled:false,partnerEnabled:false};}
function biCalendarMonths_(stamp,months){
 const local=new Date(Date.parse(stamp)+7*3600000),year=local.getUTCFullYear(),month=local.getUTCMonth(),day=local.getUTCDate();
 const first=new Date(Date.UTC(year,month+months,1)),last=new Date(Date.UTC(first.getUTCFullYear(),first.getUTCMonth()+1,0)).getUTCDate();
 return new Date(Date.UTC(first.getUTCFullYear(),first.getUTCMonth(),Math.min(day,last))).toISOString().slice(0,10);
}
function biTradeAuthority_(o){return o.tradeAuthorizationId?get_('Cấu_Hình',o.tradeAuthorizationId):null;}
function biTradeValidate_(a,o,d){
 if(!a||a.kind!=='TRADE_AUTHORIZATION'||a.state!=='REVIEWED'||a.boundOrderId||Date.parse(a.expiresAt)<=Date.now())fail_('TRADE_AUTHORITY_REQUIRED');
 if(a.amount!==d.tradeCredit||a.subsidy!==d.subsidy)fail_('TRADE_AMOUNT_CHANGED');
 const lead=get_('Leads',a.leadId),q=get_('Báo_Giá',a.quoteId);
 if(!lead||lead.revision!==a.leadRevision||lead.quoteId!==a.quoteId||lead.orderId||!q||biDigest_(q)!==a.quoteHash)fail_('TRADE_QUOTE_CHANGED');
 biRequire_(cfg_());if(!biAftercare_().tradeInEnabled||cfg_().tradeInEnabled!==true)fail_('TRADE_NOT_ACTIVE');
 if(a.mode==='PARTNER'&&!biAftercare_().partnerEnabled)fail_('PARTNER_NOT_VERIFIED');
 return biRequireCapital_('TRADE:'+a.leadId,a.amount,a.allocationId||'');
}
function biApplyTrade_(o,d,writes,email){
 if(!o.businessVersion)return;
 if(o.tradeAuthorizationId||o.tradeAssessmentId)fail_('TRADE_ALREADY_BOUND');
 if(d.tradeCredit===0&&d.subsidy===0)return;
 const a=get_('Cấu_Hình',text_(d.inspectionId,100,true)),capital=biTradeValidate_(a,o,d);
 a.state='BOUND';a.boundOrderId=o.id;a.boundAt=now_();o.tradeAuthorizationId=a.id;o.leadId=a.leadId;o.quoteId=a.quoteId;
 const l=get_('Leads',a.leadId);l.orderId=o.id;l.revision++;
 writes.push({table:'Cấu_Hình',data:a},{table:'Leads',data:l},{table:'Cấu_Hình',data:{...capital,id:'bi:trade-capital:'+o.id,kind:'CAPITAL_COMMITMENT',state:'LOCKED',orderId:o.id,tradeId:a.id,createdAt:now_()}},auditWrite_('TRADE_BOUND_TO_ORDER',o.id,email));
}
function biTradeComplete_(o,writes,email){
 if(!o.tradeAuthorizationId)return;
 const a=biTradeAuthority_(o);if(!a||a.state!=='PHYSICALLY_RECEIVED'||!a.transferVerified||a.boundOrderId!==o.id)fail_('TRADE_PHYSICAL_TRANSFER_REQUIRED');
 if(a.mode==='PARTNER')fail_('PARTNER_SETTLEMENT_REQUIRED'); // no assumed partner cash or custody
 const unitId='TRADE-'+hash_(a.deviceRef).slice(0,32).toUpperCase();if(get_('Kho_Chiếc',unitId))fail_('TRADE_DEVICE_ALREADY_RECORDED');
 a.state='ACQUIRED';a.acquiredAt=now_();a.unitId=unitId;
 const u={id:unitId,productId:'',status:'UNCHECKED',checked:false,orderId:'',holdUntil:'',createdAt:now_(),updatedAt:now_(),cost:a.amount,condition:'Chờ kiểm tra lại trước niêm yết',photos:[],photoAssets:[],mediaRevision:0,source:{state:'SHOP_OWNED',ownershipVerified:true,ownershipEvidence:a.ownershipEvidence,inspectionEvidence:a.receiptEvidence,sourceRef:a.id,remainingSpendVnd:0,allocationId:''},acquiredViaOrder:o.id};
 writes.push({table:'Cấu_Hình',data:a},{table:'Kho_Chiếc',data:u},auditWrite_('TRADE_NONCASH_ACQUIRED',unitId,email));
}
function biLegacyAftercarePlan_(action,d,email){
 if(action==='business.aftercare.configure'){
  const old=biAftercare_();if(d.revision!==old.revision)fail_('REVISION_CONFLICT');
  if(d.tradeInEnabled===true)biRequire_(cfg_());
  if(d.partnerEnabled===true)fail_('PARTNER_SETTLEMENT_REQUIRED');
  const r={id:'bi:aftercare',kind:'AFTERCARE_CONFIG',revision:old.revision+1,tradeInEnabled:d.tradeInEnabled===true,partnerEnabled:false,updatedAt:now_(),evidence:biEvidence_(d.evidence),updatedBy:email};
  const operating={...cfg_(),tradeInEnabled:r.tradeInEnabled};
  return{writes:[{table:'Cấu_Hình',data:{id:'operating',updatedAt:now_(),value:operating}},{table:'Cấu_Hình',data:r},auditWrite_('AFTERCARE_CONFIG_RECORDED',r.id,email)],result:{id:r.id,revision:r.revision,tradeInEnabled:r.tradeInEnabled,partnerEnabled:false}};
 }
 if(action==='business.trade.review'){
  biRequire_(cfg_());const cfg=biAftercare_();if(!cfg.tradeInEnabled||cfg_().tradeInEnabled!==true)fail_('TRADE_NOT_ACTIVE');
  const lead=get_('Leads',text_(d.leadId,100,true));if(!lead)fail_('NOT_FOUND');leadEditable_(lead);
  if(d.revision!==lead.revision)fail_('REVISION_CONFLICT');const q=get_('Báo_Giá',lead.quoteId),ins=q&&get_('Báo_Giá',q.previousQuoteId);
  if(!q||q.kind!=='HELD'||tradeEligibility_(q)==='REJECTED'||Date.parse(q.expiresAt)<=Date.now()||!ins||ins.source!=='OWNER_INSPECTION'||!ins.inspection||ins.inspection.conditionsHash!==biDigest_(q.conditions))fail_('TRADE_INSPECTION_REQUIRED');
  if(d.ownershipVerified!==true||d.activationLockCleared!==true||d.mdmClear!==true||d.customerAgreed!==true)fail_('TRADE_OWNERSHIP_REQUIRED');
  const mode=String(d.mode||'');if(mode!=='SELF')fail_(mode==='PARTNER'?'PARTNER_SETTLEMENT_REQUIRED':'TRADE_MODE_REQUIRED');
  const amount=biMoney_(d.amount,1),subsidy=biMoney_(d.subsidy),deviceRef=biText_(d.deviceRef,120);
  if(amount<q.finalMin||amount>q.finalMax||subsidy>(q.subsidy||0))fail_('TRADE_AMOUNT_OUTSIDE_QUOTE');
  if(rows_('Cấu_Hình').some(x=>x.kind==='TRADE_AUTHORIZATION'&&x.deviceRef===deviceRef&&!['VOID','RETURNED_TO_CUSTOMER'].includes(x.state)))fail_('TRADE_DEVICE_ALREADY_BOUND');
  const allocationId=text_(d.allocationId,100,false);biRequireCapital_('TRADE:'+lead.id,amount,allocationId);
  const r={id:id_('TRADEAUTH'),kind:'TRADE_AUTHORIZATION',state:'REVIEWED',leadId:lead.id,leadRevision:lead.revision,quoteId:q.id,quoteHash:biDigest_(q),deviceRef,amount,subsidy,mode,allocationId,ownershipEvidence:biEvidence_(d.ownershipEvidence),agreementEvidence:biEvidence_(d.agreementEvidence),createdAt:now_(),expiresAt:q.expiresAt,createdBy:email};
  return{writes:[{table:'Cấu_Hình',data:r},auditWrite_('TRADE_AUTHORITY_RECORDED',r.id,email)],result:{id:r.id,amount,subsidy,expiresAt:r.expiresAt}};
 }
 if(action==='business.trade.receive'||action==='business.trade.return'){
  const o=get_('Đơn_Hàng',text_(d.id,100,true)),a=o&&biTradeAuthority_(o);if(!a||a.boundOrderId!==o.id)fail_('TRADE_AUTHORITY_REQUIRED');
  const writes=[],evidence=biEvidence_(d.evidence);
  if(action==='business.trade.receive'){
   biVerifyContract_(o);if(a.state!=='BOUND'||o.acceptedRevision!==o.revision||!['RESERVED','PROCESSING'].includes(o.status)||Date.parse(o.holdUntil)<=Date.now()||d.physicallyReceived!==true||d.transferVerified!==true||d.deviceRef!==a.deviceRef)fail_('TRADE_PHYSICAL_TRANSFER_REQUIRED');
   a.state='PHYSICALLY_RECEIVED';a.receiptEvidence=evidence;a.transferVerified=true;a.receivedAt=now_();
  }else{
   if(a.state!=='PHYSICALLY_RECEIVED'||o.completedAt||d.returnedToCustomer!==true)fail_('TRADE_RETURN_EVIDENCE_REQUIRED');
   a.state='RETURNED_TO_CUSTOMER';a.returnEvidence=evidence;a.returnedAt=now_();
   // A cancelled purchase cannot silently reuse an authorization already returned.
   if(!['CANCELLED','EXPIRED','PAYMENT_REVIEW'].includes(o.status))fail_('CANCEL_ORDER_BEFORE_TRADE_RETURN');
  }
  writes.push({table:'Cấu_Hình',data:a},auditWrite_(action==='business.trade.receive'?'TRADE_IN_CUSTODY':'TRADE_RETURNED_TO_CUSTOMER',a.id,email));
  return{writes,result:{id:a.id,orderId:o.id,state:a.state}};
 }
 fail_('INVALID_ADMIN_ACTION');
}
