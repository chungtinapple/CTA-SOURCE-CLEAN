/** BI03. Delivery quotes are owner-issued capability records, bound to ONE unit
 * and one order. Quoting is not booking a carrier; no external API is called. */
function biDeliveryQuotePlan_(d,email){
 const u=get_('Kho_Chiếc',text_(d.unitId,60,true));if(!u||u.status!=='READY'||u.orderId)fail_('UNAVAILABLE');biRequireOwned_(u);
 if(!['STORE','DELIVERY'].includes(d.delivery)||!['MEETUP','SELF_DELIVERY','CARRIER'].includes(d.method))fail_('DELIVERY_NOT_APPROVED');
 if(d.COD===true)fail_('COD_NOT_APPROVED');
 if(d.delivery==='STORE'&&d.method!=='MEETUP'||d.delivery==='DELIVERY'&&d.method==='MEETUP')fail_('DELIVERY_METHOD_MISMATCH');
 if(d.method==='CARRIER')fail_('CARRIER_ACCEPTANCE_REQUIRED'); // factual acceptance remains an explicit live gate
 const originLabel=biText_(d.originLabel,160),destination=biText_(d.destination,400);
 if(d.originConfirmed!==true||/\bKTX\b|ký túc xá/i.test(originLabel))fail_('PUBLIC_ORIGIN_REQUIRED');
 const distanceKm=d.distanceKm;if(typeof distanceKm!=='number'||!Number.isFinite(distanceKm)||distanceKm<0||distanceKm>2000)fail_('DISTANCE_UNKNOWN');
 const referenceFee=biMoney_(d.referenceFee),surcharge=biMoney_(d.surcharge),shopSupport=biMoney_(d.shopSupport),customerFee=biMoney_(d.customerFee);
 if(referenceFee+surcharge-shopSupport!==customerFee||shopSupport>referenceFee+surcharge||customerFee>5000000)fail_('DELIVERY_FEE_INCONSISTENT');
 const pricingBasis=String(d.pricingBasis||'');
 if(d.method==='SELF_DELIVERY'){
  if(distanceKm<10){if(d.freeConditionsConfirmed!==true||customerFee!==0||pricingBasis!=='FREE_BELOW_10KM')fail_('FREE_DELIVERY_CONDITIONS_REQUIRED');}
  else if(pricingBasis!=='GRAB_REFERENCE'||d.referenceService!=='GrabExpress')fail_('DELIVERY_REFERENCE_REQUIRED');
 }else if(pricingBasis!=='MEETUP_AGREED'||customerFee!==0)fail_('MEETUP_FEE_REQUIRED');
 const expiresAt=String(d.expiresAt||'');if(!Number.isFinite(Date.parse(expiresAt))||Date.parse(expiresAt)<=Date.now()||Date.parse(expiresAt)>Date.now()+86400000)fail_('DELIVERY_QUOTE_EXPIRY_INVALID');
 const id=id_('DQ'),tokenHash=requireCapability_(d),content={unitId:u.id,productId:u.productId,delivery:d.delivery,method:d.method,originLabel,destination,distanceKm,referenceFee,surcharge,shopSupport,customerFee,pricingBasis,referenceService:text_(d.referenceService,80,false),quotedAt:now_(),expiresAt,COD:false};
 const r={id,kind:'DELIVERY_QUOTE',content,contentHash:biDigest_(content),tokenHash,state:'CONFIRMED',createdAt:now_(),createdBy:email,evidence:biEvidence_(d.evidence),originEvidence:biEvidence_(d.originEvidence),freeConditionsConfirmed:d.freeConditionsConfirmed===true};
 return{writes:[{table:'Cấu_Hình',data:r},auditWrite_('DELIVERY_QUOTE_CREATED',id,email)],result:{id,hash:r.contentHash,accessKey:d.accessKey,fee:customerFee,expiresAt}};
}
function biDeliveryQuote_(d,u){
 if(!d||!d.deliveryQuoteId||!d.deliveryQuoteKey)fail_('DELIVERY_QUOTE_REQUIRED');
 const q=capability_(get_('Cấu_Hình',text_(d.deliveryQuoteId,100,true)),d.deliveryQuoteKey);
 if(q.kind!=='DELIVERY_QUOTE'||q.contentHash!==biDigest_(q.content)||q.state!=='CONFIRMED')fail_('DELIVERY_QUOTE_INVALID');
 if(Date.parse(q.content.expiresAt)<=Date.now())fail_('DELIVERY_QUOTE_EXPIRED');
 if(q.content.unitId!==u.id||q.content.productId!==u.productId||q.content.delivery!==d.delivery)fail_('DELIVERY_QUOTE_SCOPE');
 if(q.orderId)fail_('DELIVERY_QUOTE_USED');
 return q;
}
function biDeliveryQuoteView_(d){const q=capability_(get_('Cấu_Hình',text_(d.id,100,true)),d.accessKey);if(q.kind!=='DELIVERY_QUOTE'||q.contentHash!==biDigest_(q.content))fail_('DELIVERY_QUOTE_INVALID');return{id:q.id,hash:q.contentHash,content:biClone_(q.content),usable:q.state==='CONFIRMED'&&!q.orderId&&Date.parse(q.content.expiresAt)>Date.now()};}
function biAttachDelivery_(o,u,d,writes){const q=biDeliveryQuote_(d,u);o.deliveryQuote={id:q.id,hash:q.contentHash,content:biClone_(q.content)};o.paymentMethod=d.paymentMethod||'BANK_TRANSFER';if(!biPolicy_().content.paymentMethods.includes(o.paymentMethod))fail_('PAYMENT_METHOD_NOT_APPROVED');
 if(o.delivery==='DELIVERY'&&text_(d.address,400,true)!==q.content.destination)fail_('DELIVERY_ADDRESS_CHANGED');
 q.orderId=o.id;q.usedAt=now_();writes.push({table:'Cấu_Hình',data:q});
 o.holdUntil=new Date(Math.min(Date.parse(o.holdUntil),Date.parse(q.content.expiresAt),Date.parse(activeBundle_().prices.updatedAt)+48*3600000)).toISOString();
 if(Date.parse(o.holdUntil)<=Date.now())fail_('HOLD_EXPIRED');
 if(biPolicy_().content.inspectBeforePayment)o.inspection={state:'NOT_STARTED',revision:0,custody:'SHOP',customerAccepted:false,acceptedOrderRevision:null,history:[]};
}
function biInspectionNeeded_(o){const s=o.policySnapshot;return !!(s&&s.content&&s.content.policy&&s.content.policy.content&&s.content.policy.content.inspectBeforePayment);}
function biInspectionAccepted_(o){return !!(o.inspection&&o.inspection.state==='CUSTOMER_ACCEPTED'&&o.inspection.customerAccepted&&o.inspection.acceptedOrderRevision===o.revision);}
function biCustodyOpen_(o){return !!(o.inspection&&['IN_TRANSIT','AWAITING_INSPECTION','CUSTOMER_ACCEPTED','REFUSED'].includes(o.inspection.state)&&o.inspection.custody!=='SHOP_RECHECKED');}
function biInspectionPlan_(d,email,customer){
 const o=customer?capability_(get_('Đơn_Hàng',text_(d.orderId,100,true)),d.accessKey):get_('Đơn_Hàng',text_(d.id,100,true));if(!o||!o.businessVersion||!biInspectionNeeded_(o))fail_('INSPECTION_PROTOCOL_REQUIRED');
 biVerifyContract_(o);const f=o.inspection;if(!f||d.revision!==f.revision)fail_('REVISION_CONFLICT');
 const state=String(d.state||'');const next={NOT_STARTED:['PREPARING'],PREPARING:['IN_TRANSIT','AWAITING_INSPECTION','REFUSED'],IN_TRANSIT:['AWAITING_INSPECTION','REFUSED','RETURN_CHECKED'],AWAITING_INSPECTION:['CUSTOMER_ACCEPTED','REFUSED','RETURN_CHECKED'],CUSTOMER_ACCEPTED:['REFUSED','RETURN_CHECKED'],REFUSED:['RETURN_CHECKED']};
 if(!(next[f.state]||[]).includes(state))fail_('INVALID_INSPECTION_TRANSITION');
 if(customer&&!['CUSTOMER_ACCEPTED','REFUSED'].includes(state))fail_('FORBIDDEN');
 const u=get_('Kho_Chiếc',o.unitId),writes=[];
 if(!u||u.orderId!==o.id||u.status!=='RESERVED'||o.completedAt||o.returnId)fail_('INSPECTION_STOCK_MISMATCH');
 if(!['REFUSED','RETURN_CHECKED'].includes(state)&&(!['RESERVED','PROCESSING'].includes(o.status)||o.holdExpired||Date.parse(o.holdUntil)<=Date.now()))fail_('ORDER_NOT_INSPECTABLE');
 if(state==='CUSTOMER_ACCEPTED'&&(o.acceptedRevision!==o.revision||d.confirm!==true))fail_('CUSTOMER_ACCEPTANCE_REQUIRED');
 const evidence=biEvidence_(d.evidence);if(f.history.length>=30)fail_('INSPECTION_HISTORY_LIMIT');
 f.revision++;f.state=state;f.history.push({state,at:now_(),actor:email||'CUSTOMER',evidence,orderRevision:o.revision});
 if(['IN_TRANSIT','AWAITING_INSPECTION','CUSTOMER_ACCEPTED'].includes(state))f.custody='SHOP_CARRYING_NOT_HANDED_OVER';
 if(state==='CUSTOMER_ACCEPTED'){f.customerAccepted=true;f.acceptedOrderRevision=o.revision;f.acceptedAt=now_();}
 if(state==='REFUSED'){
  f.customerAccepted=false;f.custody='RETURN_INSPECTION_REQUIRED';o.status='CANCELLED';o.cancelledAt=now_();o.cancelReason='Khách từ chối nhận: '+evidence;
  u.checked=false;refreshMoney_(o,[]);voidIntents_(o,writes);if(o.netReceived>0)o.paymentStatus='REFUND_PENDING';
 }
 if(state==='RETURN_CHECKED'){
  if(customer||d.checked!==true||d.returnedToShop!==true)fail_('PHYSICAL_RECHECK_REQUIRED');
  f.custody='SHOP_RECHECKED';f.customerAccepted=false;u.checked=true;u.source.inspectionEvidence=evidence;
  if(!['CANCELLED','EXPIRED','REFUNDED','PAYMENT_REVIEW'].includes(o.status)){o.status='CANCELLED';o.cancelledAt=now_();o.cancelReason='Đã thu hồi máy trước bàn giao';}
  writes.push({table:'Kho_Chiếc',data:u});
  // The closure reads the planned unit below; financial settlement remains required.
  refreshMoney_(o,[]);voidIntents_(o,writes);if(o.netReceived>0)o.paymentStatus='REFUND_PENDING';
  reservationClosure_(o,writes,email);
 }
 if(state!=='RETURN_CHECKED')writes.push({table:'Kho_Chiếc',data:u});
 writes.push({table:'Đơn_Hàng',data:o},auditWrite_('INSPECTION_'+state,o.id,email||'CUSTOMER'));return{writes,result:publicOrder_(o)};
}
function biInspectionPublic_(o){if(!o.inspection)return null;return{state:o.inspection.state,revision:o.inspection.revision,customerAccepted:o.inspection.customerAccepted===true,awaitingPayment:biInspectionAccepted_(o)&&o.paymentStatus!=='PAID',handedOver:!!o.completedAt};}
function biCashReceipt_(d,email){
 const o=get_('Đơn_Hàng',text_(d.id,100,true));if(!o||!o.businessVersion)fail_('CASH_ORDER_REQUIRED');
 if(d.counted!==true||d.receivedFromCustomer!==true)fail_('CASH_RECEIPT_EVIDENCE_REQUIRED');
 const amount=biMoney_(d.amount,1),reference=biText_(d.reference,120),evidence=biEvidence_(d.evidence),stamp=now_(),h=hash_('CASH:'+reference.toUpperCase()),id='CASH-'+h;
 if(get_('Thanh_Toán',id)||get_('Thanh_Toán','CASHREFUND-'+h))fail_('DUPLICATE_CASH_REFERENCE');
 refreshMoney_(o,[]);const reasons=[],u=get_('Kho_Chiếc',o.unitId),c=cfg_(),contractProblem=biContractProblem_(o);if(contractProblem)reasons.push(contractProblem);
 if(!c.payments||!biEnabled_(c))reasons.push('COLLECTION_DISABLED');
 if(!collectionOpen_(o)||!u||u.status!=='RESERVED'||u.orderId!==o.id)reasons.push('HOLD_NOT_VALID');
 if(o.acceptedRevision!==o.revision)reasons.push('REVISION_NOT_ACCEPTED');
 if(!['ADVANCE','BALANCE'].includes(d.purpose))fail_('CASH_PURPOSE_REQUIRED');
 if(d.purpose==='ADVANCE'&&amount>depositRemaining_(o))reasons.push('OVERPAYMENT');
 if(d.purpose==='BALANCE'&&biInspectionNeeded_(o)&&!biInspectionAccepted_(o))reasons.push('INSPECTION_NOT_ACCEPTED');
 if(amount>o.total-o.eligibleReceived)reasons.push('OVERPAYMENT');
 if(o.needsResolution)reasons.push('UNRESOLVED_PREVIOUS_CASH');
 const r={id,createdAt:stamp,orderId:o.id,kind:'RECEIPT',amount,status:'CONFIRMED',method:'CASH',bankRef:'',cashReference:reference,evidence,confirmedBy:email,receivedAt:stamp,reconciliation:reasons.length?'REVIEW':'ELIGIBLE',eligibleAmount:reasons.length?0:amount,refundedAmount:0,refundedEligible:0,reasons,purpose:d.purpose};
 const writes=[{table:'Thanh_Toán',data:r}];if(reasons.length)writes.push({table:'Thanh_Toán',data:{id:'CASHCASE-'+h,createdAt:stamp,orderId:o.id,receiptId:id,kind:'CASE',status:'OPEN',amount,remaining:amount,reasons,history:[]}});
 refreshMoney_(o,writes);voidIntents_(o,writes);if(!o.needsResolution&&o.paymentStatus==='PAID'&&o.status==='RESERVED')o.status='PROCESSING';
 writes.push({table:'Đơn_Hàng',data:o},auditWrite_('CASH_ACTUALLY_RECEIVED',o.id,email));return{writes,result:publicOrder_(o)};
}
function biDeliveryPlan_(action,d,email){
 if(action==='business.delivery.quote')return biDeliveryQuotePlan_(d,email);
 if(action==='business.delivery.progress')return biInspectionPlan_(d,email,false);
 if(action==='business.cash.receive')return biCashReceipt_(d,email);
 if(action==='business.cash.refund')return confirmRefund_({...d,method:'CASH'},email);
 if(action==='business.cash.resolve')return resolveMoney_(d,email);
 fail_('INVALID_ADMIN_ACTION');
}
function biDeliveryValidatePlan_(op){for(const w of op.writes){if(w.table==='Cấu_Hình'&&w.data.kind==='DELIVERY_QUOTE'){
 const old=get_(w.table,w.data.id);if(w.data.contentHash!==biDigest_(w.data.content))fail_('DELIVERY_QUOTE_INVALID');
 if(old&&(old.contentHash!==w.data.contentHash||old.tokenHash!==w.data.tokenHash||old.orderId&&old.orderId!==w.data.orderId))fail_('IMMUTABLE_DELIVERY_QUOTE');
}}}
