/** BI04: applies the ORIGINAL contract; never rewrites money or old warranty
 * because today's settings changed. All handlers are owner-only, inside tx/lock. */
function biCoverage_(o,d){
 const s=o.businessVersion? (biVerifyContract_(o),o.policySnapshot):null;
 if(!s)return null;
 const w=s.content.policy.content.warranty;let expiresAt='';
 if(w.shopMonths>0){
  if(!w.capabilityConfirmed)fail_('WARRANTY_CAPABILITY_REQUIRED');
  expiresAt=biCalendarMonths_(now_(),w.shopMonths);
  if(d.warrantyEnd&&d.warrantyEnd!==expiresAt)fail_('WARRANTY_CONTRACT_MISMATCH');
 }else if(w.fixedEnd){
  if(!w.capabilityConfirmed)fail_('WARRANTY_CAPABILITY_REQUIRED');expiresAt=w.fixedEnd;
  if(d.warrantyEnd&&d.warrantyEnd!==expiresAt)fail_('WARRANTY_CONTRACT_MISMATCH');
 }else if(w.manualEndDate===true&&w.capabilityConfirmed){
  if(!/^\d{4}-\d{2}-\d{2}$/.test(d.warrantyEnd||'')||!Number.isFinite(Date.parse(d.warrantyEnd))||Date.parse(d.warrantyEnd)<Date.now()-86400000)fail_('WARRANTY_END_REQUIRED');expiresAt=d.warrantyEnd;
 }
 return{expiresAt,policy:w.shop,contractHash:s.hash,policyVersion:s.content.policy.version,warrantySnapshot:biClone_(w),coverageStatus:expiresAt?'RECORDED_CONTRACT':'NO_ADDITIONAL_SHOP_TERM',care:{days:[7,10],sendAutomatically:false},followupWindowDays:[7,10],fullPolicyText:[w.manufacturer,w.supplier,w.shop,w.mandatoryRights].join('\n')};
}
function biInventoryRecheck_(d,email){
 const o=get_('Đơn_Hàng',text_(d.id,100,true)),u=o&&get_('Kho_Chiếc',o.unitId);
 if(!o||!u||!['CANCELLED','EXPIRED','PAYMENT_REVIEW','REFUNDED'].includes(o.status)||o.completedAt||o.returnId||u.status!=='RESERVED'||u.orderId!==o.id)fail_('INVENTORY_RECHECK_NOT_ALLOWED');
 if(d.checked!==true||d.returnedToShop!==true||d.confirmOwnership!==true)fail_('PHYSICAL_RECHECK_REQUIRED');
 const evidence=biEvidence_(d.evidence);u.source=biSource_({source:d.source},u,email);u.checked=true;biRequireOwned_(u);
 if(o.inspection){o.inspection.custody='SHOP_RECHECKED';o.inspection.customerAccepted=false;o.inspection.state='RETURN_CHECKED';o.inspection.revision++;o.inspection.history.push({state:'RETURN_CHECKED',at:now_(),actor:email,evidence});}
 const writes=[{table:'Kho_Chiếc',data:u}];const outcome=reservationClosure_(o,writes,email);writes.push({table:'Đơn_Hàng',data:o},auditWrite_('POST_CANCELLATION_INVENTORY_RECHECKED',o.id,email));return{writes,result:{...publicOrder_(o),releaseAllowed:outcome.closed,releaseBlockers:outcome.reasons}};
}
function biTradePrepare_(d,email){
 biRequire_(cfg_());if(cfg_().tradeInEnabled!==true)fail_('TRADE_IN_NOT_ACTIVE');
 const o=get_('Đơn_Hàng',text_(d.orderId,100,true));if(!o||o.status!=='RESERVED'||o.received!==0||o.holdExpired||Date.parse(o.holdUntil)<=Date.now())fail_('ORDER_LOCKED');biVerifyContract_(o);
 if(d.physicallyInspected!==true||d.ownershipVerified!==true||d.activationLockCleared!==true||d.mdmCleared!==true)fail_('TRADE_OWNERSHIP_REQUIRED');
 const evidence=biEvidence_(d.evidence),mode=String(d.mode||'');if(!['SHOP','PARTNER'].includes(mode))fail_('TRADE_MODE_REQUIRED');
 if(mode==='PARTNER'&&(d.partnerConfirmed!==true||!d.partnerEvidence))fail_('TRADE_PARTNER_NOT_CONFIRMED');
 const credit=biMoney_(d.tradeCredit,1),subsidy=biMoney_(d.subsidy),newUnitId=biText_(d.newUnitId,60);
 if(!/^[A-Za-z0-9_-]{3,60}$/.test(newUnitId)||get_('Kho_Chiếc',newUnitId))fail_('TRADE_UNIT_ID_CONFLICT');
 if(rows_('Cấu_Hình').some(x=>x.kind==='TRADE_ASSESSMENT'&&x.content.newUnitId===newUnitId&&(x.orderId||Date.parse(x.content.expiresAt)>Date.now())))fail_('TRADE_UNIT_ID_CONFLICT');
 let lead=null,quote=null;
 if(d.leadId){lead=get_('Leads',d.leadId);quote=lead&&get_('Báo_Giá',lead.quoteId);
  if(!lead||lead.orderId||!quote||quote.kind!=='HELD'||quote.isRejected||Date.parse(quote.expiresAt)<=Date.now()||credit<quote.finalMin||credit>quote.finalMax||subsidy>(quote.subsidy||0))fail_('TRADE_QUOTE_NOT_CONFIRMED');
   leadEditable_(lead);
 }else if(d.manualInspection!==true||d.manualPricingConfirmed!==true)fail_('TRADE_QUOTE_NOT_CONFIRMED');
 const expiresAt=String(d.expiresAt||'');if(!Number.isFinite(Date.parse(expiresAt))||Date.parse(expiresAt)<=Date.now()||Date.parse(expiresAt)>Math.min(Date.parse(o.holdUntil),Date.now()+86400000))fail_('TRADE_QUOTE_EXPIRED');
 const entity='TRADE-'+newUnitId,capital=biRequireCapital_(entity,credit,typeof d.allocationId==='string'?d.allocationId:'');
 const content={orderId:o.id,orderRevision:o.revision,leadId:lead?lead.id:'',leadRevision:lead?lead.revision:null,quoteId:quote?quote.id:'',quoteHash:quote?biDigest_(quote):'',mode,newUnitId,productId:biText_(d.productId,100),tradeCredit:credit,subsidy,expiresAt,ownershipVerified:true,activationLockCleared:true,mdmCleared:true,physicallyInspected:true,evidence,partnerEvidence:mode==='PARTNER'?biEvidence_(d.partnerEvidence):'',capital};
 if(!activeBundle_().prices.catalog[content.productId])fail_('UNKNOWN_PRODUCT');
 const r={id:id_('TRD'),kind:'TRADE_ASSESSMENT',content,hash:biDigest_(content),createdAt:now_(),createdBy:email};
 return{writes:[{table:'Cấu_Hình',data:r},auditWrite_('TRADE_ASSESSED',r.id,email)],result:{id:r.id,hash:r.hash,expiresAt,tradeCredit:credit,subsidy}};
}
function biTradeApply_(o,d,writes){
 if(!o.businessVersion)return;
 const legacy=get_('Cấu_Hình',d.inspectionId);if(legacy&&legacy.kind==='TRADE_AUTHORIZATION')return biApplyTrade_(o,d,writes,ownerEmail_());
 if(o.tradeAssessmentId||o.tradeAuthorizationId)fail_('TRADE_ALREADY_BOUND');
 const r=get_('Cấu_Hình',d.inspectionId);
 if(!r||r.kind!=='TRADE_ASSESSMENT'||r.hash!==biDigest_(r.content)||r.content.orderId!==o.id||r.content.orderRevision!==o.revision||Date.parse(r.content.expiresAt)<=Date.now()||r.orderId)fail_('TRADE_ASSESSMENT_REQUIRED');
 biRequire_(cfg_());if(cfg_().tradeInEnabled!==true)fail_('TRADE_IN_NOT_ACTIVE');
 if(r.content.tradeCredit!==d.tradeCredit||r.content.subsidy!==d.subsidy)fail_('TRADE_AMOUNT_MISMATCH');
 if(r.content.leadId){const l=get_('Leads',r.content.leadId);const q=l&&get_('Báo_Giá',l.quoteId);if(!l||l.orderId||l.revision!==r.content.leadRevision||l.quoteId!==r.content.quoteId||!q||Date.parse(q.expiresAt)<=Date.now()||r.content.quoteHash&&biDigest_(q)!==r.content.quoteHash)fail_('TRADE_QUOTE_CHANGED');leadEditable_(l);l.orderId=o.id;l.revision++;o.leadId=l.id;o.quoteId=q.id;writes.push({table:'Leads',data:l});}
 const cap=biRequireCapital_(r.content.capital.entityId,r.content.tradeCredit,r.content.capital.allocationId);
 writes.push({table:'Cấu_Hình',data:{...cap,id:'bi:commit:trade:'+o.id+':'+(o.revision+1),kind:'CAPITAL_COMMITMENT',state:'LOCKED',orderId:o.id,createdAt:now_()}});
 o.tradeAssessmentId=r.id;o.tradeAssessmentHash=r.hash;r.orderId=o.id;r.appliedAt=now_();writes.push({table:'Cấu_Hình',data:r});
}
function biTradeReceive_(d,email){
 const o=get_('Đơn_Hàng',text_(d.id,100,true)),r=o&&get_('Cấu_Hình',o.tradeAssessmentId);
 if(!o||!r||r.orderId!==o.id||r.content.orderId!==o.id||r.hash!==biDigest_(r.content)||r.hash!==o.tradeAssessmentHash||o.acceptedRevision!==o.revision||!['RESERVED','PROCESSING'].includes(o.status)||o.holdExpired||Date.parse(o.holdUntil)<=Date.now())fail_('TRADE_TRANSFER_NOT_READY');
 biVerifyContract_(o);if(d.physicallyReceived!==true||d.ownerTransferConfirmed!==true||d.dataErasureConfirmed!==true)fail_('TRADE_TRANSFER_EVIDENCE_REQUIRED');
 const evidence=biEvidence_(d.evidence);if(o.tradeReceiptId)fail_('TRADE_ALREADY_RECEIVED');
 const id='bi:trade-receipt:'+o.id,receipt={id,kind:'TRADE_PHYSICAL_RECEIPT',state:'RECEIVED',orderId:o.id,assessmentId:r.id,receivedAt:now_(),receivedBy:email,evidence,customerConsentRevision:o.acceptedRevision,mode:r.content.mode};o.tradeReceiptId=id;
 const writes=[{table:'Cấu_Hình',data:receipt},{table:'Đơn_Hàng',data:o},auditWrite_('TRADE_PHYSICALLY_RECEIVED',o.id,email)];
 if(r.content.mode==='SHOP'){
  if(get_('Kho_Chiếc',r.content.newUnitId))fail_('TRADE_UNIT_ID_CONFLICT');
  writes.push({table:'Kho_Chiếc',data:{id:r.content.newUnitId,productId:r.content.productId,status:'UNCHECKED',checked:false,orderId:'',holdUntil:'',cost:r.content.tradeCredit,condition:'Chờ kiểm tra lại sau tiếp nhận thu cũ',createdAt:now_(),source:{state:'SHOP_OWNED',ownershipVerified:true,ownershipEvidence:evidence,inspectionEvidence:'',remainingSpendVnd:0,sourceRef:r.id},tradeSourceOrderId:o.id}});
 }
 return{writes,result:{id:o.id,tradeReceiptId:id,inventoryStatus:'UNCHECKED'}};
}
function biTradeHandover_(o,writes,email){if(o.tradeAuthorizationId)return biTradeComplete_(o,writes,email);if(o.tradeCredit>0&&o.businessVersion){const r=get_('Cấu_Hình',o.tradeReceiptId);if(!r||r.kind!=='TRADE_PHYSICAL_RECEIPT'||r.orderId!==o.id||r.assessmentId!==o.tradeAssessmentId||r.state==='RETURNED_TO_CUSTOMER')fail_('TRADE_PHYSICAL_RECEIPT_REQUIRED');}}
function biAftercarePlan_(action,d,email){
 if(['business.aftercare.configure','business.trade.review'].includes(action))return biLegacyAftercarePlan_(action,d,email);
 if(['business.trade.receive','business.trade.return'].includes(action)){const o=get_('Đơn_Hàng',d.id);if(o&&o.tradeAuthorizationId)return biLegacyAftercarePlan_(action,d,email);}
 if(action==='business.inventory.recheck')return biInventoryRecheck_(d,email);
 if(action==='business.trade.prepare')return biTradePrepare_(d,email);
 if(action==='business.trade.receive')return biTradeReceive_(d,email);
 if(action==='business.trade.return')return biTradeReturn_(d,email);
 fail_('INVALID_ADMIN_ACTION');
}
function biTradeCustodyOpen_(o){const legacy=biTradeAuthority_(o);if(legacy)return legacy.state==='PHYSICALLY_RECEIVED';const r=o.tradeReceiptId&&get_('Cấu_Hình',o.tradeReceiptId);return !!(r&&r.state!=='RETURNED_TO_CUSTOMER'&&!o.completedAt);}
function biTradeReturn_(d,email){
 const o=get_('Đơn_Hàng',text_(d.id,100,true)),r=o&&get_('Cấu_Hình',o.tradeReceiptId),a=o&&get_('Cấu_Hình',o.tradeAssessmentId);
 if(!o||!r||!a||o.completedAt||o.returnId||r.state==='RETURNED_TO_CUSTOMER'||d.physicallyReturned!==true||d.customerConfirmed!==true||d.confirmCancel!==true)fail_('TRADE_RETURN_EVIDENCE_REQUIRED');
 const evidence=biEvidence_(d.evidence),writes=[];
 if(a.content.mode==='SHOP'){const u=get_('Kho_Chiếc',a.content.newUnitId);if(!u||u.orderId||u.status!=='UNCHECKED'||u.tradeSourceOrderId!==o.id)fail_('TRADE_RETURN_STOCK_REVIEW');u.status='UNAVAILABLE';u.checked=false;u.source.state='UNVERIFIED';u.source.ownershipVerified=false;u.returnedToPriorOwnerAt=now_();writes.push({table:'Kho_Chiếc',data:u});}
 r.state='RETURNED_TO_CUSTOMER';r.returnedAt=now_();r.returnedBy=email;r.returnEvidence=evidence;
 o.status='CANCELLED';o.cancelledAt=now_();o.cancelReason='Đã trả lại máy thu cũ trước bàn giao';
 writes.push({table:'Cấu_Hình',data:r});refreshMoney_(o,writes);voidIntents_(o,writes);
 // Physical transfer is recorded without inventing a cash refund; closure is
 // deliberately a separate owner operation once all financial facts settle.
 o.closureReviewRequired=true;o.closureBlockers=['TRADE_RETURN_RECHECK_CLOSURE'];
 writes.push({table:'Đơn_Hàng',data:o},auditWrite_('TRADE_RETURNED_BEFORE_HANDOVER',o.id,email));return{writes,result:publicOrder_(o)};
}
function biAftercareValidatePlan_(op){for(const w of op.writes){if(w.table!=='Cấu_Hình'||!['TRADE_ASSESSMENT','TRADE_PHYSICAL_RECEIPT'].includes(w.data.kind))continue;const old=get_('Cấu_Hình',w.data.id);if(w.data.kind==='TRADE_ASSESSMENT'){if(w.data.hash!==biDigest_(w.data.content)||old&&(old.hash!==w.data.hash||old.orderId&&old.orderId!==w.data.orderId))fail_('TRADE_ASSESSMENT_IMMUTABLE');}else if(old&&['orderId','assessmentId','receivedAt','receivedBy','evidence','customerConsentRevision','mode'].some(k=>old[k]!==w.data[k]))fail_('TRADE_RECEIPT_IMMUTABLE');}}
/** Recovery of an already durable refund must not be held hostage by a stale
 * stock-release write. Only suppress READY; never edit a ledger amount or grant
 * stock authority. The amended plan and reason are durable before replay. */
