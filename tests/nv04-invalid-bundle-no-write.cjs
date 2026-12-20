/** Adversarial tests: no order/ledger/reservation writes from invalid active bundles.
 * Local GAS mock only, synthetic fixtures, no Google/bank/network calls.
 */
const assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const {fixture,core,rid,ROOT}=require('./fixture.cjs');
const {confirmedInput}=require('./checkout-fixture-adapter.cjs');
const rows=[];
function test(id,fn){try{const d=fn();rows.push({id,status:'PASS',detail:d});console.log('PASS',id);}
catch(e){rows.push({id,status:'FAIL',error:e.stack});console.error('FAIL',id,e.message);}}
function fresh(){
 const f=fixture(),d=f.order();Object.assign(d,confirmedInput((a,data)=>f.pub(a,data),d));
 return {f,d};
}
function resign(f,record,active){
 const b=record.bundle;
 b.hash=f.a.call('hash_',core.canonical({schemaVersion:b.schemaVersion,prices:b.prices,products:b.products,rules:b.rules}));
 b.priceVersion='P-'+b.hash.slice(0,16);
 b.ruleVersion='R-'+f.a.call('hash_',core.canonical(b.rules)).slice(0,16);
 record.id=b.priceVersion;record.hash=b.hash;record.ruleVersion=b.ruleVersion;active.version=b.priceVersion;active.hash=b.hash;
}
const mutations=[
 ['ROW-HASH-MISSING','BUNDLE_RECORD_MISMATCH',(f,r,a)=>{delete r.hash;}],
 ['ROW-HASH-WRONG','BUNDLE_RECORD_MISMATCH',(f,r,a)=>{r.hash='0'.repeat(64);}],
 ['ROW-RULE-MISSING','BUNDLE_RECORD_MISMATCH',(f,r,a)=>{delete r.ruleVersion;}],
 ['ACTIVE-HASH-MISSING','BUNDLE_RECORD_MISMATCH',(f,r,a)=>{delete a.hash;}],
 ['ACTIVE-HASH-WRONG','BUNDLE_RECORD_MISMATCH',(f,r,a)=>{a.hash='0'.repeat(64);}],
 ['CONTENT-PRICE-TAMPER','BUNDLE_HASH_MISMATCH',(f,r,a)=>{r.bundle.prices.catalog.up_15pm_256.price++;}],
 ['RULE-METADATA-TAMPER','RULE_HASH_MISMATCH',(f,r,a)=>{r.bundle.ruleVersion='R-'+'0'.repeat(16);}],
 ['128GB-WITH-VALID-HASH','INVALID_17E_CAPACITY',(f,r,a)=>{r.bundle.prices.tradeIn['iPhone 17e'].prices['128GB']=13500000;resign(f,r,a);}],
 ['128GB-DEFAULT-VALID-HASH','INVALID_17E_DEFAULT',(f,r,a)=>{r.bundle.prices.tradeIn['iPhone 17e'].pop='128GB';resign(f,r,a);}],
 ['ROW-STATE-NOT-READY','PRICE_NOT_READY',(f,r,a)=>{r.state='DRAFT';}],
];
for(const [id,code,mutate] of mutations)for(const entry of ['PUBLIC','OWNER']){
 test('INVALID-BUNDLE-'+id+'-'+entry,()=>{
  const {f,d}=fresh();let rec=f.a.call('get_','Bảng_Giá',f.b.priceVersion),active=f.a.call('get_','Cấu_Hình','activePrice');
  mutate(f,rec,active);f.a.call('put_','Bảng_Giá',rec);f.a.call('put_','Cấu_Hình',active);d.priceVersion=active.version;
  const tables=['Đơn_Hàng','Thanh_Toán','Kho_Chiếc','Báo_Giá','Leads'];
  const snapshot=Object.fromEntries(tables.map(t=>[t,core.canonical(f.a.call('rows_',t))]));
  const reply=entry==='PUBLIC'?f.pub('order.create',d):
    (f.a.user('owner@example.invalid'),f.a.call('adminRpc','order.create',{...d,requestId:rid()},f.nonce));
  assert.equal(reply.code,code,JSON.stringify(reply));assert.notEqual(reply.status,'SAVED');assert.notEqual(reply.ok,true);
  for(const t of tables)assert.equal(core.canonical(f.a.call('rows_',t)),snapshot[t],t+' changed');
  assert.equal(f.a.call('rows_','Đơn_Hàng').length,0);assert.equal(f.a.call('rows_','Thanh_Toán').length,0);
  assert.equal(f.a.call('get_','Kho_Chiếc','TEST-UNIT-1').status,'READY');
  return {entry,expectedCode:code,actualCode:reply.code,unchangedTables:tables};
 });
}
test('VALID-BUNDLE-ORDER-CONTROL',()=>{const {f,d}=fresh();const r=f.pub('order.create',d);
 assert.equal(r.status,'SAVED',JSON.stringify(r));assert.equal(f.a.call('rows_','Đơn_Hàng').length,1);
 assert.equal(f.a.call('rows_','Thanh_Toán').length,0);});
const result={scope:'Real approved backend functions with local GAS mock; no live finance',results:rows,
 counts:{PASS:rows.filter(r=>r.status==='PASS').length,FAIL:rows.filter(r=>r.status==='FAIL').length}};
fs.mkdirSync(path.join(ROOT,'evidence/nv05'),{recursive:true});fs.writeFileSync(path.join(ROOT,'evidence/nv05/invalid-bundle-no-write.json'),JSON.stringify(result,null,2));
console.log(result.counts);process.exitCode=result.counts.FAIL?1:0;
