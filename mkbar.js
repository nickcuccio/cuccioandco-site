/* Cuccio & Co. market bar: slim live ticker across the very top of every page.
   Quotes: TradingView ticker tape widget (no-cost embed, keeps their required credit link).
   Add to a page with: <script src="/mkbar.js?v=1" defer></script> (next to consent.js).
   Dec 12, 2026: market light at the left (NYSE open/closed, time left or next open). Holidays + early closes from economic-calendar.html, through 2027.
   Round 8: type "bull" or "bear" for a little run across the bar. */
(function () {
  if (window.self !== window.top) return;            // never inside embeds/iframes
  if (document.getElementById('mkbar')) return;
  var es = /^es/.test(document.documentElement.lang || '') || /^\/es\//.test(location.pathname);
  var css = document.createElement('style');
  css.textContent =
    '#mkbar{display:flex;align-items:center;background:#0a2a1c;border-bottom:2px solid #c8102e;height:46px;overflow:hidden;position:relative;z-index:6}' +
    '#mkbar .tradingview-widget-container{flex:1;min-width:0;height:46px}' +
    '#mkbar .mkc{flex:none;display:flex;align-items:center;height:46px;padding:0 10px;font:600 10px/1 system-ui,sans-serif;color:#9fc2b0;text-decoration:none;border-left:1px solid rgba(255,255,255,.12)}' +
    '#mkbar .mkl{flex:none;display:flex;align-items:center;gap:7px;height:46px;padding:0 12px 0 14px;font:700 12px/1 system-ui,sans-serif;color:#e8f2ec;white-space:nowrap;border-right:1px solid rgba(255,255,255,.12)}' +
    '#mkbar .mkl i{width:8px;height:8px;border-radius:50%;background:#7d8f86;flex:none}' +
    '#mkbar .mkl.on i{background:#2fd47a;box-shadow:0 0 0 0 rgba(47,212,122,.6);animation:mkP 2s infinite}' +
    '#mkbar .mkl small{font-weight:500;color:#9fc2b0;font-size:11px}' +
    '@keyframes mkP{70%{box-shadow:0 0 0 7px rgba(47,212,122,0)}100%{box-shadow:0 0 0 0 rgba(47,212,122,0)}}' +
    '@media (prefers-reduced-motion:reduce){#mkbar .mkl.on i{animation:none}}' +
    '@media (max-width:600px){#mkbar .mkc{display:none}#mkbar .mkl small{display:none}#mkbar .mkl{padding:0 10px}}' +
    '@media print{#mkbar{display:none}}';
  document.head.appendChild(css);

  var bar = document.createElement('div');
  bar.id = 'mkbar';
  bar.setAttribute('role', 'region');
  bar.setAttribute('aria-label', es ? 'Mercados en vivo' : 'Live markets');
  bar.innerHTML =
    '<div class="mkl" role="status"><i></i><span></span><small></small></div>' +
    '<div class="tradingview-widget-container"><div class="tradingview-widget-container__widget"></div></div>' +
    '<a class="mkc" href="https://www.tradingview.com/" rel="noopener nofollow" target="_blank">' +
    (es ? 'Datos: TradingView' : 'Data: TradingView') + '</a>';
  document.body.insertBefore(bar, document.body.firstChild);

  // Market light: NYSE regular hours 9:30 a.m. to 4:00 p.m. ET, weekdays, minus holidays.
  var HOL = ['2026-12-25','2027-01-01','2027-01-18','2027-02-15','2027-03-26','2027-05-31','2027-06-18','2027-07-05','2027-09-06','2027-11-25','2027-12-24'];
  var EARLY = ['2026-12-24','2027-11-26']; // 1:00 p.m. ET close
  var DAYS = es ? ['dom','lun','mar','mié','jue','vie','sáb'] : ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
  function ny(d) {
    var o = {}; new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23', weekday: 'short' })
      .formatToParts(d).forEach(function (p) { o[p.type] = p.value; });
    return { ymd: o.year + '-' + o.month + '-' + o.day, min: (+o.hour) * 60 + (+o.minute), wd: ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(o.weekday) };
  }
  function trading(t) { return t.wd > 0 && t.wd < 6 && HOL.indexOf(t.ymd) < 0; }
  function closeMin(t) { return EARLY.indexOf(t.ymd) >= 0 ? 780 : 960; }
  function left(m) { var h = Math.floor(m / 60), r = m % 60; return (h ? h + 'h ' : '') + r + 'm'; }
  function paint() {
    var el = bar.querySelector('.mkl'); if (!el) return;
    var now = new Date(), t = ny(now), open = trading(t) && t.min >= 570 && t.min < closeMin(t);
    var main, sub;
    if (open) {
      main = es ? 'Mercado abierto' : 'Market open';
      sub = es ? 'cierra en ' + left(closeMin(t) - t.min) : left(closeMin(t) - t.min) + ' left';
    } else {
      main = es ? 'Mercado cerrado' : 'Market closed';
      var n = 0, d = new Date(now), nt = t;
      if (!(trading(t) && t.min < 570)) { do { d = new Date(d.getTime() + 864e5); nt = ny(d); n++; } while (!trading(nt) && n < 10); }
      var when = (nt.ymd === t.ymd) ? (es ? 'hoy' : 'today') : (n === 1 ? (es ? 'mañana' : 'tomorrow') : DAYS[nt.wd]);
      sub = es ? 'abre ' + when + ' 9:30 a.m.' : 'opens ' + when + ' 9:30 AM';
    }
    el.classList.toggle('on', open);
    el.querySelector('span').textContent = main;
    el.querySelector('small').textContent = sub;
    el.title = main + ', ' + sub + ' (ET)';
  }
  paint(); setInterval(paint, 30000);

  // Secret: type "bull" or "bear" anywhere (outside a text box) and one runs across the bar.
  var css2 = document.createElement('style');
  css2.textContent = '#mkbar .mkrun{position:absolute;top:50%;left:-60px;font-size:30px;line-height:1;z-index:3;pointer-events:none;animation:mkRun 2.6s linear forwards}' +
    '#mkbar .mkrun.bear{left:auto;right:-60px;animation-name:mkRunL}' +
    '@keyframes mkRun{0%{transform:translate(0,-50%)}100%{transform:translate(calc(100vw + 120px),-50%)}}' +
    '@keyframes mkRunL{0%{transform:translate(0,-50%) scaleX(1)}100%{transform:translate(calc(-100vw - 120px),-50%)}}' +
    '#mkbar.mk-bull{box-shadow:inset 0 -46px 0 rgba(47,212,122,.18);transition:box-shadow .3s}#mkbar.mk-bear{box-shadow:inset 0 -46px 0 rgba(200,16,46,.28);transition:box-shadow .3s}' +
    '#mkbar .mksay{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font:800 14px/1 system-ui,sans-serif;color:#fff;background:#0a2a1c;padding:6px 12px;border-radius:999px;z-index:4;pointer-events:none;animation:mkSay 2.6s ease forwards}' +
    '@keyframes mkSay{0%{opacity:0}12%,80%{opacity:1}100%{opacity:0}}';
  document.head.appendChild(css2);
  var typed = '';
  document.addEventListener('keydown', function (e) {
    var t = e.target; if (t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable)) return;
    typed = (typed + (e.key || '')).toLowerCase().slice(-4);
    if (typed !== 'bull' && typed !== 'bear') return;
    var bull = typed === 'bull'; typed = '';
    if (bar.querySelector('.mkrun')) return;
    var a = document.createElement('span'); a.className = 'mkrun' + (bull ? '' : ' bear'); a.setAttribute('aria-hidden', 'true'); a.textContent = bull ? '🐂' : '🐻';
    var say = document.createElement('span'); say.className = 'mksay'; say.setAttribute('role', 'status');
    say.textContent = bull ? (es ? 'Mercado alcista' : 'Bull market') : (es ? 'Mercado bajista' : 'Bear market');
    if (!bull) a.style.transform = 'translate(0,-50%)';
    bar.appendChild(a); bar.appendChild(say); bar.classList.add(bull ? 'mk-bull' : 'mk-bear');
    if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) a.style.display = 'none';
    setTimeout(function () { a.remove(); say.remove(); bar.classList.remove('mk-bull', 'mk-bear'); }, 2700);
  });

  var s = document.createElement('script');
  s.src = 'https://s3.tradingview.com/external-embedding/embed-widget-ticker-tape.js';
  s.async = true;
  s.text = JSON.stringify({
    colorTheme: 'dark', isTransparent: true, locale: es ? 'es' : 'en',
    showSymbolLogo: false, displayMode: 'adaptive',
    largeChartUrl: 'https://cuccioandco.com/stock-market-tracker',
    symbols: [
      { proName: 'FOREXCOM:DJI', title: 'Dow' },
      { proName: 'FOREXCOM:SPXUSD', title: 'S&P 500' },
      { proName: 'FOREXCOM:NSXUSD', title: 'Nasdaq 100' },
      { proName: 'TVC:USOIL', title: es ? 'Petróleo' : 'Crude Oil' },
      { proName: 'TVC:GOLD', title: es ? 'Oro' : 'Gold' },
      { proName: 'FX_IDC:EURUSD', title: 'EUR/USD' },
      { proName: 'BITSTAMP:BTCUSD', title: 'Bitcoin' }
    ]
  });
  bar.querySelector('.tradingview-widget-container').appendChild(s);
})();
