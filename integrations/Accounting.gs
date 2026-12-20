/** Internal financial recognition, not tax accounting or an invoice service.
 * Immutable sale/return events are in the same WAL as stock and the order.
 * Bank deposits, extra cash and trade-in consideration must never be conflated.
 */
function saleRecognition_(o,u,email){
  const saleValue=nonnegativeMoney_(o.price+o.fee-(o.subsidy||0));
  if(saleValue!==o.total+(o.tradeCredit||0))fail_('SALE_CONSIDERATION_INCONSISTENT');
  const cost=u.cost==null?null:nonnegativeMoney_(u.cost);
  return{id:'SALE-'+o.id,orderId:o.id,unitId:o.unitId,createdAt:now_(),kind:'ACCOUNTING',decision:'SALE_COMPLETED',amount:0,status:'CONFIRMED',
    saleValue,productValue:nonnegativeMoney_(o.price-(o.subsidy||0)),deliveryValue:o.fee,cashConsideration:o.total,tradeConsideration:o.tradeCredit||0,
    costSnapshot:cost,sourceCostUpdatedAt:u.updatedAt||'',revision:o.revision,approvedBy:email,
    basis:'Giá chốt khi hoàn tất; tiền thu cũ là đối ứng phi tiền mặt. Chi phí khác được báo cáo riêng.'};
}
function returnRecognition_(o,email){
  const event=get_('Thanh_Toán','SALE-'+o.id);
  if(!event)return null; // Legacy sale has no immutable cost/revenue evidence: do not invent it.
  if(event.kind!=='ACCOUNTING'||event.decision!=='SALE_COMPLETED'||event.orderId!==o.id)fail_('ACCOUNTING_INCONSISTENT');
  return{id:'REVERSAL-'+o.id,orderId:o.id,unitId:o.unitId,createdAt:now_(),kind:'ACCOUNTING',decision:'RETURN_ACCEPTED',amount:0,status:'CONFIRMED',saleEventId:event.id,saleValue:event.saleValue,costSnapshot:event.costSnapshot,
    approvedRefund:o.returnSettlement.approvedAmount,retainedConsideration:nonnegativeMoney_(event.saleValue-o.returnSettlement.approvedAmount),approvedBy:email,
    basis:'Đảo giao dịch bán khi nhận lại máy. Phần giữ lại theo thỏa thuận chưa tự coi là doanh thu hoặc lợi nhuận.'};
}
function accountingSummary_(o,entries){
  const sales=entries.filter(x=>x.kind==='ACCOUNTING'&&x.decision==='SALE_COMPLETED'),returns=entries.filter(x=>x.kind==='ACCOUNTING'&&x.decision==='RETURN_ACCEPTED');
  if(sales.length>1||returns.length>1||returns.length&&!sales.length)fail_('ACCOUNTING_INCONSISTENT');
  const sale=sales[0],rev=returns[0],wasSold=!!o.completedAt||['COMPLETED','RETURNED','RETURN_REFUND_PENDING'].includes(o.status);
  if(!sale)return{recognizedRevenue:wasSold?null:0,recognizedCost:wasSold?null:0,recordedGrossMargin:wasSold?null:0,profit:null,accountingStatus:wasSold?'LEGACY_REVIEW_REQUIRED':'NOT_COMPLETED',cashConsideration:0,tradeConsideration:0,retainedReturnConsideration:null};
  if(sale.orderId!==o.id||sale.saleValue!==sale.cashConsideration+sale.tradeConsideration||sale.saleValue!==sale.productValue+sale.deliveryValue||sale.revision!==o.revision)fail_('ACCOUNTING_INCONSISTENT');
  ['saleValue','cashConsideration','tradeConsideration','productValue','deliveryValue'].forEach(k=>nonnegativeMoney_(sale[k]));
  if(sale.costSnapshot!==null)nonnegativeMoney_(sale.costSnapshot);
  if(rev&&(rev.saleEventId!==sale.id||rev.saleValue!==sale.saleValue||rev.costSnapshot!==sale.costSnapshot))fail_('ACCOUNTING_INCONSISTENT');
  const recognized=rev?0:sale.saleValue,cost=rev?0:sale.costSnapshot;
  return{recognizedRevenue:recognized,recognizedCost:cost,recordedGrossMargin:cost===null?null:recognized-cost,profit:null,
    accountingStatus:rev?'RETURN_REVERSED':cost===null?'COST_MISSING':'RECORDED_NOT_FINAL_PROFIT',cashConsideration:sale.cashConsideration,tradeConsideration:sale.tradeConsideration,
    retainedReturnConsideration:rev?rev.retainedConsideration:0,
    accountingNote:'Báo cáo nội bộ, không thay kế toán pháp định. Lãi gộp chỉ trừ giá vốn đã ghi; lợi nhuận ròng chưa xác nhận khi chưa đủ chi phí.'};
}
function cashClassification_(o,entries){
  let late=0,reference=0,excess=0,other=0;
  for(const p of entries.filter(x=>x.kind==='RECEIPT')){const n=receiptBalances_(p).unallocated,reasons=p.reasons||[];
    // Mutually exclusive current suspense buckets; never add the same cash twice.
    if(reasons.includes('HOLD_NOT_VALID')||reasons.includes('INTENT_EXPIRED_OR_BAD_TIME'))late+=n;
    else if(reasons.includes('REFERENCE_MISMATCH'))reference+=n;
    else if(reasons.includes('OVERPAYMENT'))excess+=n;
    else other+=n;
  }
  return{depositTarget:o.depositTarget==null?null:o.depositTarget,depositCovered:o.depositTarget==null?null:Math.min(o.depositTarget,o.total,o.eligibleReceived||0),lateCashUnresolved:late,referenceCashUnresolved:reference,excessCashUnresolved:excess,otherCashUnresolved:other};
}
