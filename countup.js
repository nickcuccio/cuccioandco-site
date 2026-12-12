/* Calculator results roll like a ticker: when a big result (.big b) changes, the number counts from
   the old value to the new one in about half a second, keeping its $ sign, commas and decimals. Off with reduced motion.
   Dec 12 round 7: when a dollar result first climbs past $1,000,000, a gold "Seven figures" tag pops up with a burst of $ signs. */
(function () {
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var st = document.createElement('style');
  st.textContent = '.cu-tag{position:absolute;pointer-events:none;z-index:40;font:800 13px/1 system-ui,sans-serif;color:#0a2a1c;background:linear-gradient(135deg,#f7dc7a,#d4a72c);padding:7px 11px;border-radius:999px;box-shadow:0 6px 16px rgba(10,42,28,.25);white-space:nowrap;animation:cuTag 2.4s ease-out forwards}' +
    '@keyframes cuTag{0%{opacity:0;transform:translate(-8px,0) scale(.7)}12%{opacity:1;transform:translate(2px,0) scale(1.08)}20%{transform:translate(0,0) scale(1)}80%{opacity:1}100%{opacity:0;transform:translate(0,-10px)}}' +
    '.cu-bit{position:absolute;pointer-events:none;z-index:39;font:800 16px/1 system-ui,sans-serif;color:#1a8a57;animation:cuBit 1.2s cubic-bezier(.2,.7,.3,1) forwards}' +
    '@keyframes cuBit{0%{opacity:1;transform:translate(0,0) scale(.6)}100%{opacity:0;transform:translate(var(--x),var(--y)) scale(1.1) rotate(var(--r))}}' +
    '.big b{font-variant-numeric:tabular-nums}.big b.cu-up{animation:cuUp .6s ease-out}@keyframes cuUp{0%{color:#1a8a57}100%{}}';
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
      if (from < 1e6 && to >= 1e6 && /\$/.test(next.pre)) setTimeout(function () { million(el); }, D);
      cancelAnimationFrame(raf); el.classList.remove('cu-up'); void el.offsetWidth; el.classList.add('cu-up');
      (function step(now) {
        var k = Math.min((now - t0) / D, 1), e = 1 - Math.pow(1 - k, 3);
        mine = fmt(next, from + (to - from) * e); el.textContent = mine;
        if (k < 1) raf = requestAnimationFrame(step);
      })(t0);
    }).observe(el, { childList: true, characterData: true, subtree: true });
  }

  function million(el) {
    var rg = document.createRange(); rg.selectNodeContents(el);
    var r = rg.getBoundingClientRect(); if (!r.width) r = el.getBoundingClientRect();
    var x = r.left + scrollX + r.width / 2, y = r.top + scrollY;
    var es = /^es/.test(document.documentElement.lang || '');
    var tag = document.createElement('span'); tag.className = 'cu-tag'; tag.setAttribute('aria-hidden', 'true');
    tag.textContent = es ? 'Siete cifras' : 'Seven figures'; var room = r.right + 160 < document.documentElement.clientWidth; // phones: sit above the number instead of beside it
    tag.style.left = ((room ? r.right + 14 : r.left) + scrollX) + 'px'; tag.style.top = (room ? y + r.height / 2 - 14 : y - 34) + 'px';
    document.body.appendChild(tag); setTimeout(function () { tag.remove(); }, 2500);
    var C = ['#1a8a57', '#d4a72c', '#0a2a1c', '#c8102e'];
    for (var i = 0; i < 18; i++) {
      var b = document.createElement('span'), a = -Math.PI * (0.1 + 0.8 * Math.random()), d = 60 + Math.random() * 110;
      b.className = 'cu-bit'; b.textContent = '$'; b.setAttribute('aria-hidden', 'true'); b.style.color = C[i % 4];
      b.style.left = (x + (Math.random() - .5) * r.width * .6) + 'px'; b.style.top = (y + r.height / 3) + 'px';
      b.style.setProperty('--x', Math.cos(a) * d + 'px'); b.style.setProperty('--y', Math.sin(a) * d + 'px'); b.style.setProperty('--r', (Math.random() * 120 - 60) + 'deg');
      document.body.appendChild(b); setTimeout(function (n) { n.remove(); }.bind(null, b), 1300);
    }
  }
  function init() { document.querySelectorAll('.big b').forEach(watch); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
