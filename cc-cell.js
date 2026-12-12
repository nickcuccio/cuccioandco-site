/* Homepage hero: the faint grid behaves like a live spreadsheet. The active cell follows the mouse,
   with its column-row name (like D7), the way Excel shows a selected cell. Mouse only, homepage hero only. */
(function () {
  var hero = document.querySelector('header.hero#top');
  if (!hero || !window.matchMedia || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  var W = 96, H = 30;
  var st = document.createElement('style');
  st.textContent = '#ccCell{position:absolute;z-index:0;pointer-events:none;width:' + W + 'px;height:' + H + 'px;box-sizing:border-box;border:2px solid #ffd84d;background:rgba(255,216,77,.08);opacity:0;transition:opacity .2s,transform .08s ease-out;left:0;top:0}' +
    '#ccCell::after{content:"";position:absolute;right:-5px;bottom:-5px;width:7px;height:7px;background:#ffd84d;border:1px solid #0f5135}' +
    '#ccCell b{position:absolute;left:-2px;top:-21px;font:700 11px/1 "Public Sans",system-ui,sans-serif;color:#0f5135;background:#ffd84d;padding:4px 6px;border-radius:3px 3px 3px 0;letter-spacing:.02em}' +
    'header.hero#top:hover #ccCell{opacity:1}' +
    '@media (prefers-reduced-motion:reduce){#ccCell{transition:opacity .2s}}';
  document.head.appendChild(st);
  var c = document.createElement('div'); c.id = 'ccCell'; c.setAttribute('aria-hidden', 'true');
  var lab = document.createElement('b'); c.appendChild(lab); hero.insertBefore(c, hero.firstChild);
  function col(n) { var s = ''; n++; while (n > 0) { var m = (n - 1) % 26; s = String.fromCharCode(65 + m) + s; n = Math.floor((n - 1) / 26); } return s; }
  var raf = 0, ex = 0, ey = 0;
  hero.addEventListener('pointermove', function (e) {
    ex = e.clientX; ey = e.clientY;
    if (raf) return;
    raf = requestAnimationFrame(function () {
      raf = 0;
      var r = hero.getBoundingClientRect();
      var cx = Math.floor((ex - r.left) / W), cy = Math.floor((ey - r.top) / H);
      c.style.transform = 'translate(' + cx * W + 'px,' + cy * H + 'px)';
      lab.textContent = col(cx) + (cy + 1);
    });
  }, { passive: true });
})();
