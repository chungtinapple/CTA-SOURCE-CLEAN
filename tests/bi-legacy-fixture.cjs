/** Explicit migration of SYNTHETIC historical fixture dependencies, not a production bypass.
 * Old suites use an approved imaginary policy with their original 2m amount.
 * BI suites use make({biFixture:false}) and supply every authority through real routes.
 * Never rewrite a result, assertion, receipt, or deliberately supplied invalid value. */
function seed(call,clock){
 const gates={},evidence={};for(const k of ['legal','supplier','financial','policy','technical','live']){gates[k]=true;evidence[k]='LOCAL SYNTHETIC baseline evidence, no live verification';}
 call('put_','Cấu_Hình',{id:'bi:readiness',kind:'BUSINESS_READINESS',revision:1,gates,evidence});
 const content=call('biNormalizeTerms_',{
  reservation:'LOCAL TEST reservation, original historical minutes',cancellation:'LOCAL TEST cancel before handover; no forfeiture',refund:'LOCAL TEST actual refunds require evidence',returns:'LOCAL TEST return inspection required',privacy:'LOCAL TEST no real customer data',payment:'LOCAL TEST receipts require owner verification',delivery:'LOCAL TEST delivery terms; not published',
  warranty:{manufacturer:'LOCAL TEST manufacturer scope',supplier:'LOCAL TEST supplier scope',shop:'LOCAL TEST warranty coverage',mandatoryRights:'Mandatory rights are not waived in this synthetic fixture',shopMonths:null,capabilityConfirmed:true,manualEndDate:true},
  advance:{legalNature:'ADVANCE',autoForfeit:false,allowedAmounts:[2000000,1000000,200000,300000,0],exceptionAmount:null},paymentMethods:['CASH','BANK_TRANSFER'],inspectBeforePayment:false});
 const p={id:'bi:policy:LEGACY-SYNTHETIC',kind:'POLICY_VERSION',version:'LEGACY-SYNTHETIC',code:'LOCAL-BASELINE',content,contentHash:call('biDigest_',content),approvalStatus:'APPROVED',missingConditions:[],effectiveAt:new Date(clock-86400000).toISOString(),expiresAt:'',scope:'SYNTHETIC ORIGINAL TEST CONTRACT',sourceDecision:'HISTORICAL-FIXTURE-NOT-OWNER-POLICY',evidence:'LOCAL TEST ONLY',createdBy:'owner@example.invalid'};
 call('put_','Cấu_Hình',{id:'CAP-SYNTHETIC-BASELINE',kind:'CAPITAL_SNAPSHOT',revision:1,cashVnd:900000000,externalCustomerLiabilityVnd:0,otherObligationsVnd:0,reserveVnd:0,allocations:[],cashEvidence:'LOCAL TEST synthetic liquidity only',restrictedAtCreation:0,observedOutflowIds:[],createdAt:new Date(clock).toISOString(),expiresAt:new Date(clock+365*86400000).toISOString(),createdBy:'owner@example.invalid'});
 call('put_','Cấu_Hình',{id:'bi:capital',snapshotId:'CAP-SYNTHETIC-BASELINE'});
 call('put_','Cấu_Hình',p);call('put_','Cấu_Hình',{id:'bi:activePolicy',policyId:p.id});
}
function before(call,name,args,clock){
 // Historical concurrency fixtures wrote READY/operating rows directly rather
 // than stock.save. Supply only the newly required synthetic authority fields.
 if(name==='put_'&&args[1]&&args[0]==='Kho_Chiếc'&&args[1].source===undefined){args[1]={...args[1],source:{state:'SHOP_OWNED',ownershipVerified:true,sourceRef:'LOCAL-HISTORICAL-CONCURRENCY',ownershipEvidence:'LOCAL synthetic original ownership',inspectionEvidence:'LOCAL synthetic prior physical check',remainingSpendVnd:0,allocationId:''}};}
 if(name==='put_'&&args[0]==='Cấu_Hình'&&args[1]?.id==='operating'&&args[1].value?.liveAcceptance===true&&args[1].value.commercialActivation===undefined){args[1]={...args[1],value:{depositVnd:null,deliveryFeeVnd:null,...args[1].value,commercialActivation:true}};}
 // The historical Portal has no fee-token inputs in its scenario setup. Empty
 // new fee controls are treated like omitted fixture dependencies ONLY here.
 if(name==='publicRpc'&&args[0]?.action==='order.preview'&&args[0].data?.deliveryQuoteId===''){const d={...args[0].data};delete d.deliveryQuoteId;delete d.deliveryQuoteKey;args[0]={...args[0],data:d};}
 if(name==='adminRpc'&&args[0]==='order.create'&&args[1]?.previewId&&args[1].deliveryQuoteId===undefined){const raw=call('CacheService.getScriptCache().get','ct-preview:'+args[1].previewId);if(raw){const p=JSON.parse(raw);args[1]={...args[1],deliveryQuoteId:p.deliveryQuoteId,deliveryQuoteKey:p.deliveryQuoteKey,paymentMethod:args[1].paymentMethod||'BANK_TRANSFER'};}}

 if(name==='publicRpc'&&args[0]){
  const r=args[0],d=r.data||{};if(r.action==='order.preview'){try{call('locked_',()=>{});}catch(e){if(e.code!=='BUSY')throw e;return;}}const unit=call('get_','Kho_Chiếc',d.unitId||'');
  if(r.action==='order.preview'&&unit&&unit.status==='READY'&&d.deliveryQuoteId===undefined&&['STORE','DELIVERY'].includes(d.delivery)){
   const c=call('cfg_');const fee=d.delivery==='STORE'?0:c.deliveryFeeVnd;
   if(Number.isSafeInteger(fee)&&fee>=0){
    const key='b'.repeat(64),id='DQ-LEGACY-'+require('crypto').randomUUID().replace(/-/g,'').toUpperCase();
    const content={unitId:unit.id,productId:unit.productId,delivery:d.delivery,method:d.delivery==='STORE'?'MEETUP':'SELF_DELIVERY',originLabel:'LOCAL synthetic public meeting',destination:d.address||'LOCAL SYNTHETIC TEST ADDRESS',distanceKm:12,referenceFee:fee,surcharge:0,shopSupport:0,customerFee:fee,pricingBasis:'LOCAL_SYNTHETIC_HISTORICAL',quotedAt:new Date(clock).toISOString(),expiresAt:new Date(clock+86400000).toISOString(),COD:false};
    call('put_','Cấu_Hình',{id,kind:'DELIVERY_QUOTE',content,contentHash:call('biDigest_',content),tokenHash:call('hash_',key),state:'CONFIRMED',createdAt:new Date(clock).toISOString(),createdBy:'owner@example.invalid',evidence:'LOCAL TEST legacy delivery terms'});
    args[0]={...r,data:{...d,deliveryQuoteId:id,deliveryQuoteKey:key,paymentMethod:d.paymentMethod||'BANK_TRANSFER'}};
   }
  }
  if(r.action==='order.create'&&d.previewId&&d.deliveryQuoteId===undefined){
   const raw=call('CacheService.getScriptCache().get','ct-preview:'+d.previewId);
   if(raw){const p=JSON.parse(raw);Object.assign(d,{deliveryQuoteId:p.deliveryQuoteId,deliveryQuoteKey:p.deliveryQuoteKey,paymentMethod:d.paymentMethod||'BANK_TRANSFER'});args[0]={...r,data:d};
   }
  }
  if(r.action==='order.accept'&&d.contractHash===undefined){const o=call('get_','Đơn_Hàng',d.orderId);if(o&&o.policySnapshot)args[0]={...r,data:{...d,contractHash:o.policySnapshot.hash,termsConsent:true}};}
 }

 // Historical financial tests supplied a final manual inspection ID. Attach
 // synthetic inspection/capital/ownership evidence before that real route.
 // BI suites disable this adapter. No production path recognizes a TEST string.
 if(name==='adminRpc'&&args[0]==='order.requote'&&args[1]&&args[1].tradeCredit>0){
  const d=args[1],o=call('get_','Đơn_Hàng',d.id);
  if(o&&o.status==='RESERVED'&&o.received===0&&!call('get_','Cấu_Hình',d.inspectionId)){
   const cap=call('biCapitalState_','TRADE-LOCAL-'+o.id,d.tradeCredit,'');
   const content={orderId:o.id,orderRevision:o.revision,leadId:'',mode:'SHOP',newUnitId:'LOCAL-TRADE-'+o.id,productId:o.productId,tradeCredit:d.tradeCredit,subsidy:d.subsidy,expiresAt:o.holdUntil,ownershipVerified:true,activationLockCleared:true,mdmCleared:true,physicallyInspected:true,evidence:'LOCAL historical owner inspection dependencies',capital:cap};
   call('put_','Cấu_Hình',{id:d.inspectionId,kind:'TRADE_ASSESSMENT',content,hash:call('biDigest_',content)});
  }
 }
 if(name==='adminRpc'&&args[0]==='order.fulfill'&&args[1]){
  const o=call('get_','Đơn_Hàng',args[1].id);
  if(o&&o.tradeCredit>0&&o.tradeAssessmentId&&!o.tradeReceiptId){
   const id='bi:trade-receipt:'+o.id;call('put_','Cấu_Hình',{id,kind:'TRADE_PHYSICAL_RECEIPT',orderId:o.id,assessmentId:o.tradeAssessmentId,state:'RECEIVED',evidence:'LOCAL historical trade custody confirmed'});o.tradeReceiptId=id;call('put_','Đơn_Hàng',o);
  }
 }
 if(name==='adminRpc'&&args[0]==='stock.save'&&args[1]&&args[1].source===undefined){
  const prior=call('get_','Kho_Chiếc',args[1].id);
  args[1]={...args[1],source:prior&&prior.source?prior.source:{state:'SHOP_OWNED',ownershipVerified:true,sourceRef:'LOCAL-LEGACY-SYNTHETIC',ownershipEvidence:'LOCAL TEST checked original synthetic purchase',inspectionEvidence:'LOCAL TEST inspection, no actual device',remainingSpendVnd:0,allocationId:''}};
 }

 if(name==='adminRpc'&&args[0]==='config.save'&&args[1]&&args[1].value&&args[1].value.liveAcceptance===true&&args[1].value.commercialActivation===undefined){args[1]={...args[1],value:{...args[1].value,commercialActivation:true,...(args[1].value.tradeInEnabled===undefined?{tradeInEnabled:true}:{})}};}
}
module.exports={seed,before};
