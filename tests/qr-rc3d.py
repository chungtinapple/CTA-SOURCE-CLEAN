"""Decode original owner image and actual backend-issued dynamic payment QR independently.
No bank account access; cannot verify beneficiary in bank directory or perform payment.
"""
from pathlib import Path
import json,hashlib,subprocess,binascii,cv2,numpy as np,sys
R=Path(__file__).resolve().parents[1];E=R/'evidence/rc3d';results=[]
def check(i,v,d=None):results.append({'id':i,'status':'PASS' if v else 'FAIL','detail':d});print(results[-1]['status'],i)
def tlv(s):
 out={};i=0
 while i<len(s):
  if i+4>len(s) or not s[i:i+4].isdigit():raise ValueError('Malformed TLV')
  tag=s[i:i+2];n=int(s[i+2:i+4]);i+=4
  if tag in out or i+n>len(s):raise ValueError('Invalid TLV length/duplicate')
  out[tag]=s[i:i+n];i+=n
 return out
def crc(s):return s[-4:]==f'{binascii.crc_hqx(s[:-4].encode(),0xffff):04X}'
brand=json.loads((R/'thong-tin.json').read_text());p=E/'qr/owner-techcombank-original.webp';raw=p.read_bytes();payload,_,_=cv2.QRCodeDetector().detectAndDecode(cv2.imread(str(p)));fields=tlv(payload);merchant=tlv(fields['38']);bank=tlv(merchant['01']);c=brand['bank']
check('D-QR-original-image-decodes',bool(payload));check('D-QR-original-crc',crc(payload));check('D-QR-original-bank-BIN-matches-config',bank['00']==str(c['bin'])=='000000');check('D-QR-original-account-matches-config',bank['01']==c['account']=='00000000000');check('D-QR-static-not-order-QR',fields['01']=='11');check('D-QR-no-fixed-amount','54' not in fields);check('D-QR-no-transfer-reference','62' not in fields or '08' not in tlv(fields['62']));check('D-QR-currency-country-guid-service',fields['53']=='704' and fields['58']=='VN' and merchant['00']=='A000000727' and merchant['02']=='QRIBFTTA');check('D-QR-name-not-encoded-no-bank-verification','59' not in fields)
js="""const fs=require('fs'),vm=require('vm'),{mediaFixture}=require('./tests/rc3d-helpers.cjs');let qr={};vm.createContext(qr);vm.runInContext(fs.readFileSync('assets/qr-local.js','utf8'),qr);let out=[];for(const purpose of ['FULL','DEPOSIT','BALANCE']){const f=mediaFixture(),o=f.create();if(purpose==='BALANCE'){const p=f.payment(o,'DEPOSIT');f.receipt(p,2000000);}const p=f.payment(o,purpose==='BALANCE'?'FULL':purpose);let v=f.pub('payment.get',{paymentId:p,accessKey:o.data.accessKey});if(v.status!=='OK')throw Error(JSON.stringify(v));out.push({purpose,data:v.data,matrix:qr.CTQR.matrix(v.data.qrPayload)});}console.log(JSON.stringify(out));"""
items=json.loads(subprocess.check_output(['node','-e',js],cwd=R,text=True))
for item in items:
 d=item['data'];m=np.array(item['matrix'],dtype=np.uint8);img=np.repeat(np.repeat(np.pad(255-m*255,4,constant_values=255),10,0),10,1);decoded,_,_=cv2.QRCodeDetector().detectAndDecode(img);t=tlv(decoded);b=tlv(tlv(t['38'])['01']);check('D-QR-'+item['purpose']+'-independent-decode',decoded==d['qrPayload']);check('D-QR-'+item['purpose']+'-crc-bank',crc(decoded) and b==bank);check('D-QR-'+item['purpose']+'-backend-amount-reference',t['01']=='12' and t['54']==str(d['amount']) and tlv(t['62'])['08']==d['reference'])
report={'originalImage':p.relative_to(R).as_posix(),'sha256':hashlib.sha256(raw).hexdigest(),'decoder':'OpenCV QRCodeDetector','payload':payload,'fields':fields,'bank':bank,'bankConfigMatches':True,'static':True,'fixedAmount':None,'transferReference':None,'crc':fields['63'],'beneficiaryPrintedOnUserImage':'CTA DEMO ONLY','beneficiaryInPayload':False,'bankAppVerified':False,'moneyTransferred':False,'limitations':['Decoding verifies encoded bank/account and CRC, not actual bank ownership.','Saved/static QR remains scannable outside website; no remote revocation is claimed.','Original image is reference evidence only, never included in Public Build.']};(E/'QR-VERIFICATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));out={'suite':'qr-rc3d','mode':'ORIGINAL_IMAGE_AND_BACKEND_QR_INDEPENDENT_DECODE','bankAppVerified':False,'passed':sum(x['status']=='PASS' for x in results),'failed':sum(x['status']=='FAIL' for x in results),'results':results};(E/'qr-rc3d.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));sys.exit(bool(out['failed']))
