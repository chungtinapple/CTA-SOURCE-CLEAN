function config_(){return cfg_();}
function ownerEmail_(){return String(props_().getProperty('CT_OWNER_EMAIL')||'').toLowerCase();}
/** RC.2 optional business schema. Run migration preview/apply before enabling these features. */
const CT_EXTRA_TABLES_={
 'Ảnh_Riêng':['id','leadId','fileId','expiresAt','status','data'],
 'Tác_Vụ':['id','createdAt','kind','status','data'],
 'Sự_Kiện':['id','createdAt','kind','sessionId','data'],
 'Chống_Trùng_Lưu_Trữ':['id','createdAt','hash','actor','data']
};
function headers_(name){return CT_TABLES_[name]||CT_EXTRA_TABLES_[name];}
function extrasReady_(){return Object.keys(CT_EXTRA_TABLES_).every(name=>{const sh=ss_().getSheetByName(name);if(!sh||sh.getLastRow()<1)return false;const expected=CT_EXTRA_TABLES_[name],actual=sh.getRange(1,1,1,expected.length).getValues()[0];return expected.every((v,i)=>actual[i]===v);});}
function requireExtras_(){if(!extrasReady_())fail_('SCHEMA_UPGRADE_REQUIRED');}
function operation_(id){return get_('Yêu_Cầu_Xử_Lý',id)||(extrasReady_()?get_('Chống_Trùng_Lưu_Trữ',id):null);}
function deleteRecord_(name,id){const sh=ss_().getSheetByName(name);if(!sh)fail_('SCHEMA_MISSING');const n=rowNumber_(name,id);if(n)sh.deleteRow(n);}
function featureConfig_(d){
 if(d.unitPhotosEnabled&&(!d.policiesApproved||!text_(d.unitPhotoPolicyVersion,100,false)))fail_('MEDIA_POLICY_REQUIRED');
 if(d.manualTradeApprovalEnabled&&(!d.policiesApproved||!text_(d.manualTradePolicyVersion,100,false)||!Array.isArray(d.manualTradeApprovalTypes)||!d.manualTradeApprovalTypes.length||d.manualTradeApprovalTypes.some(k=>!['UNPRICED','BELOW_FLOOR','INSPECTION_REQUIRED'].includes(k))))fail_('TRADE_MANUAL_POLICY_REQUIRED');
 if(d.quoteHoldEnabled&&(!d.policiesApproved||d.quoteHoldHours!==24||!text_(d.quoteHoldPolicyVersion,100,false)))fail_('HELD_QUOTE_POLICY_REQUIRED');
 if(d.photoUpload&&(!d.policiesApproved||!Number.isInteger(d.photoRetentionDays)||d.photoRetentionDays<1||d.photoRetentionDays>90||!Number.isInteger(d.photoMaxBytes)||d.photoMaxBytes<10000||d.photoMaxBytes>2097152||!Number.isInteger(d.photoMaxCount)||d.photoMaxCount<1||d.photoMaxCount>6))fail_('PHOTO_POLICY_REQUIRED');
 if(d.notifications&&(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(d.notificationEmail||'')))fail_('NOTIFICATION_EMAIL_REQUIRED');
 if(d.returnsApproved&&(!d.policiesApproved||!text_(d.returnPolicyVersion,100,false)))fail_('RETURN_POLICY_REQUIRED');
 if(d.crmMatureHours!=null&&(!Number.isInteger(d.crmMatureHours)||d.crmMatureHours<1||d.crmMatureHours>8760))fail_('INVALID_CRM_WINDOW');
 if((d.photoUpload||d.notifications||d.analytics)&&!extrasReady_())fail_('SCHEMA_UPGRADE_REQUIRED');
}
function notificationPlan_(kind,id,c){if(!extrasReady_()||!c.notifications||!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(c.notificationEmail||''))return[];return[{table:'Tác_Vụ',data:{id:'NOTICE-'+kind+'-'+id,createdAt:now_(),kind:'EMAIL',status:'QUEUED',entityId:id,event:kind,to:c.notificationEmail,attempts:0}}];}
/** A12: only customer-editable stored values may replace the existing record.
 * Creation attribution, CRM, links, capability, consent origin and unknown future
 * server fields are preserved from the locked latest record, never from defaults.
 */
