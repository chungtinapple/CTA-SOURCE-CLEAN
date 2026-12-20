/**
 * CHUNG TÍN APPLE 2.0 — Google Apps Script V8, bound to a private Google Sheet.
 * Install ALL .gs and .html files from integrations, including Checkout.gs, alongside this file.
 * All business mutations run under the SAME script lock and durable write-ahead journal.
 * No bank API, paid service, Node server or public administrative endpoint is required.
 * Private functions end in '_' and cannot be invoked by google.script.run.
 */
const CT_SCHEMA_ = 2;
const CT_TABLES_ = {
  'Leads':['id','createdAt','customerName','phone','model','storage','status','firstContactAt','owner','data'],
  'Báo_Giá':['id','createdAt','leadId','priceVersion','ruleVersion','kind','finalMin','finalMax','expiresAt','data'],
  'Kho_Chiếc':['id','productId','color','storage','battery','status','orderId','holdUntil','location','cost','data'],
  'Đơn_Hàng':['id','createdAt','unitId','productId','status','paymentStatus','total','received','holdUntil','data'],
  'Thanh_Toán':['id','createdAt','orderId','kind','amount','status','bankRef','confirmedBy','receivedAt','data'],
  'Bảo_Hành':['id','orderId','unitId','createdAt','expiresAt','status','data'],
  'Bảng_Giá':['id','createdAt','state','hash','ruleVersion','data'],
  'Quy_Tắc':['id','createdAt','hash','data'],
  'Bị_Chặn':['id','createdAt','reason','subjectHash','data'],
  'Nhật_Ký_Hệ_Thống':['id','createdAt','event','entityId','actor','data'],
  'Yêu_Cầu_Xử_Lý':['id','createdAt','state','hash','actor','data'],
  'Cấu_Hình':['id','updatedAt','data'],
  'Tổng_Quan':['id','updatedAt','value','data']
};
const CT_PUBLIC_ACTIONS_ = ['operation.get','catalog','order.preview','lead.options','lead.preview','lead.history','lead.create','lead.get','order.create','order.get','order.accept','payment.create','payment.get','payment.notify','warranty.get','support.create','lead.update','event.record','unit.photos.get','unit.photo.get','support.get','support.list','support.message','order.activity','delivery.quote.get','payment.history.get','payment.history','order.inspection'];

