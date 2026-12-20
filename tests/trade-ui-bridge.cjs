'use strict';
// Local-only bridge. Real production functions run inside the isolated Sheets model.
const readline=require('node:readline'),{fixture,rid,token}=require('./fixture.cjs');let f;
function reset(options={}){f=fixture();if(options.disabled){const c=f.a.call('cfg_');c.leads=false;f.a.call('put_','Cấu_Hình',{id:'operating',value:c});}return{priceVersion:f.b.priceVersion,ruleVersion:f.b.ruleVersion,clock:f.a.clock(),draft:f.lead()};}
readline.createInterface({input:process.stdin,crlfDelay:Infinity}).on('line',line=>{try{const r=JSON.parse(line);let out;
 if(r.action==='__reset')out=reset(r.options||{});
 else if(r.action==='__public')out=f.pub(r.request.action,r.request.data,r.request.requestId);
 else if(r.action==='__snapshot')out={leads:f.a.call('rows_','Leads'),quotes:f.a.call('rows_','Báo_Giá'),orders:f.a.call('rows_','Đơn_Hàng'),units:f.a.call('rows_','Kho_Chiếc'),operations:f.a.call('rows_','Yêu_Cầu_Xử_Lý'),issues:f.a.call('consistency_')};
 else if(r.action==='__advance'){f.a.setClock(f.a.clock()+r.ms);out={clock:f.a.clock()};}
 else if(r.action==='__seedLead'){const d=f.lead(r.data||{}),key=rid(),res=f.pub('lead.create',d,key);out={data:d,key,response:res};}
 else if(r.action==='__approve'){f.admin('config.save',{value:{quoteHoldEnabled:true,quoteHoldHours:24,quoteHoldPolicyVersion:'LOCAL-ONLY'}});out=f.admin('quote.approve',{id:r.id,revision:r.revision,finalMin:15000000,finalMax:15200000,evidence:'LOCAL policy and device inspection'});}
 else if(r.action==='__update'){const l=f.a.call('get_','Leads',r.id);out=f.pub('lead.update',{...f.lead(),...l.conditions,id:l.id,revision:l.revision,accessKey:r.accessKey,...r.data});}
 else if(r.action==='__lead'){const l=f.a.call('get_','Leads',r.id);Object.assign(l,r.value);f.a.call('put_','Leads',l);out={ok:true};}
 else if(r.action==='__unit'){const u=f.a.call('get_','Kho_Chiếc',r.id||'TEST-UNIT-1');Object.assign(u,r.value);f.a.call('put_','Kho_Chiếc',u);out={ok:true};}
 else if(r.action==='__fail'){f.a.fail(r.point,r.after);out={ok:true};}
 else if(r.action==='__clearFail'){f.a.clearFailure();out={ok:true};}
 else if(r.action==='__revoke'){const l=f.a.call('get_','Leads',r.id);l.tokenHash=f.a.call('hash_',token());f.a.call('put_','Leads',l);out={ok:true};}
 else throw Error('UNKNOWN LOCAL ACTION');
 process.stdout.write(JSON.stringify(out)+'\n');}catch(e){process.stdout.write(JSON.stringify({bridgeError:e.stack})+'\n');}});