const CT_LEAD_EDIT_INPUT_ = ['model','storage','regionId','batteryId','appearanceId','partsId','tradeId','upgradeId','eligibilityId','deliveryId','failedChecks','customerName','customerPhone','privacyConsent','region','area','contactTime','note','clientSeen','priceVersion','ruleVersion','accessKey'];
const CT_LEAD_EDIT_STORED_ = ['model','storage','quoteId','quote','conditions','clientSeen','note','region','contactTime','phone','customerName'];
function leadUpdate_(d,c){
 const old=requireLeadRevision_(d),input={};CT_LEAD_EDIT_INPUT_.forEach(k=>{if(Object.prototype.hasOwnProperty.call(d,k))input[k]=d[k];});
 const plan=leadCreate_(input,c,old.id),lw=plan.writes.find(w=>w.table==='Leads'),qw=plan.writes.find(w=>w.table==='Báo_Giá');
 if(!lw||!qw)fail_('DUPLICATE_LEAD_REVIEW_REQUIRED');
 const generatedId=lw.data.id,fresh=Object.assign({},old);
 CT_LEAD_EDIT_STORED_.forEach(k=>{fresh[k]=lw.data[k];});
 Object.assign(fresh,{updatedAt:now_(),revision:(old.revision||1)+1,previousQuoteId:old.quoteId,approvedQuoteId:approvedQuoteId_(old)});
 qw.data.leadId=old.id;qw.data.leadRevision=fresh.revision;qw.data.previousQuoteId=old.quoteId;
 qw.data.correctionReason='CUSTOMER_EDIT';fresh.quote=qw.data;lw.data=fresh;
 plan.writes=plan.writes.filter(w=>w.table!=='Tác_Vụ');plan.writes.forEach(w=>{if(w.table==='Nhật_Ký_Hệ_Thống'&&w.data.entityId===generatedId){w.data.entityId=old.id;w.data.event='LEAD_REVISED';}});
 plan.result=publicLead_(fresh);return plan;
}
function tradeEligibility_(q){
 if(q.isRejected===true || (q.conditions||{}).eligibilityId==='reject')return 'REJECTED';
 if(q.isUnpriced===true)return 'UNPRICED';
 if(q.belowFloor===true)return 'BELOW_FLOOR';
 if(q.requiresStaffInspection===true)return 'INSPECTION_REQUIRED';
 if(!Number.isSafeInteger(q.finalMin)||!Number.isSafeInteger(q.finalMax)||q.finalMin<0||q.finalMax<=0||q.finalMax<q.finalMin)return 'UNPRICED';
 return 'ELIGIBLE';
}
/** Owner records a real inspection as a NEW estimate revision. No approval, stock
 * movement, cash receipt or financial obligation is created by this operation. */
