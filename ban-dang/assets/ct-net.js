/* Full-body timeout; strictly versioned responses. No no-cors fallback. */
var CTNet=(function(){'use strict';
async function json(url, options, timeout){const c=new AbortController();let timer;
try{return await Promise.race([(async()=>{const r=await fetch(url,Object.assign({},options,{signal:c.signal}));if(!r.ok||r.type==='opaque')throw new Error('HTTP_ERROR');const text=await r.text();if(!text.trim())throw new Error('EMPTY_RESPONSE');return JSON.parse(text);})(),new Promise((_,reject)=>{timer=setTimeout(()=>{c.abort();reject(new Error('UNCONFIRMED_TIMEOUT'));},timeout||15000);})]);}finally{clearTimeout(timer);}}
async function mutation(url, request, timeout){const r=await json(url,{method:'POST',headers:{'Content-Type':'text/plain;charset=UTF-8'},body:JSON.stringify(request)},timeout);if(!CTCore.validResponse(r,request.requestId))throw new Error(r&&r.code||'UNCONFIRMED_RESPONSE');return r;}
return Object.freeze({json,mutation});}());
if(typeof module!=='undefined')module.exports=CTNet;
