'use strict';
const readline=require('node:readline'),{setup}=require('./financial-fixture.cjs');let x;
function reset(legacy){x=setup();x.money(1000000,{referenceMatches:false});x.f.a.setClock(x.f.a.clock()+31*60000);x.f.pub('order.get',{id:x.o.id,accessKey:x.o.data.accessKey});
 if(legacy){x.refund(1000000,{purpose:'EXCESS'});const o=x.read(),u=x.unit();o.status='PAYMENT_REVIEW';delete o.financialClosure;delete o.closedAt;u.status='RESERVED';u.orderId=o.id;u.holdUntil=o.holdUntil;x.f.a.call('put_','Đơn_Hàng',o);x.f.a.call('put_','Kho_Chiếc',u);}
 return{id:x.o.id,accessKey:x.o.data.accessKey};}
readline.createInterface({input:process.stdin,crlfDelay:Infinity}).on('line',line=>{try{const r=JSON.parse(line);let out;
 if(r.action==='__reset')out=reset(r.legacy);
 else if(r.action==='__snapshot')out={order:x.read(),unit:x.unit(),issues:x.f.a.call('consistency_'),ledger:x.f.a.call('rows_','Thanh_Toán'),view:x.f.pub('order.get',{id:x.o.id,accessKey:x.o.data.accessKey}).data};
 else if(r.action==='__public')out=x.f.a.call('publicRpc',r.request);
 else out=x.raw(r.action,r.data,r.data?.requestId);
 process.stdout.write(JSON.stringify(out)+'\n');
 }catch(e){process.stdout.write(JSON.stringify({ok:false,error:e.stack})+'\n');}});