function inspectTradeLead_(d,email){
 const lead=get_('Leads',text_(d.id,80,true));if(!lead)fail_('NOT_FOUND');leadEditable_(lead);
 if(d.revision!==(lead.revision||1))fail_('REVISION_CONFLICT');
 if(d.physicallyInspected!==true)fail_('TRADE_INSPECTION_REQUIRED');
 const evidence=text_(d.evidence,1000,true);if(evidence.length<8)fail_('TRADE_INSPECTION_REQUIRED');
 const b=activeBundle_(text_(d.priceVersion,40,true));if(d.ruleVersion!==b.ruleVersion)fail_('RULE_VERSION_MISMATCH');
 const conditions=tradeInput_(d),q=CTCore.quote(conditions,b.prices,b.rules),approvedId=approvedQuoteId_(lead);
 Object.assign(q,{id:id_('BG'),leadId:lead.id,leadRevision:(lead.revision||1)+1,createdAt:now_(),kind:'ESTIMATE',statusAtCreation:'ESTIMATE',source:'OWNER_INSPECTION',
  previousQuoteId:lead.quoteId,priceVersion:b.priceVersion,ruleVersion:b.ruleVersion,expiresAt:new Date(Math.min(Date.now()+24*3600000,Date.parse(b.prices.updatedAt)+48*3600000)).toISOString(),tokenHash:lead.tokenHash,
  inspection:{at:now_(),by:email,evidence,conditionsHash:hash_(CTCore.canonical(conditions))}});
 Object.assign(lead,{revision:q.leadRevision,updatedAt:now_(),previousQuoteId:lead.quoteId,quoteId:q.id,quote:q,model:conditions.model,storage:conditions.storage,conditions,approvedQuoteId:approvedId});
 return{writes:[{table:'Báo_Giá',data:q},{table:'Leads',data:lead},auditWrite_('TRADE_INSPECTION_RECORDED',q.id,email)],result:{id:lead.id,revision:lead.revision,quoteId:q.id,eligibility:tradeEligibility_(q)}};
}
/** Owner-only correction of attribution. It cannot change customer conditions,
 * capability, status or business links. Every change has its own revision/evidence. */
