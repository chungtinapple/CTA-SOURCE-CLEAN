#!/usr/bin/env python3
"""Decode actual local JavaScript encoder output using OpenCV; NOT a banking-app acceptance."""
from pathlib import Path
import json,subprocess,cv2,numpy as np,binascii
R=Path(__file__).resolve().parents[1]
js="""const fs=require('fs'),vm=require('vm'),C=require('./assets/ct-core.js');let v={};vm.createContext(v);vm.runInContext(fs.readFileSync('assets/qr-local.js','utf8'),v);const bank={bin:'000000',account:'00000000000'};console.log(JSON.stringify([21200000,2000000,10900000,1].map((amount,i)=>{const ref='CTAPPLE TEST '+i,payload=C.vietqr(bank,amount,ref);return {amount,ref,payload,matrix:v.CTQR.matrix(payload)};})));"""
items=json.loads(subprocess.check_output(['node','-e',js],cwd=R,text=True));results=[]
def tlv(s):
 o={};i=0
 while i<len(s):
  tag=s[i:i+2];n=int(s[i+2:i+4]);i+=4;assert i+n<=len(s);o[tag]=s[i:i+n];i+=n
 return o
for item in items:
 m=np.array(item['matrix'],dtype=np.uint8);image=np.pad(255-m*255,4,constant_values=255);image=np.repeat(np.repeat(image,10,0),10,1)
 decoded,_,_=cv2.QRCodeDetector().detectAndDecode(image);assert decoded==item['payload'],(decoded,item)
 t=tlv(decoded);merchant=tlv(t['38']);account=tlv(merchant['01']);assert account=={'00':'000000','01':'00000000000'};assert t['54']==str(item['amount']) and t['53']=='704' and tlv(t['62'])['08']==item['ref'];assert t['63']==f'{binascii.crc_hqx(decoded[:-4].encode(),0xffff):04X}'
 results.append(dict(name=f'QR {item["amount"]} VND',status='PASS',decoded=decoded,dimension=len(m)))
(R/'evidence/qr-tests.json').write_text(json.dumps({'bankAppVerified':False,'method':'JavaScript QR matrix → raster → independent OpenCV decoder; TLV+CRC binascii','tests':results},indent=2));print(results)
