'use strict';
const C=require(process.argv[2]);
const item={id:'AUDIT-SYNTH-P',name:'iPhone 15 Pro Max 256GB',group:'used',color:'Titan tự nhiên',battery:'100%',cond:'Lướt đẹp',price:17000000};
const unit={id:'AUDIT-SYNTH-U',productId:item.id,status:'READY',color:'Titan đen',battery:'86%',condition:'Trầy xước'};
const options={verifiedUnits:()=>[unit]};
const checks=[['query-pin-95','pin 95',{},0],['query-pin-86','pin 86',{},1],['query-catalog-colour','titan tự nhiên',{},0],['query-actual-colour','titan đen',{},1],['query-catalog-condition','lướt đẹp',{},0],['query-actual-condition','trầy xước',{},1],['combined-colour-pin-conflict','pin 95',{color:'Titan đen'},0],['model-only','15pm',{},1]];
const results=checks.map(([id,searchQuery,filters,expected])=>{const actual=C.select([item],{stock:'VERIFIED',searchQuery,...filters},options).length;return {id,searchQuery,filters,expected,actual,status:expected===actual?'PASS':'FAIL'}});
console.log(JSON.stringify({id:'A09',scope:'Local synthetic test, not real inventory',item,unit,results},null,2));process.exitCode=results.some(r=>r.status==='FAIL')?1:0;
