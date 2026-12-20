const fs=require('fs'),path=require('path'),assert=require('assert'),crypto=require('crypto');
const {make,ROOT}=require('./gas-mock.cjs');const core=require('../assets/ct-core.js');
const output=[];function test(name,fn){try{const detail=fn();output.push({name,status:'PASS',detail:detail||''});console.log('PASS',name);}catch(e){output.push({name,status:'FAIL',error:e.stack});console.error('FAIL',name,e.message);}}
const rid=()=>crypto.randomUUID(),token=()=>crypto.randomBytes(32).toString('hex');
const raw=JSON.parse(fs.readFileSync(path.join(ROOT,'quan-ly/phat-hanh/backend-bundle.json')));
function fixture(options={}){const a=make(options);a.seed();const nonce=a.authorize();
 let b=JSON.parse(JSON.stringify(raw));b.prices.updatedAt=new Date(a.clock()-3600000).toISOString();
 const clean={schemaVersion:b.schemaVersion,prices:b.prices,products:b.products,rules:b.rules};b.hash=a.call('hash_',core.canonical(clean));b.priceVersion='P-'+b.hash.slice(0,16);b.ruleVersion='R-'+a.call('hash_',core.canonical(b.rules)).slice(0,16);
 const admin=(action,data)=>{a.user('owner@example.invalid');const r=a.call('adminRpc',action,Object.assign({requestId:rid()},data),nonce);assert.equal(r.ok,true,JSON.stringify(r));a.user('');return r.data;};
 admin('price.stage',{bundle:b});admin('price.activate',{version:b.priceVersion});
 admin('config.save',{value:{leads:true,orders:true,payments:true,policiesApproved:true,liveAcceptance:true,holdMinutes:30,depositVnd:2000000,storePickup:true,deliveryFeeVnd:45000,policyVersion:'LOCAL-TEST-ONLY'},qrVerified:true});
 const stock=(id='TEST-UNIT-1')=>admin('stock.save',{id,productId:'up_15pm_256',color:'Titan tự nhiên',storage:'256GB',condition:'Dữ liệu kiểm thử, không phải tồn thật',battery:'94%',cost:17000000,imei:'000000000000000',status:'READY',checked:true,warrantyPolicy:'Chính sách thử, không công bố',photos:[]});if(!options.skipDefaultStock)stock();
 const pub=(action,data,id=rid())=>a.call('publicRpc',{action,requestId:id,data});
 const customer={customerName:'KHÁCH KIỂM THỬ KHÔNG GỬI THẬT',customerPhone:'0900000000',privacyConsent:true};
 const lead=(extra={})=>Object.assign({accessKey:token(),priceVersion:b.priceVersion,ruleVersion:b.ruleVersion,model:'iPhone 15 Pro Max',storage:'256GB',regionId:'vna',eligibilityId:'clean',batteryId:'bat_85_plus',appearanceId:'app_99',partsId:'part_zin',failedChecks:[],tradeId:'sell_cash',upgradeId:'',deliveryId:'local'},customer,extra);
 const order=(extra={})=>Object.assign({accessKey:token(),priceVersion:b.priceVersion,unitId:'TEST-UNIT-1',expectedPrice:21200000,expectedTotal:21200000,delivery:'STORE'},customer,extra);
 const create=(data=order())=>{const r=pub('order.create',data);assert.equal(r.status,'SAVED',JSON.stringify(r));return{data,id:r.data.id,record:r.data};};
 const payment=(o,purpose='FULL')=>{const r=pub('payment.create',{orderId:o.id,accessKey:o.data.accessKey,purpose});assert.equal(r.status,'SAVED',JSON.stringify(r));return r.data.id;};
 const receipt=(id,amount,extra={})=>admin('payment.confirm',Object.assign({paymentId:id,amount,bankRef:'TEST-'+rid(),receivedAt:new Date(a.clock()).toISOString(),checkedInBank:true,referenceMatches:true},extra));
 return {a,b,nonce,admin,stock,pub,lead,order,create,payment,receipt};}


module.exports={fixture,make,ROOT,rid,token,core};
