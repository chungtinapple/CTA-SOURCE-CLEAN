/** RC3-D customer-safe projections. No bank reference, internal note, owner email,
 * Drive ID, token hash, cost or profit may cross these explicit allowlists. */
function supportAccess_(id,key){const w=capability_(get_('Bảo_Hành',text_(id,80,true)),key);capability_(get_('Đơn_Hàng',w.orderId),key);return w;}
// Creation is derived from createdAt in the customer timeline. The stored
// history remains one entry per follow-up/physical action, preserving A08
// idempotency/recovery cardinality and all prior records without migration.
/** A15: overflow correspondence is append-only in the existing audit table.
 * Legacy inline history remains byte-for-byte intact. Physical workflow history
 * stays on its original record; these messages never establish custody.
 * These events are retained by archive and included in privacy/backup scopes.
 */
function supportCorrespondence_(w,pending){
 const found=rows_('Nhật_Ký_Hệ_Thống').filter(x=>x.event==='SUPPORT_CORRESPONDENCE'&&x.supportId===w.id&&x.orderId===w.orderId);
 const map={};found.concat(pending||[]).forEach(x=>map[x.id]=x);return Object.values(map);
}
function supportEntries_(w,pending){
 const inline=(w.history||[]).map((h,i)=>({key:'inline:'+i,entry:h,ordinal:i+1}));
 const extra=supportCorrespondence_(w,pending).map(x=>({key:x.id,entry:x.entry,ordinal:x.sequence||0}));
 const all=inline.concat(extra).sort((a,b)=>String(a.entry.at||'').localeCompare(String(b.entry.at||''))||a.ordinal-b.ordinal||a.key.localeCompare(b.key));
 if(w.kind!=='COVERAGE'&&!all.some(h=>h.entry.at===w.createdAt&&h.entry.status==='REQUESTED'&&!h.entry.publicNote))
  all.unshift({key:'created',entry:{at:w.createdAt,status:'REQUESTED',role:'CUSTOMER',publicNote:'Yêu cầu được lưu để shop xem xét; chưa chấp thuận giao dịch hoặc xử lý vật lý.'}});
 return all;
}
function supportView_(w,options,pending){
 const d=options||{},physical=w.physicalState||'UNVERIFIED_REQUEST',closed=['CLOSED','REJECTED','RESOLVED'].includes(w.status),all=supportEntries_(w,pending);
 const limit=d.historyLimit===undefined?20:d.historyLimit;if(!Number.isInteger(limit)||limit<0||limit>20)fail_('INVALID_HISTORY_LIMIT');
 let end=all.length;const prefix=hash_(w.id).slice(0,12)+':'+(w.revision||1)+':';
 if(d.historyCursor){const cursor=text_(d.historyCursor,100,true);if(!cursor.startsWith(prefix))fail_('HISTORY_CHANGED');const value=cursor.slice(prefix.length);if(!/^\d+$/.test(value))fail_('HISTORY_CURSOR_INVALID');end=Number(value);if(end<1||end>all.length)fail_('HISTORY_CURSOR_INVALID');}
 const start=Math.max(0,end-limit),page=limit?all.slice(start,end):[];
 return{id:w.id,orderId:w.orderId,unitId:w.unitId,kind:w.kind||'',status:w.status,revision:w.revision||1,createdAt:w.createdAt,expiresAt:w.expiresAt||'',
 policy:w.policy||'',policyStatus:w.policy?'CONFIRMED_FOR_RECORD':'NOT_PUBLISHED',issue:w.issue||'',physicalState:physical,
 nextStep:w.kind==='COVERAGE'?'Liên hệ shop hoặc gửi yêu cầu bảo hành khi cần hỗ trợ.':closed?'Đọc kết quả xử lý; liên hệ shop nếu cần trao đổi thêm.':physical==='RECEIVED'?'Shop đang giữ máy để kiểm tra. Theo dõi phản hồi trong hồ sơ.':'Yêu cầu đang chờ shop xác nhận; chưa đồng nghĩa chấp thuận đổi trả, nhận máy hay hoàn tiền.',
 historyTotal:all.length,historyPageStart:start,nextHistoryCursor:limit&&start>0?prefix+start:'',
 history:page.map(x=>({id:x.key,at:x.entry.at,status:x.entry.status,note:x.entry.publicNote||'',by:x.entry.role==='CUSTOMER'?'CUSTOMER':'SHOP'}))};
}
function supportList_(d){const o=capability_(get_('Đơn_Hàng',text_(d.orderId,80,true)),d.accessKey),all=rows_('Bảo_Hành').filter(w=>w.orderId===o.id&&w.tokenHash===o.tokenHash).reverse();
 let i=0;if(d.cursor){i=all.findIndex(w=>w.id===d.cursor);if(i<0)fail_('HISTORY_CURSOR_INVALID');i++;}const page=all.slice(i,i+20);
 // Listing cases is not a bulk dump of every conversation.
 return{id:o.id,items:page.map(w=>supportView_(w,{historyLimit:0})),nextCursor:i+20<all.length?page[page.length-1].id:'',total:all.length};}
