/** Isolated Drive/Mail/extra spreadsheet adapter. No Google account or network access. */
const crypto=require('crypto');
module.exports=function install(a){
 function patch(fn){a.patchDb(fn);}function read(){return a.db();}
 patch(d=>{d.drive={files:{},folders:{backups:{sharing:'PRIVATE'},photos:{sharing:'PRIVATE'}}};d.sentMail=[];d.mailQuota=100;});
 const owner=()=>({getEmail:()=> 'owner@example.invalid'});
 function blob(v,mime='application/json',name='file.json'){const b=typeof v==='string'?Buffer.from(v):Buffer.from(v);return{getDataAsString:()=>b.toString(),getBytes:()=>[...b],getName:()=>name,getContentType:()=>mime};}
 function props(get){return{getSharingAccess:()=>get().sharing||'PRIVATE',getOwner:owner,getEditors:()=>[],getViewers:()=>[]};}
 function file(id){const get=()=>{const f=read().drive.files[id];if(!f)throw Error('FILE_NOT_FOUND');return f;};return{...props(get),getId:()=>id,getUrl:()=> 'https://drive.google.com/file/d/LOCAL-'+id,getBlob:()=>blob(Buffer.from(get().base64,'base64'),get().mime,get().name),isTrashed:()=>!!get().trashed,setTrashed(v){patch(d=>d.drive.files[id].trashed=v);return this;},setSharing(access){patch(d=>d.drive.files[id].sharing=access);return this;}};}
 function folder(id){const get=()=>{const f=read().drive.folders[id];if(!f)throw Error('FOLDER_NOT_FOUND');return f;};return{...props(get),getFilesByName(name){const list=Object.entries(read().drive.files).filter(([fileId,f])=>f.folder===id && f.name===name && !f.trashed);let i=0;return{hasNext:()=>i<list.length,next:()=>file(list[i++][0])};},createFile(b){const key=crypto.randomUUID();patch(d=>d.drive.files[key]={name:b.getName(),mime:b.getContentType(),base64:Buffer.from(b.getBytes()).toString('base64'),sharing:'PRIVATE',folder:id});return file(key);}};}
 const u=a.ctx.Utilities;u.newBlob=blob;u.base64Decode=s=>[...Buffer.from(s,'base64')];u.base64Encode=b=>Buffer.from(b).toString('base64');
 a.ctx.DriveApp={Access:{PRIVATE:'PRIVATE'},Permission:{NONE:'NONE'},getFileById:file,getFolderById:folder};
 a.ctx.MailApp={getRemainingDailyQuota:()=>read().mailQuota,sendEmail(mail){if(read().failMail)throw Error('MAIL_FAIL');patch(d=>{d.sentMail.push(mail);d.mailQuota--;});}};
 a.call('props_').setProperties({CT_BACKUP_FOLDER_ID:'backups',CT_PHOTO_FOLDER_ID:'photos'});
 return{file,folder,patch};
};
