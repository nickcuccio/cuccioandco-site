/* Homepage hero: the faint grid behaves like a live spreadsheet. The active cell follows the mouse,
   with its column-row name (like D7), the way Excel shows a selected cell. Mouse only, homepage hero only.
   Dec 12: click an empty spot to type in that cell, like a real sheet. Numbers, words and formulas
   (=A1+B1, =SUM(A1:A4), =AVERAGE, =MIN, =MAX, + - * / and %). Enter moves down, Tab moves right, Esc cancels.
   Nothing is saved: a reload clears the sheet. */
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
      lab.textContent = col(cx) + (cy + 1) + (hinted ? '' : hintTxt);
    });
  }, { passive: true });

  // ---- Typing in the grid ----
  st.textContent += '.ccv{position:absolute;z-index:0;width:' + W + 'px;height:' + H + 'px;box-sizing:border-box;padding:0 8px;display:flex;align-items:center;justify-content:flex-end;font:600 14px/1 "Public Sans",system-ui,sans-serif;color:#fff;font-variant-numeric:tabular-nums;white-space:nowrap;overflow:hidden;pointer-events:none;background:rgba(255,255,255,.06)}' +
    '.ccv.txt{justify-content:flex-start}.ccv.err{color:#ffb3bd}.ccv.pop{animation:ccPop .35s ease-out}@keyframes ccPop{0%{background:rgba(255,216,77,.45)}100%{}}' +
    '#ccEd{position:absolute;z-index:3;width:' + W + 'px;height:' + H + 'px;box-sizing:border-box;margin:0;padding:0 7px;border:2px solid #ffd84d;border-radius:0;background:#fffdf6;color:#0a2a1c;font:600 14px/1 "Public Sans",system-ui,sans-serif;outline:none;box-shadow:0 6px 18px rgba(0,0,0,.3)}' +
    '#ccEd.wide{width:' + (W * 2) + 'px}' +
    '#ccFx{position:absolute;z-index:3;left:0;top:0;margin-top:' + H + 'px;font:600 12px/1 "Public Sans",system-ui,sans-serif;color:#0a2a1c;background:#ffd84d;padding:5px 8px;border-radius:0 0 4px 4px;white-space:nowrap;pointer-events:none}';
  var cells = {}, ed = null, fx = null, cur = null, hinted = false;
  function name(x, y) { return col(x) + (y + 1); }
  function parseRef(r) { var m = /^([A-Z]+)(\d+)$/.exec(r); if (!m) return null; var x = 0; for (var i = 0; i < m[1].length; i++) x = x * 26 + (m[1].charCodeAt(i) - 64); return { x: x - 1, y: +m[2] - 1 }; }
  function num(v) { if (typeof v === 'number') return v; var t = String(v || '').replace(/[$,\s]/g, ''); var pc = /%$/.test(t); t = t.replace(/%$/, ''); if (t === '' || isNaN(t)) return NaN; return pc ? +t / 100 : +t; }
  function val(ref, seen) {
    var raw = cells[ref]; if (raw == null || raw === '') return 0;
    if (raw[0] !== '=') { var n = num(raw); return isNaN(n) ? raw : n; }
    if (seen[ref]) throw 'loop'; seen[ref] = 1;
    var out = calc(raw.slice(1), seen); delete seen[ref]; return out;
  }
  function range(a, b, seen) {
    var p = parseRef(a), q = parseRef(b), out = []; if (!p || !q) throw 'ref';
    for (var x = Math.min(p.x, q.x); x <= Math.max(p.x, q.x); x++) for (var y = Math.min(p.y, q.y); y <= Math.max(p.y, q.y); y++) { var v = val(name(x, y), seen); if (typeof v === 'number') out.push(v); }
    return out;
  }
  var FN = { SUM: function (a) { return a.reduce(function (s, v) { return s + v; }, 0); }, AVERAGE: function (a) { return a.length ? FN.SUM(a) / a.length : 0; }, MIN: function (a) { return a.length ? Math.min.apply(0, a) : 0; }, MAX: function (a) { return a.length ? Math.max.apply(0, a) : 0; } };
  FN.AVG = FN.AVERAGE;
  function calc(f, seen) {
    f = f.toUpperCase().replace(/\s+/g, '');
    f = f.replace(/(SUM|AVERAGE|AVG|MIN|MAX)\(([^()]*)\)/g, function (_, fn, args) {
      var list = [];
      args.split(',').forEach(function (a) {
        if (!a) return; var m = /^([A-Z]+\d+):([A-Z]+\d+)$/.exec(a);
        if (m) list = list.concat(range(m[1], m[2], seen)); else { var v = calc(a, seen); if (typeof v === 'number') list.push(v); }
      });
      return '(' + FN[fn](list) + ')';
    });
    f = f.replace(/\$?([A-Z]+)\$?(\d+)/g, function (_, c, r) { var v = val(c + r, seen); if (typeof v !== 'number') throw 'text'; return '(' + v + ')'; });
    f = f.replace(/(\d+(?:\.\d+)?)%/g, '($1/100)').replace(/[$,]/g, '');
    if (!/^[0-9+\-*/().eE]+$/.test(f)) throw 'bad';
    var r = Function('"use strict";return (' + f + ')')();
    if (typeof r !== 'number' || !isFinite(r)) throw 'num';
    return r;
  }
  function show(ref) {
    var raw = cells[ref], money = /\$/.test(raw || ''), v;
    if (raw == null || raw === '') return { t: '', k: '' };
    if (raw[0] !== '=') { var n = num(raw); if (isNaN(n)) return { t: raw, k: 'txt' }; v = n; }
    else { try { v = val(ref, {}); } catch (e) { return { t: e === 'loop' ? '#LOOP!' : '#ERROR!', k: 'err' }; } if (typeof v !== 'number') return { t: String(v), k: 'txt' }; money = money || refsMoney(raw); }
    var t = Math.abs(v) >= 1000 || money ? v.toLocaleString('en-US', { minimumFractionDigits: money && v % 1 ? 2 : 0, maximumFractionDigits: 2 }) : String(Math.round(v * 1e6) / 1e6);
    if (/%$/.test(raw.trim()) && raw[0] !== '=') t = raw.trim();
    return { t: (money ? (v < 0 ? '-$' + t.replace('-', '') : '$' + t) : t), k: '' };
  }
  function refsMoney(raw, seen) { // a formula shows $ if any cell it uses (or that cell's own formula) has $
    seen = seen || {}; var refs = [], u = raw.toUpperCase();
    u.replace(/([A-Z]+\d+):([A-Z]+\d+)/g, function (_, a, b) { var p = parseRef(a), q = parseRef(b); for (var x = Math.min(p.x, q.x); x <= Math.max(p.x, q.x); x++) for (var y = Math.min(p.y, q.y); y <= Math.max(p.y, q.y); y++) refs.push(name(x, y)); return ''; })
     .replace(/[A-Z]+\d+/g, function (r) { refs.push(r); return ''; });
    return refs.some(function (r) { if (seen[r]) return false; seen[r] = 1; var v = cells[r] || ''; return /\$/.test(v) || (v[0] === '=' && refsMoney(v.slice(1), seen)); });
  }
  function paint(changed) {
    Object.keys(cells).forEach(function (ref) {
      var p = parseRef(ref), el = hero.querySelector('.ccv[data-r="' + ref + '"]'), o = show(ref);
      if (!o.t) { if (el) el.remove(); if (!cells[ref]) delete cells[ref]; return; }
      if (!el) { el = document.createElement('div'); el.className = 'ccv'; el.setAttribute('data-r', ref); el.setAttribute('aria-hidden', 'true'); el.style.left = p.x * W + 'px'; el.style.top = p.y * H + 'px'; hero.insertBefore(el, c); }
      el.className = 'ccv' + (o.k ? ' ' + o.k : ''); el.textContent = o.t;
      if (ref === changed) { void el.offsetWidth; el.classList.add('pop'); }
    });
  }
  function close(commit, dx, dy) {
    if (!ed) return; var ref = cur, v = ed.value.trim(), x = +ed.dataset.x, y = +ed.dataset.y;
    ed.remove(); fx.remove(); ed = fx = null; cur = null;
    if (commit) { if (v) cells[ref] = v; else delete cells[ref]; var el = hero.querySelector('.ccv[data-r="' + ref + '"]'); if (!v && el) el.remove(); paint(ref); }
    if (commit && (dx || dy)) open(x + dx, y + dy);
  }
  function open(x, y) {
    if (x < 0 || y < 0) return;
    var hr = hero.getBoundingClientRect(); if ((x + 1) * W > hr.width || (y + 1) * H > hr.height) return;
    cur = name(x, y);
    ed = document.createElement('input'); ed.id = 'ccEd'; ed.type = 'text'; ed.autocomplete = 'off'; ed.spellcheck = false;
    ed.setAttribute('aria-label', 'Cell ' + cur); ed.dataset.x = x; ed.dataset.y = y;
    ed.style.left = x * W + 'px'; ed.style.top = y * H + 'px'; ed.value = cells[cur] || '';
    fx = document.createElement('div'); fx.id = 'ccFx'; fx.style.left = x * W + 'px'; fx.style.top = y * H + 'px';
    function fxText() { fx.textContent = cur + (ed.value ? '  ' + ed.value : '  Type a number, a word, or =A1+B1'); ed.classList.toggle('wide', ed.value.length > 9); }
    fxText(); ed.addEventListener('input', fxText);
    ed.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { e.preventDefault(); close(true, 0, e.shiftKey ? -1 : 1); }
      else if (e.key === 'Tab') { e.preventDefault(); close(true, e.shiftKey ? -1 : 1, 0); }
      else if (e.key === 'Escape') { e.preventDefault(); close(false); }
      e.stopPropagation(); // keeps site-wide typing secrets quiet while you type here
    });
    ed.addEventListener('blur', function () { setTimeout(function () { if (ed && document.activeElement !== ed) close(true); }, 0); });
    hero.appendChild(fx); hero.appendChild(ed); ed.focus();
    c.style.opacity = '0';
    hinted = true;
  }
  var BLOCK = 'a,button,input,textarea,select,label,h1,h2,h3,p,li,img,svg,video,iframe,figure,table,form,[role],.ccv,#ccEd,#ccFx';
  hero.addEventListener('click', function (e) {
    var t = e.target;
    if (t.closest(BLOCK) || t.closest('.sample,.report,.btns,.lede')) return;
    // only the empty grid: the hero itself or its layout boxes, never words, buttons or the dashboard
    if (!(t === hero || t.classList.contains('wrap') || (t.parentElement && t.parentElement.classList.contains('wrap') && t.tagName === 'DIV'))) return;
    if (window.getSelection && String(getSelection())) return;
    var r = hero.getBoundingClientRect();
    if (ed) close(true);
    open(Math.floor((e.clientX - r.left) / W), Math.floor((e.clientY - r.top) / H));
  });
  hero.addEventListener('pointermove', function () { if (!ed) c.style.opacity = ''; }, { passive: true });
  // First visit hint on the cell label until someone types.
  var hintTxt = /^es/.test(document.documentElement.lang || '') ? ' · clic para escribir' : ' · click to type';
})();
