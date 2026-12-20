'use strict';const fs=require('fs'),path=require('path');const{A,rid,ROOT}=require('./bi-fixture.cjs');const H=require('./a17-helpers.cjs'),{execute}=require('./bi-workers.cjs');const results=[];
async function test(id,fn){try{await fn();results.push({id,status:'PASS'});}catch(e){results.push({id,status:'FAIL',error:e.stack});}console.log(results.at(-1).status,id);}
(async()=>{
for(const method of ['CASH','BANK_TRANSFER']){
 for(const order of [null,[0,1],[1,0]])await test('A17-RACE-'+method+'-'+(order?order.join(''):'simultaneous'),async()=>{const shared=new SharedArrayBuffer(16000000),x=H.prepare(method,{shared});H.corrupt(x,'revision');const d=H.data(x);const r=await execute(x.f,shared,[0,1].map(()=>({action:H.action(x),data:{...d,requestId:rid()}})),order);A.equal(r.filter(y=>y.ok).length,1);A.match(r.find(y=>!y.ok).code,/DUPLICATE_(CASH|BANK)_REFERENCE/);H.assertReview(x);});
 await test('A17-RACE-'+method+'-same-key-replay',async()=>{const shared=new SharedArrayBuffer(16000000),x=H.prepare(method,{shared});H.corrupt(x,'fee');const d={...H.data(x),requestId:rid()};const r=await execute(x.f,shared,[0,1].map(()=>({action:H.action(x),data:d})));A.equal(r.filter(y=>y.ok).length,2);A.equal(r.filter(y=>y.status==='SAVED').length,1);H.assertReview(x);});
}
const out={suite:'a17-concurrency',mode:'TWO_NODE_WORKERS_SHARED_STORE_ATOMIC_LOCK',passed:results.filter(x=>x.status==='PASS').length,failed:results.filter(x=>x.status==='FAIL').length,skip:0,notRun:0,results};fs.mkdirSync(path.join(ROOT,'evidence/business-integration/current'),{recursive:true});fs.writeFileSync(path.join(ROOT,'evidence/business-integration/current/a17-concurrency.json'),JSON.stringify(out,null,2));console.log('TOTAL',out.passed,out.failed);process.exitCode=out.failed?1:0;
})();
