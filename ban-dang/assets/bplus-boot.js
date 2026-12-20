/* Timeout is an error, not empty stock. Recovery requires the app's completed initialization. */
(() => {
 'use strict';
 let timer;
 const hiddenBeforeFailure = new Map();
 function fail(reason) {
  if (document.documentElement.dataset.previewReady === 'true') return;
  document.documentElement.dataset.previewState = 'error';
  const box = document.getElementById('app-feedback');
  if (box) {
   box.hidden = false;
   box.textContent = 'Chưa tải được giao diện tham khảo. ' + reason + ' Không phải trạng thái hết hàng. Bạn có thể tải lại trang hoặc mở danh mục tĩnh.';
   const a = document.createElement('a');
   a.href = (document.body.dataset.prefix || '') + 'iphone.html?static=1';
   a.className = 'button outline'; a.textContent = 'Xem danh mục tĩnh'; box.appendChild(a);
  }
  for (const id of ['catalog-state', 'catalog-grid', 'product-top']) {
   const e = document.getElementById(id);
   if (e) { if (!hiddenBeforeFailure.has(id)) hiddenBeforeFailure.set(id, e.hidden); e.hidden = true; }
  }
 }
 window.CT_BOOT_FAIL = fail;
 window.CT_BOOT_DONE = () => {
  // Do not certify a missing/broken app merely because a timer or another script called DONE.
  if (document.documentElement.dataset.previewReady !== 'true' ||
      document.body.dataset.bplusInitialized !== document.body.dataset.page) return false;
  clearTimeout(timer);
  if (document.body.dataset.page === 'product') {
   const top = document.getElementById('product-top');
   if (top && hiddenBeforeFailure.has('product-top')) top.hidden = hiddenBeforeFailure.get('product-top');
  }
  // Catalog's initialized filter render owns its loaded/empty visibility; never override it here.
  const box = document.getElementById('app-feedback');
  if (box) { box.hidden = true; box.textContent = ''; }
  hiddenBeforeFailure.clear();
  document.documentElement.dataset.previewState = 'loaded'; return true;
 };
 window.addEventListener('error', e => {
  if (e.target?.tagName === 'SCRIPT') fail('Không tải được tệp JavaScript.');
  else if (e.message) fail('Dữ liệu hoặc chương trình chưa hợp lệ.');
 }, true);
 timer = setTimeout(() => fail('Đã quá thời gian chờ 6 giây.'), 6000);
})();
