/** RC3-C. Immutable quote snapshots and capability-scoped revision history.
 * Pricing remains exclusively CTCore.quote (unchanged Core.gs).
 * Public views are allowlists, not record dumps. All writes join the existing
 * locked tx_ write-ahead plan; these helpers never persist independently.
 */
const CT_CONDITION_FIELDS_=['model','storage','regionId','batteryId','appearanceId','partsId','tradeId','upgradeId','eligibilityId','deliveryId'];
const CT_QUOTE_VALUE_FIELDS_=['basePrice','regionDelta','batteryDeduction','appearanceDeduction','partsDeduction','checksDeduction','rawTotalDeductionAbs','cappedTotalDeductionAbs','isDeductionCapped','subsidy','finalMin','finalMax','diffMin','diffMax','upgradePrice','isUnpriced','isRejected','belowFloor','requiresStaffInspection'];
const CT_TRADE_LABELS_={
 regionId:{vna:'VN/A · Việt Nam',lla:'LL/A · Mỹ',other:'Phiên bản khác'},
 eligibilityId:{clean:'Quốc tế sạch, đã thoát iCloud, không MDM/Panic-full',reject:'Còn khóa iCloud, Lock, MDM hoặc Panic-full'},
 batteryId:{bat_85_plus:'Pin từ 85% trở lên',bat_80_84:'Pin từ 80–84%',bat_under80:'Pin dưới 80% / báo bảo trì'},
 appearanceId:{app_99:'Đẹp 99%, không cấn móp',app_light:'Trầy nhẹ / xước lông mèo',app_heavy:'Trầy cấn / xước màn hình sâu'},
 partsId:{part_zin:'Nguyên bản, đầy đủ chức năng',part_rep:'Đã thay pin / ép kính',part_unknown:'Báo linh kiện không xác định',part_severe:'Mất Face ID / lỗi camera / sửa main',part_inspect_null:'Trường hợp đặc biệt, cần shop kiểm tra'},
 tradeId:{sell_cash:'Bán máy cũ',trade_up:'Thu cũ lên đời'},
 deliveryId:{local:'Hẹn kiểm tra tại shop',cod:'Đề nghị tư vấn giao xa, chưa chốt phí'},
 failedChecks:{chk_faceid:'Face ID',chk_truetone:'True Tone',chk_speaker:'Loa trong / ngoài',chk_mic:'Mic thu âm / gọi',chk_camera:'Camera trước / sau',chk_charge:'Sạc có dây / không dây',chk_buttons:'Nút nguồn / âm lượng',chk_network:'Wi-Fi / SIM / sóng',chk_touch:'Cảm ứng / màn hình',chk_body:'Vỏ / khung sườn'}
};
function tradeInput_(d){
 const input={};CT_CONDITION_FIELDS_.forEach(k=>input[k]=text_(d[k],100,false));
 if(input.deliveryId&&!['local','cod'].includes(input.deliveryId))fail_('INVALID_DELIVERY');
 input.failedChecks=d.failedChecks||[];return input;
}
function leadEditable_(lead){
 if(['CLOSED','ANONYMIZED'].includes(lead.status))fail_('LEAD_CLOSED');
 if(lead.orderId||rows_('Đơn_Hàng').some(o=>o.leadId===lead.id||o.inspectionId===lead.id||o.quoteId===lead.quoteId||(o.quoteId&&((get_('Báo_Giá',o.quoteId)||{}).leadId===lead.id))))fail_('LEAD_LINKED_ORDER');
}
function requireLeadRevision_(d){
 const lead=capability_(get_('Leads',text_(d.id,80,true)),d.accessKey);leadEditable_(lead);
 if(!Number.isInteger(d.revision)||d.revision!==(lead.revision||1))fail_('REVISION_CONFLICT');return lead;
}
function safeConditions_(d){const o={};for(const k of CT_CONDITION_FIELDS_)o[k]=typeof(d||{})[k]==='string'?d[k]:'';o.failedChecks=Array.isArray((d||{}).failedChecks)?d.failedChecks.filter(k=>Object.prototype.hasOwnProperty.call(CT_TRADE_LABELS_.failedChecks,k)):[];return o;}
function approvedQuoteId_(lead){
 if(lead.approvedQuoteId)return lead.approvedQuoteId;
 // Read-only compatibility for pre-RC3-C leads whose later estimate lost the
 // pointer. Only an existing owner-approved HELD snapshot is evidence; never
 // construct an approval from a customer estimate. Expiry is evaluated below.
 if(lead.quote&&lead.quote.kind==='HELD')return lead.quoteId;
 const held=rows_('Báo_Giá').filter(q=>q.leadId===lead.id&&q.kind==='HELD'&&q.approvedBy&&q.policyVersion&&q.evidence);
 return held.length?held[held.length-1].id:'';
}
function quoteView_(q,lead,approvedId){
 if(!q)return null;
 const out={id:q.id,leadId:lead.id,revision:q.leadRevision||q.revision||1,createdAt:q.createdAt,priceVersion:q.priceVersion,ruleVersion:q.ruleVersion,kind:q.kind,expiresAt:q.expiresAt,previousQuoteId:q.previousQuoteId||'',policyVersion:q.policyVersion||'',conditions:safeConditions_(q.conditions||lead.conditions)};
 for(const k of CT_QUOTE_VALUE_FIELDS_)if(q[k]!==undefined)out[k]=q[k];
 out.status=['CLOSED','ANONYMIZED'].includes(lead.status)?'CLOSED':!Number.isFinite(Date.parse(q.expiresAt))||Date.parse(q.expiresAt)<=Date.now()?'EXPIRED':q.kind==='HELD'?(q.id===(approvedId===undefined?approvedQuoteId_(lead):approvedId)?'APPROVED':'SUPERSEDED'):q.id===lead.quoteId?'ESTIMATE':'SUPERSEDED';
 out.eligibility=tradeEligibility_(q);out.approvalBasis=q.approvalBasis||'';
 if(q.kind==='HELD'&&(q.isRejected===true||(q.conditions||{}).eligibilityId==='reject'||q.isUnpriced===true||q.belowFloor===true||q.requiresStaffInspection===true))out.status='REVIEW_REQUIRED';
 out.calculatedMin=q.calculatedMin==null?q.finalMin:q.calculatedMin;out.calculatedMax=q.calculatedMax==null?q.finalMax:q.calculatedMax;
 return out;
}
function leadView_(o){
 const q=o.quote||get_('Báo_Giá',o.quoteId),approvedId=approvedQuoteId_(o);
 let blocked='';try{leadEditable_(o);}catch(e){blocked=e.code||'LEAD_CLOSED';}
 const c=cfg_();return {id:o.id,createdAt:o.createdAt,updatedAt:o.updatedAt||o.createdAt,model:o.model,storage:o.storage,status:o.status,revision:o.revision||1,quoteId:o.quoteId,quote:quoteView_(q,o,approvedId),approvedQuote:approvedId?quoteView_(get_('Báo_Giá',approvedId),o,approvedId):null,conditions:safeConditions_(o.conditions),customerName:o.customerName,customerPhone:o.phone,region:o.region,contactTime:o.contactTime,note:o.note,canEdit:!blocked,editBlocker:blocked,
 photoPolicy:{enabled:!!(c.photoUpload&&c.policiesApproved&&c.liveAcceptance),days:c.photoRetentionDays,count:c.photoMaxCount,bytes:c.photoMaxBytes}};
}
function leadOptions_(d,c){
 const b=activeBundle_();return {id:'trade-options',priceVersion:b.priceVersion,ruleVersion:b.ruleVersion,updatedAt:b.prices.updatedAt,expiresAt:new Date(Math.min(Date.now()+60000,Date.parse(b.prices.updatedAt)+48*3600000)).toISOString(),leadsEnabled:!!(c.leads&&c.policiesApproved&&c.liveAcceptance),
 models:Object.keys(b.prices.tradeIn).map(name=>({name,storages:Object.keys(b.prices.tradeIn[name].prices).filter(s=>name!=='iPhone 17e'||['256GB','512GB'].includes(s))})),
 upgrades:b.products.products.filter(p=>b.prices.catalog[p.id]).map(p=>({id:p.id,name:p.name,available:b.prices.catalog[p.id].available!==false,price:b.prices.catalog[p.id].price})),
 labels:CT_TRADE_LABELS_,deductions:b.rules.DEDUCTION_RATES,subsidy:b.rules.TRADE_IN_SUBSIDY};
}
function leadPreview_(d,c){
 if(!c.leads||!c.policiesApproved||!c.liveAcceptance)fail_('FEATURE_DISABLED');
 const lead=d.id?requireLeadRevision_(d):null,b=activeBundle_(text_(d.priceVersion,40,true));
 if(d.ruleVersion!==b.ruleVersion)fail_('RULE_VERSION_MISMATCH');
 const q=CTCore.quote(tradeInput_(d),b.prices,b.rules);
 return Object.assign(q,{id:'trade-preview',leadId:lead?lead.id:'',revision:lead?(lead.revision||1):0,priceVersion:b.priceVersion,ruleVersion:b.ruleVersion,createdAt:now_(),expiresAt:new Date(Math.min(Date.now()+60000,Date.parse(b.prices.updatedAt)+48*3600000)).toISOString(),kind:'ESTIMATE_PREVIEW',saved:false});
}
function leadHistory_(d){
 const lead=capability_(get_('Leads',text_(d.id,80,true)),d.accessKey),items=rows_('Báo_Giá').filter(q=>q.leadId===lead.id);
 // Stable append order, newest first; cursor is a quote ID, not an unstable offset.
 items.reverse();const cursor=text_(d.cursor,80,false);let index=0;
 if(cursor){index=items.findIndex(q=>q.id===cursor);if(index<0)fail_('HISTORY_CURSOR_INVALID');index++;}
 const page=items.slice(index,index+20),approvedId=approvedQuoteId_(lead);return {id:lead.id,revision:lead.revision||1,quotes:page.map(q=>quoteView_(q,lead,approvedId)),nextCursor:index+20<items.length?page[page.length-1].id:'',total:items.length};
}
function checkLeadReplay_(op,d){accessForOperation_(op,d);}
