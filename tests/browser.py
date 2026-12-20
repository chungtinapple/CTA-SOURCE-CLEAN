#!/usr/bin/env python3
"""Local content-mode regression. Does not bypass browser navigation policies or contact live services.
Use --native on an authorized environment to require real local HTTP navigation instead.
"""
from pathlib import Path
import argparse,json,re,sys,time,threading,mimetypes,datetime,functools,http.server,traceback,shutil
R=Path(__file__).resolve().parents[1];E=R/'evidence';S=E/'screens';S.mkdir(parents=True,exist_ok=True)
a=argparse.ArgumentParser();a.add_argument('--native',action='store_true');a.add_argument('--root',type=Path);args=a.parse_args();root=args.root or R
try:from playwright.sync_api import sync_playwright
except ImportError:print('BLOCKED: Chưa cài Playwright. Không có kiểm thử trình duyệt.');sys.exit(2)
import runpy
content_storage=runpy.run_path(str(R/'tests/content-fixture.py'))['install_content_storage']
results=[];blocked=[];now=int(datetime.datetime.fromisoformat('2026-12-02T00:00:00+07:00').timestamp()*1000)
def check(name,fn):
 try:d=fn();results.append({'name':name,'status':'PASS','detail':d});print('PASS',name,flush=True)
 except Exception as ex:results.append({'name':name,'status':'FAIL','error':str(ex)});print('FAIL',name,ex,flush=True)
