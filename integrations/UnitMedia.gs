/** RC3-D: private Drive storage, explicit per-photo review and revocable delivery.
 * No Drive URL/file ID is projected publicly. Only PNG derivatives are served;
 * server-side chunk parsing strips all ancillary metadata. Pixel privacy review
 * remains an explicit owner action, not a claim of automatic IMEI detection.
 * State-changing metadata is a tx_ plan under the existing shared lock/journal.
 */
const CT_MEDIA_ANGLES_=['FRONT','BACK','EDGE','CAMERA','SCRATCH','DEFECT','OTHER'];
function mediaUint_(b,i){return b[i]*16777216+b[i+1]*65536+b[i+2]*256+b[i+3];}
function mediaCrc_(bytes){let crc=0xffffffff;for(const b of bytes){crc^=b;for(let i=0;i<8;i++)crc=(crc>>>1)^((crc&1)?0xedb88320:0);}return (crc^0xffffffff)>>>0;}
function sanitizeUnitPng_(base64){
 if(typeof base64!=='string'||base64.length>560000||!/^[A-Za-z0-9+/]+={0,2}$/.test(base64)||base64.length%4)fail_('INVALID_MEDIA_ENCODING');
 const bytes=Utilities.base64Decode(base64).map(x=>(x+256)%256);
 if(bytes.length>400000||bytes.length<45||bytes.slice(0,8).join(',')!=='137,80,78,71,13,10,26,10')fail_('INVALID_MEDIA_PNG');
 let at=8,width=0,height=0,header=false,end=false,image=false;const out=bytes.slice(0,8);
 while(at<bytes.length){
  if(at+12>bytes.length)fail_('INVALID_MEDIA_PNG');const n=mediaUint_(bytes,at),type=String.fromCharCode(...bytes.slice(at+4,at+8));
  if(n>bytes.length-at-12||!/^[A-Za-z]{4}$/.test(type))fail_('INVALID_MEDIA_PNG');
  if(mediaCrc_(bytes.slice(at+4,at+8+n))!==mediaUint_(bytes,at+8+n))fail_('MEDIA_CRC_MISMATCH');
  if(!header && type!=='IHDR')fail_('INVALID_MEDIA_PNG');
  if(type==='IHDR'){
   if(header||n!==13)fail_('INVALID_MEDIA_PNG');header=true;width=mediaUint_(bytes,at+8);height=mediaUint_(bytes,at+12);
   if(!width||!height||width>2000||height>2000||width*height>4000000||bytes[at+18]!==0||bytes[at+19]!==0||bytes[at+20]>1)fail_('MEDIA_DIMENSIONS_EXCEEDED');
  }
  if(type==='IDAT')image=true;
  if(type==='IEND'){if(n!==0||!image||at+12!==bytes.length)fail_('INVALID_MEDIA_PNG');end=true;}
  if(['IHDR','PLTE','IDAT','IEND','tRNS'].includes(type)){for(let i=at;i<at+12+n;i++)out.push(bytes[i]);}
  else if(type[0]===type[0].toUpperCase())fail_('INVALID_MEDIA_PNG');
  at+=12+n;
 }
 if(!end)fail_('INVALID_MEDIA_PNG');
 // Apps Script byte arrays are signed; preserve binary values when writing Blob.
 const data=out.map(v=>v>127?v-256:v),encoded=Utilities.base64Encode(data);
 return{bytes:data,base64:encoded,width,height,contentHash:hash_(encoded),mime:'image/png'};
}
function mediaDescription_(s){const t=text_(s,300,false);if(/(?:\d[\s.-]*){9,}|https?:\/\/|[\w.+-]+@[\w.-]+\.[a-z]{2,}|\b(?:imei|serial|số sê.?ri)\s*[:#]/i.test(t))fail_('MEDIA_PRIVATE_DESCRIPTION');return t;}
function mediaUnit_(id){const u=get_('Kho_Chiếc',text_(id,60,true));if(!u)fail_('UNIT_NOT_FOUND');return u;}
function mediaFind_(u,id){const p=(u.photoAssets||[]).find(x=>x.id===id&&x.schemaVersion===1);if(!p||p.unitId!==u.id||p.productId!==u.productId)fail_('MEDIA_NOT_FOUND');return p;}
function mediaFile_(p){const f=DriveApp.getFileById(p.fileId);assertPrivate_(f);if(f.isTrashed())fail_('MEDIA_NOT_FOUND');const b64=Utilities.base64Encode(f.getBlob().getBytes());if(hash_(b64)!==p.contentHash)fail_('MEDIA_HASH_MISMATCH');return b64;}
function mediaPublicAllowed_(u,p){return p&&p.schemaVersion===1&&p.unitId===u.id&&p.productId===u.productId&&p.kind==='ACTUAL'&&p.status==='APPROVED'&&p.approved===true&&p.privacyReviewed===true&&p.rightsConfirmed===true&&p.actualDeviceConfirmed===true&&!!p.approvedBy&&!!p.approvedAt&&!!p.fileId&&p.reviewedHash===p.contentHash;}
function mediaPublicationEnabled_(){const c=cfg_();return c.unitPhotosEnabled===true&&c.policiesApproved===true&&!!c.unitPhotoPolicyVersion;}
function unitPhotoProjection_(u){
 if(!mediaPublicationEnabled_())return [];
 return (u.photoAssets||[]).filter(p=>mediaPublicAllowed_(u,p)).sort((a,b)=>Number(b.main)-Number(a.main)||(a.order||0)-(b.order||0)||a.id.localeCompare(b.id)).map(p=>({id:p.id,unitId:u.id,productId:u.productId,source:'CONTROLLED_MEDIA',kind:'ACTUAL',description:p.description,angle:p.angle,main:!!p.main,order:p.order,revision:p.revision,createdAt:p.createdAt,approvedAt:p.approvedAt}));
}
/** RC3-D1 A14: a durable PLANNED intent owns one of the twelve slots.
 * Count uncommitted reservations, including legacy intents, while holding the
 * same script lock as every media write. A lost response never frees a slot.
 * CANCEL_PENDING keeps its slot until the private file is verified in trash.
 */
const CT_UNIT_MEDIA_LIMIT_ = 12;
function mediaPending_(u){
 const ids=new Set((u.photoAssets||[]).map(p=>p.id));
 return rows_('Cấu_Hình').filter(x=>x.kind==='UNIT_MEDIA_UPLOAD'&&x.unitId===u.id&&
  ['PLANNED','CANCEL_PENDING'].includes(x.status)&&!ids.has(x.id.replace(/^media-upload:/,'')));
}
function mediaCapacity_(u){const pending=mediaPending_(u);return{limit:CT_UNIT_MEDIA_LIMIT_,committed:(u.photoAssets||[]).length,reserved:pending.length,
 available:Math.max(0,CT_UNIT_MEDIA_LIMIT_-(u.photoAssets||[]).length-pending.length),overCapacity:(u.photoAssets||[]).length+pending.length>CT_UNIT_MEDIA_LIMIT_};}
function mediaRequireSlot_(u,state){
 const c=mediaCapacity_(u);
 if(state){if(!mediaPending_(u).some(x=>x.id===state.id)||c.overCapacity||c.committed>=CT_UNIT_MEDIA_LIMIT_)fail_('MEDIA_COUNT_LIMIT');}
 else if(c.available<1||c.overCapacity)fail_('MEDIA_COUNT_LIMIT');
}
/** Defense for journal replay as well as first apply. Fail closed on an invalid
 * legacy plan rather than overwriting approved assets or committing image 13.
 */
function mediaValidateCommit_(op){
 if(!op.id.startsWith('media-commit:'))return;
 const write=op.writes.find(w=>w.table==='Kho_Chiếc'),state=op.writes.find(w=>w.table==='Cấu_Hình'&&w.data.kind==='UNIT_MEDIA_UPLOAD');
 if(!write||!state||state.data.status!=='DONE')fail_('MEDIA_RECOVERY_REVIEW_REQUIRED');
 const u=write.data,images=u.photoAssets||[],latest=mediaUnit_(u.id);
 if(images.length>CT_UNIT_MEDIA_LIMIT_||new Set(images.map(p=>p.id)).size!==images.length)fail_('MEDIA_COUNT_LIMIT');
 if(latest.productId!==u.productId||!images.some(p=>p.id===op.id.slice('media-commit:'.length)))fail_('MEDIA_RECOVERY_REVIEW_REQUIRED');
 for(const p of latest.photoAssets||[]){const planned=images.find(x=>x.id===p.id);if(!planned||CTCore.canonical(planned)!==CTCore.canonical(p))fail_('MEDIA_RECOVERY_REVIEW_REQUIRED');}
}
/** Find at most one deterministic file. A duplicated name is a manual review,
 * never permission to create another file or arbitrarily delete one. */
function mediaIntentFile_(state,folder){
 const it=folder.getFilesByName(state.filename);let found=null;
 if(it.hasNext())found=it.next();if(it.hasNext())fail_('MEDIA_FILE_AMBIGUOUS');
 if(state.fileId){const pinned=DriveApp.getFileById(state.fileId);if(found&&found.getId()!==pinned.getId())fail_('MEDIA_FILE_AMBIGUOUS');return pinned;}
 return found;
}
/** Explicit owner cancellation, not expiry or automatic deletion. Persist the
 * cancellation intent before touching Drive; keep deterministic identity and
 * hash forever. Trash is reversible and is not permanent deletion. */
function cancelUnitMediaUpload_(d,email){
 if(!/^[a-f0-9-]{32,64}$/i.test(d.requestId||''))fail_('INVALID_REQUEST_ID');
 const u=mediaUnit_(d.unitId),id=text_(d.uploadId,100,true),state=get_('Cấu_Hình',id);
 if(!state||state.kind!=='UNIT_MEDIA_UPLOAD'||state.unitId!==u.id)fail_('MEDIA_UPLOAD_NOT_FOUND');
 const reason=text_(d.reason,300,true),digest=hash_(CTCore.canonical({unitId:u.id,uploadId:id,reason,requestId:d.requestId}));
 if((u.photoAssets||[]).some(p=>p.id===id.replace(/^media-upload:/,''))||state.status==='DONE')fail_('MEDIA_UPLOAD_COMMITTED');
 if(state.cancelHash&&state.cancelHash!==digest)fail_('CONFLICT');
 if(state.status==='CANCELLED')return{ok:true,status:'ALREADY_SAVED',data:{id,unitId:u.id,status:'CANCELLED',trashIsNotPermanentDeletion:true}};
 if(!['PLANNED','CANCEL_PENDING'].includes(state.status))fail_('MEDIA_UPLOAD_NOT_PENDING');
 if(state.status==='PLANNED'){Object.assign(state,{status:'CANCEL_PENDING',cancelHash:digest,cancelRequestId:d.requestId,cancelReason:reason,cancelledBy:email,cancelStartedAt:now_()});put_('Cấu_Hình',state);}
 const file=mediaIntentFile_(state,privateFolder_('CT_UNIT_PHOTO_FOLDER_ID'));
 if(file){
  assertPrivate_(file);if(hash_(Utilities.base64Encode(file.getBlob().getBytes()))!==state.contentHash)fail_('MEDIA_HASH_MISMATCH');
  if(rows_('Kho_Chiếc').some(x=>(x.photoAssets||[]).some(p=>p.fileId===file.getId())))fail_('MEDIA_FILE_REFERENCED');
  // File ID is durable before trashing, including recovery by deterministic name.
  if(state.fileId!==file.getId()){state.fileId=file.getId();put_('Cấu_Hình',state);}
  if(!file.isTrashed())file.setTrashed(true);if(!file.isTrashed())fail_('MEDIA_TRASH_UNCONFIRMED');
 }
 const result=tx_('media-cancel:'+d.requestId,digest,email,()=>{
  state.status='CANCELLED';state.cancelledAt=now_();state.updatedAt=now_();state.fileDisposition=file?'TRASHED':'NO_FILE';
  return{writes:[{table:'Cấu_Hình',data:state},auditWrite_('UNIT_MEDIA_UPLOAD_CANCELLED',id,email)],result:{id,unitId:u.id,status:'CANCELLED',trashIsNotPermanentDeletion:true}};
 });return{ok:true,status:result.status,data:result.data};
}

function mediaReadUnit_(d){
 const u=mediaUnit_(d.unitId);if(!mediaPublicationEnabled_())fail_('MEDIA_PUBLICATION_DISABLED');
 if(d.orderId){const o=capability_(get_('Đơn_Hàng',d.orderId),d.accessKey);if(o.unitId!==u.id||u.orderId!==o.id)fail_('NOT_FOUND_OR_FORBIDDEN');}
 else if(u.status!=='READY'||u.checked!==true||u.orderId)fail_('MEDIA_NOT_AVAILABLE');
 return u;
}
function unitPhotosGet_(d){const u=mediaReadUnit_(d);return{id:u.id,photos:unitPhotoProjection_(u),mediaRevision:u.mediaRevision||0,validUntil:new Date(Date.now()+30000).toISOString()};}
function unitPhotoGet_(d){const u=mediaReadUnit_(d),p=mediaFind_(u,text_(d.photoId,80,true));if(!mediaPublicAllowed_(u,p))fail_('MEDIA_NOT_AVAILABLE');if(d.revision!==p.revision)fail_('MEDIA_REVISION_CHANGED');
 return{id:p.id,unitId:u.id,revision:p.revision,mime:'image/png',base64:mediaFile_(p),description:p.description,kind:'ACTUAL',contentHash:p.contentHash,validUntil:new Date(Date.now()+30000).toISOString()};}
function unitMediaList_(d){const u=mediaUnit_(d.unitId);return{id:u.id,productId:u.productId,revision:u.mediaRevision||0,capacity:mediaCapacity_(u),pending:mediaPending_(u).map(x=>({id:x.id,status:x.status,createdAt:x.createdAt,hasFile:!!x.fileId,cancelRequestId:x.cancelRequestId||'',cancelReason:x.cancelReason||''})),items:(u.photoAssets||[]).filter(p=>p.schemaVersion===1).map(p=>({id:p.id,unitId:u.id,productId:u.productId,kind:p.kind,angle:p.angle,main:!!p.main,order:p.order,description:p.description,revision:p.revision,status:p.status,privacyReviewed:p.privacyReviewed,createdAt:p.createdAt,approvedBy:p.approvedBy||'',approvedAt:p.approvedAt||'',width:p.width,height:p.height}))};}
function unitMediaPreview_(d){const u=mediaUnit_(d.unitId),p=mediaFind_(u,d.photoId);return{id:p.id,revision:p.revision,mime:'image/png',base64:mediaFile_(p),reviewHash:p.contentHash,status:p.status};}
/** Separate bounded upload RPC: the normal 44KB admin mutation limit is unchanged. */
function adminUnitPhotoUpload(payload,nonce){
 try{const email=adminAuth_(nonce);if(typeof payload!=='string'||payload.length>565000)fail_('MEDIA_TOO_LARGE');const req=JSON.parse(payload),d=req.data||{};
  if(req.schemaVersion!==2||!/^[a-f0-9-]{32,64}$/i.test(req.requestId||''))fail_('INVALID_REQUEST');
  return locked_(()=>{
   const u=mediaUnit_(d.unitId);if(!['ACTUAL','INTERNAL'].includes(d.kind)||!CT_MEDIA_ANGLES_.includes(d.angle)||d.mime!=='image/png')fail_('INVALID_MEDIA_TYPE');
   const img=sanitizeUnitPng_(d.base64),description=mediaDescription_(d.description),id='MD-'+hash_(req.requestId).slice(0,32),key='media-upload:'+id;
   const payloadHash=hash_(CTCore.canonical({unitId:u.id,productId:u.productId,kind:d.kind,angle:d.angle,description,contentHash:img.contentHash}));
   let state=get_('Cấu_Hình',key);
   if(state&&state.payloadHash!==payloadHash)fail_('CONFLICT');
   if(state&&state.status==='DONE'){const p=mediaFind_(u,id);return{ok:true,status:'ALREADY_SAVED',data:{id:p.id,unitId:u.id,revision:p.revision,status:p.status}};}
   if(state&&!['PLANNED','DONE'].includes(state.status))fail_(state.status==='CANCELLED'?'MEDIA_UPLOAD_CANCELLED':'MEDIA_CANCELLATION_PENDING');
   if(!state){mediaRequireSlot_(u,null);state={id:key,kind:'UNIT_MEDIA_UPLOAD',status:'PLANNED',createdAt:now_(),payloadHash,filename:id+'.png',unitId:u.id,productId:u.productId,contentHash:img.contentHash,slotVersion:1};put_('Cấu_Hình',state);}
   mediaRequireSlot_(mediaUnit_(u.id),state);
   const folder=privateFolder_('CT_UNIT_PHOTO_FOLDER_ID');let file=mediaIntentFile_(state,folder);
   if(!file)file=folder.createFile(Utilities.newBlob(img.bytes,'image/png',state.filename));
   file.setSharing(DriveApp.Access.PRIVATE,DriveApp.Permission.NONE);assertPrivate_(file);
   if(file.isTrashed()||hash_(Utilities.base64Encode(file.getBlob().getBytes()))!==img.contentHash)fail_('MEDIA_HASH_MISMATCH');
   state.fileId=file.getId();put_('Cấu_Hình',state);
   const r=tx_('media-commit:'+id,payloadHash,email,()=>{
    // Keep the upload intent plus single deterministic Drive filename for recovery.
    const latest=mediaUnit_(u.id);if(latest.productId!==state.productId)fail_('MEDIA_UNIT_CHANGED');
    if((latest.photoAssets||[]).some(x=>x.id===id))fail_('MEDIA_DUPLICATE_STATE');
    mediaRequireSlot_(latest,state);
    const p={schemaVersion:1,id,unitId:u.id,productId:u.productId,kind:d.kind,angle:d.angle,main:false,order:(latest.photoAssets||[]).length,description,
      createdAt:state.createdAt,createdBy:email,revision:1,status:'DRAFT',approved:false,privacyReviewed:false,rightsConfirmed:false,actualDeviceConfirmed:false,
      fileId:file.getId(),contentHash:img.contentHash,width:img.width,height:img.height,mime:'image/png',bytes:img.bytes.length};
    latest.photoAssets=(latest.photoAssets||[]).concat([p]);latest.mediaRevision=(latest.mediaRevision||0)+1;state.status='DONE';state.updatedAt=now_();
    return{writes:[{table:'Kho_Chiếc',data:latest},{table:'Cấu_Hình',data:state},auditWrite_('UNIT_MEDIA_UPLOADED',id,email)],result:{id,unitId:u.id,revision:1,status:'DRAFT'}};
   });return{ok:true,status:r.status,data:r.data};
  });
 }catch(e){return{ok:false,code:e.code||'MEDIA_UPLOAD_UNCONFIRMED',message:'Chưa xác nhận lưu ảnh. Giữ nguyên ảnh và mã thao tác để thử lại.'};}
}
function unitMediaPlan_(action,d,email){
 const u=mediaUnit_(d.unitId),p=mediaFind_(u,text_(d.photoId,80,true));if(d.revision!==p.revision)fail_('MEDIA_REVISION_CHANGED');
 if(action==='unitPhoto.approve'){
  if(d.privacyReviewed!==true||d.rightsConfirmed!==true||d.actualDeviceConfirmed!==true||p.kind!=='ACTUAL'||d.reviewHash!==p.contentHash)fail_('MEDIA_REVIEW_REQUIRED');
  mediaFile_(p);mediaDescription_(p.description);
  Object.assign(p,{status:'APPROVED',approved:true,privacyReviewed:true,rightsConfirmed:true,actualDeviceConfirmed:true,approvedBy:email,approvedAt:now_(),reviewedHash:p.contentHash});
 }else if(action==='unitPhoto.revoke'){
  Object.assign(p,{status:'REVOKED',approved:false,privacyReviewed:false,revokedBy:email,revokedAt:now_(),revocationReason:text_(d.reason,300,true)});
 }else if(action==='unitPhoto.update'){
  const description=mediaDescription_(d.description),angle=text_(d.angle,30,true);if(!CT_MEDIA_ANGLES_.includes(angle)||!Number.isInteger(d.order)||d.order<0||d.order>99)fail_('INVALID_MEDIA_METADATA');
  if(description!==p.description||angle!==p.angle){p.status='DRAFT';p.approved=false;p.privacyReviewed=false;}
  Object.assign(p,{description,angle,order:d.order,main:d.main===true});
  if(p.main)for(const x of u.photoAssets)if(x.id!==p.id&&x.main){x.main=false;x.revision=(x.revision||1)+1;}
 }else fail_('INVALID_ADMIN_ACTION');
 p.revision++;p.updatedAt=now_();u.mediaRevision=(u.mediaRevision||0)+1;
 return{writes:[{table:'Kho_Chiếc',data:u},auditWrite_(action,p.id,email)],result:{id:p.id,unitId:u.id,revision:p.revision,status:p.status,mediaRevision:u.mediaRevision}};
}
