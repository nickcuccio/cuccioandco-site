/* Calculator results roll like a ticker: when a big result (.big b) changes, the number counts from
   the old value to the new one in about half a second, keeping its $ sign, commas and decimals. Off with reduced motion. */
(function () {
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var st = document.createElement('style');
  st.textContent = '.big b{font-variant-numeric:tabular-nums}.big b.cu-up{animation:cuUp .6s ease-out}@keyframes cuUp{0%{color:#1a8a57}100%{}}';
  document.head.appendChild(st);
  var RX = /^([^0-9\-]*)(-?[0-9][0-9,]*(?:\.[0-9]+)?)(.*)$/;
  function parse(t) { var m = RX.exec(t.trim()); if (!m) return null; return { pre: m[1], num: parseFloat(m[2].replace(/,/g, '')), dec: (m[2].split('.')[1] || '').length, comma: m[2].indexOf(',') > -1 || Math.abs(parseFloat(m[2].replace(/,/g, ''))) >= 1000, suf: m[3] }; }
  function fmt(p, v) { var s = v.toLocaleString('en-US', { minimumFractionDigits: p.dec, maximumFractionDigits: p.dec, useGrouping: p.comma }); return p.pre + s + p.suf; }
  function watch(el) {
    var last = parse(el.textContent), mine = null, raf = 0;
    new MutationObserver(function () {
      if (el.textContent === mine) return; // our own animation frame
      var next = parse(el.textContent);
      if (!next || !last || next.pre !== last.pre || next.suf !== last.suf || next.num === last.num) { last = next; return; }
      var from = last.num, to = next.num, t0 = performance.now(), D = 500; last = next;
      cancelAnimationFrame(raf); el.classList.remove('cu-up'); void el.offsetWidth; el.classList.add('cu-up');
      (function step(now) {
        var k = Math.min((now - t0) / D, 1), e = 1 - Math.pow(1 - k, 3);
        mine = fmt(next, from + (to - from) * e); el.textContent = mine;
        if (k < 1) raf = requestAnimationFrame(step);
      })(t0);
    }).observe(el, { childList: true, characterData: true, subtree: true });
  }
  function init() { document.querySelectorAll('.big b').forEach(watch); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
