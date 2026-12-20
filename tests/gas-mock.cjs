/** Local Google Apps Script adapter; NOT a Google service integration test.
 * Can share the JSON store/lock between real Node worker threads for local contention tests.
 * setValues is modeled as one complete row write. Partial cell corruption and actual quotas are not simulated.
 */
const fs=require('fs'),path=require('path'),vm=require('vm'),crypto=require('crypto');
const ROOT=path.resolve(__dirname,'..');
function make(options={}){
 const header=options.shared?new Int32Array(options.shared,0,8):null;
 const bytes=options.shared?new Uint8Array(options.shared,32):null;
 let db=options.db||{sheets:{},properties:{CT_OWNER_EMAIL:'owner@example.invalid',CT_SHEET_ID:'LOCAL_SHEET'},cache:{}};
 let clock=options.clock||Date.parse('2026-12-02T00:00:00+07:00'),activeUser=options.user===undefined?'':options.user,held=false;
 let failAt=0,failAfter=false,writes=0;const calls=[];
 function read(){if(bytes){const n=Atomics.load(header,1);return n?JSON.parse(Buffer.from(bytes.subarray(0,n)).toString()):db;}return db;}
 function save(o){db=o;if(bytes){const buffer=Buffer.from(JSON.stringify(o));if(buffer.length>bytes.length)throw Error('MOCK_STORE_FULL');bytes.set(buffer);Atomics.store(header,1,buffer.length);}}
 if(bytes&&Atomics.load(header,1)===0)save(db);
 function values(name){return read().sheets[name]||[];}
 function mutation(fn){writes++;if(failAt===writes&&!failAfter){failAt=0;throw Error('INJECTED_BEFORE_WRITE');}const d=read();fn(d);save(d);if(failAt===writes&&failAfter){failAt=0;throw Error('INJECTED_AFTER_WRITE');}}
 class Range{
  constructor(name,row,col,nr=1,nc=1){Object.assign(this,{name,row,col,nr,nc});}
  getValues(){const a=values(this.name);return Array.from({length:this.nr},(_,i)=>Array.from({length:this.nc},(_,j)=>(a[this.row+i-1]||[])[this.col+j-1]??''));}
  getValue(){return this.getValues()[0][0];}
  setValues(v){mutation(d=>{const a=d.sheets[this.name]||(d.sheets[this.name]=[]);v.forEach((row,i)=>{const idx=this.row+i-1;while(a.length<=idx)a.push([]);row.forEach((value,j)=>a[idx][this.col+j-1]=value);});});return this;}
  setNumberFormat(){return this;}setFontWeight(){return this;}getRow(){return this.row;}
  createTextFinder(term){const self=this;return{matchEntireCell(){return this;},useRegularExpression(){return this;},findNext(){const a=self.getValues();for(let i=0;i<a.length;i++)if(String(a[i][0])===String(term))return new Range(self.name,self.row+i,self.col);return null;}};}
 }
 const protection={setWarningOnly(){return this;},addEditor(){return this;},getEditors(){return[];},canDomainEdit(){return false;},removeEditors(){return this;},setDomainEdit(){return this;},setDescription(){return this;}};
 class Sheet{constructor(name){this.name=name;}getName(){return this.name;}clear(){mutation(d=>d.sheets[this.name]=[]);return this;}deleteRow(n){mutation(d=>d.sheets[this.name].splice(n-1,1));return this;}getMaxRows(){return (read().capacity||{})[this.name]?.rows||1000;}getMaxColumns(){return (read().capacity||{})[this.name]?.cols||26;}insertRowsAfter(pos,n){const d=read();d.capacity=d.capacity||{};d.capacity[this.name]={rows:this.getMaxRows()+n,cols:this.getMaxColumns()};save(d);return this;}insertColumnsAfter(pos,n){const d=read();d.capacity=d.capacity||{};d.capacity[this.name]={rows:this.getMaxRows(),cols:this.getMaxColumns()+n};save(d);return this;}getRange(...a){if(a[0]+(a[2]||1)-1>this.getMaxRows()||a[1]+(a[3]||1)-1>this.getMaxColumns())throw Error('RANGE_OUT_OF_GRID');return new Range(this.name,...a);}getLastRow(){return values(this.name).length;}getLastColumn(){return Math.max(0,...values(this.name).map(r=>r.length));}setFrozenRows(){return this;}setColumnWidths(){return this;}setColumnWidth(){return this;}getProtections(){return [];}protect(){return protection;}}
 function bookFor(id){const prefix=id==='LOCAL_SHEET'?'':id+'::';return{getId:()=>id,getUrl:()=> 'https://docs.google.com/spreadsheets/d/'+id,setSpreadsheetTimeZone(){},getSheetByName:n=>Object.prototype.hasOwnProperty.call(read().sheets,prefix+n)?new Sheet(prefix+n):null,insertSheet(n){mutation(d=>d.sheets[prefix+n]=[]);return new Sheet(prefix+n);}};}
 const book={getId:()=> 'LOCAL_SHEET',setSpreadsheetTimeZone(){},getSheetByName:n=>Object.prototype.hasOwnProperty.call(read().sheets,n)?new Sheet(n):null,insertSheet(n){mutation(d=>d.sheets[n]=[]);return new Sheet(n);}};
 const menu={addItem(){return this;},addSeparator(){return this;},addToUi(){return this;}};
 const RealDate=Date;class FakeDate extends RealDate{constructor(...args){super(...(args.length?args:[clock]));}static now(){return clock;}}
 const props={getProperty:k=>read().properties[k]||null,setProperty(k,v){mutation(d=>d.properties[k]=String(v));return this;},setProperties(v){mutation(d=>Object.assign(d.properties,v));return this;}};
 const cache={get(k){const v=read().cache[k];return v&&v.until>clock?v.value:null;},put(k,v,ttl){const d=read();d.cache[k]={value:String(v),until:clock+ttl*1000};save(d);},remove(k){const d=read();delete d.cache[k];save(d);}};
 const lock={tryLock(ms){if(header){const end=Date.now()+Math.min(ms,5000);while(Date.now()<end){if(Atomics.compareExchange(header,0,0,1)===0){held=true;return true;}Atomics.wait(header,0,1,5);}return false;}if(held)return false;held=true;return true;},releaseLock(){held=false;if(header){Atomics.store(header,0,0);Atomics.notify(header,0);}}};
 const ctx=vm.createContext({console,Date:FakeDate,Set,Map,Uint8Array,Math,Number,JSON,Object,Array,String,RegExp,Error,Infinity,NaN,
  Utilities:{getUuid:()=>crypto.randomUUID(),computeDigest:(a,s)=>[...crypto.createHash('sha256').update(String(s),'utf8').digest()],DigestAlgorithm:{SHA_256:'SHA_256'},Charset:{UTF_8:'UTF_8'}},
  SpreadsheetApp:{openById:id=>{if(id==='LOCAL_SHEET')return book;if((read().books||[]).includes(id))return bookFor(id);throw Error('BAD_SHEET');},create:title=>{const id='RESTORE-'+crypto.randomUUID();mutation(d=>{d.books=d.books||[];d.books.push(id);d.drive.files[id]={name:title,sharing:'PRIVATE',base64:''};});return bookFor(id);},getActiveSpreadsheet:()=>book,flush(){calls.push('flush');},ProtectionType:{SHEET:'SHEET'},getUi:()=>({createMenu:()=>menu,showSidebar(){}})},
  PropertiesService:{getScriptProperties:()=>props},CacheService:{getScriptCache:()=>cache},Session:{getActiveUser:()=>({getEmail:()=>activeUser}),getEffectiveUser:()=>({getEmail:()=> 'owner@example.invalid'})},LockService:{getScriptLock:()=>lock},
  HtmlService:{createTemplateFromFile:()=>({evaluate:()=>({setTitle(){return this;},addMetaTag(){return this;}})}),createHtmlOutputFromFile:()=>({getContent:()=>''})},ContentService:{createTextOutput:s=>({text:s,setMimeType(){return this;}}),MimeType:{JSON:'JSON'}},
  ScriptApp:{getProjectTriggers:()=>[],newTrigger:()=>({timeBased(){return this;},everyMinutes(){return this;},create(){return this;}})},
  DriveApp:{getFileById:()=>({makeCopy:()=>({getId:()=> 'MOCK_BACKUP',getUrl:()=> 'https://docs.google.com/spreadsheets/d/MOCK_BACKUP'})}),getFolderById:()=>({})}
 });
 for(const file of ['Core.gs','Brand.gs','google-apps-script.gs',...fs.readdirSync(path.join(ROOT,'integrations')).filter(n=>n.endsWith('.gs')&&!['Core.gs','Brand.gs','google-apps-script.gs'].includes(n)).sort()])vm.runInContext(fs.readFileSync(path.join(ROOT,'integrations',file),'utf8'),ctx,{filename:file});
 const run=s=>vm.runInContext(s,ctx),rawCall=(name,...args)=>{ctx.__args=args;return run(name+'(...__args)');};
 const migration=options.biFixture===false?null:require('./bi-legacy-fixture.cjs');
 const call=(name,...args)=>{if(migration)migration.before(rawCall,name,args,clock);return rawCall(name,...args);};
 return {ctx,call,run,patchDb:fn=>{const d=read();fn(d);save(d);},db:()=>JSON.parse(JSON.stringify(read())),clock:()=>clock,setClock:n=>clock=n,user:s=>activeUser=s,writeCount:()=>writes,fail(n,after=false){writes=0;failAt=n;failAfter=after;},clearFailure(){failAt=0;},clearCache(){const d=read();d.cache={};save(d);},lock(){held=true;},unlock(){held=false;},calls,
 seed(){activeUser='owner@example.invalid';call('setup_');if(migration)migration.seed(rawCall,clock);activeUser='';writes=0;},
 authorize(){activeUser='owner@example.invalid';cache.put('admin:'+call('hash_','LOCAL_NONCE'),'owner@example.invalid',1800);return 'LOCAL_NONCE';}
 };
}
module.exports={make,ROOT};
