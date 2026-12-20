#!/usr/bin/env python3
"""Independent Decimal oracle. Reconstructed cases, not the unavailable historical audit scripts."""
from pathlib import Path
import json,subprocess,copy
from decimal import Decimal,ROUND_HALF_UP
R=Path(__file__).resolve().parents[1];g=json.loads((R/'gia.json').read_text());q=json.loads((R/'quy-tac.json').read_text());rates=q['DEDUCTION_RATES']
base=dict(model='iPhone 15 Pro Max',storage='256GB',eligibilityId='clean',regionId='vna',batteryId='bat_85_plus',appearanceId='app_99',partsId='part_zin',tradeId='sell_cash',failedChecks=[],upgradeId='',deliveryId='local')
cases=[]
def add(name,**v):cases.append(dict(name=name,input=dict(base,**v)))
add('Máy chuẩn 17 triệu')
for k,vals in [('batteryId',['bat_80_84','bat_under80']),('appearanceId',['app_light','app_heavy']),('partsId',['part_rep','part_unknown','part_severe','part_inspect_null']),('regionId',['lla','other'])]:
 for v in vals:add(k+' '+v,**{k:v})
for k in rates['SELF_CHECKS']:add('Lỗi riêng '+k,failedChecks=[k])
add('Cộng dồn pin và vỏ',batteryId='bat_80_84',appearanceId='app_light')
add('Cộng dồn linh kiện',batteryId='bat_80_84',appearanceId='app_light',partsId='part_rep')
add('Cộng dồn camera',batteryId='bat_80_84',appearanceId='app_light',partsId='part_rep',failedChecks=['chk_camera'])
add('Cộng dồn LL/A',batteryId='bat_80_84',appearanceId='app_light',partsId='part_rep',failedChecks=['chk_camera'],regionId='lla')
add('Không cộng chồng linh kiện',partsId='part_severe',failedChecks=['chk_faceid','chk_camera'])
add('Không cộng chồng vỏ',appearanceId='app_heavy',failedChecks=['chk_touch','chk_body'])
add('Hai nhóm chồng',appearanceId='app_heavy',partsId='part_severe',failedChecks=['chk_faceid','chk_camera','chk_touch','chk_body'])
add('Trần 60%',batteryId='bat_under80',appearanceId='app_heavy',partsId='part_severe',failedChecks=list(rates['SELF_CHECKS']))
add('Từ chối máy khóa',eligibilityId='reject')
add('Máy thiếu giá',model='iPhone SE (2020/2022)',storage='512GB')
add('Máy đời thấp lỗi nặng',model='iPhone SE (2020/2022)',storage='64GB',batteryId='bat_under80',appearanceId='app_heavy',partsId='part_severe',failedChecks=list(rates['SELF_CHECKS']))
add('Lên đời 13PM sang 15PM',model='iPhone 13 Pro Max',tradeId='trade_up',upgradeId='up_15pm_256')
add('LL/A đời dưới 14',model='iPhone 13 Pro Max',regionId='lla')
add('Làm tròn VND',batteryId='bat_80_84');cases[-1]['overrideBase']=17000017

def oracle(c):
 i=c['input'];p=g['tradeIn'][i['model']];b=c.get('overrideBase',p['prices'][i['storage']]);missing=b is None;rejected=i['eligibilityId']=='reject'
 def deduction(r):return None if r is None else 0 if missing else int((Decimal(b)*Decimal(str(r))).quantize(Decimal('1'),rounding=ROUND_HALF_UP))
 ds=[deduction(rates[k][i[n]]) for k,n in [('BATTERY','batteryId'),('APPEARANCE','appearanceId'),('PARTS','partsId')]]
 # Independently group deductions as sets, choosing max at each primary/functional overlap.
 remaining=set(i['failedChecks']);groups=[]
 for ov in q['OVERLAP_RULES']:
  key='partsId' if ov['group']=='parts' else 'appearanceId';idx=2 if ov['group']=='parts' else 1
  if i[key]==ov['optionId']:
   selected=remaining.intersection(ov['checkIds']);groups.append(max(ds[idx] or 0,sum(deduction(rates['SELF_CHECKS'][x]) or 0 for x in selected)));remaining-=selected;ds[idx]=0
 raw=sum(v or 0 for v in ds)+sum(groups)+sum(deduction(rates['SELF_CHECKS'][x]) or 0 for x in remaining)
 cap=deduction(rates['MAX_TOTAL_DEDUCTION_PCT']);applied=min(raw,cap or 0) if not missing else 0
 reg=0 if i['regionId']=='vna' else q['REGION_DELTAS']['lla_esim14Plus' if p['esim14Plus'] else 'lla_default'] if i['regionId']=='lla' else q['REGION_DELTAS']['other']
 subsidy=q['TRADE_IN_SUBSIDY'] if i['tradeId']=='trade_up' else 0
 capped=not missing and raw>cap; net=0 if missing or rejected else b+reg+subsidy-applied
 low=not missing and not rejected and (net<q['MIN_TRADE_VALUE'] or b+reg+subsidy-raw<q['MIN_TRADE_VALUE'] or p['tier']==1 and capped)
 hi=0 if missing or rejected or low else max(0,net);lo=max(0,hi-q['SPREAD']) if hi else 0
 out=dict(finalMin=lo,finalMax=hi,rawTotalDeductionAbs=raw,cappedTotalDeductionAbs=applied,isDeductionCapped=capped,belowFloor=low,isUnpriced=missing,isRejected=rejected)
 if i['tradeId']=='trade_up' and i['upgradeId'] and hi:out.update(diffMin=g['catalog'][i['upgradeId']]['price']-hi,diffMax=g['catalog'][i['upgradeId']]['price']-lo)
 return out
for c in cases:c['expected']=oracle(c)
(R/'tests/fixtures/pricing.json').write_text(json.dumps(cases,ensure_ascii=False,indent=2))
js="""const fs=require('fs'),C=require('./assets/ct-core.js'),q=require('./quy-tac.json'),g=require('./gia.json');const a=require('./tests/fixtures/pricing.json');console.log(JSON.stringify(a.map(c=>{let p=JSON.parse(JSON.stringify(g));if(c.overrideBase)p.tradeIn[c.input.model].prices[c.input.storage]=c.overrideBase;return C.quote(c.input,p,q);})));"""
actual=json.loads(subprocess.check_output(['node','-e',js],cwd=R,text=True));results=[]
for c,a in zip(cases,actual):
 errors={k:[v,a.get(k)] for k,v in c['expected'].items() if a.get(k)!=v};results.append({'name':c['name'],'status':'FAIL' if errors else 'PASS','expected':c['expected'],'differences':errors})
assert cases[0]['expected']['finalMax']==17000000
assert cases[24]['expected']['finalMax']==13100000
upgrade=next(c for c in cases if c['name'].startswith('Lên đời'));assert (upgrade['expected']['diffMin'],upgrade['expected']['diffMax'])==(10900000,11100000)
(R/'evidence/pricing-tests.json').write_text(json.dumps({'environment':'Independent Python Decimal oracle vs shared JavaScript','historicalExactManifestAvailable':False,'tests':results},ensure_ascii=False,indent=2))
print(len(results),'cases;',sum(r['status']=='PASS' for r in results),'PASS');raise SystemExit(any(r['status']=='FAIL' for r in results))