function fail_(code) { const e = new Error(code); e.code = code; throw e; }
function now_() { return new Date().toISOString(); }
function id_(prefix) { return prefix + '-' + Utilities.getUuid().replace(/-/g,'').toUpperCase(); }
function hash_(s) { return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256,String(s),Utilities.Charset.UTF_8).map(b => ((b+256)%256).toString(16).padStart(2,'0')).join(''); }
function props_() { return PropertiesService.getScriptProperties(); }
function ss_() { const id = props_().getProperty('CT_SHEET_ID'); if (!id) fail_('NOT_CONFIGURED'); return SpreadsheetApp.openById(id); }
function table_(name) { if (!headers_(name)) fail_('INVALID_TABLE'); const sh = ss_().getSheetByName(name); if (!sh) fail_('SCHEMA_MISSING'); return sh; }
function text_(v, max, required) { const s = String(v == null ? '' : v).trim(); if (s.length > max || (required && !s)) fail_('INVALID_TEXT'); return s; }
function cell_(v) { const s = typeof v === 'object' ? JSON.stringify(v) : String(v == null ? '' : v); return /^[=+\-@\t\r]/.test(s) ? "'" + s : s; }
function plain_(v) { const s = String(v == null ? '' : v); return s.startsWith("'") ? s.slice(1) : s; }
function rows_(name) {
  const sh = table_(name), n = sh.getLastRow(); if (n < 2) return [];
  return sh.getRange(2, headers_(name).length, n-1, 1).getValues().filter(r => r[0]).map(r => JSON.parse(plain_(r[0])));
}
function rowNumber_(name, id) {
  const sh = table_(name); if (sh.getLastRow() < 2) return 0;
  const found = sh.getRange(2,1,sh.getLastRow()-1,1).createTextFinder(String(id)).matchEntireCell(true).useRegularExpression(false).findNext();
  return found ? found.getRow() : 0;
}
function get_(name, id) { const n = rowNumber_(name,id); return n ? JSON.parse(plain_(table_(name).getRange(n,headers_(name).length).getValue())) : null; }
function put_(name, obj) {
  if (!obj || typeof obj.id !== 'string' || obj.id.length > 180) fail_('INVALID_RECORD');
  const payload = JSON.stringify(obj); if (payload.length > 45000) fail_('RECORD_TOO_LARGE');
  const sh = table_(name), head = headers_(name), n = rowNumber_(name,obj.id) || sh.getLastRow()+1;
  ensureCapacity_(sh,n,head.length);
  sh.getRange(n,1,1,head.length).setNumberFormat('@').setValues([head.map(k => cell_(k === 'data' ? payload : obj[k]))]);
}
function cfg_() { const o = get_('Cấu_Hình','operating'); return o ? o.value : {}; }
function defaultConfig_() {
  return {leads:false,orders:false,payments:false,policiesApproved:false,liveAcceptance:false,commercialActivation:false,COD:false,tradeInEnabled:false,holdMinutes:null,depositVnd:null,
    storePickup:false,deliveryFeeVnd:null,quoteHoldHours:null,bankVerifiedHash:'',policyVersion:'',unitPhotosEnabled:false,unitPhotoPolicyVersion:'',manualTradeApprovalEnabled:false,manualTradePolicyVersion:'',manualTradeApprovalTypes:[],maxRows:5000};
}
function bankHash_() { return hash_(CTCore.canonical(CT_BRAND_.bank)); }
function owner_() {
  const actual = String(Session.getActiveUser().getEmail() || '').toLowerCase();
  const expected = String(props_().getProperty('CT_OWNER_EMAIL') || '').toLowerCase();
  // NEVER use getEffectiveUser(): a public web app runs with the owner's effective identity.
  if (!actual || !expected || actual !== expected) fail_('FORBIDDEN');
  return actual;
}
function auditWrite_(event, entityId, actor) {
  return {table:'Nhật_Ký_Hệ_Thống', data:{id:id_('LOG'),createdAt:now_(),event,entityId,actor:actor || 'PUBLIC'}};
}
function applyPlan_(op) {
  if (!Array.isArray(op.writes) || op.writes.length > 100) fail_('INVALID_PLAN');
  biRecheckRefundRelease_(op);
  if(op.id.startsWith('media-commit:'))mediaValidateCommit_(op);
  validateSupportClosurePlan_(op);
  biValidatePlan_(op);
  biSupplyValidatePlan_(op);biDeliveryValidatePlan_(op);biAftercareValidatePlan_(op);
  op.writes.forEach(w => {if(w.remove)deleteRecord_(w.table,w.data.id);else put_(w.table,w.data);});
  SpreadsheetApp.flush();
  op.writes.forEach(w => { if (w.remove ? !!get_(w.table,w.data.id) : CTCore.canonical(get_(w.table,w.data.id)) !== CTCore.canonical(w.data)) fail_('INCONSISTENT_WRITE'); });
  op.state = 'COMMITTED'; op.completedAt = now_(); put_('Yêu_Cầu_Xử_Lý',op); SpreadsheetApp.flush();
}
function recover_() {
  const pending = rows_('Yêu_Cầu_Xử_Lý').filter(o => o.state === 'PREPARED');
  if (pending.length > 20) fail_('RECOVERY_REQUIRED');
  pending.forEach(applyPlan_);
}
function tx_(key, requestHash, actor, build) {
  const prior = operation_(key);
  if (prior) { if (prior.hash !== requestHash) fail_('CONFLICT'); if (prior.state !== 'COMMITTED') fail_('PENDING'); return {status:'ALREADY_SAVED',data:prior.result}; }
  const p = build();
  const op = {id:key,createdAt:now_(),state:'PREPARED',hash:requestHash,actor:actor || 'PUBLIC',writes:p.writes,result:p.result};
  put_('Yêu_Cầu_Xử_Lý',op); SpreadsheetApp.flush(); // The entire plan is durable BEFORE the first business write.
  applyPlan_(op);
  return {status:'SAVED',data:p.result};
}
function expireHolds_() {
  const current = Date.now();
  rows_('Đơn_Hàng').filter(o => o.status === 'RESERVED' && Date.parse(o.holdUntil) <= current).forEach(o => {
    tx_('expire:'+o.id+':'+hash_(o.holdUntil).slice(0,16),hash_(o.holdUntil),'SYSTEM',() => {
      const writes = [];
      o.status='PAYMENT_REVIEW';o.holdExpired=true;
      refreshMoney_(o,[]);
      reservationClosure_(o,writes,'SYSTEM');
      voidIntents_(o,writes);
      writes.push({table:'Đơn_Hàng',data:o},auditWrite_('HOLD_EXPIRED',o.id,'SYSTEM'));
      return {writes,result:{id:o.id}};
    });
  });
}
function locked_(fn) {
  const lock = LockService.getScriptLock(); if (!lock.tryLock(5000)) fail_('BUSY');
  try { recover_(); expireHolds_(); return fn(); } finally { try { SpreadsheetApp.flush(); } finally { lock.releaseLock(); } }
}
function capability_(obj, token) {
  if (!obj || !/^[a-f0-9]{64}$/i.test(String(token || '')) || obj.tokenHash !== hash_(token)) fail_('NOT_FOUND_OR_FORBIDDEN');
  return obj;
}
function requireCapability_(d) { if (!/^[a-f0-9]{64}$/i.test(String(d.accessKey || ''))) fail_('INVALID_ACCESS_KEY'); return hash_(d.accessKey); }
function validateContact_(d) {
  const phone = String(d.customerPhone || '').replace(/[\s.()-]/g,'').replace(/^\+84/,'0');
  if (!/^0[35789]\d{8}$/.test(phone) || d.privacyConsent !== true) fail_('INVALID_CONTACT');
  return {phone,customerName:text_(d.customerName,80,true)};
}
function rate_(bucket, max, ttl) {
  const cache = CacheService.getScriptCache(), key = 'ct-rate:' + bucket;
  const value = Number(cache.get(key) || 0) + 1; if (value > max) fail_('BLOCKED'); cache.put(key,String(value),ttl);
}
function activeBundle_(version) {
  const rec = get_('Cấu_Hình','activePrice'); if (!rec || !rec.version) fail_('PRICE_NOT_READY');
  const bundle = get_('Bảng_Giá',rec.version); if (!bundle || bundle.state !== 'READY') fail_('PRICE_NOT_READY');
  if (version && version !== bundle.id) fail_('PRICE_VERSION_MISMATCH');
  validateBundle_(bundle.bundle);
  if (bundle.id !== bundle.bundle.priceVersion || bundle.hash !== bundle.bundle.hash ||
      bundle.ruleVersion !== bundle.bundle.ruleVersion || rec.hash !== bundle.hash) fail_('BUNDLE_RECORD_MISMATCH');
  const age = CTCore.freshness(bundle.bundle.prices.updatedAt,Date.now(),24,48);
  if (['INVALID','EXPIRED'].includes(age)) fail_('PRICE_EXPIRED');
  return bundle.bundle;
}
function price_(b, productId) {
  const p = b.prices.catalog[productId]; if (!p || p.available === false) fail_('UNAVAILABLE');
  return CTCore.money(p.price,300000);
}
function publicOrder_(o,writes) {
  const cash=o.cashReview||cashClassification_(o,ledger_(o,[])),contractProblem=biContractProblem_(o,writes);
  return {id:o.id,createdAt:o.createdAt,unitId:o.unitId,productId:o.productId,productName:o.productName,status:o.status,
    inspection:biInspectionPublic_(o),paymentMethod:o.paymentMethod||'BANK_TRANSFER',terms:biContractView_(o,writes),cashReview:cash,holdExpired:!!o.holdExpired,paymentStatus:o.paymentStatus,price:contractProblem?null:o.price,fee:contractProblem?null:o.fee,tradeCredit:contractProblem?null:(o.tradeCredit || 0),subsidy:contractProblem?null:(o.subsidy || 0),
    total:contractProblem?null:o.total,received:o.received,eligibleReceived:o.eligibleReceived||0,needsResolution:!!o.needsResolution,refunded:o.refunded||0,netReceived:o.netReceived===undefined?o.received-(o.refunded||0):o.netReceived,unallocatedReceived:o.unallocatedReceived===undefined?null:o.unallocatedReceived,unresolvedBalance:o.unresolvedBalance===undefined?null:o.unresolvedBalance,returnRefundTarget:o.returnRefundTarget==null?null:o.returnRefundTarget,returnRefunded:o.returnRefunded==null?null:o.returnRefunded,returnRefundDue:o.returnRefundDue==null?null:o.returnRefundDue,refundDue:o.refundDue==null?null:o.refundDue,legacyReturnReview:!!o.legacyReturnReview,contractReviewRequired:!!contractProblem,remaining:contractProblem?null:collectionOpen_(o)?Math.max(0,o.total-(o.eligibleReceived||0)):0,depositRemaining:contractProblem?null:depositRemaining_(o),depositTarget:contractProblem?null:o.depositTarget==null?null:o.depositTarget,depositRevision:o.depositRevision||o.revision,unresolvedCases:o.openCaseCount||0,canRequestBalance:!contractProblem&&(!biInspectionNeeded_(o)||biInspectionAccepted_(o)),canRequestPayment:!contractProblem&&collectionOpen_(o)&&(!o.businessVersion||biEnabled_(cfg_()))&&o.acceptedRevision===o.revision&&cfg_().payments===true&&cfg_().policiesApproved===true&&cfg_().liveAcceptance===true&&cfg_().bankVerifiedHash===bankHash_(),closureReviewRequired:!!o.closureReviewRequired,holdUntil:o.holdUntil,
    revision:o.revision,acceptedRevision:o.acceptedRevision,priceVersion:o.priceVersion,delivery:o.delivery,
    unitSnapshot:safeUnitSnapshot_(o.unitSnapshot),policyVersion:o.policyVersion || '',tracking:o.tracking || '',warrantyId:o.warrantyId || '',offerNote:o.offerNote || ''};
}
function publicLead_(o) { return leadView_(o); }
// Legacy photo URLs are private by default. Public imagery requires explicit, per-file approval.
function approvedUnitPhotos_(u){return unitPhotoProjection_(u);}
function publicUnit_(u,b) {
  return {id:u.id,productId:u.productId,productName:(b.products.products.find(p=>p.id===u.productId)||{}).name||'',color:u.color,storage:u.storage,battery:u.battery,condition:u.condition,
    repairs:u.repairs,accessories:u.accessories,photos:approvedUnitPhotos_(u).filter(p=>p.path).map(p=>p.path),photoAssets:approvedUnitPhotos_(u),photoKind:approvedUnitPhotos_(u).some(p=>p.kind==='ACTUAL')?'ACTUAL':'ILLUSTRATION',
    checked:u.checked===true,batteryVerified:u.batteryVerified!==false&&!!u.battery,colorVerified:u.colorVerified!==false&&!!u.color,conditionVerified:u.conditionVerified!==false&&!!u.condition,updatedAt:u.updatedAt||'',status:u.status,price:price_(b,u.productId),priceVersion:b.priceVersion,warrantyPolicy:u.warrantyPolicy || 'Xác nhận trước giao dịch'};
}
function leadCreate_(d,c,excludeId) {
  if (!c.leads || !c.policiesApproved || !c.liveAcceptance) fail_('FEATURE_DISABLED');
  biRequire_(c);
  const contact=validateContact_(d), tokenHash=requireCapability_(d), b=activeBundle_(text_(d.priceVersion,40,true));
  const input=tradeInput_(d);
  if (d.ruleVersion !== b.ruleVersion) fail_('RULE_VERSION_MISMATCH');
  const q=CTCore.quote(input,b.prices,b.rules);
  q.priceVersion=b.priceVersion; q.ruleVersion=b.ruleVersion; q.createdAt=now_();
  q.expiresAt=new Date(Math.min(Date.now()+24*3600000,Date.parse(b.prices.updatedAt)+48*3600000)).toISOString();
  q.kind='ESTIMATE'; q.id=id_('BG');q.leadRevision=1;q.previousQuoteId='';q.statusAtCreation='ESTIMATE';
  const id=id_('PH');
  const lead=Object.assign({id,createdAt:now_(),revision:1,status:'NEW',tokenHash,model:input.model,storage:input.storage,
    quoteId:q.id,quote:q,conditions:input,clientSeen:{finalMin:d.clientSeen && Number.isFinite(d.clientSeen.finalMin)?d.clientSeen.finalMin:null,finalMax:d.clientSeen && Number.isFinite(d.clientSeen.finalMax)?d.clientSeen.finalMax:null},
    note:text_(d.note,1000,false),region:text_(d.region || d.area,150,false),contactTime:text_(d.contactTime,120,false),channel:text_(d.channel,100,false),
    utmCampaign:text_(d.utmCampaign,120,false),parentId:text_(d.parentId,60,false),consentAt:now_(),policyVersion:c.policyVersion,owner:'',firstContactAt:''},contact);
  q.leadId=id; q.tokenHash=tokenHash;
  return {writes:[{table:'Leads',data:lead},{table:'Báo_Giá',data:q},auditWrite_('LEAD_SAVED',id),...notificationPlan_('LEAD',id,c)],result:publicLead_(lead)};
}
function orderCreate_(d,c) {
  if (!c.orders || !c.policiesApproved || !c.liveAcceptance || !Number.isInteger(c.holdMinutes) || c.holdMinutes < 1 || c.holdMinutes > 1440) fail_('FEATURE_DISABLED');
  if(d.checkoutVersion===undefined)fail_('CHECKOUT_VERSION_REQUIRED');
  biRequire_(c);
  const contact=validateContact_(d), tokenHash=requireCapability_(d), b=activeBundle_(text_(d.priceVersion,40,true));
  const unit=get_('Kho_Chiếc',text_(d.unitId,60,true));
  if (!unit || unit.status !== 'READY' || unit.checked !== true || unit.orderId) fail_('UNAVAILABLE');
  validateCheckout_(d,unit,b,c);
  biRequireOwned_(unit);biAdvanceCheck_(unit,c);
  const price=price_(b,unit.productId);
  const fee=checkoutTerms_(c,d.delivery,d,unit);
  if (d.expectedPrice !== price || d.expectedTotal !== price+fee) fail_('PRICE_CONFIRM_REQUIRED');
  const item=b.products.products.find(p => p.id === unit.productId);
  if (!item) fail_('UNKNOWN_PRODUCT');
  const id=id_('DH'), until=new Date(Date.now()+c.holdMinutes*60000).toISOString();
  const o=Object.assign({id,createdAt:now_(),unitId:unit.id,productId:unit.productId,productName:item.name,unitSnapshot:publicUnit_(unit,b),tokenHash,
    status:'RESERVED',paymentStatus:'UNPAID',price,fee,total:price+fee,tradeCredit:0,subsidy:0,received:0,refunded:0,
    holdUntil:until,priceVersion:b.priceVersion,ruleVersion:b.ruleVersion,revision:1,acceptedRevision:1,paymentLedgerVersion:2,eligibleReceived:0,needsResolution:false,depositTarget:c.depositVnd==null?null:Math.min(CTCore.money(c.depositVnd,1),price+fee),depositRevision:1,
    delivery:d.delivery,address:d.delivery === 'DELIVERY' ? text_(d.address,400,true) : '',policyVersion:c.policyVersion,bankVersion:CT_BRAND_.bank.version},contact);
  const contractWrites=[];biAttachDelivery_(o,unit,d,contractWrites);biReserveCapital_(o,unit,contractWrites);biAttachContract_(o,unit,c,contractWrites);
  unit.status='RESERVED';unit.orderId=id;unit.holdUntil=o.holdUntil;
  return {writes:[...contractWrites,{table:'Kho_Chiếc',data:unit},{table:'Đơn_Hàng',data:o},auditWrite_('ORDER_RESERVED',id),...notificationPlan_('ORDER',id,c)],result:publicOrder_(o,contractWrites)};
}
// Payment implementation is in Payments.gs (RC.2).
function acceptOrder_(d) {
  const o=capability_(get_('Đơn_Hàng',d.orderId),d.accessKey);
  if (!['RESERVED','PROCESSING'].includes(o.status) || d.revision !== o.revision || d.total !== o.total) fail_('OFFER_CHANGED');
  if(o.businessVersion){biVerifyContract_(o);if(d.termsConsent!==true||d.contractHash!==o.policySnapshot.hash)fail_('TERMS_CONFIRMATION_REQUIRED');}
  o.acceptedRevision=o.revision; o.acceptedAt=now_();
  return {writes:[{table:'Đơn_Hàng',data:o},auditWrite_('CUSTOMER_ACCEPTED_OFFER',o.id)],result:publicOrder_(o)};
}
function supportCreate_(d) {
  const o=capability_(get_('Đơn_Hàng',d.orderId),d.accessKey);
  const id=id_('HT'), w={id,orderId:o.id,unitId:o.unitId,createdAt:now_(),tokenHash:o.tokenHash,status:'REQUESTED',
    kind:text_(d.kind,30,true),issue:text_(d.issue,1000,true),revision:1,history:[],expiresAt:'',
    requestStage:o.status,requestClassification:(o.completedAt||o.returnId||o.warrantyId)?'AFTER_SALE_REQUEST':'PRE_SALE_REQUEST',
    physicalState:'UNVERIFIED_REQUEST'};
  if (!['WARRANTY','RETURN','CANCEL','PRIVACY','CONSULT','DELIVERY','PAYMENT','COMPLAINT'].includes(w.kind)) fail_('INVALID_SUPPORT_KIND');
  return {writes:[{table:'Bảo_Hành',data:w},auditWrite_('SUPPORT_REQUESTED',id)],result:supportView_(w)};
}
function rpcResponse_(status, requestId, data, code) { return {schemaVersion:2,status,requestId:requestId || '',serverTime:now_(),data:data || null,code:code || ''}; }
function publicRpc(request) {
  let key='', prepared=false;
  try {
    if (!request || typeof request !== 'object' || Array.isArray(request) || JSON.stringify(request).length > 18000) fail_('INVALID_REQUEST');
    key=text_(request.requestId,100,true);
    if (!/^[a-f0-9-]{32,64}$/i.test(key) || !CT_PUBLIC_ACTIONS_.includes(request.action)) fail_('INVALID_REQUEST');
    const d=request.data || {}, c0=Object.assign({},d); delete c0.clientAgeMs;
    const digest=hash_(CTCore.canonical({action:request.action,data:c0}));
    return locked_(() => {
      const c=cfg_(), isRead=['operation.get','catalog','order.preview','lead.options','lead.preview','lead.history','lead.get','order.get','payment.get','warranty.get','support.get','support.list','order.activity','unit.photos.get','unit.photo.get','delivery.quote.get','payment.history.get','payment.history'].includes(request.action);
      if (isRead) {
        rate_('read-global',150,60);
        let result;
        if (request.action === 'operation.get') {
          const op=operation_(text_(d.operationId,100,true)), h=requireCapability_(d);
          if(!op || op.actor!=='PUBLIC' || !((op.writes||[]).some(w=>w.data&&w.data.tokenHash===h)||(op.accessHashes||[]).includes(h)||accessForOperation_(op,d))) fail_('NOT_FOUND_OR_FORBIDDEN');
          if(op.state!=='COMMITTED') fail_('PENDING');
          checkLeadReplay_(op,d);
          result={id:op.result.id,state:op.state,result:op.result};
        } else if(request.action==='delivery.quote.get'){ result=biDeliveryQuoteView_(d);
        } else if (request.action === 'catalog') {
          const b=activeBundle_();
          result={id:'catalog-current',priceVersion:b.priceVersion,ruleVersion:b.ruleVersion,updatedAt:b.prices.updatedAt,verifiedAt:now_(),validUntil:new Date(Date.now()+60000).toISOString(),
            units:rows_('Kho_Chiếc').filter(u => u.status === 'READY' && u.checked === true && biOwned_(u) && b.prices.catalog[u.productId] && b.prices.catalog[u.productId].available !== false).map(u => publicUnit_(u,b)),
            policy:{perOrderDeliveryQuoteRequired:true,storePickup:c.storePickup,deliveryFeeVnd:c.deliveryFeeVnd,holdMinutes:c.holdMinutes,depositVnd:c.depositVnd,policyVersion:c.policyVersion},ordersEnabled:checkoutEnabled_(c)};
        } else if (request.action === 'order.preview') result=checkoutPreview_(d,c);
        else if (request.action === 'lead.options') result=leadOptions_(d,c);
        else if (request.action === 'lead.preview') result=leadPreview_(d,c);
        else if (request.action === 'lead.history') result=leadHistory_(d);
        else if (request.action === 'lead.get') result=publicLead_(capability_(get_('Leads',d.id),d.accessKey));
        else if (request.action === 'order.get') {const order=capability_(get_('Đơn_Hàng',d.id),d.accessKey);if(order.businessVersion&&(!order.policySnapshot||!order.policySnapshot.content||order.policySnapshot.hash!==biDigest_(order.policySnapshot.content)))fail_('POLICY_SNAPSHOT_INVALID');refreshMoney_(order,[]);result=publicOrder_(order);}
        else if(request.action==='payment.history.get')result=paymentHistoryView_(d);
        else if(request.action==='payment.history')result=biPaymentHistory_(d);
        else if(request.action==='unit.photos.get')result=unitPhotosGet_(d);
        else if(request.action==='unit.photo.get')result=unitPhotoGet_(d);
        else if(request.action==='support.list')result=supportList_(d);
        else if(request.action==='order.activity')result=orderActivity_(d);
        else if (request.action === 'payment.get') result=paymentView_(d,c);
        else result=supportView_(supportAccess_(d.id,d.accessKey),d);
        return rpcResponse_('OK',key,result);
      }
      // Check durable replay BEFORE consuming the create-rate quota.
      const old=operation_(key);
      if (old) { if (old.hash !== digest) fail_('CONFLICT'); checkLeadReplay_(old,d); return rpcResponse_(old.state === 'COMMITTED' ? 'ALREADY_SAVED' : 'PENDING',key,old.state === 'COMMITTED' ? old.result : null); }
      if (d.website) { put_('Bị_Chặn',{id:id_('BLOCK'),createdAt:now_(),reason:'HONEYPOT',subjectHash:hash_(String(d.customerPhone || ''))}); fail_('BLOCKED'); }
      rate_('new-global',40,600);
      if (d.customerPhone) rate_('phone:'+hash_(String(d.customerPhone).replace(/\D/g,'')),3,3600);
      if (table_('Yêu_Cầu_Xử_Lý').getLastRow() > (c.maxRows || 5000)) fail_('ARCHIVE_REQUIRED');
      const res=tx_(key,digest,'PUBLIC',() => {
        switch (request.action) {
          case 'lead.create':return leadCreate_(d,c);
          case 'lead.update':return leadUpdate_(d,c);
          case 'event.record':return eventPlan_(d,c);
          case 'order.create':return orderCreate_(d,c);
          case 'order.accept':return acceptOrder_(d);
          case 'order.inspection':return biInspectionPlan_(d,'CUSTOMER',true);
          case 'payment.create':return paymentCreate_(d,c);
          case 'payment.notify':return notifyPayment_(d,c);
          case 'support.create':return supportCreate_(d);
          case 'support.message':return customerSupportMessage_(d);
          default:fail_('INVALID_REQUEST');
        }
      });
      return rpcResponse_(res.status,key,res.data);
    });
  } catch(e) {
    try { prepared=!!key && !!get_('Yêu_Cầu_Xử_Lý',key); } catch(ignore) {}
    const code=e.code || 'SYSTEM_ERROR';
    const status=prepared && !['CONFLICT','BLOCKED'].includes(code) ? 'PENDING' : code === 'CONFLICT' ? 'CONFLICT' : code === 'BLOCKED' ? 'BLOCKED' : code === 'BUSY' ? 'BUSY' : code === 'SYSTEM_ERROR' ? 'ERROR' : 'INVALID';
    return rpcResponse_(status,key,null,code);
  }
}
function jsonForHtml_(data) { return JSON.stringify(data).replace(/</g,'\\u003c').replace(/\u2028/g,'\\u2028').replace(/\u2029/g,'\\u2029'); }
function portal_(boot) {
  const t=HtmlService.createTemplateFromFile('Portal'); t.boot=jsonForHtml_(boot || {}); t.brand=jsonForHtml_(CT_BRAND_);
  return t.evaluate().setTitle('CHUNG TÍN APPLE | Giao dịch an toàn').addMetaTag('viewport','width=device-width, initial-scale=1');
}
function include_(file) { if (!['Qr'].includes(file)) fail_('INVALID_TEMPLATE'); return HtmlService.createHtmlOutputFromFile(file).getContent(); }
function doGet(e) {
  const p=e && e.parameter || {};
  if(p.view==='admin'){const email=owner_(),nonce=Utilities.getUuid()+Utilities.getUuid();CacheService.getScriptCache().put('admin:'+hash_(nonce),email,1800);const t=HtmlService.createTemplateFromFile('Admin');t.nonce=jsonForHtml_(nonce);t.brand=jsonForHtml_(CT_BRAND_);return t.evaluate().setTitle('CHUNG TÍN APPLE — Quản lý').addMetaTag('viewport','width=device-width, initial-scale=1');}
  return portal_({view:['order','lookup','payment','warranty'].includes(p.view) ? p.view : 'lookup',productId:String(p.productId || '').replace(/[^a-z0-9_]/g,'').slice(0,80),unitId:String(p.unitId || '').replace(/[^A-Za-z0-9_-]/g,'').slice(0,60)});
}
function doPost(e) {
  // Navigation POST renders a REVIEW page. It does NOT save the lead, create an order, or confirm payment.
  try {
    const raw=e && e.parameter && e.parameter.handoff;
    if (raw && raw.length < 16000) return portal_({view:'lead',draft:JSON.parse(raw)});
    // Public static pages may read the safe inventory projection. Mutations stay
    // on HtmlService/google.script.run; no unreadable no-cors success fallback.
    if(e && e.postData && e.postData.contents && e.postData.contents.length < 18000){
      const request=JSON.parse(e.postData.contents);
      if(['catalog','unit.photos.get','unit.photo.get','delivery.quote.get','payment.history.get','payment.history'].includes(request.action))return ContentService.createTextOutput(JSON.stringify(publicRpc(request))).setMimeType(ContentService.MimeType.JSON);
    }
    return ContentService.createTextOutput(JSON.stringify(rpcResponse_('INVALID','',null,'USE_HTML_SERVICE'))).setMimeType(ContentService.MimeType.JSON);
  } catch(ignore) { return portal_({view:'lookup',error:'Dữ liệu chuyển tiếp không hợp lệ. Vui lòng quay lại website.'}); }
}

