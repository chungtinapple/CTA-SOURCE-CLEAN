'use strict';
// Exact integrated GAS, synthetic store only. No legacy fixture migration.
const readline=require('readline'),H=require('./a17-helpers.cjs');let x;
function reset(){x=H.prepare('CASH');H.corrupt(x,'fee');return{clock:x.f.a.clock(),id:x.o.id,key:x.o.d.accessKey,nonce:x.f.nonce};}
function dispatch(r){if(r.action==='__reset')return reset();x.f.noRate();
 if(r.action==='__public')return x.f.pub(r.request.action,r.request.data,r.request.requestId);
 if(r.action==='__admin')return x.f.raw(r.name,r.data,r.data.requestId);
 if(r.action==='__snapshot')return H.stored(x);
 if(r.action==='__advance'){x.f.a.setClock(x.f.a.clock()+r.ms);return{clock:x.f.a.clock()};}
 throw Error('Unknown synthetic action');}
readline.createInterface({input:process.stdin}).on('line',s=>{try{console.log(JSON.stringify(dispatch(JSON.parse(s))));}catch(e){console.log(JSON.stringify({bridgeError:e.stack}));}});
