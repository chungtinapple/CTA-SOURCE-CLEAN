'use strict';
const path=require('path');const {fixture,rid}=require(path.join(process.argv[2],'tests/fixture.cjs'));
const f=fixture(), d=f.lead({channel:'ZALO',utmCampaign:'student-launch',parentId:'PH-REF-TEST'}), r=f.pub('lead.create',d), id=r.data.id;
const before=f.a.call('get_','Leads',id);const edit={...d,id,revision:1,batteryId:'bat_80_84'};for(const k of ['channel','utmCampaign','parentId'])delete edit[k];
const response=f.pub('lead.update',edit);const after=f.a.call('get_','Leads',id);const fields=['channel','utmCampaign','parentId'];const pick=o=>Object.fromEntries(fields.map(k=>[k,o[k]]));console.log(JSON.stringify({scope:'Local synthetic fixture; normal editor does not send attribution fields',createStatus:r.status,updateStatus:response.status,before:pick(before),after:pick(after),lostFields:fields.filter(k=>before[k]!==after[k]),revision:after.revision},null,2));