/* -------------------- Owner-only administration -------------------- */
function setup_() {
  const email=String(Session.getActiveUser().getEmail() || '').toLowerCase(); if (!email) fail_('OWNER_IDENTITY_REQUIRED');
  const ss=SpreadsheetApp.getActiveSpreadsheet(); if (!ss) fail_('RUN_IN_BOUND_SHEET');
  const oldOwner=props_().getProperty('CT_OWNER_EMAIL'); if (oldOwner && oldOwner !== email) fail_('FORBIDDEN');
  // Validate ALL existing headers before changing anything. Never overwrite a legacy Leads table.
  Object.keys(CT_TABLES_).forEach(name => {
    const sh=ss.getSheetByName(name); if (sh && sh.getLastRow() > 0) {
      const head=sh.getRange(1,1,1,Math.max(sh.getLastColumn(),headers_(name).length)).getValues()[0];
      if (JSON.stringify(head) !== JSON.stringify(CT_TABLES_[name])) fail_('LEGACY_SCHEMA_CREATE_NEW_WORKBOOK');
    }
  });
  props_().setProperties({CT_OWNER_EMAIL:email,CT_SHEET_ID:ss.getId()});
  ss.setSpreadsheetTimeZone('Asia/Ho_Chi_Minh');
  Object.keys(CT_TABLES_).forEach(name => {
    let sh=ss.getSheetByName(name); if (!sh) sh=ss.insertSheet(name);
    if (sh.getLastRow() === 0) sh.getRange(1,1,1,headers_(name).length).setValues([CT_TABLES_[name]]);
    sh.setFrozenRows(1); sh.getRange(1,1,1,headers_(name).length).setFontWeight('bold');
    sh.setColumnWidths(1,headers_(name).length,150); sh.setColumnWidth(headers_(name).length,350);
    const existing=sh.getProtections(SpreadsheetApp.ProtectionType.SHEET);
    const protection=existing.length ? existing[0] : sh.protect().setDescription('CT Apple: chỉ sửa bằng menu nghiệp vụ');
    protection.setWarningOnly(false); protection.addEditor(email);
    const others=protection.getEditors().filter(u => u.getEmail().toLowerCase() !== email); if (others.length) protection.removeEditors(others);
    if (protection.canDomainEdit()) protection.setDomainEdit(false);
  });
  if (!get_('Cấu_Hình','operating')) put_('Cấu_Hình',{id:'operating',updatedAt:now_(),value:defaultConfig_()});
  put_('Cấu_Hình',{id:'brand',updatedAt:now_(),value:CT_BRAND_});
  SpreadsheetApp.flush(); onOpen();
  return 'Đã khởi tạo. Chưa bật nhận phiếu, đơn hàng hoặc thanh toán.';
}
function onOpen() {
  const ui=SpreadsheetApp.getUi();
  const menu=ui.createMenu('CHUNG TÍN APPLE — QUẢN LÝ');
  ['Tổng quan','Phiếu mới / CRM','Quản lý kho','Quản lý đơn','Xác nhận thanh toán','Giao nhận / Hủy / Hoàn','Bảo hành','Đồng bộ bảng giá','Cấu hình / Nghiệm thu','Kiểm tra / Sao lưu'].forEach(label => menu.addItem(label,'openAdmin_'));
  menu.addToUi();
}
function openAdmin_() {
  const email=owner_(), nonce=Utilities.getUuid()+Utilities.getUuid();
  CacheService.getScriptCache().put('admin:'+hash_(nonce),email,1800);
  const t=HtmlService.createTemplateFromFile('Admin');t.nonce=jsonForHtml_(nonce);t.brand=jsonForHtml_(CT_BRAND_);
  SpreadsheetApp.getUi().showSidebar(t.evaluate().setTitle('CHUNG TÍN APPLE 2.0'));
}
function adminAuth_(nonce) { const email=owner_(); if (!nonce || CacheService.getScriptCache().get('admin:'+hash_(nonce)) !== email) fail_('ADMIN_SESSION_EXPIRED'); return email; }
function validate17eTradeData_(trade) {
  if (!trade || typeof trade !== 'object' || Array.isArray(trade)) fail_('INVALID_17E_DATA');
  if (!Object.prototype.hasOwnProperty.call(trade, 'iPhone 17e')) return;
  const row = trade['iPhone 17e'], allowed = ['256GB','512GB'];
  if (!row || typeof row !== 'object' || !row.prices || typeof row.prices !== 'object' || Array.isArray(row.prices)) fail_('INVALID_17E_DATA');
  if (!allowed.includes(row.pop)) fail_('INVALID_17E_DEFAULT');
  if (!allowed.every(s => Object.prototype.hasOwnProperty.call(row.prices, s))) fail_('INVALID_17E_DATA');
  Object.keys(row.prices).forEach(s => {
    const value = row.prices[s];
    if (!allowed.includes(s) && value !== null) fail_('INVALID_17E_CAPACITY');
    if (allowed.includes(s) && value !== null &&
        (!Number.isSafeInteger(value) || value < 1 || value > 100000000)) fail_('INVALID_17E_PRICE');
  });
}
function validateBundle_(b) {
  if (!b || b.schemaVersion !== 2 || !/^P-[a-f0-9]{16}$/.test(b.priceVersion) || !/^R-[a-f0-9]{16}$/.test(b.ruleVersion)) fail_('INVALID_BUNDLE');
  const clean={schemaVersion:b.schemaVersion,prices:b.prices,rules:b.rules,products:b.products};
  if (hash_(CTCore.canonical(clean)) !== b.hash || b.priceVersion !== 'P-'+b.hash.slice(0,16)) fail_('BUNDLE_HASH_MISMATCH');
  if (b.ruleVersion !== 'R-'+hash_(CTCore.canonical(b.rules)).slice(0,16)) fail_('RULE_HASH_MISMATCH');
  if (JSON.stringify(b).length > 35000) fail_('BUNDLE_TOO_LARGE');
  validate17eTradeData_(b.prices && b.prices.tradeIn);
  Object.keys(b.prices.catalog).forEach(k => CTCore.money(b.prices.catalog[k].price,300000));
  Object.values(b.prices.tradeIn).forEach(v => Object.values(v.prices).forEach(p => { if (p !== null) CTCore.money(p,1); }));
  const seen=new Set(); b.products.products.forEach(p => { if (!/^[a-z0-9_]+$/.test(p.id) || seen.has(p.id) || !b.prices.catalog[p.id]) fail_('INVALID_PRODUCT');seen.add(p.id); });
  if (CTCore.freshness(b.prices.updatedAt,Date.now(),24,48) === 'INVALID') fail_('INVALID_PRICE_TIME');
}
function adminPlan_(action,d,email) {
  const stamp=now_(), writes=[]; let result;
  if(action.startsWith('business.trade.')||action==='business.inventory.recheck'||action==='business.aftercare.configure')return biAftercarePlan_(action,d,email);
  if(action.startsWith('business.'))return action.startsWith('business.capital.')||action.startsWith('business.supplierHold.')?biCapitalPlan_(action,d,email):action.startsWith('business.delivery.')||action.startsWith('business.cash.')?biDeliveryPlan_(action,d,email):biPolicyPlan_(action,d,email);
  if(action==='order.create')return orderCreate_(d,cfg_());
  if(action==='quote.approve')return approveQuote_(d,email);
  if(['unitPhoto.approve','unitPhoto.revoke','unitPhoto.update'].includes(action))return unitMediaPlan_(action,d,email);
  if(action==='support.reply')return ownerSupportReply_(d,email);
  if(action==='lead.inspect')return inspectTradeLead_(d,email);
  if(action==='crm.attribution.update')return attributionUpdate_(d,email);
  if(action==='archive.apply')return archiveApply_(d,email);
  if(action==='privacy.apply')return privacyApply_(d,email);
  if(action==='return.adopt.apply')return adoptLegacyReturn_(d,email);
  if(action==='return.receive')return receiveReturn_(d,email);
  if(action==='return.restock')return restockReturn_(d,email);
  if (action === 'price.stage') {
    const b=typeof d.bundle === 'string' ? JSON.parse(d.bundle) : d.bundle;validateBundle_(b);
    const existing=get_('Bảng_Giá',b.priceVersion); if (existing && existing.hash !== b.hash) fail_('PRICE_VERSION_CONFLICT');
    writes.push({table:'Bảng_Giá',data:{id:b.priceVersion,createdAt:stamp,state:'READY',hash:b.hash,ruleVersion:b.ruleVersion,bundle:b}},
      {table:'Quy_Tắc',data:{id:b.ruleVersion,createdAt:stamp,hash:hash_(CTCore.canonical(b.rules)),rules:b.rules}});
    result={id:b.priceVersion,hash:b.hash};
  } else if (action === 'price.activate') {
    const b=get_('Bảng_Giá',d.version); if (!b || b.state !== 'READY') fail_('PRICE_NOT_READY');
    validateBundle_(b.bundle); // READY is not proof of semantic validity; old staging may predate this guard.
    if (b.id !== b.bundle.priceVersion || b.hash !== b.bundle.hash || b.ruleVersion !== b.bundle.ruleVersion) fail_('BUNDLE_RECORD_MISMATCH');
    if (['INVALID','EXPIRED'].includes(CTCore.freshness(b.bundle.prices.updatedAt,Date.now()))) fail_('PRICE_EXPIRED');
    writes.push({table:'Cấu_Hình',data:{id:'activePrice',updatedAt:stamp,version:b.id,hash:b.hash}}); result={id:b.id,hash:b.hash};
  } else if (action === 'config.save') {
    const c=Object.assign({},cfg_()), incoming=d.value || {};
    ['leads','orders','payments','policiesApproved','liveAcceptance','storePickup','commercialActivation','tradeInEnabled'].forEach(k => { if (incoming[k] !== undefined) c[k]=incoming[k] === true; });
    ['holdMinutes','depositVnd','deliveryFeeVnd','quoteHoldHours'].forEach(k => { if (incoming[k] !== undefined) c[k]=incoming[k]; });
    c.policyVersion=text_(incoming.policyVersion === undefined ? c.policyVersion : incoming.policyVersion,100,false);
    if (d.qrVerified === true) c.bankVerifiedHash=bankHash_();
    if (d.qrVerified === false) {c.bankVerifiedHash='';c.payments=false;}
    if (c.orders && (!c.policiesApproved || !c.liveAcceptance || !Number.isInteger(c.holdMinutes) || c.holdMinutes<1 || c.holdMinutes>1440)) fail_('POLICY_REQUIRED');
    if (c.leads && (!c.policiesApproved || !c.liveAcceptance || !c.policyVersion)) fail_('POLICY_REQUIRED');
    if (c.payments && (!c.orders || c.bankVerifiedHash !== bankHash_())) fail_('QR_VERIFICATION_REQUIRED');
    if (c.depositVnd !== null) CTCore.money(c.depositVnd,1);
    if (c.deliveryFeeVnd !== null) CTCore.money(c.deliveryFeeVnd,0,5000000);
    for(const k of ['quoteHoldEnabled','quoteHoldHours','quoteHoldPolicyVersion','photoUpload','photoRetentionDays','photoMaxBytes','photoMaxCount','notifications','notificationEmail','returnsApproved','returnPolicyVersion','crmMatureHours','analytics','manualTradeApprovalEnabled','manualTradePolicyVersion','manualTradeApprovalTypes','unitPhotosEnabled','unitPhotoPolicyVersion'])if(Object.prototype.hasOwnProperty.call(d.value||{},k))c[k]=d.value[k];
    featureConfig_(c);
    if(c.commercialActivation===true&&!biGatesReady_())fail_('BUSINESS_NOT_READY');
    if(incoming.COD===true)fail_('COD_NOT_APPROVED');
    if(c.tradeInEnabled===true&&!biEnabled_(c))fail_('TRADE_IN_NOT_READY');
    writes.push({table:'Cấu_Hình',data:{id:'operating',updatedAt:stamp,value:c}});result={id:'operating',value:c};
  } else if (action === 'stock.save') {
    const id=text_(d.id,60,true); if (!/^[A-Za-z0-9_-]{3,60}$/.test(id)) fail_('INVALID_UNIT_ID');
    const prior=get_('Kho_Chiếc',id); if (prior && (prior.orderId || ['RESERVED','SOLD','WARRANTY'].includes(prior.status))) fail_('UNIT_LOCKED');
    const b=activeBundle_(); if (!b.prices.catalog[d.productId]) fail_('UNKNOWN_PRODUCT');
    if (!['UNCHECKED','READY','UNAVAILABLE'].includes(d.status)) fail_('INVALID_UNIT_STATUS');
    const product=b.products.products.find(x=>x.id===d.productId); const capacity=product && product.name.match(/(64GB|128GB|256GB|512GB|1TB)/i); if (capacity && String(d.storage).toUpperCase()!==capacity[1].toUpperCase()) fail_('UNIT_VARIANT_MISMATCH');
    const photos=d.photos || []; if (!Array.isArray(photos) || photos.length>12 || photos.some(u => typeof u !== 'string' || !/^(images\/|https:\/\/)/.test(u))) fail_('INVALID_PHOTO_URL');
    if(prior&&prior.productId!==d.productId&&(prior.photoAssets||[]).length)fail_('MEDIA_UNIT_CHANGED');
    const u={photoAssets:prior?prior.photoAssets||[]:[],mediaRevision:prior?prior.mediaRevision||0:0,id,productId:text_(d.productId,80,true),color:text_(d.color,80,true),storage:text_(d.storage,20,true),battery:text_(d.battery,40,false),
      condition:text_(d.condition,500,true),repairs:text_(d.repairs,500,false),accessories:text_(d.accessories,300,false),photos,
      photoKind:d.photoKind === 'ACTUAL' ? 'ACTUAL' : 'ILLUSTRATION',batteryVerified:d.batteryVerified!==false&&!!d.battery,colorVerified:d.colorVerified!==false&&!!d.color,conditionVerified:d.conditionVerified!==false&&!!d.condition,checked:d.checked === true,status:d.status,orderId:'',holdUntil:'',
      cost:d.cost === '' || d.cost == null ? null : CTCore.money(d.cost,0),location:text_(d.location,100,false),imei:text_(d.imei,20,false),
      warrantyPolicy:text_(d.warrantyPolicy,500,false),checkedBy:email,updatedAt:stamp,createdAt:prior ? prior.createdAt : stamp};
    u.source=biSource_(d,prior,email);
    if (u.status === 'READY' && (!u.checked || !u.warrantyPolicy)) fail_('INSPECTION_REQUIRED');
    if(u.status==='READY')biRequireOwned_(u);
    writes.push({table:'Kho_Chiếc',data:u});result={id};
  } else if (action === 'crm.update') {
    const lead=get_('Leads',d.id);if (!lead) fail_('NOT_FOUND');
    if (!['NEW','CONTACTED','CONSULTING','APPOINTMENT','QUOTED','WON','LOST'].includes(d.status)) fail_('INVALID_STATUS');
    lead.status=d.status; lead.owner=email;lead.adminNote=text_(d.note,1000,false);lead.orderId=text_(d.orderId,60,false);if(lead.orderId&&!get_('Đơn_Hàng',lead.orderId))fail_('ORDER_NOT_FOUND');lead.unavailable=d.unavailable===true;lead.lostReason=text_(d.lostReason,300,false);
    if (d.status !== 'NEW' && !lead.firstContactAt) lead.firstContactAt=stamp;
    writes.push({table:'Leads',data:lead});result={id:lead.id};
  } else if (action === 'order.requote') {
    const o=get_('Đơn_Hàng',d.id);if (!o || o.status !== 'RESERVED' || o.received !== 0) fail_('ORDER_LOCKED');
    if(o.businessVersion)biVerifyContract_(o);
    if((o.tradeAssessmentId||o.tradeAuthorizationId)&&d.tradeCredit===0)fail_('TRADE_ALREADY_BOUND');
    if(d.tradeCredit>0)biTradeApply_(o,d,writes);
    o.tradeCredit=CTCore.money(d.tradeCredit,0);o.subsidy=CTCore.money(d.subsidy,0);o.fee=CTCore.money(d.fee,0,5000000);
    o.total=CTCore.money(o.price+o.fee-o.tradeCredit-o.subsidy,1);o.inspectionId=text_(d.inspectionId,100,true);o.offerNote=text_(d.note,500,true);o.revision+=1;o.depositRevision=o.revision;voidIntents_(o,writes);
    if(o.businessVersion)biAttachContract_(o,get_('Kho_Chiếc',o.unitId),cfg_(),writes);
    writes.push({table:'Đơn_Hàng',data:o}); result=publicOrder_(o,writes);
  } else if(action==='payment.confirm'){return confirmMoney_(d,email);
  } else if(action==='payment.resolve'){return resolveMoney_(d,email);
  } else if (action === 'order.cancel') {
    const o=get_('Đơn_Hàng',d.id);if (!o || !['RESERVED','PROCESSING','PAYMENT_REVIEW','READY_PICKUP'].includes(o.status)) fail_('ORDER_LOCKED');
    if(biTradeCustodyOpen_(o)&&!o.tradeAuthorizationId)fail_('TRADE_RETURN_REVIEW_REQUIRED');
    o.status='CANCELLED';o.cancelReason=text_(d.note,500,true);o.cancelledAt=stamp;
    refreshMoney_(o,[]);voidIntents_(o,writes);if (o.received > (o.refunded || 0)) o.paymentStatus='REFUND_PENDING';
    const u=get_('Kho_Chiếc',o.unitId);
    if (physicalSupportObligation_(o,writes) || o.completedAt || o.returnId || o.warrantyId) fail_('PHYSICAL_REVIEW_REQUIRED');
    if (u && u.orderId === o.id && u.status === 'RESERVED' && u.checked===true && !biCustodyOpen_(o) && !biTradeCustodyOpen_(o) && (!o.businessVersion||biOwned_(u))) {u.status='READY';u.orderId='';u.holdUntil='';writes.push({table:'Kho_Chiếc',data:u});}
    writes.push({table:'Đơn_Hàng',data:o});result=publicOrder_(o);
  } else if(action==='order.closeSettled'){return closeSettledReservation_(d,email);
  } else if(action==='refund.confirm'){return confirmRefund_(d,email);
  } else if (action === 'order.fulfill') {
    const o=get_('Đơn_Hàng',d.id);if(!o)fail_('PAYMENT_REQUIRED');refreshMoney_(o,[]);if(o.paymentStatus!=='PAID'||o.needsResolution||o.eligibleReceived!==o.total||o.paymentLedgerVersion!==2)fail_('PAYMENT_REQUIRED');
    if(o.businessVersion){biVerifyContract_(o);if(biInspectionNeeded_(o)&&!biInspectionAccepted_(o))fail_('CUSTOMER_INSPECTION_REQUIRED');}
    if(physicalSupportObligation_(o,writes))fail_('PHYSICAL_REVIEW_REQUIRED');
    const allowed={PROCESSING:['SHIPPING','READY_PICKUP','COMPLETED'],SHIPPING:['COMPLETED'],READY_PICKUP:['COMPLETED']};
    if (!(allowed[o.status] || []).includes(d.status)) fail_('INVALID_TRANSITION');
    const u=get_('Kho_Chiếc',o.unitId);if (!u || u.orderId !== o.id || u.status !== 'RESERVED') fail_('INCONSISTENT_STOCK');
    o.status=d.status; o.tracking=text_(d.tracking,100,false);o.deliveryNote=text_(d.note,500,false);
    if (d.status === 'COMPLETED') {
      biTradeHandover_(o,writes,email);const coverage=biCoverage_(o,d);
      if (!coverage && (!/^\d{4}-\d{2}-\d{2}$/.test(String(d.warrantyEnd || '')) || !Number.isFinite(Date.parse(d.warrantyEnd)) || Date.parse(d.warrantyEnd)<Date.now()-86400000)) fail_('WARRANTY_END_REQUIRED');
      o.completedAt=stamp;writes.push({table:'Thanh_Toán',data:saleRecognition_(o,u,email)});u.status='SOLD';u.holdUntil='';o.warrantyId=id_('BH');
      writes.push({table:'Kho_Chiếc',data:u},{table:'Bảo_Hành',data:{id:o.warrantyId,orderId:o.id,unitId:o.unitId,createdAt:stamp,expiresAt:coverage?coverage.expiresAt:d.warrantyEnd,
        status:coverage&&!coverage.expiresAt?'INFORMATION_ONLY':'ACTIVE',kind:'COVERAGE',policy:coverage?coverage.policy:text_(d.policy,1000,true),...(coverage||{}),tokenHash:o.tokenHash,history:[]}});
    }
    writes.push({table:'Đơn_Hàng',data:o});result=publicOrder_(o);
  } else if (action === 'warranty.update') {
    const w=get_('Bảo_Hành',d.id);if (!w) fail_('NOT_FOUND');
    if (!['RECEIVED','INSPECTING','PROCESSING','RESOLVED','REJECTED','CLOSED'].includes(d.status)) fail_('INVALID_STATUS');
    // A16: financial requests cannot bypass the shared closure guard via legacy routing.
    assertSupportFinancialClosure_(w,d.status,false);
    if(d.revision!==undefined && d.revision!==(w.revision||1))fail_('REVISION_CONFLICT');
    if(w.kind==='PAYMENT' && ['CLOSED','RESOLVED','REJECTED'].includes(d.status) && d.revision===undefined)fail_('REVISION_REQUIRED');
    if(['CLOSED','RESOLVED','REJECTED'].includes(w.status) && d.status!==w.status)fail_(w.kind==='WARRANTY'?'WARRANTY_CASE_CLOSED':'SUPPORT_CASE_CLOSED');
    const note=text_(d.note,1000,true),o=get_('Đơn_Hàng',w.orderId),u=o&&get_('Kho_Chiếc',o.unitId);
    const receiving=['RECEIVED','INSPECTING','PROCESSING'].includes(d.status);
    if(receiving && ['WARRANTY','RETURN'].includes(w.kind)) {
      // Returns have their own receipt/refund protocol; never bypass it here.
      if(w.kind==='RETURN')fail_('USE_RETURN_RECEIVE');
      if(w.physicalState==='RETURNED_TO_CUSTOMER' || ['CLOSED','RESOLVED','REJECTED'].includes(w.status))fail_('WARRANTY_CASE_CLOSED');
      if(!o || o.status!=='COMPLETED' || !o.completedAt || !u || w.unitId!==u.id || u.orderId!==o.id ||
          !['SOLD','WARRANTY'].includes(u.status))fail_('WARRANTY_AFTER_DELIVERY_REQUIRED');
      if(u.status==='WARRANTY' && !w.physicallyReceivedAt && w.physicalState!=='RECEIVED')fail_('WARRANTY_CUSTODY_ACTIVE');
      if(!w.physicallyReceivedAt && d.physicallyReceived!==true)fail_('PHYSICAL_RECEIPT_REQUIRED');
      w.physicallyReceivedAt=w.physicallyReceivedAt||stamp;w.receivedBy=w.receivedBy||email;
      w.physicalState='RECEIVED';u.status='WARRANTY';writes.push({table:'Kho_Chiếc',data:u});
    }
    if(['RESOLVED','REJECTED','CLOSED'].includes(d.status) && w.kind==='WARRANTY' &&
        (w.physicallyReceivedAt || ['RECEIVED','INSPECTING','PROCESSING'].includes(w.status)) && w.physicalState!=='RETURNED_TO_CUSTOMER') {
      if(d.returnedToCustomer!==true || !o || !o.completedAt || !u || u.orderId!==o.id || w.unitId!==u.id || u.status!=='WARRANTY')fail_('WARRANTY_HANDBACK_REQUIRED');
      w.physicalState='RETURNED_TO_CUSTOMER';w.returnedToCustomerAt=stamp;w.returnedToCustomerBy=email;
      u.status='SOLD';writes.push({table:'Kho_Chiếc',data:u});
    }
    if(w.kind==='RETURN' && w.returnReceivedAt && ['REJECTED','CLOSED','RESOLVED'].includes(d.status) && (!o || !o.restockedAt))fail_('USE_RETURN_RESTOCK');
    w.status=d.status;w.revision=(w.revision||1)+1;w.history=w.history || [];w.history.push({at:stamp,status:w.status,note,actor:email,publicNote:text_(d.publicNote,1000,false),role:'SHOP'});
    writes.push({table:'Bảo_Hành',data:w});
    // An owner may close an inappropriate request on an old A08 record. Closing
    // the request never erases money or actual custody; use the common closure gate.
    if(o && o.status==='PAYMENT_REVIEW' && o.holdExpired && ['CLOSED','REJECTED','RESOLVED'].includes(w.status)) {
      reservationClosure_(o,writes,email);voidIntents_(o,writes);writes.push({table:'Đơn_Hàng',data:o});
    }
    result={id:w.id,status:w.status};
  } else fail_('INVALID_ADMIN_ACTION');
  writes.push(auditWrite_(action,result.id,email));
  return {writes,result};
}
function consistency_() {
  const issues=[],units=rows_('Kho_Chiếc'),orders=rows_('Đơn_Hàng');
  units.filter(u => u.status === 'RESERVED').forEach(u => { const o=orders.find(o => o.id === u.orderId);if (!o || o.unitId !== u.id || ['CANCELLED','EXPIRED','COMPLETED'].includes(o.status)) issues.push('Kho giữ không khớp đơn: '+u.id); });
  orders.filter(o => ['RESERVED','PROCESSING','SHIPPING','READY_PICKUP','PAYMENT_REVIEW'].includes(o.status)).forEach(o => {const u=units.find(u => u.id === o.unitId);if (!u || u.orderId !== o.id || u.status !== 'RESERVED') issues.push('Đơn không khớp kho: '+o.id);});
  // Do not silently report healthy for historical A07 records or blocked physical closure.
  orders.forEach(o=>{
    if(o.closureReviewRequired)issues.push('RESERVATION_CLOSURE_REVIEW: '+o.id);
    if(o.status==='PAYMENT_REVIEW' && o.holdExpired){
      const copy=JSON.parse(JSON.stringify(o));
      try{refreshMoney_(copy,[]);if(copy.netReceived===0 && copy.refundDue===0 && !copy.needsResolution)
        issues.push('EXPIRED_SETTLED_RESERVATION_NOT_CLOSED: '+o.id);
      }catch(e){issues.push('RESERVATION_LEDGER_REVIEW: '+o.id);}
    }
  });
  const receipts=rows_('Thanh_Toán');
  orders.forEach(o => {const amount=receipts.filter(p => p.orderId === o.id && p.kind === 'RECEIPT').reduce((s,p)=>s+p.amount,0);if (o.received !== amount) issues.push('Tiền không khớp sổ: '+o.id);});
  orders.forEach(o=>{try{financialIssues_(o,ledger_(o,[])).forEach(issue=>issues.push('Sổ tiền '+o.id+': '+issue));}catch(e){issues.push('Sổ tiền '+o.id+': '+(e.code||'LEDGER_INCONSISTENT'));}});
  return issues;
}
function dashboard_() {
  const leads=rows_('Leads'),units=rows_('Kho_Chiếc'),orders=rows_('Đơn_Hàng'),payments=rows_('Thanh_Toán');
  const completed=orders.filter(o=>o.status==='COMPLETED'&&o.paymentStatus==='PAID'&&!o.needsResolution&&o.eligibleReceived===o.total);
  return {id:'dashboard',newLeads:leads.filter(l => l.status === 'NEW').length,consulting:leads.filter(l => l.status === 'CONSULTING').length,
    readyUnits:units.filter(u=>u.status==='READY').length,reservedUnits:units.filter(u=>u.status==='RESERVED').length,soldUnits:units.filter(u=>u.status==='SOLD').length,
    orders:orders.length,awaitingPayment:orders.filter(o=>o.status==='RESERVED').length,awaitingDelivery:orders.filter(o=>['PROCESSING','SHIPPING','READY_PICKUP'].includes(o.status)).length,
    moneyReceived:payments.filter(p=>p.kind==='RECEIPT').reduce((s,p)=>s+p.amount,0),refunds:payments.filter(p=>p.kind==='REFUND').reduce((s,p)=>s+p.amount,0),
    confirmedRevenue:completed.reduce((s,o)=>s+o.total,0),profit:null,profitNote:'Chưa tính lợi nhuận: cần quy tắc giá vốn, thu cũ, phí và thuế được duyệt.',
    warrantyCases:rows_('Bảo_Hành').filter(w=>w.kind!=='COVERAGE' && w.status!=='CLOSED').length,
    issues:consistency_(),config:cfg_(),activePrice:get_('Cấu_Hình','activePrice')};
}
function adminRpc(action,data,nonce) {
  let authenticated=false;
  try {
    const email=adminAuth_(nonce),d=data || {};authenticated=true;
    if (JSON.stringify(d).length>44000) fail_('REQUEST_TOO_LARGE');
    return locked_(() => {
      if (action === 'bank.preview') {const amount=CTCore.money(d.amount,1);return {ok:true,data:{id:'BANK-PREVIEW',kind:'TEST_ONLY_DO_NOT_PAY',bank:CT_BRAND_.bank,amount,reference:'CTAPPLE KIEM TRA KHONG CHUYEN',qrPayload:CTCore.vietqr(CT_BRAND_.bank,amount,'CTAPPLE KIEM TRA KHONG CHUYEN'),note:'CHỈ QUÉT ĐỂ ĐỐI CHIẾU. KHÔNG CHUYỂN TIỀN. Không tạo đơn hoặc ghi nhận đã thanh toán.'}};}
      if(maintenanceAction_(action)){const m=maintenanceOwner_({action,requestId:String(d.requestId||'').replace(/-/g,''),data:d},email);return{ok:m.ok,status:m.status||'OK',data:m.result};}
      if(action==='order.preview')return{ok:true,data:checkoutPreview_(d,cfg_())};
      if(action==='unitPhoto.upload.cancel')return cancelUnitMediaUpload_(d,email);
      if(action==='support.history'){const w=get_('Bảo_Hành',text_(d.id,80,true));if(!w)fail_('SUPPORT_CASE_NOT_FOUND');return{ok:true,data:supportView_(w,d)};}
      if(action==='unitPhoto.list')return{ok:true,data:unitMediaList_(d)};
      if(action==='unitPhoto.preview')return{ok:true,data:unitMediaPreview_(d)};
      if(action==='lead.inspect.options'){const lead=get_('Leads',d.id);if(!lead)fail_('NOT_FOUND');return{ok:true,data:{id:lead.id,revision:lead.revision||1,conditions:safeConditions_(lead.conditions),options:leadOptions_({},cfg_())}};}
      if(action==='ledger.preview')return{ok:true,data:ledgerPreview_(d)};
      if(action==='business.payment.lookup')return{ok:true,data:biPaymentLookup_(d)};
      if(action==='return.adopt.preview')return{ok:true,data:legacyReturnPreview_(d)};
      if(action==='metrics.get')return{ok:true,data:businessMetrics_()};
      if(action==='business.state.get')return{ok:true,data:{id:'BUSINESS-STATE',readiness:biGates_(),activePolicy:biPolicy_(),capital:biCapital_(),pendingCommitments:rows_('Cấu_Hình').filter(x=>x.kind==='CAPITAL_COMMITMENT'&&x.state==='LOCKED').slice(-100)}};
      if (action === 'dashboard') return {ok:true,data:dashboard_()};
      if (action === 'list') {if (!['Leads','Kho_Chiếc','Đơn_Hàng','Thanh_Toán','Bảo_Hành','Bị_Chặn','Bảng_Giá','Báo_Giá','Tác_Vụ','Ảnh_Riêng'].includes(d.table)) fail_('INVALID_TABLE');return {ok:true,data:rows_(d.table).slice(-200).reverse()};}
      if (action === 'health') return {ok:true,data:{issues:consistency_(),pending:rows_('Yêu_Cầu_Xử_Lý').filter(o=>o.state!=='COMMITTED').length}};
      if(action==='backup')return{ok:true,data:backupSnapshot_('BACKUP-'+text_(d.requestId,80,true))};
      const key='admin:'+text_(d.requestId,80,true);if (!/^admin:[a-f0-9-]{32,64}$/i.test(key)) fail_('INVALID_REQUEST_ID');
      const digest=hash_(CTCore.canonical({action,data:d}));
      const res=tx_(key,digest,email,()=>adminPlan_(action,d,email));return {ok:true,status:res.status,data:res.data};
    });
  } catch(e) {
    const code=e.code||'SYSTEM_ERROR';let definitive=false;
    // Never abandon a prepared mutation or reveal its state to an unauthenticated caller.
    if(authenticated && !['SYSTEM_ERROR','BUSY'].includes(code)){try{const k='admin:'+String(data&&data.requestId||'');definitive=/^admin:[a-f0-9-]{32,64}$/i.test(k)&&!operation_(k);if(action==='unitPhoto.upload.cancel'){const st=get_('Cấu_Hình',String(data&&data.uploadId||''));if(st&&st.status==='CANCEL_PENDING'||operation_('media-cancel:'+String(data&&data.requestId||'')))definitive=false;}}catch(ignore){}}
    return {ok:false,code,definitive,message:'Chưa xác nhận thao tác. '+code};
  }
}
function stampSafe_() {return now_().replace(/[:.]/g,'-');}
function maintain_() {owner_();return locked_(()=>({issues:consistency_(),tasks:extrasReady_()?tasksRun_():null}));}
function installTrigger_() { owner_();if (!ScriptApp.getProjectTriggers().some(t=>t.getHandlerFunction()==='maintain_')) ScriptApp.newTrigger('maintain_').timeBased().everyMinutes(10).create(); }
