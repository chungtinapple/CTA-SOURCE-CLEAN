"""Explicit opaque-origin test doubles; NOT proof of HTTPS storage or WebCrypto behavior."""
import hashlib

def install_content_storage(page):
    page.expose_function('__testSha256',lambda values:list(hashlib.sha256(bytes(values)).digest()))
    page.evaluate('''() => {
      const values = new Map();
      Object.defineProperty(window,'sessionStorage',{configurable:true,value:{getItem:k=>values.get(k)||null,setItem:(k,v)=>values.set(k,String(v)),removeItem:k=>values.delete(k),clear:()=>values.clear()}});
      if(!crypto.subtle)Object.defineProperty(crypto,'subtle',{configurable:true,value:{digest:async(algorithm,bytes)=>new Uint8Array(await __testSha256(Array.from(new Uint8Array(bytes.buffer||bytes)))).buffer}});
      if(!crypto.randomUUID)crypto.randomUUID=()=>[...crypto.getRandomValues(new Uint8Array(16))].map(x=>x.toString(16).padStart(2,'0')).join('');
    }''')