function appendSupportMessage_(w,entry){
 const writes=[],extra=supportCorrespondence_(w),candidate=(w.history||[]).concat([entry]);let pending=[];
 // A bounded inline tail preserves legacy consumers. Overflow is never dropped
 // or overwritten and does not enlarge the case cell or the transaction result.
 if(!extra.length&&candidate.length<=30&&JSON.stringify(candidate).length<=8000){w.history=candidate;}
 else{const row={id:id_('SUPMSG'),createdAt:entry.at,event:'SUPPORT_CORRESPONDENCE',entityId:w.id,supportId:w.id,orderId:w.orderId,sequence:w.revision,entry};
  writes.push({table:'Nhật_Ký_Hệ_Thống',data:row});pending=[row];}
 writes.push({table:'Bảo_Hành',data:w});
 // Only the newest entry is snapshotted in the mutation journal; older entries
 // remain available through the paginated read. This bounds journal cell size.
 return{writes,result:supportView_(w,{historyLimit:1},pending)};
}
function orderActivity_(d){const o=capability_(get_('Đơn_Hàng',text_(d.orderId,80,true)),d.accessKey);refreshMoney_(o,[]);
 const all=ledger_(o,[]).filter(p=>['RECEIPT','REFUND','CASE'].includes(p.kind)).reverse();let i=0;
 if(d.cursor){i=all.findIndex(x=>x.id===d.cursor);if(i<0)fail_('HISTORY_CURSOR_INVALID');i++;}const page=all.slice(i,i+20);
 return{id:o.id,order:publicOrder_(o),entries:page.map(p=>({id:p.id,kind:p.kind,at:p.receivedAt||p.createdAt,amount:p.amount,status:p.status,
  eligibleAmount:p.kind==='RECEIPT'?(p.eligibleAmount||0):null,remaining:p.kind==='CASE'?p.remaining:null,purpose:p.kind==='REFUND'?p.purpose||'':undefined})),nextCursor:i+20<all.length?page[page.length-1].id:'',total:all.length};}
function customerSupportMessage_(d){const w=supportAccess_(d.id,d.accessKey);if(['CLOSED','RESOLVED','REJECTED'].includes(w.status)||w.kind==='COVERAGE')fail_('SUPPORT_CASE_CLOSED');
 if(d.revision!==(w.revision||1))fail_('REVISION_CONFLICT');
 // Preserve the old customer anti-spam ceiling across inline AND overflow data.
 if((w.history||[]).length+supportCorrespondence_(w).length>=30)fail_('SUPPORT_HISTORY_LIMIT');
 const note=text_(d.message,1000,true);w.revision=(w.revision||1)+1;w.updatedAt=now_();
 const p=appendSupportMessage_(w,{at:now_(),status:w.status,role:'CUSTOMER',publicNote:note,sequence:w.revision});
 p.writes.push(auditWrite_('CUSTOMER_SUPPORT_MESSAGE',w.id));return p;}
