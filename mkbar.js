/* Cuccio & Co. market bar: slim live ticker across the very top of every page.
   Quotes: TradingView ticker tape widget (no-cost embed, keeps their required credit link).
   Add to a page with: <script src="/mkbar.js?v=1" defer></script> (next to consent.js). */
(function () {
  if (window.self !== window.top) return;            // never inside embeds/iframes
  if (document.getElementById('mkbar')) return;
  var es = /^es/.test(document.documentElement.lang || '') || /^\/es\//.test(location.pathname);
  var css = document.createElement('style');
  css.textContent =
    '#mkbar{display:flex;align-items:center;background:#0a2a1c;border-bottom:2px solid #c8102e;height:46px;overflow:hidden;position:relative;z-index:6}' +
    '#mkbar .tradingview-widget-container{flex:1;min-width:0;height:46px}' +
    '#mkbar .mkc{flex:none;display:flex;align-items:center;height:46px;padding:0 10px;font:600 10px/1 system-ui,sans-serif;color:#9fc2b0;text-decoration:none;border-left:1px solid rgba(255,255,255,.12)}' +
    '@media (max-width:600px){#mkbar .mkc{display:none}}' +
    '@media print{#mkbar{display:none}}';
  document.head.appendChild(css);

  var bar = document.createElement('div');
  bar.id = 'mkbar';
  bar.setAttribute('role', 'region');
  bar.setAttribute('aria-label', es ? 'Mercados en vivo' : 'Live markets');
  bar.innerHTML =
    '<div class="tradingview-widget-container"><div class="tradingview-widget-container__widget"></div></div>' +
    '<a class="mkc" href="https://www.tradingview.com/" rel="noopener nofollow" target="_blank">' +
    (es ? 'Datos: TradingView' : 'Data: TradingView') + '</a>';
  document.body.insertBefore(bar, document.body.firstChild);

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
      { proName: 'FOREXCOM:NSXUSD', title: 'Nasdaq' },
      { proName: 'TVC:USOIL', title: es ? 'Petróleo' : 'Crude Oil' },
      { proName: 'TVC:GOLD', title: es ? 'Oro' : 'Gold' },
      { proName: 'FX_IDC:EURUSD', title: 'EUR/USD' },
      { proName: 'BITSTAMP:BTCUSD', title: 'Bitcoin' }
    ]
  });
  bar.querySelector('.tradingview-widget-container').appendChild(s);
})();
