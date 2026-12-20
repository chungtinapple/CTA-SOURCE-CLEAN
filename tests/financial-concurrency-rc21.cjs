'use strict';
/** Two real Node workers sharing only mock Sheets + script lock, never Google/bank calls. */
const {Worker,isMainThread,parentPort,workerData}=require('node:worker_threads');
const {make,ROOT}=require('./gas-mock.cjs');
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
if(!isMainThread){
 const a=make({shared:workerData.shared,user:'owner@example.invalid'}),gate=new Int32Array(workerData.shared,0,8);
 a.setClock(workerData.clock);parentPort.postMessage({ready:true});Atomics.wait(gate,2,0,10000);
 parentPort.postMessage({result:JSON.parse(JSON.stringify(a.call('adminRpc',workerData.action,workerData.data,'LOCAL_NONCE')))});
}else(async()=>{
 const {setup}=require('./financial-fixture.cjs'),{rid}=require('./checkout-fixture-adapter.cjs');const tests=[];
 async function race(s,actions){
  s.f.a.authorize();s.f.a.user('');const gate=new Int32Array(s.shared,0,8);Atomics.store(gate,2,0);let ready=0;const workers=[];
  try{return await Promise.all(actions.map((x,index)=>new Promise((resolve,reject)=>{
   let done=false;const w=new Worker(__filename,{workerData:{shared:s.shared,clock:s.f.a.clock(),...x}});workers.push(w);
   const timer=setTimeout(()=>{if(!done){done=true;reject(Error('Worker timed out'));}},15000);
   w.on('error',e=>{clearTimeout(timer);reject(e);});w.on('exit',c=>{if(!done&&c){clearTimeout(timer);reject(Error('Worker exit '+c));}});
   w.on('message',m=>{if(m.ready){if(++ready===actions.length){Atomics.store(gate,2,1);Atomics.notify(gate,2,actions.length);}}else if('result'in m){done=true;clearTimeout(timer);resolve({index,...m.result});}});
  })));}finally{await Promise.all(workers.map(w=>w.terminate()));}
 }
 const makeReturn=()=>{const shared=new SharedArrayBuffer(8*1024*1024),s=setup({shared});s.shared=shared;s.sold();s.returned();return s;};
 const refund=(s,amount,purpose='RETURN',requestId=rid(),bankRef='RC21-RACE-OUT-'+rid())=>({action:'refund.confirm',data:{id:s.o.id,amount,purpose,requestId,bankRef,checkedInBank:true,note:'LOCAL TEST verified bank refund and beneficiary'}});
 const receipt=s=>({action:'payment.confirm',data:{paymentId:s.p,amount:1000000,requestId:rid(),bankRef:'RC21-RACE-IN-'+rid(),checkedInBank:true,referenceMatches:true,receivedAt:new Date(s.f.a.clock()).toISOString()}});
 async function test(name,body){try{await body();tests.push({name,status:'PASS'});console.log('PASS',name);}catch(e){tests.push({name,status:'FAIL',error:e.stack});console.error('FAIL',name,e.stack);}}
 function consistent(s){assert.deepEqual(JSON.parse(JSON.stringify(s.f.a.call('consistency_'))),[]);}
 for(let repeat=0;repeat<3;repeat++)await test('A05 concurrent late receipt / principal return refund #'+repeat,async()=>{
  const s=makeReturn(),result=await race(s,[receipt(s),refund(s,21200000)]);assert(result.every(x=>x.ok));
  assert.equal(s.read().received,22200000);assert.equal(s.read().refunded,21200000);assert.equal(s.read().unallocatedReceived,1000000);assert.equal(s.read().returnRefundDue,0);assert.equal(s.read().needsResolution,true);
  assert(['RETURNED','RETURN_REFUND_PENDING'].includes(s.read().status));assert.equal(s.unit().status,'UNCHECKED');assert.equal(s.restock().ok,false);consistent(s);
  s.refund(1000000,{purpose:'EXCESS'});assert.equal(s.read().status,'RETURNED');assert.equal(s.read().needsResolution,false);assert.equal(s.restock().ok,true);consistent(s);
 });
 await test('Same RETURN operation replays without consuming extra receipt',async()=>{const s=makeReturn();s.money(1000000);const action=refund(s,21200000),r=await race(s,[action,action]);assert(r.every(x=>x.ok));assert.equal(r.filter(x=>x.status==='ALREADY_SAVED').length,1);assert.equal(s.read().refunded,21200000);assert.equal(s.read().unallocatedReceived,1000000);consistent(s);});
 await test('Distinct full RETURN operations cannot refund twice or consume excess',async()=>{const s=makeReturn();s.money(1000000);const r=await race(s,[refund(s,21200000),refund(s,21200000)]);assert.equal(r.filter(x=>x.ok).length,1);assert.equal(s.read().refunded,21200000);assert.equal(s.read().returnRefundDue,0);assert.equal(s.read().unallocatedReceived,1000000);consistent(s);});
 await test('Distinct partial RETURN refunds accumulate once each',async()=>{const s=makeReturn();const r=await race(s,[refund(s,11000000),refund(s,10200000)]);assert(r.every(x=>x.ok));assert.equal(s.read().status,'RETURNED');assert.equal(s.read().refunded,21200000);consistent(s);});
 await test('Independent RETURN and EXCESS obligations can serialize either way',async()=>{const s=makeReturn();s.money(1000000);const r=await race(s,[refund(s,21200000),refund(s,1000000,'EXCESS')]);assert(r.every(x=>x.ok));assert.equal(s.read().status,'RETURNED');assert.equal(s.read().netReceived,0);assert.equal(s.read().needsResolution,false);assert.equal(s.unit().status,'UNCHECKED');consistent(s);});
 await test('Late cash AFTER RETURNED with two full EXCESS refund attempts',async()=>{const s=makeReturn();s.refund(21200000);s.money(1000000);const r=await race(s,[refund(s,1000000,'EXCESS'),refund(s,1000000,'EXCESS')]);assert.equal(r.filter(x=>x.ok).length,1);assert.equal(s.read().refunded,22200000);assert.equal(s.read().status,'RETURNED');assert.equal(s.unit().status,'UNCHECKED');consistent(s);});
 await test('Same bank reference across distinct outgoing operations is unique',async()=>{const s=makeReturn(),ref='RC21-SAMEBANK-'+rid();const r=await race(s,[refund(s,1000000,'RETURN',rid(),ref),refund(s,1000000,'RETURN',rid(),ref)]);assert.equal(r.filter(x=>x.ok).length,1);assert.equal(r.filter(x=>x.code==='DUPLICATE_BANK_REFERENCE').length,1);assert.equal(s.read().refunded,1000000);consistent(s);});
 await test('Restock versus final refund requires successful reinspection transaction',async()=>{const s=makeReturn();const restock={action:'return.restock',data:{id:s.o.id,requestId:rid(),checked:true,condition:'LOCAL inspected',inspectionNote:'LOCAL full inspection complete'}};const r=await race(s,[refund(s,21200000),restock]);assert.equal(r[0].ok,true);assert.equal(s.read().returnRefundDue,0);if(r[1].ok)assert.equal(s.unit().status,'READY');else{assert.equal(s.unit().status,'UNCHECKED');assert.equal(s.restock().ok,true);}consistent(s);});
 const out={suite:'financial-concurrency-rc21',version:'2.0.0-rc.2.1',mode:'REAL_NODE_WORKERS_SHARED_MOCK_ATOMICS_LOCK_NOT_GOOGLE',passed:tests.filter(x=>x.status==='PASS').length,failed:tests.filter(x=>x.status==='FAIL').length,tests};fs.mkdirSync(path.join(ROOT,'evidence/rc21'),{recursive:true});fs.writeFileSync(path.join(ROOT,'evidence/rc21/financial-concurrency-rc21.json'),JSON.stringify(out,null,2));process.exitCode=out.failed?1:0;
})();