function attributionUpdate_(d,email){
 const lead=get_('Leads',text_(d.id,80,true));if(!lead)fail_('NOT_FOUND');leadEditable_(lead);
 if(d.revision!==(lead.revision||1))fail_('REVISION_CONFLICT');const reason=text_(d.reason,500,true);if(reason.length<8)fail_('ATTRIBUTION_REASON_REQUIRED');
 const before={};for(const k of ['channel','utmCampaign','parentId']){before[k]=lead[k]||'';if(Object.prototype.hasOwnProperty.call(d,k))lead[k]=text_(d[k],k==='parentId'?60:120,false);}
 if(lead.parentId && lead.parentId!==before.parentId && (lead.parentId===lead.id||!get_('Leads',lead.parentId)))fail_('PARENT_LEAD_NOT_FOUND');
 lead.revision=(lead.revision||1)+1;lead.updatedAt=now_();const audit=auditWrite_('CRM_ATTRIBUTION_CORRECTED',lead.id,email);audit.data.before=before;audit.data.after={channel:lead.channel,utmCampaign:lead.utmCampaign,parentId:lead.parentId};audit.data.reason=reason;
 return{writes:[{table:'Leads',data:lead},audit],result:{id:lead.id,revision:lead.revision}};
}
function approveQuote_(d,email){
 const c=config_();if(!c.quoteHoldEnabled||!c.policiesApproved||c.quoteHoldHours!==24||!c.quoteHoldPolicyVersion)fail_('HELD_QUOTE_POLICY_NOT_APPROVED');
 const lead=get_('Leads',d.id);if(!lead)fail_('LEAD_CLOSED');leadEditable_(lead);if(d.revision!==(lead.revision||1))fail_('REVISION_CONFLICT');
 const old=get_('Báo_Giá',lead.quoteId);if(!old||!Number.isFinite(Date.parse(old.expiresAt))||Date.parse(old.expiresAt)<=Date.now())fail_('QUOTE_EXPIRED');if(old.kind==='HELD')fail_('HELD_QUOTE_ALREADY_ACTIVE');
 const b=activeBundle_(old.priceVersion);if(b.ruleVersion!==old.ruleVersion)fail_('RULE_VERSION_MISMATCH');
 if(!old.conditions || CTCore.canonical(old.conditions)!==CTCore.canonical(lead.conditions))fail_('TRADE_CONDITIONS_CONFLICT');
 // Recompute using the unchanged pricing engine. Never legitimize a rejected
 // snapshot by clearing a flag or by accepting the amounts supplied by Admin.
 const calculated=CTCore.quote(old.conditions,b.prices,b.rules),classification=tradeEligibility_(calculated);
 if(classification==='REJECTED'||old.isRejected===true)fail_('TRADE_NOT_ELIGIBLE');
 let manual=false;
 if(classification!=='ELIGIBLE'){
  if(!c.manualTradeApprovalEnabled||!c.manualTradePolicyVersion||!Array.isArray(c.manualTradeApprovalTypes)||!c.manualTradeApprovalTypes.includes(classification))fail_('TRADE_MANUAL_POLICY_REQUIRED');
  if(d.acknowledgeManual!==true||old.source!=='OWNER_INSPECTION'||!old.inspection||old.inspection.by!==email||old.inspection.conditionsHash!==hash_(CTCore.canonical(old.conditions)))fail_('TRADE_INSPECTION_REQUIRED');
  manual=true;
 }
 const min=CTCore.money(d.finalMin,1),max=CTCore.money(d.finalMax,1),evidence=text_(d.evidence,1000,true);if(max<min||evidence.length<8)fail_('INVALID_HELD_QUOTE');
 lead.revision=(lead.revision||1)+1;lead.updatedAt=now_();
 const q={...calculated,id:id_('BG'),leadId:lead.id,tokenHash:lead.tokenHash,createdAt:now_(),kind:'HELD',statusAtCreation:'APPROVED',previousQuoteId:old.id,leadRevision:lead.revision,
  priceVersion:b.priceVersion,ruleVersion:b.ruleVersion,calculatedMin:calculated.finalMin,calculatedMax:calculated.finalMax,finalMin:min,finalMax:max,
  expiresAt:new Date(Date.now()+24*3600000).toISOString(),approvedBy:email,evidence,policyVersion:c.quoteHoldPolicyVersion,
  eligibility:classification,approvalBasis:manual?'OWNER_INSPECTION_MANUAL_POLICY':'ELIGIBLE_CURRENT_RULES',calculationSnapshot:calculated};
 if(manual){q.manualPolicyVersion=c.manualTradePolicyVersion;q.inspectionQuoteId=old.id;q.isUnpriced=false;q.belowFloor=false;q.requiresStaffInspection=false;}
 if(q.upgradePrice!=null){q.diffMin=q.upgradePrice-max;q.diffMax=q.upgradePrice-min;}
 lead.quoteId=q.id;lead.approvedQuoteId=q.id;lead.quote=JSON.parse(JSON.stringify(q));
 return{writes:[{table:'Báo_Giá',data:q},{table:'Leads',data:lead},auditWrite_('HELD_QUOTE_APPROVED',q.id,email)],result:{id:lead.id,quoteId:q.id,revision:lead.revision,expiresAt:q.expiresAt,finalMin:min,finalMax:max}};
}
function eventPlan_(d,c){
 requireExtras_();if(!c.analytics)fail_('ANALYTICS_DISABLED');const kind=text_(d.kind,40,true);if(!['product_view','search','contact_click','quote_start','quote_step','quote_complete','lead_submit_attempt','price_expired_visible'].includes(kind))fail_('EVENT_NOT_ALLOWED');
 const sessionId=text_(d.sessionId,64,true);if(!/^[a-f0-9]{32,64}$/i.test(sessionId))fail_('INVALID_SESSION');const dimensions={};
 if(d.productId){const id=text_(d.productId,100,true);if(!activeBundle_().products.products.find(p=>p.id===id))fail_('PRODUCT_NOT_FOUND');dimensions.productId=id;}
 if(d.step!==undefined){if(!Number.isInteger(d.step)||d.step<1||d.step>7)fail_('INVALID_STEP');dimensions.step=d.step;}
 let operationId='';if(d.operationId){operationId=text_(d.operationId,64,true);if(!/^[a-f0-9]{32,64}$/i.test(operationId))fail_('INVALID_OPERATION');}
 const id=id_('EV');return{writes:[{table:'Sự_Kiện',data:{id,createdAt:now_(),kind,sessionId,dimensions,operationId}}],result:{id}};
}
function businessMetrics_(){
 const leads=rows_('Leads'),quotes=rows_('Báo_Giá'),orders=rows_('Đơn_Hàng'),events=extrasReady_()?rows_('Sự_Kiện'):[],c=config_(),has=c.analytics&&extrasReady_();
 const sessions=k=>new Set(events.filter(x=>x.kind===k).map(x=>x.sessionId)),ratio=(a,b)=>b?a/b:null,views=sessions('product_view'),contacts=sessions('contact_click'),starts=sessions('quote_start'),ends=sessions('quote_complete');
 const attempts=new Set(events.filter(x=>x.kind==='lead_submit_attempt'&&x.operationId).map(x=>x.operationId));let saved=0;attempts.forEach(id=>{const op=operation_(id);if(op&&op.state==='COMMITTED')saved++;});
 const times=leads.filter(x=>x.firstContactAt).map(x=>(Date.parse(x.firstContactAt)-Date.parse(x.createdAt))/60000).filter(x=>Number.isFinite(x)&&x>=0).sort((a,b)=>a-b),mid=Math.floor(times.length/2);
 const paid=new Set(orders.filter(o=>o.status==='COMPLETED'&&o.paymentStatus==='PAID'&&!o.needsResolution&&o.eligibleReceived===o.total).map(o=>o.id));
 const mature=c.crmMatureHours==null?null:leads.filter(x=>Date.now()-Date.parse(x.createdAt)>=c.crmMatureHours*3600000);const logs=rows_('Nhật_Ký_Hệ_Thống');
 return[
 {id:'M01',label:'Xem máy → liên hệ',value:has?ratio([...views].filter(x=>contacts.has(x)).length,views.size):null,unit:'ratio',basis:'Phiên tự nguyện; không nhận dạng cá nhân'},
 {id:'M02',label:'Bắt đầu → hoàn tất định giá',value:has?ratio([...starts].filter(x=>ends.has(x)).length,starts.size):null,unit:'ratio',basis:'Phiên tự nguyện; cần cảm biến giao diện'},
 {id:'M03',label:'Yêu cầu gửi → phiếu đã lưu',value:has?ratio(saved,attempts.size):null,unit:'ratio',basis:'Đối chiếu operationId với nhật ký COMMITTED'},
 {id:'M04',label:'Yêu cầu trùng / xung đột',value:null,unit:'count',basis:'Chưa có bộ đo trùng/xung đột đầy đủ; không suy ra số 0 từ thiếu nhật ký'},
 {id:'M05',label:'Trung vị phút phản hồi đầu',value:times.length?(times.length%2?times[mid]:(times[mid-1]+times[mid])/2):null,unit:'minutes',basis:'Thời điểm chủ shop ghi liên hệ đầu tiên'},
 {id:'M06',label:'Khách → đơn hoàn tất đủ tiền',value:ratio(leads.filter(x=>x.orderId&&paid.has(x.orderId)).length,leads.length),unit:'ratio',basis:'Chỉ các đơn được liên kết rõ với khách'},
 {id:'M07',label:'Khách không có máy phù hợp',value:ratio(leads.filter(x=>x.unavailable===true).length,leads.length),unit:'ratio',basis:'Chủ shop đánh dấu lý do'},
 {id:'M08',label:'Sự cố hiển thị giá số đã hết hạn',value:has?events.filter(x=>x.kind==='price_expired_visible').length:null,unit:'count',basis:'Chỉ sự cố còn hiển thị giá số sau hạn; không đếm cảnh báo đúng'},
 {id:'M09',label:'Báo giá phải sửa do nhập liệu',value:ratio(quotes.filter(x=>x.correctionReason==='DATA_ENTRY_ERROR').length,quotes.length),unit:'ratio',basis:'Lý do sửa được ghi nhận rõ'},
 {id:'M10',label:'Khách đã đủ tuổi theo dõi được đóng',value:mature?ratio(mature.filter(x=>x.owner&&['WON','LOST','CLOSED'].includes(x.status)).length,mature.length):null,unit:'ratio',basis:c.crmMatureHours==null?'Chưa duyệt cửa sổ theo dõi':String(c.crmMatureHours)+' giờ; khách có chủ xử lý'}
 ];
}
function receiveReturn_(d,email){
 const c=config_();if(!c.returnsApproved||!c.returnPolicyVersion||!c.policiesApproved)fail_('RETURN_POLICY_NOT_APPROVED');const o=get_('Đơn_Hàng',d.id),w=get_('Bảo_Hành',d.supportId);if(!o||o.status!=='COMPLETED'||o.needsResolution||o.paymentStatus!=='PAID'||o.eligibleReceived!==o.total||!w||w.orderId!==o.id||w.kind!=='RETURN'||d.physicallyReceived!==true)fail_('RETURN_INSPECTION_REQUIRED');
 if(o.businessVersion){biVerifyContract_(o);o.returnContractHash=o.policySnapshot.hash;o.returnTerms=biClone_(o.policySnapshot.content.policy.content.returns);o.returnTermsSnapshot={contractHash:o.policySnapshot.hash,version:o.policySnapshot.content.policy.version,returns:o.returnTerms,refund:o.policySnapshot.content.policy.content.refund};}
 refreshMoney_(o,[]);if(o.needsResolution||o.paymentStatus!=='PAID'||o.eligibleReceived!==o.total)fail_('RETURN_INSPECTION_REQUIRED');const u=get_('Kho_Chiếc',o.unitId);if(!u||u.orderId!==o.id||u.status!=='SOLD')fail_('INCONSISTENT_STOCK');const amount=CTCore.money(d.refundAmount,0),note=text_(d.inspectionNote,1000,true);if(amount>o.eligibleReceived)fail_('REFUND_TOO_LARGE');
 o.refundTarget=(o.refunded||0)+amount;o.returnId=w.id;o.returnSettlement={version:1,id:id_('RS'),approvedAmount:amount,adoptedRefunded:0,acceptedAt:now_(),priorRefunded:o.refunded,eligibleAtAcceptance:o.eligibleReceived,approvedBy:email,policyVersion:o.returnTermsSnapshot?o.returnTermsSnapshot.version:c.returnPolicyVersion};o.returnPolicyVersion=o.returnSettlement.policyVersion;o.returnInspection=note;o.status=amount?'RETURN_REFUND_PENDING':'RETURNED';o.paymentStatus=amount?'REFUND_PENDING':o.paymentStatus;u.status='UNCHECKED';u.checked=false;w.status='IN_PROGRESS';w.returnReceivedAt=now_();w.physicalState='RECEIVED';w.receivedBy=email;refreshMoney_(o,[]);
 const writes=[{table:'Đơn_Hàng',data:o},{table:'Kho_Chiếc',data:u},{table:'Bảo_Hành',data:w},auditWrite_('RETURN_PHYSICALLY_RECEIVED',o.id,email)],recognition=returnRecognition_(o,email);if(recognition)writes.push({table:'Thanh_Toán',data:recognition});return{writes,result:publicOrder_(o)};
}
function restockReturn_(d,email){const o=get_('Đơn_Hàng',d.id),u=o&&get_('Kho_Chiếc',o.unitId),c=config_();if(o)refreshMoney_(o,[]);if(!o||o.legacyReturnReview||o.returnRefundDue!==0||o.status!=='RETURNED'||o.needsResolution||!u||u.orderId!==o.id||u.status!=='UNCHECKED'||d.checked!==true||!c.returnsApproved)fail_('RESTOCK_NOT_ALLOWED');u.checked=true;if(o.businessVersion){if(u.source)u.source.inspectionEvidence=biEvidence_(d.inspectionNote);biRequireOwned_(u);}u.status='READY';u.orderId='';u.holdUntil='';u.condition=text_(d.condition,500,true);u.returnInspection=text_(d.inspectionNote,1000,true);o.restockedAt=now_();const w=get_('Bảo_Hành',o.returnId),writes=[{table:'Kho_Chiếc',data:u},{table:'Đơn_Hàng',data:o},auditWrite_('RETURN_RESTOCKED',o.id,email)];if(w){w.status='CLOSED';w.resolution='Return inspected, refund completed and unit restocked';writes.push({table:'Bảo_Hành',data:w});}return{writes,result:publicUnit_(u,activeBundle_())};}
