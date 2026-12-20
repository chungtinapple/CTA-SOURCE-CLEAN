/** Real local worker concurrency, shared mock Sheet and lock; NOT live Google contention. */
const {Worker,isMainThread,parentPort,workerData}=require('worker_threads');const {make,ROOT}=require('./gas-mock.cjs');
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert'),core=require('../assets/ct-core.js');
if(!isMainThread){const a=make({shared:workerData.shared});const gate=new Int32Array(workerData.shared,0,8);Atomics.add(gate,3,1);parentPort.postMessage({ready:true});Atomics.wait(gate,2,0);const result=a.call('publicRpc',workerData.request);parentPort.postMessage({result});}
else (async()=>{
 const rows=[];
 async function race(sameKey){
 const shared=new SharedArrayBuffer(8*1024*1024),gate=new Int32Array(shared,0,8),a=make({shared});a.seed();a.authorize();
 const b=JSON.parse(fs.readFileSync(path.join(ROOT,'quan-ly/phat-hanh/backend-bundle.json')));b.prices.updatedAt=new Date(a.clock()-3600000).toISOString();b.hash=a.call('hash_',core.canonical({schemaVersion:2,prices:b.prices,products:b.products,rules:b.rules}));b.priceVersion='P-'+b.hash.slice(0,16);
 a.call('put_','Bảng_Giá',{id:b.priceVersion,state:'READY',hash:b.hash,ruleVersion:b.ruleVersion,bundle:b});a.call('put_','Cấu_Hình',{id:'activePrice',version:b.priceVersion,hash:b.hash});a.call('put_','Cấu_Hình',{id:'operating',value:{orders:true,liveAcceptance:true,policiesApproved:true,holdMinutes:30,storePickup:true,policyVersion:'LOCAL-TEST-ONLY',maxRows:5000}});
 a.call('put_','Kho_Chiếc',{id:'TEST-LAST-UNIT',productId:'up_15pm_256',status:'READY',checked:true,color:'TEST',storage:'256GB',cost:1,imei:'000000000000000'});
 const base={customerName:'CONCURRENT TEST',customerPhone:'0900000000',privacyConsent:true,unitId:'TEST-LAST-UNIT',priceVersion:b.priceVersion,expectedPrice:21200000,expectedTotal:21200000,delivery:'STORE',accessKey:crypto.randomBytes(32).toString('hex')};
 Object.assign(base,require('./checkout-fixture-adapter.cjs').confirmedInput((action,data)=>a.call('publicRpc',{action,requestId:crypto.randomUUID(),data}),base));
 const key=crypto.randomUUID();let ready=0;const results=[];const workers=[];
 const finished=Array.from({length:2},(_,i)=>new Promise((resolve,reject)=>{const worker=new Worker(__filename,{workerData:{shared,request:{action:'order.create',requestId:sameKey?key:crypto.randomUUID(),data:sameKey?base:{...base,accessKey:crypto.randomBytes(32).toString('hex')}}}});workers.push(worker);worker.on('error',reject);worker.on('message',m=>{if(m.ready){ready++;if(ready===2){Atomics.store(gate,2,1);Atomics.notify(gate,2,2);}}else{results.push(m.result);resolve();}});worker.on('exit',code=>{if(code)reject(Error('Worker exit '+code));});}));
 await Promise.all(finished);for(const worker of workers)await worker.terminate();
 assert.equal(a.call('rows_','Đơn_Hàng').length,1);assert.deepEqual(a.call('consistency_'),[]);
 assert.equal(results.filter(r=>r.status==='SAVED').length,1);
 if(sameKey)assert.equal(results.filter(r=>r.status==='ALREADY_SAVED').length,1);else assert.equal(results.filter(r=>r.code==='UNAVAILABLE').length,1);
 return results.map(r=>({status:r.status,code:r.code}));
 }
 for(const same of [false,true]){const name=same?'Two workers, same key → one order and replay':'Two workers, different customers → one last unit';try{rows.push({name,status:'PASS',results:await race(same)});}catch(e){rows.push({name,status:'FAIL',error:e.stack});}}
 fs.writeFileSync(path.join(ROOT,'evidence/concurrency-tests.json'),JSON.stringify({environment:'Two real Node worker_threads started on barrier; shared in-memory Sheet; Atomics lock adapter',liveGoogle:false,tests:rows},null,2));console.log(JSON.stringify(rows,null,2));process.exit(rows.some(r=>r.status==='FAIL')?1:0);
})();
