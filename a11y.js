/* Cuccio & Co. accessibility: skip link, reading options (larger text, easy reading, high contrast, less motion), label fixes. */
(function () {
  var KEY = 'a11y';
  var T = {
    en: { skip: 'Skip to content', btn: 'Reading options', title: 'Reading options', big: 'Larger text', easy: 'Easy reading (more spacing)', hc: 'High contrast', calm: 'Less motion', reset: 'Reset', more: 'Accessibility', close: 'Close' },
    es: { skip: 'Saltar al contenido', btn: 'Opciones de lectura', title: 'Opciones de lectura', big: 'Letra más grande', easy: 'Lectura fácil (más espacio)', hc: 'Alto contraste', calm: 'Menos movimiento', reset: 'Restablecer', more: 'Accesibilidad', close: 'Cerrar' }
  };
  var OPTS = ['big', 'easy', 'hc', 'calm'];
  function lang() { return (document.documentElement.lang || 'en').slice(0, 2) === 'es' ? 'es' : 'en'; }
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  function apply(s) { OPTS.forEach(function (o) { document.documentElement.classList.toggle('a11y-' + o, !!s[o]); }); }
  apply(load());

  var css = '' +
    '.a11y-skip{position:absolute;left:8px;top:-60px;z-index:9999;background:#0d3f29;color:#fff;padding:10px 16px;border-radius:8px;font-weight:700;text-decoration:none}' +
    '.a11y-skip:focus{top:8px}' +
    ':focus-visible{outline:3px solid #ffb800!important;outline-offset:2px!important;border-radius:4px}' +
    'nav a,footer a,.bankf a,.utilbar a,.ubar a{display:inline-block;min-height:24px;line-height:24px}' +
    '#langSel{min-height:32px}' +
    '.a11y-wrap{display:inline-flex;align-items:center;margin-left:10px;position:relative}' +
    '.a11y-btn{display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:4px 12px;border-radius:8px;border:1px solid currentColor;background:transparent;color:inherit;font:inherit;font-size:14px;cursor:pointer}' +
    '.a11y-panel{position:absolute;bottom:44px;right:0;z-index:9998;width:270px;background:#fff;color:#11181c;border:1px solid #cfe3d8;border-radius:14px;box-shadow:0 18px 40px rgba(0,0,0,.25);padding:14px 16px;text-align:left}' +
    '.a11y-panel[hidden]{display:none}.a11y-panel b{display:block;font-size:16px;margin-bottom:8px}' +
    '.a11y-panel label{display:flex;gap:10px;align-items:center;padding:7px 0;font-size:15px;cursor:pointer;border-top:1px solid #e3ece7}' +
    '.a11y-panel input{width:20px;height:20px;accent-color:#14623f}' +
    '.a11y-panel .row{display:flex;justify-content:space-between;align-items:center;margin-top:10px;font-size:14px}' +
    '.a11y-panel .row a,.a11y-panel .row button{color:#14623f;font-weight:700;background:none;border:0;font:inherit;cursor:pointer;text-decoration:underline;min-height:24px}' +
    'html.a11y-big{font-size:118%}html.a11y-big body{font-size:1.15em}html.a11y-big p,html.a11y-big li,html.a11y-big td{font-size:1.08em}' +
    'html.a11y-easy body{letter-spacing:.04em;word-spacing:.14em}html.a11y-easy p,html.a11y-easy li,html.a11y-easy td,html.a11y-easy small{line-height:1.85!important;text-align:left!important}' +
    'html.a11y-easy p{max-width:62ch}html.a11y-easy em,html.a11y-easy i{font-style:normal}html.a11y-easy .hand,html.a11y-easy .kick{font-family:inherit!important;transform:none!important}' +
    'html.a11y-hc body{background:#fff!important;color:#000!important}html.a11y-hc p,html.a11y-hc li,html.a11y-hc small,html.a11y-hc td,html.a11y-hc .hint,html.a11y-hc .lede{color:#000!important}' +
    'html.a11y-hc a{text-decoration:underline!important}html.a11y-hc .hero,html.a11y-hc .hero p,html.a11y-hc .hero li,html.a11y-hc .hero h1{color:#fff!important}html.a11y-hc .hero{background:#062a1b!important}' +
    'html.a11y-hc .hero .doodles,html.a11y-hc .studio .art{display:none}' +
    'html.a11y-calm *,html.a11y-calm *::before,html.a11y-calm *::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}' +
    '@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.001ms!important;transition-duration:.001ms!important}}';
  var st = document.createElement('style'); st.id = 'a11y-css'; st.textContent = css;
  (document.head || document.documentElement).appendChild(st);

  function ready(fn) { if (document.readyState !== 'loading') fn(); else document.addEventListener('DOMContentLoaded', fn); }
  ready(function () {
    var L = T[lang()];
    // Skip link to main content
    var target = document.querySelector('main') || document.querySelector('header.hero') || document.querySelector('h1');
    if (target) {
      if (!target.id) target.id = 'main';
      if (!target.hasAttribute('tabindex')) target.setAttribute('tabindex', '-1');
      var sk = document.createElement('a'); sk.className = 'a11y-skip'; sk.href = '#' + target.id; sk.textContent = L.skip;
      document.body.insertBefore(sk, document.body.firstChild);
    }
    // Connect labels to the field right after them, and name unlabeled fields
    document.querySelectorAll('label:not([for])').forEach(function (lb) {
      if (lb.querySelector('input,select,textarea')) return;
      var n = lb.nextElementSibling;
      if (n && /^(INPUT|SELECT|TEXTAREA)$/.test(n.tagName)) { if (!n.id) n.id = 'f' + Math.random().toString(36).slice(2, 8); lb.htmlFor = n.id; }
    });
    document.querySelectorAll('input:not([type=hidden]),select,textarea').forEach(function (i) {
      if (i.getAttribute('aria-label') || i.title || i.closest('label')) return;
      if (i.id && document.querySelector('label[for="' + i.id + '"]')) return;
      var name = i.placeholder || (i.closest('tr') && i.closest('table') && (function () { var c = i.closest('td,th'); if (!c) return ''; var idx = [].indexOf.call(c.parentNode.children, c); var h = i.closest('table').querySelector('thead th:nth-child(' + (idx + 1) + '), tr th:nth-child(' + (idx + 1) + ')'); return h ? h.textContent.trim() : ''; })()) || i.name || '';
      if (name) i.setAttribute('aria-label', name);
    });
    // Reading options button, next to the language picker
    var host = document.getElementById('langselWrap');
    var wrap = document.createElement('div'); wrap.className = 'a11y-wrap';
    wrap.innerHTML = '<button type="button" class="a11y-btn" aria-expanded="false" aria-controls="a11yPanel"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="4.5" r="2"/><path d="M4 8.5l8 1.5 8-1.5M12 10v5l-3 6M12 15l3 6"/></svg><span></span></button>' +
      '<div class="a11y-panel" id="a11yPanel" role="dialog" hidden><b></b>' + OPTS.map(function (o) { return '<label><input type="checkbox" data-o="' + o + '"><span data-l="' + o + '"></span></label>'; }).join('') +
      '<div class="row"><button type="button" data-r="1"></button><a href="/accessibility"></a></div></div>';
    if (host && host.parentNode) host.parentNode.insertBefore(wrap, host.nextSibling);
    else { wrap.style.cssText = 'position:fixed;left:14px;bottom:14px;z-index:9997;background:#fff;border-radius:10px'; document.body.appendChild(wrap); }
    var btn = wrap.querySelector('.a11y-btn'), panel = wrap.querySelector('.a11y-panel');
    function label() {
      var L = T[lang()];
      btn.querySelector('span').textContent = L.btn; panel.querySelector('b').textContent = L.title;
      OPTS.forEach(function (o) { panel.querySelector('[data-l="' + o + '"]').textContent = L[o]; });
      panel.querySelector('[data-r]').textContent = L.reset; panel.querySelector('.row a').textContent = L.more;
      var sk = document.querySelector('.a11y-skip'); if (sk) sk.textContent = L.skip;
    }
    function sync() { var s = load(); panel.querySelectorAll('input').forEach(function (c) { c.checked = !!s[c.dataset.o]; }); }
    label(); sync();
    btn.addEventListener('click', function () { var open = panel.hidden; panel.hidden = !open; btn.setAttribute('aria-expanded', open); if (open) panel.querySelector('input').focus(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) { panel.hidden = true; btn.setAttribute('aria-expanded', 'false'); btn.focus(); } });
    document.addEventListener('click', function (e) { if (!wrap.contains(e.target)) { panel.hidden = true; btn.setAttribute('aria-expanded', 'false'); } });
    panel.addEventListener('change', function (e) { var s = load(); s[e.target.dataset.o] = e.target.checked; save(s); apply(s); });
    panel.querySelector('[data-r]').addEventListener('click', function () { save({}); apply({}); sync(); });
    new MutationObserver(label).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  });
})();