function biRecheckRefundRelease_(op){
 if(op.state!=='PREPARED'||op.actor!==ownerEmail_()||!op.writes.some(w=>w.table==='Thanh_Toán'&&w.data.kind==='REFUND'))return;
 const changes=[];
 for(let i=op.writes.length-1;i>=0;i--){const w=op.writes[i];if(w.table!=='Kho_Chiếc'||w.data.status!=='READY')continue;
  const current=get_('Kho_Chiếc',w.data.id);
  // An already applied identical release is idempotent; do not undo it.
  if(current&&biDigest_(current)===biDigest_(w.data))continue;
  const ow=op.writes.find(x=>x.table==='Đơn_Hàng'&&x.data.unitId===w.data.id);if(!ow||!ow.data.businessVersion)continue;
  const o=ow.data,prior=get_('Đơn_Hàng',o.id);
  const safe=current&&current.status==='RESERVED'&&current.orderId===o.id&&biOwned_(current)&&biOwned_(w.data)&&!biCustodyOpen_(o)&&!biTradeCustodyOpen_(o)&&!physicalSupportObligation_(o,op.writes);
  if(safe)continue;
  changes.push({unitId:w.data.id,reason:'REFUND_RELEASE_REQUIRES_REVIEW',suppressedWriteHash:biDigest_(w.data)});
  // Preserve the current unit exactly, including a different order's hold.
  op.writes.splice(i,1);
  if(prior&&prior.status==='PAYMENT_REVIEW')o.status=prior.status;
  o.closureReviewRequired=true;o.closureBlockers=[...new Set([...(o.closureBlockers||[]),'REFUND_RELEASE_REQUIRES_REVIEW'])];
  if(o.financialClosure)o.financialClosure.unitReleased=false;
  refreshMoney_(o,op.writes);op.result=publicOrder_(o,op.writes);
 }
 if(changes.length){op.recoveryAdjustments=(op.recoveryAdjustments||[]).concat([{at:now_(),reason:'PRESERVE_ACTUAL_REFUND_NOT_UNSAFE_READY',changes}]);put_('Yêu_Cầu_Xử_Lý',op);SpreadsheetApp.flush();}
}
