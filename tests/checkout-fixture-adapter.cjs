'use strict';
/** A10 migration of SYNTHETIC test input only. A preview is requested before the
 * test begins its mutation; no RPC result/assertion is fabricated or weakened.
 * Does not refresh an existing preview, change price/total, retry a mutation or
 * override explicitly supplied consent. The raw fixture stays legacy for probes.
 */
function confirmedInput(pub,d){
 if(d.checkoutVersion!==undefined)return d;
 const r=pub('order.preview',{unitId:d.unitId,priceVersion:d.priceVersion,delivery:d.delivery});
 return {...d,checkoutVersion:1,termsConsent:d.termsConsent===undefined?true:d.termsConsent,
  ...(r.status==='OK'?{previewId:r.data.id,previewFingerprint:r.data.fingerprint,ruleVersion:r.data.ruleVersion,policyVersion:r.data.policyVersion}:{} )};
}
function fixture(options={}){
 const base=require('./fixture.cjs'),f=base.fixture(options),legacy=f.order;
 f.order=(extra={})=>confirmedInput(f.pub,legacy(extra));
 f.create=(data=f.order())=>{const r=f.pub('order.create',data);require('assert').equal(r.status,'SAVED',JSON.stringify(r));return {data,id:r.data.id,record:r.data};};return f;
}
module.exports={...require('./fixture.cjs'),fixture,confirmedInput};
