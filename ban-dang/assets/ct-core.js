/* CHUNG TÍN APPLE 2.0. Pure functions shared by browser and Apps Script.
 * No network, storage or DOM. Currency: integer VND. */
var CTCore = (function () {
  'use strict';
  function fail(code) { const e = new Error(code); e.code = code; throw e; }
  function canonical(v) {
    if (v === null || typeof v !== 'object') return JSON.stringify(v);
    if (Array.isArray(v)) return '[' + v.map(canonical).join(',') + ']';
    return '{' + Object.keys(v).sort().filter(k => v[k] !== undefined).map(k => JSON.stringify(k) + ':' + canonical(v[k])).join(',') + '}';
  }
  function money(v, min, max) {
    if (typeof v !== 'number' || !Number.isSafeInteger(v) || v < (min === undefined ? 0 : min) || v > (max === undefined ? 100000000 : max)) fail('INVALID_AMOUNT');
    return v;
  }
  function freshness(updatedAt, now, warn, max) {
    const t = typeof updatedAt === 'string' && /T.*(?:Z|[+-]\d\d:\d\d)$/.test(updatedAt) ? Date.parse(updatedAt) : NaN;
    const n = now === undefined ? Date.now() : now;
    if (!Number.isFinite(t) || t > n + 300000) return 'INVALID';
    const age = (n - t) / 3600000;
    return age >= (max || 48) ? 'EXPIRED' : age >= (warn || 24) ? 'WARN' : 'FRESH';
  }
  function quote(input, prices, rules) {
    if (!input || !prices || !rules || !Object.prototype.hasOwnProperty.call(prices.tradeIn || {}, input.model)) fail('UNKNOWN_MODEL');
    // RC3E-PD-03: reject non-existent 17e capacities before any calculation.
    if (input.model === 'iPhone 17e' && !['256GB','512GB'].includes(input.storage)) fail('UNKNOWN_STORAGE');
    const info = prices.tradeIn[input.model], r = rules.DEDUCTION_RATES;
    if (!Object.prototype.hasOwnProperty.call(info.prices, input.storage)) fail('UNKNOWN_STORAGE');
    const b = info.prices[input.storage], unpriced = b == null, rejected = input.eligibilityId === 'reject';
    if (!['clean', 'reject'].includes(input.eligibilityId)) fail('INVALID_ELIGIBILITY');
    if (!['vna','lla','other'].includes(input.regionId)) fail('INVALID_REGION');
    if (!['sell_cash','trade_up'].includes(input.tradeId)) fail('INVALID_TRADE');
    [['BATTERY','batteryId'],['APPEARANCE','appearanceId'],['PARTS','partsId']].forEach(([g,k]) => {
      if (!Object.prototype.hasOwnProperty.call(r[g], input[k])) fail('INVALID_CONDITION');
    });
    const checks = input.failedChecks || [];
    if (!Array.isArray(checks) || checks.length > 10 || new Set(checks).size !== checks.length || checks.some(k => !Object.prototype.hasOwnProperty.call(r.SELF_CHECKS,k))) fail('INVALID_CHECKS');
    if (!unpriced) money(b, 1);
    const deduction = pct => pct == null ? null : (unpriced ? 0 : Math.round(b * pct));
    const bat = deduction(r.BATTERY[input.batteryId]), app = deduction(r.APPEARANCE[input.appearanceId]), part = deduction(r.PARTS[input.partsId]);
    const covered = new Set(); let additional = 0;
    (rules.OVERLAP_RULES || []).forEach(ov => {
      if ((ov.group === 'parts' && input.partsId === ov.optionId) || (ov.group === 'appearance' && input.appearanceId === ov.optionId)) {
        const primary = ov.group === 'parts' ? (part || 0) : (app || 0);
        let sum = 0;
        ov.checkIds.forEach(k => { if (checks.includes(k)) { covered.add(k); sum += deduction(r.SELF_CHECKS[k]) || 0; } });
        additional += Math.max(0, sum - primary);
      }
    });
    const checksAmount = additional + checks.reduce((s,k) => s + (covered.has(k) ? 0 : (deduction(r.SELF_CHECKS[k]) || 0)),0);
    const raw = (bat || 0) + (app || 0) + (part || 0) + checksAmount;
    const cap = unpriced ? 0 : Math.round(b * r.MAX_TOTAL_DEDUCTION_PCT);
    const applied = cap > 0 ? Math.min(raw, cap) : raw, capped = cap > 0 && raw > cap;
    const reg = input.regionId === 'vna' ? rules.REGION_DELTAS.vna : input.regionId === 'lla' ? (info.esim14Plus ? rules.REGION_DELTAS.lla_esim14Plus : rules.REGION_DELTAS.lla_default) : rules.REGION_DELTAS.other;
    const subsidy = input.tradeId === 'trade_up' ? rules.TRADE_IN_SUBSIDY : 0;
    const net = unpriced || rejected ? 0 : b + reg - applied + subsidy;
    const uncapped = unpriced || rejected ? 0 : b + reg - raw + subsidy;
    const belowFloor = !unpriced && !rejected && (net < rules.MIN_TRADE_VALUE || uncapped < rules.MIN_TRADE_VALUE || (info.tier === 1 && capped));
    const finalMax = rejected || unpriced || belowFloor ? 0 : Math.max(0, net);
    const finalMin = rejected || unpriced || belowFloor ? 0 : Math.max(0, finalMax - rules.SPREAD);
    let diffMin = null, diffMax = null, upgradePrice = null;
    if (input.upgradeId) {
      const item = (prices.catalog || {})[input.upgradeId];
      if (!item) fail('UNKNOWN_UPGRADE');
      if (!rejected && !unpriced && !belowFloor && input.tradeId === 'trade_up' && item.available !== false) {
        upgradePrice = money(item.price,300000); diffMin = item.price - finalMax; diffMax = item.price - finalMin;
      }
    }
    return {basePrice:b == null ? null : b, regionDelta:reg, batteryDeduction:bat, appearanceDeduction:app, partsDeduction:part,
      checksDeduction:checksAmount, rawTotalDeductionAbs:raw, cappedTotalDeductionAbs:applied,
      isDeductionCapped:capped, subsidy, finalMin, finalMax, diffMin, diffMax, upgradePrice,
      isUnpriced:unpriced, isRejected:rejected, belowFloor, requiresStaffInspection:[bat,app,part].includes(null),
      kind:'ESTIMATE', conditions:JSON.parse(canonical(input))};
  }
  function normalizeSearch(s) {
    return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[đĐ]/g,'d').toLowerCase()
      .replace(/\bip\s*(?=\d)/g,'iphone ').replace(/(\d+)\s*pm\b/g,'$1 pro max').replace(/promax/g,'pro max')
      .replace(/\bcu\b/g,'used').replace(/\bmoi\b/g,'new').replace(/[^a-z0-9]+/g,' ').trim().replace(/\s+/g,' ');
  }
  function matchesSearch(item, query) {
    let q = normalizeSearch(query); const battery = q.match(/\bpin\s+(\d{2,3})\b/);
    if (battery) { if ((parseInt(String(item.battery || '').replace(/\D/g,''),10) || 0) < +battery[1]) return false; q = q.replace(battery[0],''); }
    const hay = normalizeSearch([item.name,item.cond,item.tag,item.color,item.battery,item.group,item.group === 'used' ? 'luot dep used' : 'new'].join(' '));
    return q.split(' ').filter(Boolean).every(t => hay.includes(t));
  }
  function crc16(text) {
    let crc = 0xFFFF;
    for (let i=0;i<text.length;i++) { crc ^= text.charCodeAt(i) << 8; for (let b=0;b<8;b++) crc = ((crc & 0x8000) ? (crc << 1) ^ 0x1021 : crc << 1) & 0xFFFF; }
    return crc.toString(16).toUpperCase().padStart(4,'0');
  }
  function tlv(tag, value) { const s = String(value); if (!/^\d{2}$/.test(tag) || s.length > 99 || /[^\x20-\x7e]/.test(s)) fail('INVALID_QR_FIELD'); return tag + String(s.length).padStart(2,'0') + s; }
  function vietqr(bank, amount, reference) {
    money(amount, 1);
    if (!bank || !/^\d{6}$/.test(bank.bin) || !/^\d{6,19}$/.test(bank.account) || !/^[A-Z0-9 ]{1,50}$/.test(reference)) fail('INVALID_QR');
    const merchant = tlv('00','A000000727') + tlv('01', tlv('00',bank.bin) + tlv('01',bank.account)) + tlv('02','QRIBFTTA');
    const body = tlv('00','01') + tlv('01','12') + tlv('38',merchant) + tlv('53','704') + tlv('54',amount) + tlv('58','VN') + tlv('62',tlv('08',reference)) + '6304';
    return body + crc16(body);
  }
  function paymentStatus(due, received, late) {
    money(due,0); money(received,0,1000000000);
    if (late && received > 0) return 'MISMATCH';
    return received === 0 ? 'UNPAID' : received < due ? 'PARTIALLY_PAID' : received === due ? 'PAID' : 'MISMATCH';
  }
  function validResponse(r, requestId) { return !!(r && r.schemaVersion === 2 && r.requestId === requestId && ['SAVED','ALREADY_SAVED'].includes(r.status) && r.data && typeof r.data.id === 'string' && r.data.id.length > 10); }
  return Object.freeze({canonical,money,freshness,quote,normalizeSearch,matchesSearch,crc16,vietqr,paymentStatus,validResponse});
}());
if (typeof module !== 'undefined' && module.exports) module.exports = CTCore;
