'use strict';
document.querySelectorAll('[data-ct-error="e0"]').forEach(el=>el.addEventListener("error",function(event){const result=(function(event){window.handleCtImageError(this)
}).call(this,event);if(result===false)event.preventDefault();}));
document.querySelectorAll('[data-ct-error="e1"]').forEach(el=>el.addEventListener("error",function(event){const result=(function(event){window.handleCtImageError(this)
}).call(this,event);if(result===false)event.preventDefault();}));