def need(v,message='Không khớp kỳ vọng'):
 if not v:raise AssertionError(message)
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Access-Control-Allow-Origin','*');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(root)));threading.Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}/'
with sync_playwright() as pw:
 try:b=pw.chromium.launch(executable_path=shutil.which('chromium') or None,headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 except Exception as ex:print('BLOCKED: Không khởi chạy được trình duyệt:',ex);sys.exit(2)
 def new(width=390,height=844,slow=False,failimages=False):
  ctx=b.new_context(viewport={'width':width,'height':height},accept_downloads=True);p=ctx.new_page();p._errors=[];p._requests=[]
  if not args.native:content_storage(p)
  p.on('pageerror',lambda e:p._errors.append(str(e)))
  def route(rt):
   url=rt.request.url;p._requests.append(url)
   if not url.startswith(base):rt.abort();return
   if failimages and '/images/products/' in url:rt.abort();return
   if slow and re.search(r'/(gia|products|quy-tac)\.json',url):rt.abort();return
   rt.continue_()
  p.route('**/*',route)
  p.evaluate('''(t)=>{window.__testNow=t;window.NativeDate=Date;window.Date=class extends NativeDate{constructor(...a){super(...(a.length?a:[window.__testNow]));}static now(){return window.__testNow;}};}''',now)
  return p
 def load(p,filename='index.html',html=None):
  if args.native and html is None:p.goto(base+filename,wait_until='domcontentloaded')
  else:
   h=html if html is not None else (root/filename).read_text();h=h.replace('<head>','<head><base href="'+base+'">',1);p.set_content(h,wait_until='domcontentloaded')
  p.wait_for_timeout(350)
  if filename=='index.html' and html is None:p.wait_for_function('typeof window.calculateTradeIn === "function" && document.querySelectorAll(".product-card").length>0',timeout=10000)
 def shot(p,name,selector=None):
  p.add_style_tag(content='html,body,* {scroll-behavior:auto!important; animation:none!important;transition:none!important}')
  if selector:p.locator(selector).first.evaluate('(e)=>e.scrollIntoView({block:"start"})')
  p.wait_for_timeout(100);p.screenshot(path=str(S/(name+'.png')))
 def overflow(p):return p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 p=new(1366,768)
 try:load(p)
 except Exception as ex:
  (E/'browser-tests.json').write_text(json.dumps({'status':'BLOCKED','mode':'native' if args.native else 'content','reason':str(ex)},indent=2));print('BLOCKED',ex);b.close();server.shutdown();sys.exit(2)
 check('Trang chính không có lỗi JavaScript',lambda:need(not p._errors,str(p._errors)))
 check('10 sản phẩm; 4 mới, 6 cũ',lambda:need(p.locator('.product-card').count()==10 and p.evaluate('SHOP_UPGRADE_CATALOG.filter(x=>x.group==="new").length')==4))
 check('7 bước định giá còn hoạt động',lambda:need(p.evaluate('Array.from({length:7},(_,i)=>{state.touched=true;goToStep(i+1);return state.currentStep;}).join(",")')=='1,2,3,4,5,6,7'))
 def pricing():
  cases=json.loads((R/'tests/fixtures/pricing.json').read_text());values=p.evaluate('''cs=>cs.map(c=>{const old=TRADE_IN_DATA[c.input.model].prices[c.input.storage];if(c.overrideBase)TRADE_IN_DATA[c.input.model].prices[c.input.storage]=c.overrideBase;const out=calculateTradeIn(c.input);TRADE_IN_DATA[c.input.model].prices[c.input.storage]=old;return out;})''',cases)
  for c,v in zip(cases,values):
   for k,ex in c['expected'].items():need(v.get(k)==ex,f'{c["name"]}: {k}, {v.get(k)} ≠ {ex}')
  return '35 / 35 khớp oracle Decimal; công thức gốc được giữ.'
 check('35 phép tính trong công thức giao diện gốc',pricing)
 for query in ['iphone 15 pro max','ip 15 promax','15pm','15 pro max 256','luot dep','lướt đẹp','iphone cu','iphone pin 90']:
  def search(query=query):
   p.locator('#p4-live-search').fill(query);p.wait_for_timeout(400);need(p.locator('#p4-search-dropdown [data-sku]').count()>0,query)
  check('Tìm kiếm '+query,search)
 def keyboard():
  p.locator('#p4-live-search').fill('15pm');p.wait_for_timeout(400);p.locator('#p4-live-search').press('ArrowDown');need(p.evaluate('document.activeElement.hasAttribute("data-sku")'));p.keyboard.press('Enter');need('15 Pro Max' in p.locator('#p4-detail-title').inner_text());p.keyboard.press('Escape')
 check('Gợi ý tìm kiếm chọn bằng bàn phím',keyboard)
 p.locator('#p4-live-search').fill('');p.wait_for_timeout(400)
 check('Chặn gửi khi chưa cấu hình, không báo đã lưu',lambda:need(p.evaluate('async()=>{const r=await sendLeadIfConfigured();return r.ok===false && r.configured===false;}')))
 def userretained():
  p.evaluate('state.customerName="Khách thử";state.customerPhone="0900000000";state.touched=true;goToStep(5);goToStep(4);goToStep(5);');need(p.evaluate('state.customerName==="Khách thử" && state.customerPhone==="0900000000"'))
 check('Lùi/tiến giữ dữ liệu liên hệ trong phiên',userretained)
 check('Thông tin liên hệ và không tự gọi hệ thống ngoài',lambda:need(p.locator('a[href="tel:+84000000000"]').count()>0 and p.locator('a[href="https://zalo.example.invalid/0000000000"]').count()>0 and not any('script.google.com' in u for u in p._requests)))
 def ageing():
  old=p.locator('#p4-detail-price').inner_text();p.evaluate('__testNow+=49*3600000');p.wait_for_timeout(1250);need('Liên hệ' in p.locator('#p4-detail-price').inner_text(),old+' → '+p.locator('#p4-detail-price').inner_text());need(p.evaluate('isPriceExpired()'))
 check('Tab đang mở tự ẩn giá sau 48 giờ',ageing)
 check('Mốc sai và tương lai đều không đủ hiệu lực',lambda:need(p.evaluate('CTCore.freshness("bad")==="INVALID" && CTCore.freshness("2099-01-01T00:00:00Z")==="INVALID"')))
 p.context.close()
 p=new(slow=True);load(p);check('JSON không đến vẫn có danh sách từ dữ liệu nhúng',lambda:need(p.locator('.product-card').count()==10));p.context.close()
 p=new(failimages=True);load(p)
 def broken():
  p.evaluate('renderAll();renderAll()');p.wait_for_timeout(400);bad=p.evaluate('Array.from(document.querySelectorAll(".product-card img[src]")).filter(x=>x.complete && x.naturalWidth===0).map(x=>x.src)');need(not bad,str(bad))
 check('Ảnh bị chặn, vẽ lại vẫn không có ảnh sản phẩm vỡ',broken);p.context.close()
 for w,h in [(360,640),(390,844),(412,915),(768,1024),(1366,768),(1920,1080)]:
  p=new(w,h);load(p);tag=f'{w}x{h}';shot(p,tag+'_home');shot(p,tag+'_catalog','#sec-may-cu-hot');p.locator('.p4-btn-view-detail[data-sku="up_15pm_256"]').first.click();shot(p,tag+'_detail','#p4-detail-title');p.evaluate('state.touched=true;goToStep(2)');shot(p,tag+'_quote','#sec-wizard-dinh-gia');p.evaluate('goToStep(5)');shot(p,tag+'_form','#sec-wizard-dinh-gia');check('Không tràn ngang '+tag,lambda:need(overflow(p)));check('Không lỗi JS '+tag,lambda:need(not p._errors,str(p._errors)));load(p,'chinh-sach.html');shot(p,tag+'_policy');check('Chính sách không tràn ngang '+tag,lambda:need(overflow(p)));p.context.close()
 # HtmlService templates are rendered with an explicitly synthetic google.script.run adapter.
 brand=json.loads((R/'thong-tin.json').read_text());fixture=json.loads((R/'tests/fixtures/payment-view.json').read_text());fixture['expiresAt']='2026-12-02T00:30:00+07:00';qr=(R/'integrations/Qr.html').read_text()
 h=(R/'integrations/Portal.html').read_text().replace("<?!= include_('Qr') ?>",qr).replace('<?!= boot ?>',json.dumps({'view':'lookup'})).replace('<?!= brand ?>',json.dumps(brand)).replace('<base target="_top">','')
 mock='''<script>window.__calls=[];window.__fixture=FIXTURE;window.google={script:{get run(){let success,failure;return {withSuccessHandler(f){success=f;return this},withFailureHandler(f){failure=f;return this},publicRpc(r){__calls.push(r);let data=r.action==='payment.get'?__fixture:r.action==='order.get'?__fixture.order:{id:__fixture.id};setTimeout(()=>success({schemaVersion:2,requestId:r.requestId,status:r.action.endsWith('.get')?'OK':'SAVED',serverTime:'2026-12-02T00:00:00+07:00',data}),5);}};}}};</script>'''.replace('FIXTURE',json.dumps(fixture))
 h=h.replace('<script>\n\'use strict\';',mock+'<script>\n\'use strict\';',1)
 p=new(390,844);load(p,html=h)
 def qrview():
  p.evaluate('(id)=>CTPortal.fetchPayment(id)',fixture['id']);need(p.locator('#payment').is_visible());need(p.locator('#pay-detail').inner_text().find('CTA DEMO ONLY')>=0);need(p.locator('#pay-amount').inner_text().startswith('21.200.000'));need(p.locator('#qr').evaluate('e=>e.width')>100)
 check('Giao diện QR đúng dữ liệu backend giả lập',qrview)
 check('Portal QR không tràn ngang 390px',lambda:need(overflow(p)))
 p.set_viewport_size({'width':360,'height':640});check('Portal QR không tràn ngang 360px',lambda:need(overflow(p)));p.set_viewport_size({'width':390,'height':844})
 shot(p,'portal-payment','#payment')
 def notified():
  p.locator('#reported').click();p.wait_for_timeout(100);need('Chưa xác nhận tiền' in p.locator('#status').inner_text());need(p.evaluate('__calls.filter(x=>x.action==="payment.notify").length')==1)
 check('Nút đã chuyển khoản chỉ báo chờ đối soát',notified)
 def badreceipt():
  p.evaluate("google.script.runDummy=1;Object.defineProperty(google.script,'run',{get(){let h;return {withSuccessHandler(f){h=f;return this},withFailureHandler(){return this},publicRpc(r){h({schemaVersion:2,requestId:r.requestId,status:'OK',data:{id:'FAKE-STATUS-001'}})}}}})")
  r=p.evaluate('async()=>{try{await CTPortal.call("lead.create",{},"test");return false}catch(e){return true}}');need(r)
 check('Portal không nhận trạng thái OK giả làm đã ghi',badreceipt)
 check('Portal không lỗi JavaScript',lambda:need(not p._errors,str(p._errors)));p.context.close()
 # Sidebar screenshot, owner UI only. Not proof of real Google authorization.
 h=(R/'integrations/Admin.html').read_text().replace("<?!= include_('Qr') ?>",qr).replace('<?!= nonce ?>','"LOCAL-TEST-NONCE"').replace('<?!= brand ?>',json.dumps(brand));p=new(450,960);load(p,html=h);p.select_option('#job','payment.confirm');shot(p,'admin-reconciliation');check('Sidebar đối soát có hai xác nhận ngân hàng',lambda:need(p.locator('#checkedInBank').count()==1 and p.locator('#referenceMatches').count()==1));check('Sidebar không lỗi JS khi mở biểu mẫu',lambda:need(not p._errors,str(p._errors)));p.context.close()
 b.close()
server.shutdown()
report={'mode':'native' if args.native else 'content: original HTML/JS with local HTTP assets; no navigation policy bypass','browser':'Chromium system via Playwright','liveServicesVerified':False,'opaqueOriginTestDoubles':'sessionStorage map and SHA256 bridge; not native HTTPS validation','screenshots':len(list(S.glob('*.png'))),'tests':results,'blocked':['Google deployment, real Sheets/locks/quota, actual bank app, physical iPhone/Safari, actual Cloudflare headers/redirect/CORS and live performance']}
(E/'browser-tests.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print('TOTAL',len(results),'PASS',sum(x['status']=='PASS' for x in results),'FAIL',sum(x['status']=='FAIL' for x in results));sys.exit(any(x['status']=='FAIL' for x in results))
