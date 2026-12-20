'use strict';
const {Worker,isMainThread,parentPort,workerData}=require('node:worker_threads');
const {make}=require('./gas-mock.cjs');
if(!isMainThread){
 const a=make({shared:workerData.shared,user:workerData.user||'owner@example.invalid'});
 a.setClock(workerData.clock);const gate=new Int32Array(workerData.shared,0,8);
 parentPort.postMessage({ready:true});Atomics.wait(gate,workerData.slot,0,15000);
 let result;
 if(workerData.public)result=a.call('publicRpc',workerData.request);
 else result=a.call('adminRpc',workerData.action,workerData.data,'LOCAL_NONCE');
 parentPort.postMessage({result:JSON.parse(JSON.stringify(result))});
}
async function execute(f,shared,actions,order){
 f.a.authorize();f.a.user('');const gate=new Int32Array(shared,0,8);[2,3].forEach(i=>Atomics.store(gate,i,0));
 const workers=[],promises=[],ready=[];
 try{
  for(let i=0;i<actions.length;i++){
   let rr,readyResolve;ready.push(new Promise(r=>readyResolve=r));
   const p=new Promise((resolve,reject)=>{
    const w=new Worker(__filename,{workerData:{shared,clock:f.a.clock(),slot:2+i,...actions[i]}});workers.push(w);
    const timer=setTimeout(()=>reject(new Error('WORKER_TIMEOUT')),20000);
    w.on('message',m=>{if(m.ready)readyResolve();else{clearTimeout(timer);resolve(m.result);}});
    w.on('error',e=>{clearTimeout(timer);reject(e);});w.on('exit',c=>{if(c)reject(new Error('WORKER_EXIT_'+c));});
   });promises.push(p);
  }
  await Promise.all(ready);
  if(order){for(const i of order){Atomics.store(gate,2+i,1);Atomics.notify(gate,2+i,1);await promises[i];}}
  else{for(let i=0;i<actions.length;i++){Atomics.store(gate,2+i,1);Atomics.notify(gate,2+i,1);}}
  return await Promise.all(promises);
 }finally{await Promise.all(workers.map(w=>w.terminate()));}
}
module.exports={execute};
