'use strict';
// Real Apps Script in local Sheets/cache models. No remote services.
const readline=require('node:readline'),{fixture,rid}=require('./fixture.cjs');let f;
function reset(options={}){f=fixture();let u=f.a.call('get_','Kho_Chiếc','TEST-UNIT-1');Object.assign(u,{color:'Titan đen',battery:'86%',condition:'Trầy xước',photos:[],photoAssets:[]});f.a.call('put_','Kho_Chiếc',u);if(options.multiple){for(const [id,color,battery,condition] of [['LOCAL-UNIT-2','Titan tự nhiên','100%','Lướt đẹp'],['LOCAL-UNIT-3','Titan xanh','93%','Trầy nhẹ']])f.admin('stock.save',{...u,id,color,battery,condition});}if(options.disabled){const c=f.a.call('cfg_');c.orders=false;f.a.call('put_','Cấu_Hình',{id:'operating',value:c});}return{priceVersion:f.b.priceVersion,ruleVersion:f.b.ruleVersion,clock:f.a.clock()};}
readline.createInterface({input:process.stdin,crlfDelay:Infinity}).on('line',line=>{try{const r=JSON.parse(line);let out;
 if(r.action==='__reset')out=reset(r.options);
 else if(r.action==='__public')out=f.pub(r.request.action,r.request.data,r.request.requestId);
 else if(r.action==='__snapshot')out={orders:f.a.call('rows_','Đơn_Hàng'),units:f.a.call('rows_','Kho_Chiếc'),payments:f.a.call('rows_','Thanh_Toán'),pending:f.a.call('rows_','Yêu_Cầu_Xử_Lý').filter(x=>x.state==='PREPARED'),issues:f.a.call('consistency_')};
 else if(r.action==='__advance'){f.a.setClock(f.a.clock()+r.ms);out={clock:f.a.clock()};}
 else if(r.action==='__unit'){const u=f.a.call('get_','Kho_Chiếc',r.id||'TEST-UNIT-1');Object.assign(u,r.value);f.a.call('put_','Kho_Chiếc',u);out={ok:true};}
 else if(r.action==='__price'){const b=f.a.call('get_','Bảng_Giá',f.b.priceVersion);b.bundle.prices.catalog.up_15pm_256.price=r.value;f.a.call('put_','Bảng_Giá',b);out={ok:true};}
 else if(r.action==='__cancel'){const nonce=f.a.authorize();out=f.a.call('adminRpc','order.cancel',{id:r.id,note:'LOCAL cancellation',requestId:rid()},nonce);f.a.user('');}
 else if(r.action==='__fail'){f.a.fail(r.point,r.after);out={ok:true};}
 else throw Error('UNKNOWN LOCAL ACTION');
 process.stdout.write(JSON.stringify(out)+'\n');}catch(e){process.stdout.write(JSON.stringify({bridgeError:e.stack})+'\n');}});
