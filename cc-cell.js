/* Homepage hero: the faint grid behaves like a live spreadsheet. The active cell follows the mouse,
   with its column-row name (like D7), the way Excel shows a selected cell. Mouse only, homepage hero only.
   Dec 12: click an empty spot to type in that cell, like a real sheet. Numbers, words and formulas
   (=A1+B1, =SUM(A1:A4), =AVERAGE, =MIN, =MAX, + - * / and %). Enter moves down, Tab moves right, Esc cancels.
   Nothing is saved: a reload clears the sheet.
   Round 10: arrow keys move between cells; an Excel-style status bar shows Average, Count and Sum.
   Round 9: hover a filled cell and drag its little corner square to fill, like Excel (Jan > Feb, 100 > 200 after two cells, formulas shift). */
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
    if (e.target && e.target.id === 'ccHandle') return; // hovering the fill handle: keep the box where it is
    ex = e.clientX; ey = e.clientY;
    if (raf) return;
    raf = requestAnimationFrame(function () {
      raf = 0;
      var r = hero.getBoundingClientRect();
      var cx = Math.floor((ex - r.left) / W), cy = Math.floor((ey - r.top) / H);
      c.style.transform = 'translate(' + cx * W + 'px,' + cy * H + 'px)';
      lab.textContent = col(cx) + (cy + 1) + (hinted ? '' : hintTxt);
      if (window.__ccHover) window.__ccHover(cx, cy);
    });
  }, { passive: true });

  // ---- Typing in the grid ----
  st.textContent += '.ccv{position:absolute;z-index:0;width:' + W + 'px;height:' + H + 'px;box-sizing:border-box;padding:0 8px;display:flex;align-items:center;justify-content:flex-end;font:600 14px/1 "Public Sans",system-ui,sans-serif;color:#fff;font-variant-numeric:tabular-nums;white-space:nowrap;overflow:hidden;pointer-events:none;background:rgba(255,255,255,.06)}' +
    '.ccv.txt{justify-content:flex-start}.ccv.err{color:#ffb3bd}.ccv.pop{animation:ccPop .35s ease-out}@keyframes ccPop{0%{background:rgba(255,216,77,.45)}100%{}}' +
    '#ccEd{position:absolute;z-index:3;width:' + W + 'px;height:' + H + 'px;box-sizing:border-box;margin:0;padding:0 7px;border:2px solid #ffd84d;border-radius:0;background:#fffdf6;color:#0a2a1c;font:600 14px/1 "Public Sans",system-ui,sans-serif;outline:none;box-shadow:0 6px 18px rgba(0,0,0,.3)}' +
    '#ccEd.wide{width:' + (W * 2) + 'px}' +
    '#ccFx{position:absolute;z-index:3;left:0;top:0;margin-top:' + H + 'px;font:600 12px/1 "Public Sans",system-ui,sans-serif;color:#0a2a1c;background:#ffd84d;padding:5px 8px;border-radius:0 0 4px 4px;white-space:nowrap;pointer-events:none}';
  // Excel-style data bars behind numbers in any column with 2+ numbers (gold; red for negatives). Width animates via a registered custom property.
  st.textContent += '@property --bw{syntax:"<percentage>";inherits:false;initial-value:0%}' +
    '.ccv.bar{--bc:255,216,77;background-image:linear-gradient(90deg,rgba(var(--bc),.42) 0,rgba(var(--bc),.14) var(--bw),transparent var(--bw));transition:--bw .55s cubic-bezier(.2,.8,.2,1)}.ccv.bar.neg{--bc:255,120,135}' +
    '#ccUndo{position:absolute;z-index:4;padding:5px 9px;background:#0a2a1c;color:#ffd84d;font:600 12px/1 "Public Sans",system-ui,sans-serif;border-radius:4px;pointer-events:none;opacity:0;transition:opacity .2s}#ccUndo.on{opacity:1}';
  var cells = {}, ed = null, fx = null, cur = null, hinted = false, hist = [];
  function snap() { hist.push(JSON.stringify(cells)); if (hist.length > 50) hist.shift(); }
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
  // Excel-style status bar: Sum, Average and Count of every number on the sheet.
  st.textContent += '#ccStat{position:absolute;left:0;top:0;transition:top .2s,left .2s;z-index:3;display:none;gap:18px;padding:7px 14px;background:rgba(10,42,28,.82);color:#e8f2ec;font:600 12px/1 "Public Sans",system-ui,sans-serif;border-top:2px solid #ffd84d;border-right:1px solid rgba(255,255,255,.15);font-variant-numeric:tabular-nums;pointer-events:none;border-radius:0 0 6px 6px;white-space:nowrap}#ccStat b{color:#ffd84d;font-weight:700;margin-left:5px}';
  var stat = document.createElement('div'); stat.id = 'ccStat'; stat.setAttribute('aria-live', 'polite'); hero.appendChild(stat);
  function status() {
    var nums = [], money = false, minX = 1e9, maxY = -1;
    Object.keys(cells).forEach(function (ref) {
      var raw = cells[ref], v; if (!raw) return;
      try { v = raw[0] === '=' ? val(ref, {}) : num(raw); } catch (e) { return; }
      if (typeof v === 'number' && !isNaN(v)) { var q = parseRef(ref); if (q.x < minX) minX = q.x; if (q.y > maxY) maxY = q.y; nums.push(v); if (/\$/.test(raw) || (raw[0] === '=' && refsMoney(raw))) money = true; }
    });
    if (!nums.length) { stat.style.display = 'none'; return; }
    var es = /^es/.test(document.documentElement.lang || ''), sum = nums.reduce(function (a, b) { return a + b; }, 0);
    function f(v) { var t = v.toLocaleString('en-US', { maximumFractionDigits: 2, minimumFractionDigits: money && v % 1 ? 2 : 0 }); return money ? (v < 0 ? '-$' + t.replace('-', '') : '$' + t) : t; }
    stat.innerHTML = '<span>' + (es ? 'Promedio' : 'Average') + '<b></b></span><span>' + (es ? 'Cuenta' : 'Count') + '<b></b></span><span>' + (es ? 'Suma' : 'Sum') + '<b></b></span>';
    var bs = stat.querySelectorAll('b'); bs[0].textContent = f(sum / nums.length); bs[1].textContent = nums.length; bs[2].textContent = f(sum);
    stat.style.display = 'flex';
    var hw = hero.getBoundingClientRect().width, left = Math.min(minX * W, hw - stat.offsetWidth - 8);
    stat.style.left = Math.max(0, left) + 'px'; stat.style.top = (maxY + 1) * H + 4 + 'px';
  }
  function paint(changed) { paintCells(changed); bars(); status(); }
  function bars() {
    var colsV = {};
    Object.keys(cells).forEach(function (ref) {
      var raw = cells[ref], v; if (!raw) return;
      try { v = raw[0] === '=' ? val(ref, {}) : num(raw); } catch (e) { return; }
      if (typeof v !== 'number' || isNaN(v)) return;
      var x = parseRef(ref).x; (colsV[x] = colsV[x] || []).push([ref, v]);
    });
    [].forEach.call(hero.querySelectorAll('.ccv'), function (el) { el.dataset.keep = ''; });
    Object.keys(colsV).forEach(function (x) {
      var list = colsV[x]; if (list.length < 2) return;
      var max = Math.max.apply(null, list.map(function (p) { return Math.abs(p[1]); })) || 1;
      list.forEach(function (p) {
        var el = hero.querySelector('.ccv[data-r="' + p[0] + '"]'); if (!el) return;
        el.dataset.keep = '1'; el.classList.add('bar'); el.classList.toggle('neg', p[1] < 0);
        el.style.setProperty('--bw', Math.max(4, Math.round(Math.abs(p[1]) / max * 100)) + '%');
      });
    });
    [].forEach.call(hero.querySelectorAll('.ccv.bar'), function (el) { if (!el.dataset.keep) { el.classList.remove('bar', 'neg'); el.style.removeProperty('--bw'); } });
  }
  function paintCells(changed) {
    Object.keys(cells).forEach(function (ref) {
      var p = parseRef(ref), el = hero.querySelector('.ccv[data-r="' + ref + '"]'), o = show(ref);
      if (!o.t) { if (el) el.remove(); if (!cells[ref]) delete cells[ref]; return; }
      if (!el) { el = document.createElement('div'); el.className = 'ccv'; el.setAttribute('data-r', ref); el.setAttribute('aria-hidden', 'true'); el.style.left = p.x * W + 'px'; el.style.top = p.y * H + 'px'; hero.insertBefore(el, c); }
      el.className = 'ccv' + (o.k ? ' ' + o.k : '') + (el.classList.contains('bar') ? ' bar' : '') + (el.classList.contains('neg') ? ' neg' : ''); el.textContent = o.t;
      if (ref === changed) { void el.offsetWidth; el.classList.add('pop'); }
    });
  }
  function close(commit, dx, dy) {
    if (!ed) return; var ref = cur, v = ed.value.trim(), x = +ed.dataset.x, y = +ed.dataset.y;
    ed.remove(); fx.remove(); ed = fx = null; cur = null;
    if (commit && v !== (cells[ref] || '')) snap(); if (commit) { if (v) cells[ref] = v; else delete cells[ref]; var el = hero.querySelector('.ccv[data-r="' + ref + '"]'); if (!v && el) el.remove(); paint(ref); }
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
      else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); close(true, 0, e.key === 'ArrowDown' ? 1 : -1); }
      else if ((e.key === 'ArrowRight' && ed.selectionStart === ed.value.length) || (e.key === 'ArrowLeft' && ed.selectionStart === 0 && ed.selectionEnd === 0)) { e.preventDefault(); close(true, e.key === 'ArrowRight' ? 1 : -1, 0); }
      e.stopPropagation(); // keeps site-wide typing secrets quiet while you type here
    });
    ed.addEventListener('blur', function () { setTimeout(function () { if (ed && document.activeElement !== ed) close(true); }, 0); });
    hero.appendChild(fx); hero.appendChild(ed); ed.focus(); if (window.__ccHandleHide) window.__ccHandleHide();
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

  // ---- Fill handle: drag the corner square of a filled cell to copy or continue it ----
  st.textContent += '#ccHandle{position:absolute;z-index:4;width:11px;height:11px;margin:-6px 0 0 -6px;background:#ffd84d;border:2px solid #0f5135;box-sizing:border-box;cursor:crosshair;display:none;touch-action:none}' +
    '#ccRange{position:absolute;z-index:2;border:2px dashed #ffd84d;box-sizing:border-box;pointer-events:none;display:none}';
  var hd = document.createElement('div'); hd.id = 'ccHandle'; hd.title = 'Drag to fill'; hero.appendChild(hd);
  var rg = document.createElement('div'); rg.id = 'ccRange'; hero.appendChild(rg);
  var src = null, drag = null;
  window.__ccHandleHide = function () { hd.style.display = 'none'; };
  window.__ccHover = function (cx, cy) {
    if (drag || ed) return;
    var ref = name(cx, cy);
    if (cells[ref]) { src = { x: cx, y: cy }; hd.style.left = (cx + 1) * W + 'px'; hd.style.top = (cy + 1) * H + 'px'; hd.style.display = 'block'; }
    else hd.style.display = 'none';
  };
  var MON = ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'], MONL = ['january','february','march','april','may','june','july','august','september','october','november','december'];
  var DAY = ['mon','tue','wed','thu','fri','sat','sun'], DAYL = ['monday','tuesday','wednesday','thursday','friday','saturday','sunday'];
  function caseLike(w, t) { return t === t.toUpperCase() ? w.toUpperCase() : t[0] === t[0].toUpperCase() ? w[0].toUpperCase() + w.slice(1) : w; }
  function shiftRefs(f, dx, dy) { return f.replace(/(\$?)([A-Za-z]+)(\$?)(\d+)/g, function (m, d1, c, d2, r) { if (/^(SUM|AVERAGE|AVG|MIN|MAX)$/i.test(c)) return m; var p = parseRef(c.toUpperCase() + r); if (!p) return m; var x = d1 ? p.x : p.x + dx, y = d2 ? p.y : p.y + dy; if (x < 0 || y < 0) return '#REF'; return d1 + col(x) + d2 + (y + 1); }); }
  function nextVal(raw, prev, k, dx, dy) {
    if (raw[0] === '=') return '=' + shiftRefs(raw.slice(1), dx * k, dy * k);
    var t = raw.trim(), lo = t.toLowerCase(), i;
    if ((i = MONL.indexOf(lo)) > -1) return caseLike(MONL[(i + k) % 12], t);
    if ((i = MON.indexOf(lo)) > -1) return caseLike(MON[(i + k) % 12], t);
    if ((i = DAYL.indexOf(lo)) > -1) return caseLike(DAYL[(i + k) % 7], t);
    if ((i = DAY.indexOf(lo)) > -1) return caseLike(DAY[(i + k) % 7], t);
    var m = /^(.*?)(\d+)$/.exec(t);
    if (m && isNaN(num(t))) return m[1] + (+m[2] + k); // Week 1 > Week 2, Q1 > Q2
    var a = num(t);
    if (!isNaN(a) && prev != null && !isNaN(num(prev))) { // two numbers in a row: keep the step going
      var v = a + (a - num(prev)) * k, money = /\$/.test(t), pc = /%$/.test(t);
      v = Math.round(v * 1e6) / 1e6;
      return pc ? (v * 100).toFixed(0) + '%' : money ? '$' + v : String(v);
    }
    return t; // one plain number or word: copy it, like Excel
  }
  function cellAt(e) { var r = hero.getBoundingClientRect(); return { x: Math.floor((e.clientX - r.left) / W), y: Math.floor((e.clientY - r.top) / H) }; }
  hd.addEventListener('pointerdown', function (e) {
    if (!src) return; e.preventDefault(); e.stopPropagation();
    hd.setPointerCapture(e.pointerId); drag = { from: src, to: src };
    rg.style.display = 'block'; place(); c.style.opacity = '0';
  });
  function place() {
    var a = drag.from, b = drag.to, x0 = Math.min(a.x, b.x), y0 = Math.min(a.y, b.y), x1 = Math.max(a.x, b.x), y1 = Math.max(a.y, b.y);
    rg.style.left = x0 * W + 'px'; rg.style.top = y0 * H + 'px'; rg.style.width = (x1 - x0 + 1) * W + 'px'; rg.style.height = (y1 - y0 + 1) * H + 'px';
    hd.style.left = (b.x + 1) * W + 'px'; hd.style.top = (b.y + 1) * H + 'px';
  }
  hd.addEventListener('pointermove', function (e) {
    if (!drag) return; var p = cellAt(e), a = drag.from, hr = hero.getBoundingClientRect();
    var maxX = Math.floor(hr.width / W) - 1, maxY = Math.floor(hr.height / H) - 1;
    // fill runs in one direction only, like Excel: whichever way you pulled further
    if (Math.abs(p.x - a.x) > Math.abs(p.y - a.y)) p.y = a.y; else p.x = a.x;
    p.x = Math.max(0, Math.min(maxX, p.x)); p.y = Math.max(0, Math.min(maxY, p.y));
    drag.to = p; place();
  });
  function endDrag() {
    if (!drag) return; var a = drag.from, b = drag.to; drag = null; rg.style.display = 'none'; c.style.opacity = '';
    var dx = Math.sign(b.x - a.x), dy = Math.sign(b.y - a.y), n = Math.max(Math.abs(b.x - a.x), Math.abs(b.y - a.y));
    if (!n) return;
    var raw = cells[name(a.x, a.y)], prev = cells[name(a.x - dx, a.y - dy)];
    if (prev && prev[0] === '=') prev = null;
    snap();
    for (var k = 1; k <= n; k++) cells[name(a.x + dx * k, a.y + dy * k)] = nextVal(raw, prev, k, dx, dy);
    paint();
    for (k = 1; k <= n; k++) { var el = hero.querySelector('.ccv[data-r="' + name(a.x + dx * k, a.y + dy * k) + '"]'); if (el) { el.style.animationDelay = (k * 40) + 'ms'; el.classList.remove('pop'); void el.offsetWidth; el.classList.add('pop'); } }
    src = b; hinted = true;
  }
  // Ctrl+Z / Cmd+Z undoes the last change in the grid (while you're not typing somewhere else).
  var ut = 0;
  document.addEventListener('keydown', function (e) {
    if (!(e.ctrlKey || e.metaKey) || e.shiftKey || e.altKey || (e.key || '').toLowerCase() !== 'z' || ed || !hist.length) return;
    var a = document.activeElement; if (a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName) || (a && a.isContentEditable)) return;
    var r = hero.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return;
    e.preventDefault();
    cells = JSON.parse(hist.pop());
    [].forEach.call(hero.querySelectorAll('.ccv'), function (el) { if (!cells[el.dataset.r]) el.remove(); });
    paint();
    var u = document.getElementById('ccUndo'); if (!u) { u = document.createElement('div'); u.id = 'ccUndo'; u.setAttribute('aria-live', 'polite'); hero.appendChild(u); }
    var es = /^es/.test(document.documentElement.lang || ''); u.textContent = es ? 'Deshecho' : 'Undone';
    var b = stat.style.display === 'flex' ? stat : null; u.style.left = (b ? b.offsetLeft : 8) + 'px'; u.style.top = (b ? b.offsetTop + b.offsetHeight + 6 : 8) + 'px';
    u.classList.add('on'); clearTimeout(ut); ut = setTimeout(function () { u.classList.remove('on'); }, 900);
  });
  hd.addEventListener('pointerup', endDrag); hd.addEventListener('pointercancel', endDrag);
  hero.addEventListener('pointerleave', function () { if (!drag) hd.style.display = 'none'; });
})();
