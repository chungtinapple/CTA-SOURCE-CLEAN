'use strict';
/** Test-only stdin/stdout transport for actual Admin.html -> actual .gs, local adapters only. */
const readline=require('node:readline');const {setup}=require('./financial-fixture.cjs');
let state;
function reset(legacy=false){state=setup();require('./mock-services.cjs')(state.f.a);state.sold();state.returned();
 if(legacy){state.refund(1000000,{purpose:'RETURN'});const o=state.read();delete o.returnSettlement;state.f.a.call('put_','Đơn_Hàng',o);const rf=state.f.a.call('rows_','Thanh_Toán').find(p=>p.kind==='REFUND');delete rf.purpose;delete rf.returnSettlementId;rf.allocations.forEach(a=>{delete a.eligibleAmount;delete a.unallocatedAmount;});state.f.a.call('put_','Thanh_Toán',rf);}
 else state.money(1000000);
 return{id:state.o.id,paymentId:state.p};}
readline.createInterface({input:process.stdin,crlfDelay:Infinity}).on('line',line=>{try{const req=JSON.parse(line);let result;
 if(req.action==='__reset')result=reset(req.legacy);
 else if(req.action==='__snapshot')result={order:state.read(),unit:state.unit(),issues:state.f.a.call('consistency_'),ledger:state.f.a.call('rows_','Thanh_Toán')};
 else if(req.action==='__late'){state.money(req.amount);result={ok:true};}
 else if(req.action==='__anonymous'){state.f.a.user('');result=state.f.a.call('adminRpc','ledger.preview',{id:state.o.id},'LOCAL_NONCE');}
 else result=state.raw(req.action,req.data,req.data?.requestId);
 process.stdout.write(JSON.stringify(result)+'\n');
 }catch(e){process.stdout.write(JSON.stringify({ok:false,error:e.stack})+'\n');}});
