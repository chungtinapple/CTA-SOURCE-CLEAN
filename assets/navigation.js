/* Shared generated-page menu: native disclosure semantics and Escape restoration. */
'use strict';
document.addEventListener('DOMContentLoaded',()=>{
 const menu=document.querySelector('.rc3a-page-menu');if(!menu)return;
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.open){menu.open=false;menu.querySelector('summary').focus();}});
 document.addEventListener('click',e=>{if(menu.open&&!menu.contains(e.target))menu.open=false;});
 window.addEventListener('resize',()=>{if(innerWidth>=768)menu.open=false;});
});
