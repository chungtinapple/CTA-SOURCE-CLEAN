"""Explicit test doubles for opaque-origin legacy wizard tests. NOT native Web Locks/localStorage."""
def install_trade_storage_mock(page):
    page.evaluate("""() => {
      const values=new Map();
      window.__nv06LocalWrites=[];
      Object.defineProperty(window,'localStorage',{configurable:true,value:{
        getItem:k=>values.has(String(k))?values.get(String(k)):null,
        setItem(k,v){__nv06LocalWrites.push({op:'set',key:String(k)});values.set(String(k),String(v));},
        removeItem(k){__nv06LocalWrites.push({op:'remove',key:String(k)});values.delete(String(k));},
        key:i=>[...values.keys()][i]??null,get length(){return values.size;}
      }});
      let held=false;
      Object.defineProperty(navigator,'locks',{configurable:true,value:{
        request(name,options,callback){
          if(held)return Promise.resolve(callback(null));
          held=true;return Promise.resolve(callback({name,mode:'exclusive'})).finally(()=>{held=false;});
        }
      }});
    }""")
