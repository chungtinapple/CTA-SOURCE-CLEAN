/** LOCAL TEST fixture only. Uses actual owner stage/activate guards; never bypasses validation. */
const assert=require('node:assert/strict');
const {core,rid}=require('./fixture.cjs');
function publishBundle(f,b) {
  b=JSON.parse(JSON.stringify(b));
  b.hash=f.a.call('hash_',core.canonical({schemaVersion:b.schemaVersion,prices:b.prices,products:b.products,rules:b.rules}));
  b.priceVersion='P-'+b.hash.slice(0,16);
  b.ruleVersion='R-'+f.a.call('hash_',core.canonical(b.rules)).slice(0,16);
  const stage=f.admin('price.stage',{bundle:b});assert.equal(stage.id,b.priceVersion);
  const active=f.admin('price.activate',{version:b.priceVersion});assert.equal(active.hash,b.hash);
  f.b=b;return b;
}
module.exports={publishBundle};
