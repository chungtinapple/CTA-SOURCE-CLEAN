'use strict';
const {Worker,isMainThread,parentPort,workerData}=require('node:worker_threads');
const {make,ROOT}=require('./gas-mock.cjs');
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
if(!isMainThread){
 const a=make({shared:workerData.shared,user:workerData.user===undefined?'owner@example.invalid':workerData.user}),gate=new Int32Array(workerData.shared,0,8);
 a.setClock(workerData.clock);parentPort.postMessage({ready:true});Atomics.wait(gate,2,0,10000);
 const r=workerData.public?a.call('publicRpc',workerData.data):a.call('adminRpc',workerData.action,workerData.data,'LOCAL_NONCE');
 parentPort.postMessage({result:JSON.parse(JSON.stringify(r))});
}else(async()=>{
 const {setup}=require('./financial-fixture.cjs'),{rid}=require('./checkout-fixture-adapter.cjs');const results=[];
 async function race(s,actions){s.f.a.authorize();s.f.a.user('');const gate=new Int32Array(s.shared,0,8);Atomics.store(gate,2,0);let ready=0;const workers=[];
  try{return await Promise.all(actions.map(x=>new Promise((resolve,reject)=>{let done=false;const w=new Worker(__filename,{workerData:{shared:s.shared,clock:s.f.a.clock(),...x}});workers.push(w);
   const timer=setTimeout(()=>{if(!done){done=true;reject(Error('worker timed out'));}},15000);
   w.on('error',e=>{clearTimeout(timer);reject(e);});w.on('exit',c=>{if(!done){clearTimeout(timer);reject(Error('worker exited before result '+c));}});
   w.on('message',m=>{if(m.ready){if(++ready===actions.length){Atomics.store(gate,2,1);Atomics.notify(gate,2,actions.length);}}else{done=true;clearTimeout(timer);resolve(m.result);}});
  })));}finally{await Promise.all(workers.map(w=>w.terminate()));}}

 function fresh(){const shared=new SharedArrayBuffer(8*1024*1024),x=setup({shared});x.shared=shared;return x;}
 const request=(x,kind='RETURN',key=rid())=>({public:true,data:{action:'support.create',requestId:key,data:{orderId:x.o.id,accessKey:x.o.data.accessKey,kind,issue:'LOCAL concurrent support'}}});
 const view=x=>({public:true,data:{action:'order.get',requestId:rid(),data:{id:x.o.id,accessKey:x.o.data.accessKey}}});
 const expiry=x=>x.f.a.setClock(Date.parse(x.read().holdUntil)+1);
 const support=(x,kind='RETURN')=>{const r=x.f.pub('support.create',request(x,kind).data.data);assert.equal(r.status,'SAVED');return r.data.id;};
 const refund=x=>({action:'refund.confirm',data:{id:x.o.id,amount:1000000,purpose:'EXCESS',bankRef:'A08-OUT-'+rid(),requestId:rid(),checkedInBank:true,note:'LOCAL actual refund checked'}});
 function settled(x){assert.equal(x.read().status,'EXPIRED');assert.equal(x.read().netReceived,0);assert.equal(x.read().needsResolution,false);assert.equal(x.unit().status,'READY');assert.equal(x.unit().orderId,'');assert.equal(x.ok('health').pending,0);}
 async function test(id,fn){try{await fn();results.push({id,status:'PASS'});console.log('PASS',id);}catch(e){results.push({id,status:'FAIL',error:e.stack});console.error('FAIL',id,e.message);}}
 await test('A08-RACE-duplicate-support-once',async()=>{const x=fresh(),a=request(x),r=await race(x,[a,a]);assert(r.every(x=>['SAVED','ALREADY_SAVED'].includes(x.status)));assert.equal(x.f.a.call('rows_','Bảo_Hành').length,1);expiry(x);x.ok('health');settled(x);});
 for(const kind of ['RETURN','WARRANTY'])await test('A08-RACE-'+kind+'-request-vs-expiry',async()=>{const x=fresh();expiry(x);const r=await race(x,[request(x,kind),view(x)]);assert.equal(r[0].status,'SAVED');assert.equal(r[1].status,'OK');settled(x);});
 for(const kind of ['RETURN','WARRANTY'])await test('A08-RACE-'+kind+'-support-vs-full-refund',async()=>{const x=fresh();x.money(1000000,{referenceMatches:false});expiry(x);x.ok('health');const r=await race(x,[request(x,kind),refund(x)]);assert.equal(r[0].status,'SAVED');assert.equal(r[1].ok,true);settled(x);});
 await test('A08-RACE-close-request-vs-refund',async()=>{const x=fresh();x.money(1000000,{referenceMatches:false});const id=support(x);expiry(x);x.ok('health');const r=await race(x,[{action:'warranty.update',data:{id,status:'CLOSED',note:'LOCAL close unverified request',requestId:rid()}},refund(x)]);assert(r.every(x=>x.ok));settled(x);});
 await test('A08-RACE-expiry-vs-new-owner',async()=>{const x=fresh();support(x);expiry(x);const r=await race(x,[view(x),{public:true,data:{action:'order.create',requestId:rid(),data:x.f.order()}}]);assert.equal(r[0].status,'OK');assert.equal(r[1].status,'SAVED');assert.equal(x.read().status,'EXPIRED');assert.equal(x.unit().orderId,r[1].data.id);assert.equal(x.unit().status,'RESERVED');assert.equal(x.ok('health').issues.length,0);});
 await test('A08-RACE-support-vs-new-owner',async()=>{const x=fresh();expiry(x);const r=await race(x,[request(x,'WARRANTY'),{public:true,data:{action:'order.create',requestId:rid(),data:x.f.order()}}]);assert.equal(r[0].status,'SAVED');assert.equal(r[1].status,'SAVED');assert.equal(x.unit().orderId,r[1].data.id);assert.equal(x.read().status,'EXPIRED');});
 await test('A08-RACE-warranty-intake-duplicate-once',async()=>{const x=fresh();x.sold();const id=support(x,'WARRANTY'),a={action:'warranty.update',data:{id,status:'RECEIVED',physicallyReceived:true,note:'LOCAL actual intake',requestId:rid()}},r=await race(x,[a,a]);assert(r.every(x=>x.ok));assert.equal(x.unit().status,'WARRANTY');assert.equal(x.f.a.call('get_','Bảo_Hành',id).history.length,1);});
 await test('A08-RACE-owner-vs-unauthorized-support-close',async()=>{const x=fresh(),id=support(x),a={action:'warranty.update',data:{id,status:'CLOSED',note:'LOCAL resolve request',requestId:rid()}},r=await race(x,[a,{...a,user:'intruder@example.invalid'}]);assert.equal(r[0].ok,true);assert.equal(r[1].code,'FORBIDDEN');expiry(x);x.ok('health');settled(x);});
 const out={version:JSON.parse(fs.readFileSync(path.join(ROOT,'release.json'))).version,branch:'AI-PRO-INDEPENDENT',mode:'TWO_REAL_NODE_WORKERS_SHARED_MOCK_SHEETS_AND_LOCK',liveVerified:false,passed:results.filter(x=>x.status==='PASS').length,failed:results.filter(x=>x.status==='FAIL').length,results};fs.mkdirSync(path.join(ROOT,'evidence/rc3a'),{recursive:true});fs.writeFileSync(path.join(ROOT,'evidence/rc3a/a08-concurrency.json'),JSON.stringify(out,null,2));process.exitCode=out.failed?1:0;
})().catch(e=>{console.error(e.stack);process.exitCode=1;});