function ownerSupportReply_(d,email){const w=get_('Bảo_Hành',text_(d.id,80,true));if(!w||w.kind==='COVERAGE')fail_('SUPPORT_CASE_NOT_FOUND');
 if(d.revision!==(w.revision||1))fail_('REVISION_CONFLICT');
 const s=!d.status||d.status==='UNCHANGED'?w.status:d.status;if(s!==w.status&&!['REQUESTED','ACKNOWLEDGED','WAITING_CUSTOMER','RESOLVED','REJECTED','CLOSED'].includes(s))fail_('INVALID_STATUS');
 // A message is not evidence of hand-back or refund. Include legacy physical
 // history, not just the current status, when protecting actual obligations.
 const physical=!!(w.returnReceivedAt||w.physicallyReceivedAt||w.physicalState==='RECEIVED'||
  ['RECEIVED','INSPECTING','PROCESSING','IN_PROGRESS'].includes(w.status)||(w.history||[]).some(h=>['RECEIVED','INSPECTING','PROCESSING','IN_PROGRESS'].includes(h.status)));
 if(physical&&s!==w.status)fail_('USE_PHYSICAL_SUPPORT_WORKFLOW');
 if(['CLOSED','RESOLVED','REJECTED'].includes(w.status)&&s!==w.status)fail_('SUPPORT_CASE_CLOSED');
 const o=get_('Đơn_Hàng',w.orderId);if(!o)fail_('SUPPORT_CASE_NOT_FOUND');
 if(['CLOSED','RESOLVED','REJECTED'].includes(s)&&s!==w.status)assertSupportFinancialClosure_(w,s,true);
 w.status=s;w.revision=(w.revision||1)+1;w.updatedAt=now_();
 const p=appendSupportMessage_(w,{at:now_(),status:s,role:'SHOP',actor:email,publicNote:text_(d.publicNote,1000,true),internalNote:text_(d.internalNote,1000,false),sequence:w.revision});
 p.writes.push(auditWrite_('SUPPORT_OWNER_REPLY',w.id,email));return p;
}
function safeUnitSnapshot_(s){if(!s)return null;const out={};for(const k of ['id','productId','productName','color','storage','battery','condition','repairs','accessories','checked','batteryVerified','colorVerified','conditionVerified','updatedAt','status','price','priceVersion','warrantyPolicy'])if(s[k]!==undefined)out[k]=s[k];
 // Frozen order evidence is not a back door to revoked or internal images.
 out.photos=[];out.photoAssets=[];out.photoKind='ILLUSTRATION';return out;
}
function accessForOperation_(op,d){
 const id=op&&op.result&&op.result.id;if(!id)return false;
 if(id.indexOf('PH-')===0){capability_(get_('Leads',id),d.accessKey);return true;}
 if(id.indexOf('DH-')===0){capability_(get_('Đơn_Hàng',id),d.accessKey);return true;}
 if(id.indexOf('TT-')===0){const p=capability_(get_('Thanh_Toán',id),d.accessKey);capability_(get_('Đơn_Hàng',p.orderId),d.accessKey);return true;}
 if(id.indexOf('HT-')===0||id.indexOf('BH-')===0){supportAccess_(id,d.accessKey);return true;}
 return false;
}

/** A16: caller owns the single script lock. Compute from the ledger, not a UI flag.
 * Messages are not payments. An unverified physical request remains independently
 * closable through its physical workflow (A08); PAYMENT is guarded everywhere. */
function supportFinancialObligations_(w) {
 const current=get_('Đơn_Hàng',w.orderId);if(!current)fail_('SUPPORT_CASE_NOT_FOUND');
 const o=JSON.parse(JSON.stringify(current)),all=ledger_(o,[]);
 refreshMoney_(o,[]);
 const pending=all.some(p=>p.kind==='INTENT'&&p.status==='PENDING_VERIFICATION');
 return {blocked:!!(o.refundDue===null||o.refundDue>0||o.returnRefundDue===null||o.returnRefundDue>0||
  o.needsResolution||o.legacyReturnReview||o.unallocatedReceived>0||o.openCaseCount>0||pending||financialIssues_(o,all).length),
  pendingVerification:pending,refundDue:o.refundDue,unallocated:o.unallocatedReceived};
}
function assertSupportFinancialClosure_(w,target,communication) {
 if(!['CLOSED','RESOLVED','REJECTED'].includes(target))return;
 if(w.kind!=='PAYMENT'&&!communication)return;
 if(supportFinancialObligations_(w).blocked)fail_('SUPPORT_FINANCIAL_OBLIGATION_OPEN');
}
function validateSupportClosurePlan_(op) {
 // Rechecked before every apply, including durable journal recovery. No ledger writes
 // belong to a support-close operation. A corrupt legacy plan fails closed for review.
 for(const write of op.writes||[])if(write.table==='Bảo_Hành'&&!write.remove&&write.data.kind==='PAYMENT')
  assertSupportFinancialClosure_(write.data,write.data.status,false);
}
