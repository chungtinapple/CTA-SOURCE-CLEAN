'use strict';
// Synthetic local audit only. Run: node probe-a10.cjs /path/to/source
const path=require('path');const {fixture}=require(path.resolve(process.argv[2],'tests/fixture.cjs'));
const f=fixture();const p=f.pub('order.preview',{unitId:'TEST-UNIT-1',priceVersion:f.b.priceVersion,delivery:'STORE'}).data;
const unit=f.a.call('get_','Kho_Chiếc','TEST-UNIT-1');unit.battery='80%';f.a.call('put_','Kho_Chiếc',unit);
const modern=f.order({checkoutVersion:1,previewId:p.id,previewFingerprint:p.fingerprint,policyVersion:p.policyVersion,ruleVersion:p.ruleVersion,termsConsent:true});
const rejected=f.pub('order.create',modern);
const legacy=f.order({termsConsent:false});const accepted=f.pub('order.create',legacy);
const out={scope:'Synthetic local mock only',previewBattery:p.unit.battery,actualBattery:unit.battery,modern:{status:rejected.status,code:rejected.code},legacy:{status:accepted.status,code:accepted.code,orderStatus:accepted.data?.status,unitBattery:accepted.data?.unitSnapshot?.battery},orderCount:f.a.call('rows_','Đơn_Hàng').length,expected:'No unversioned public creation without current preview and terms consent; unless explicitly authorized legacy migration path',observedBypass:rejected.code==='OFFER_CHANGED'&&accepted.status==='SAVED'};console.log(JSON.stringify(out,null,2));
