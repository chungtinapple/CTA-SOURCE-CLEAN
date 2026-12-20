/** RC3-B purchase preflight. Cache is only an expiring consent receipt, NEVER
 * the source of truth for a price or a reservation. Every mutation re-reads the
 * official price, unit and policies under the existing script lock. Eviction
 * requires a new preview and cannot authorize a sale. No payment is created. */
function checkoutEnabled_(c) {
  return !!(c.orders && c.policiesApproved && c.liveAcceptance && c.policyVersion &&
    Number.isInteger(c.holdMinutes) && c.holdMinutes >= 1 && c.holdMinutes <= 1440 && biEnabled_(c));
}
function checkoutTerms_(c,delivery,d,u) {
 if(delivery==='STORE'&&!c.storePickup)fail_('DELIVERY_NOT_APPROVED');
 if(!['STORE','DELIVERY'].includes(delivery))fail_('DELIVERY_NOT_APPROVED');
 return biDeliveryQuote_(d,u).content.customerFee;
}
function checkoutStamp_(u,b,c,delivery,d) {
  return hash_(CTCore.canonical({unit:publicUnit_(u,b),checked:u.checked,sourceAuthority:biDigest_(u.source||null),updatedAt:u.updatedAt || '',
    priceVersion:b.priceVersion,ruleVersion:b.ruleVersion,policyVersion:c.policyVersion,
    holdMinutes:c.holdMinutes,depositVnd:c.depositVnd,operatingFeeVnd:c.deliveryFeeVnd,paymentMethod:d.paymentMethod||'BANK_TRANSFER',terms:biClone_(biPolicy_().content),businessPolicyVersion:biPolicy_().version,delivery,fee:checkoutTerms_(c,delivery,d,u),deliveryQuoteHash:biDeliveryQuote_(d,u).contentHash,businessPolicy:biPolicyStamp_(c)}));
}
function checkoutPreview_(d,c) {
  if (!checkoutEnabled_(c)) fail_('FEATURE_DISABLED');
  biCheckoutPolicy_(c);
  const b=activeBundle_(d.priceVersion ? text_(d.priceVersion,40,true) : undefined);
  const u=get_('Kho_Chiếc',text_(d.unitId,60,true));
  if (!u || u.status!=='READY' || u.checked!==true || u.orderId) fail_('UNAVAILABLE');
  biRequireOwned_(u);biAdvanceCheck_(u,c);
  biRequireCapital_(u.id,u.source.remainingSpendVnd,u.source.allocationId);
  const product=b.products.products.find(p=>p.id===u.productId);if(!product)fail_('UNKNOWN_PRODUCT');
  const price=price_(b,u.productId),fee=checkoutTerms_(c,d.delivery,d,u);
  const preview={id:id_('PV'),unitId:u.id,productId:u.productId,productName:product.name,
    unit:publicUnit_(u,b),price,fee,total:price+fee,delivery:d.delivery,
    priceVersion:b.priceVersion,ruleVersion:b.ruleVersion,policyVersion:c.policyVersion,
    holdMinutes:c.holdMinutes,depositVnd:c.depositVnd,operatingFeeVnd:c.deliveryFeeVnd,paymentMethod:d.paymentMethod||'BANK_TRANSFER',terms:biClone_(biPolicy_().content),businessPolicyVersion:biPolicy_().version,
    fingerprint:checkoutStamp_(u,b,c,d.delivery,d),expiresAt:new Date(Math.min(Date.now()+60000,Date.parse(biDeliveryQuote_(d,u).content.expiresAt),Date.parse(b.prices.updatedAt)+48*3600000)).toISOString(),
    deliveryQuoteId:d.deliveryQuoteId,deliveryQuoteKey:d.deliveryQuoteKey,paymentMethod:d.paymentMethod||'BANK_TRANSFER',kind:'PURCHASE_PREVIEW',reserved:false};
  CacheService.getScriptCache().put('ct-preview:'+preview.id,JSON.stringify(preview),60);
  return preview;
}
function validateCheckout_(d,u,b,c) {
  // RC3-C A10: only NEW creation reaches this guard. Durable replay is handled
  // before validation in publicRpc/tx_, including pre-migration operations.
  if (d.checkoutVersion===undefined) fail_('CHECKOUT_VERSION_REQUIRED');
  if (d.checkoutVersion!==1) fail_('TERMS_REQUIRED');
  if (d.termsConsent!==true) fail_('TERMS_REQUIRED');
  if (!checkoutEnabled_(c)) fail_('FEATURE_DISABLED');
  if(typeof d.previewId!=='string'||!d.previewId)fail_('PREVIEW_REQUIRED');
  const id=text_(d.previewId,80,true);
  if(!/^PV-[A-F0-9]{32}$/.test(id))fail_('PREVIEW_REQUIRED');
  const raw=CacheService.getScriptCache().get('ct-preview:'+id);
  if(!raw)fail_('PREVIEW_EXPIRED');
  const preview=JSON.parse(raw);
  if(!Number.isFinite(Date.parse(preview.expiresAt))||Date.parse(preview.expiresAt)<=Date.now())fail_('PREVIEW_EXPIRED');
  // Compare identity/config before resolving a fee quote for the wrong unit.
  // A config change requires a new preview, never rewrites a saved order fee.
  if(preview.unitId!==u.id||preview.delivery!==d.delivery||preview.policyVersion!==c.policyVersion||
     preview.holdMinutes!==c.holdMinutes||preview.depositVnd!==c.depositVnd||
     preview.operatingFeeVnd!==c.deliveryFeeVnd)fail_('OFFER_CHANGED');
  if(preview.kind!=='PURCHASE_PREVIEW'||preview.reserved!==false||
     preview.productId!==u.productId||(d.productId!==undefined&&d.productId!==u.productId)||
     preview.priceVersion!==b.priceVersion||preview.ruleVersion!==b.ruleVersion||
     preview.price!==price_(b,u.productId)||preview.fee!==checkoutTerms_(c,d.delivery,d,u)||
     preview.total!==preview.price+preview.fee||
     preview.unitId!==u.id||preview.delivery!==d.delivery||d.previewFingerprint!==preview.fingerprint||
     d.policyVersion!==preview.policyVersion||d.ruleVersion!==preview.ruleVersion||
     checkoutStamp_(u,b,c,d.delivery,d)!==preview.fingerprint)fail_('OFFER_CHANGED');
  // expectedPrice/expectedTotal are checked independently against active data by orderCreate_.
}
