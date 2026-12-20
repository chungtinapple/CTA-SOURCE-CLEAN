/* CT catalog grid state: html[data-catalog-state] = loading | loaded | empty | error.
   loading: grids not rendered yet (CSS reserves space to avoid CLS). loaded: >=1 grid has cards.
   error: app bundle failed to load, or timed out with visible-but-unrendered sections (message shown, space released).
   empty: after a successful load (or timeout) the sections are hidden because no result matches - nothing reserved; returns to loaded when cards reappear. No network, no storage. */
(function(){
  var root=document.documentElement,IDS=['p4-new-grid','p4-store-grid'],TIMEOUT=12000,MSG='Không tải được danh sách iPhone. Vui lòng tải lại trang hoặc nhắn Zalo 0000 000 000.';
  function grids(){var a=[];for(var i=0;i<IDS.length;i++){var g=document.getElementById(IDS[i]);if(g)a.push(g)}return a}
  function filled(){var g=grids();for(var i=0;i<g.length;i++)if(g[i].querySelector('.ct-card'))return true;return false}
  function sectionsVisible(){var g=grids();for(var i=0;i<g.length;i++){var s=g[i].closest('section');if(s&&getComputedStyle(s).display!=='none')return true}return false}
  function set(s){if(root.getAttribute('data-catalog-state')!==s)root.setAttribute('data-catalog-state',s)}
  function clearMsg(){var m=document.querySelectorAll('.ct-catalog-state-msg');for(var i=0;i<m.length;i++)m[i].remove()}
  function showError(){set('error');var g=grids();for(var i=0;i<g.length;i++){if(!g[i].children.length&&!g[i].querySelector('.ct-catalog-state-msg')){var p=document.createElement('p');p.className='ct-catalog-state-msg';p.setAttribute('role','status');p.textContent=MSG;g[i].appendChild(p)}}}
  var loadedOnce=false;
  function evaluate(){if(filled()){loadedOnce=true;clearMsg();set('loaded')}else if(loadedOnce&&!sectionsVisible())set('empty')}
  set('loading');
  window.addEventListener('error',function(e){var t=e.target;if(t&&t.tagName==='SCRIPT'&&/\/(inline-[^/]*|catalog|ct-core)\.js/.test(t.src||''))showError()},true);
  function start(){var mo=new MutationObserver(evaluate);mo.observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['style','class','hidden']});evaluate();
    setTimeout(function(){if(filled())return;if(sectionsVisible())showError();else set('empty')},TIMEOUT)}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
