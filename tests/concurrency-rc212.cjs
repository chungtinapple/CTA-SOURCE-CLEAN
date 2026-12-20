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
 function fresh(){const shared=new SharedArrayBuffer(8*1024*1024),x=setup({shared});x.shared=shared;x.money(1000000,{referenceMatches:false});x.f.a.setClock(x.f.a.clock()+31*60000);x.ok('health');return x;}
 const refund=(x,n=1000000,purpose='EXCESS',bankRef='RACE-OUT-'+rid())=>({action:'refund.confirm',data:{id:x.o.id,amount:n,purpose,bankRef,requestId:rid(),checkedInBank:true,note:'LOCAL bank record checked'}});
 const receipt=x=>({action:'payment.confirm',data:{paymentId:x.p,amount:500000,bankRef:'RACE-IN-'+rid(),requestId:rid(),checkedInBank:true,referenceMatches:true,receivedAt:new Date(x.f.a.clock()).toISOString()}});
 function check(x,refunded,net){const o=x.read(),ledger=x.f.a.call('rows_','Thanh_Toán').filter(p=>p.orderId===o.id);assert.equal(o.refunded,refunded);assert.equal(o.netReceived,net);assert.equal(ledger.filter(p=>p.kind==='RECEIPT').reduce((s,p)=>s+p.amount,0)-ledger.filter(p=>p.kind==='REFUND').reduce((s,p)=>s+p.amount,0),net);assert.equal(x.ok('health').pending,0);assert.equal(x.f.a.call('consistency_').length,0);}
 async function test(id,fn){try{await fn();results.push({id,status:'PASS'});console.log('PASS',id);}catch(e){results.push({id,status:'FAIL',error:e.stack});console.error('FAIL',id,e.message);}}
 await test('A07-RACE-same-operation-once',async()=>{const x=fresh(),a=refund(x),r=await race(x,[a,a]);assert(r.every(r=>r.ok));assert.equal(r.filter(r=>r.status==='ALREADY_SAVED').length,1);check(x,1000000,0);assert.equal(x.read().status,'EXPIRED');assert.equal(x.unit().status,'READY');});
 await test('A07-RACE-distinct-full-refunds-only-one',async()=>{const x=fresh(),r=await race(x,[refund(x),refund(x)]);assert.equal(r.filter(r=>r.ok).length,1);check(x,1000000,0);assert.equal(x.unit().status,'READY');});
 await test('A07-RACE-partial-refunds-close-on-last',async()=>{const x=fresh(),r=await race(x,[refund(x,400000),refund(x,600000)]);assert(r.every(r=>r.ok));check(x,1000000,0);assert.equal(x.unit().status,'READY');});
 await test('A07-RACE-mixed-purposes-close-on-obligations',async()=>{const x=fresh(),r=await race(x,[refund(x,400000,'EXCESS'),refund(x,600000,'ORDER_CLOSURE')]);assert(r.every(r=>r.ok));check(x,1000000,0);assert.equal(x.read().status,'EXPIRED');});
 await test('A07-RACE-duplicate-bank-reference-rejected',async()=>{const x=fresh(),ref='RACE-DUP-'+rid(),r=await race(x,[refund(x,400000,'EXCESS',ref),refund(x,400000,'EXCESS',ref)]);assert.equal(r.filter(r=>r.ok).length,1);assert(r.some(r=>r.code==='DUPLICATE_BANK_REFERENCE'));check(x,400000,600000);assert.equal(x.unit().status,'RESERVED');});
 for(let i=1;i<=3;i++)await test('A07-RACE-refund-vs-late-receipt-'+i,async()=>{const x=fresh(),r=await race(x,[refund(x),receipt(x)]);assert(r.every(r=>r.ok));check(x,1000000,500000);assert.equal(x.read().eligibleReceived,0);assert.equal(x.read().refundDue,500000);assert(['EXPIRED','PAYMENT_REVIEW'].includes(x.read().status));assert.equal(x.read().needsResolution,true);x.refund(500000,{purpose:'EXCESS'});check(x,1500000,0);assert.equal(x.read().status,'EXPIRED');assert.equal(x.unit().status,'READY');});
 await test('A07-RACE-refund-vs-new-reservation',async()=>{const x=fresh(),d=x.f.order(),r=await race(x,[refund(x),{public:true,data:{action:'order.create',requestId:rid(),data:d}}]);assert.equal(r[0].ok,true);check(x,1000000,0);assert.equal(x.read().status,'EXPIRED');// No preview exists while the old reservation owns the unit. Both lock orders
 // are safe, with precise error contracts. Successful creation here is a regression.
 assert.equal(!!d.previewId,false);assert.equal(r[1].status,'INVALID');
 assert(['UNAVAILABLE','PREVIEW_REQUIRED'].includes(r[1].code),JSON.stringify(r[1]));
 assert.equal(x.unit().status,'READY');assert.equal(x.unit().orderId,'');
 assert.equal(x.f.a.call('rows_','Đơn_Hàng').length,1);
 assert.equal(x.f.a.call('rows_','Thanh_Toán').filter(p=>p.kind==='REFUND').length,1);});
 await test('A07-RACE-owner-vs-unauthorized',async()=>{const x=fresh(),a=refund(x),r=await race(x,[a,{...refund(x),user:'intruder@example.invalid'}]);assert.equal(r[0].ok,true);assert.equal(r[1].code,'FORBIDDEN');check(x,1000000,0);});
 const out={version:'2.0.0-rc.2.2',branch:'AI-PRO-INDEPENDENT',mode:'TWO_REAL_NODE_WORKERS_SHARED_MOCK_SHEETS_AND_LOCK',liveVerified:false,passed:results.filter(x=>x.status==='PASS').length,failed:results.filter(x=>x.status==='FAIL').length,results};fs.mkdirSync(path.join(ROOT,'evidence/rc212'),{recursive:true});fs.writeFileSync(path.join(ROOT,'evidence/rc212/concurrency-rc212.json'),JSON.stringify(out,null,2));process.exitCode=out.failed?1:0;
})().catch(e=>{console.error(e.stack);process.exitCode=1;});
