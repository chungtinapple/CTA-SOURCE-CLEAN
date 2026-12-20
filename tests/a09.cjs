'use strict';
const assert=require('node:assert/strict'),fs=require('fs'),path=require('path'),C=require('../assets/catalog.js');
const R=path.resolve(__dirname,'..'),results=[],p={id:'LOCAL-P',name:'iPhone 15 Pro Max 256GB (99%)',group:'used',color:'Titan tự nhiên',battery:'100%',cond:'Lướt đẹp',price:17000000,available:true};
const u={id:'LOCAL-U1',productId:p.id,status:'READY',color:'Titan đen',battery:'86%',condition:'Trầy xước'};
function t(id,fn){try{fn();results.push({id,status:'PASS'});}catch(e){results.push({id,status:'FAIL',error:e.stack});console.error('FAIL',id,e.message);}}
const choose=(q='',s={},us=[u],options={})=>C.select([p],{stock:'VERIFIED',searchQuery:q,...s},{verifiedUnits:()=>us,...options}).length;
for(const [q,n] of [['pin 95',0],['pin 86',1],['pin 85',1],['pin 87',0],['pin 100',0],['Titan tự nhiên',0],['titan tu nhien',0],['Titan đen',1],['titan den',1],['lướt đẹp',0],['luot dep',0],['trầy xước',1],['tray xuoc',1],['15pm',1],['ip15 promax 256gb titan den pin86 tray xuoc',1],['15pm 512gb',0],['16pm titan den',0],['15pm titan tu nhien',0],['iPhone cũ',1],['iPhone mới',0]])t('A09-query-'+q,()=>assert.equal(choose(q),n));
t('A09-combined-compatible',()=>assert.equal(choose('15pm titan den pin 86 tray xuoc',{color:'Titan đen',condition:'Trầy xước',battery:'85',storage:'256GB',model:'PRO_MAX',series:'15',group:'used'}),1));
for(const s of [{color:'Titan tự nhiên'},{condition:'Lướt đẹp'},{battery:'90'}])t('A09-combined-incompatible-'+JSON.stringify(s),()=>assert.equal(choose('15pm',s),0));
const u2={...u,id:'LOCAL-U2',color:'Titan tự nhiên',battery:'100%',condition:'Lướt đẹp'},u3={...u,id:'LOCAL-U3',color:'Titan xanh',battery:'93%',condition:'Trầy nhẹ'};
for(const us of [[u,u2],[u,u2,u3]]){
 t('A09-'+us.length+'-no-cross-unit-pin',()=>assert.equal(choose('pin 95',{color:'Titan đen'},us),0));
 t('A09-'+us.length+'-no-cross-unit-condition',()=>assert.equal(choose('luot dep',{color:'Titan đen'},us),0));
 t('A09-'+us.length+'-no-cross-unit-query',()=>assert.equal(choose('titan den pin 95',{},us),0));
 t('A09-'+us.length+'-valid-single-unit',()=>assert.equal(choose('titan tu nhien pin 95 luot dep',{},us),1));
}
for(const status of ['READY','RESERVED','SOLD','UNCHECKED','WARRANTY','UNAVAILABLE'])t('A09-status-'+status,()=>assert.equal(choose('titan den',{},[{...u,status}]),status==='READY'?1:0));
for(const key of ['battery','color','condition']){
 const q={battery:'pin 85',color:'titan den',condition:'tray xuoc'}[key];
 for(const v of ['',null,undefined])t('A09-unknown-'+key+'-'+String(v),()=>assert.equal(choose(q,{},[{...u,[key]:v}]),0));
 t('A09-unverified-'+key,()=>assert.equal(choose(q,{},[{...u,[key+'Verified']:false}]),0));
}
for(const battery of ['Chưa xác minh 95%','86–95%','Pin 95% chưa kiểm tra'])t('A09-ambiguous-battery-'+battery,()=>assert.equal(choose('pin 95',{},[{...u,battery}]),0));
t('A09-expired-provider',()=>assert.equal(choose('15pm',{},[]),0));
t('A09-explicit-stale-snapshot',()=>assert.equal(choose('15pm',{},[u],{inventoryFresh:false}),0));
t('A09-expired-snapshot-timestamp',()=>assert.equal(choose('15pm',{},[u],{now:10000,inventoryExpiresAt:new Date(9999).toISOString()}),0));
t('A09-malformed-snapshot-timestamp',()=>assert.equal(choose('15pm',{},[u],{inventoryExpiresAt:'broken'}),0));
t('A09-expired-unit-timestamp',()=>assert.equal(choose('15pm',{},[{...u,verifiedUntil:'2000-01-01T00:00:00Z'}]),0));
t('A09-unchecked-unit',()=>assert.equal(choose('15pm',{},[{...u,checked:false}]),0));
t('A09-wrong-product',()=>assert.equal(choose('15pm',{},[{...u,productId:'OTHER'}]),0));
t('A09-url-restores-physical-query',()=>{const s={...C.defaults,stock:'VERIFIED',searchQuery:'15pm pin 95',color:'Titan đen',condition:'Trầy xước'};assert.deepEqual(C.fromQuery(C.toQuery(s)),s);assert.equal(C.select([p],C.fromQuery(C.toQuery(s)),{verifiedUnits:()=>[u,u2]}).length,0);});
t('A09-missing-unit-facts-never-fallback-to-listing',()=>assert.equal(choose('titan tu nhien pin 95 luot dep',{},[{id:'LOCAL',productId:p.id,status:'READY'}]),0));
t('A09-battery-not-derived-from-listing-name-99',()=>assert.equal(choose('99',{},[u]),0));
t('A09-no-input-mutation',()=>{const before=JSON.stringify([p,u]);choose('15pm pin 95');assert.equal(JSON.stringify([p,u]),before);});
const out={suite:'a09',mode:'LOCAL_SYNTHETIC_CATALOG_NOT_REAL_STOCK',liveVerified:false,passed:results.filter(x=>x.status==='PASS').length,failed:results.filter(x=>x.status==='FAIL').length,results};fs.mkdirSync(path.join(R,'evidence/rc3b'),{recursive:true});fs.writeFileSync(path.join(R,'evidence/rc3b/a09.json'),JSON.stringify(out,null,2));console.log(out.passed,'PASS',out.failed,'FAIL');process.exitCode=out.failed?1:0;
