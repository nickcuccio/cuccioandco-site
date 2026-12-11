/* My Watchlist on the stock tracker: save your own tickers on this device, see live quotes, and open any of them in the live chart. */
(function () {
  var box = document.getElementById("watch");
  if (!box) return;
  var KEY = "cc-watchlist";
  var TV = "https://s3.tradingview.com/external-embedding/";
  var T = {
    en: { h: "My Watchlist", p: "Add the stocks you follow. Your list stays on this device, so it's here the next time you visit.", ph: "Ticker, like AAPL or NYSE:KO", add: "Add", chart: "Chart", rm: "Remove", bad: "Type a ticker like AAPL, or EXCHANGE:TICKER like NYSE:KO.", full: "Your watchlist holds up to 20 tickers.", imp: "Bring Your List", imp2: "Export your watchlist or portfolio as a file from any of these, then add it here.", drop: "Drop the file here", up: "Choose the File", got: "Added {n} from your file.", skip: "Skipped {k}: not a stock we can show.", none: "No tickers found in that file. Try the file your app exports from its portfolio or watchlist.", priv: "The file is read on this device and never sent to us.", empty: "Your watchlist is empty. Add a ticker above, or start with a few:", start: "Start With These" },
    es: { h: "Mi Lista de Seguimiento", p: "Agregue las acciones que sigue. Su lista se guarda en este dispositivo y la verá la próxima vez que entre.", ph: "Símbolo, como AAPL o NYSE:KO", add: "Agregar", chart: "Gráfica", rm: "Quitar", bad: "Escriba un símbolo como AAPL, o BOLSA:SÍMBOLO como NYSE:KO.", full: "Su lista guarda hasta 20 símbolos.", imp: "Traiga Su Lista", imp2: "Exporte su lista o portafolio como archivo desde cualquiera de estas apps y agréguelo aquí.", drop: "Suelte el archivo aquí", up: "Elegir el Archivo", got: "Se agregaron {n} de su archivo.", skip: "Se omitieron {k}: no son acciones que podamos mostrar.", none: "No encontramos símbolos en ese archivo. Pruebe el archivo que exporta su app desde su portafolio o lista.", priv: "El archivo se lee en este dispositivo y nunca nos llega.", empty: "Su lista está vacía. Agregue un símbolo arriba, o empiece con estos:", start: "Empezar con Estos" }
  };
  var APPS = ["Yahoo Finance", "Robinhood", "Fidelity", "Schwab", "Vanguard", "E*TRADE", "TradingView"];
  var STARTER = ["NASDAQ:AAPL", "NASDAQ:MSFT", "NYSE:JPM", "NYSE:KO"];
  function es() { return (document.documentElement.lang || "").slice(0, 2) === "es"; }
  function get() { try { var a = JSON.parse(localStorage.getItem(KEY) || "[]"); return Array.isArray(a) ? a.filter(ok).slice(0, 20) : []; } catch (e) { return []; } }
  function put(a) { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {} }
  function ok(s) { return typeof s === "string" && /^([A-Z]{2,12}:)?[A-Z0-9][A-Z0-9.\-!]{0,14}$/.test(s); }
  function widget(el, file, cfg) {
    el.innerHTML = "";
    var c = document.createElement("div"); c.className = "tradingview-widget-container"; c.style.height = "100%";
    var w = document.createElement("div"); w.className = "tradingview-widget-container__widget"; w.style.height = "100%";
    var s = document.createElement("script"); s.type = "text/javascript"; s.async = true; s.src = TV + file; s.text = JSON.stringify(cfg);
    c.appendChild(w); c.appendChild(s); el.appendChild(c);
  }
  var msg = "", lastQuotes = "", impN = 0, impSkip = "";
  // Yahoo Finance (and most brokers) export a CSV with a "Symbol" column; a plain list of tickers works too.
  function toTV(raw) {
    var v = String(raw || "").trim().replace(/^"|"$/g, "").toUpperCase();
    if (!v || /^[\d.,\-$%]+$/.test(v)) return null;
    if (/^[A-Z]{2,12}:/.test(v)) return ok(v) ? v : "";
    var m = v.match(/^([A-Z0-9]{1,6})-USD$/); if (m) return "COINBASE:" + m[1] + "USD";
    if (/^[A-Z]{1,5}-[A-Z]$/.test(v)) v = v.replace("-", ".");
    return /^[\^=]|\.[A-Z]{1,3}$|=/.test(v) && !/^[A-Z]{1,5}\.[A-Z]$/.test(v) ? "" : (ok(v) ? v : "");
  }
  function parse(text) {
    var rows = String(text).split(/\r?\n/).map(function (r) { return r.split(/[,;\t]/); }).filter(function (r) { return r.join("").trim(); });
    if (!rows.length) return [];
    var col = -1;
    rows[0].forEach(function (h, i) { if (col < 0 && /^"?\s*(symbol|ticker|instrument|s[ií]mbolo)\s*"?$/i.test(h)) col = i; });
    if (col >= 0) return rows.slice(1).map(function (r) { return r[col]; });
    // no header (TradingView watchlist .txt, or a plain list): every cell that looks like a ticker
    var out = [];
    rows.forEach(function (r) { r.forEach(function (c) { c = String(c).trim().replace(/^"|"$/g, ""); if (/^[A-Za-z0-9^=.:\-!]{1,24}$/.test(c) && !/^#/.test(c)) out.push(c); }); });
    return out;
  }
  function importText(text) {
    var list = get(), skipped = [], added = 0;
    parse(text).forEach(function (raw) {
      var v = toTV(raw);
      if (v === null) return;
      if (!v) { if (skipped.indexOf(raw) < 0) skipped.push(String(raw).trim()); return; }
      if (list.indexOf(v) < 0 && list.indexOf("NASDAQ:" + v) < 0 && list.indexOf("NYSE:" + v) < 0 && list.length < 20) { list.push(v); added++; }
    });
    put(list); lastQuotes = ""; impN = added;
    impSkip = skipped.slice(0, 4).join(", ") + (skipped.length > 4 ? "…" : "");
    msg = added ? "got" : (list.length >= 20 ? "full" : "none");
    render();
    if (added && skipped.length) { var m = box.querySelector(".wl-msg"); if (m) m.textContent += " " + (es() ? T.es : T.en).skip.replace("{k}", impSkip); }
    try { if (window.gtag) window.gtag("event", "watchlist_import", { count: added, skipped: skipped.length }); } catch (e) {}
  }
  function render() {
    var t = es() ? T.es : T.en, list = get();
    box.innerHTML = '<h2>' + t.h + '</h2><p class="note" style="margin:0 0 10px">' + t.p + '</p>' +
      '<form class="wl-add"><input id="wlIn" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="28" placeholder="' + t.ph + '" aria-label="' + t.ph + '"><button type="submit">' + t.add + '</button></form>' +
      '<div class="wl-imp" id="wlDrop"><div class="wl-ih"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3M7 8l5-5 5 5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/></svg><b>' + t.imp + '</b></div><p>' + t.imp2 + '</p><ul class="wl-apps">' + APPS.map(function (a) { return '<li>' + a + '</li>'; }).join("") + '</ul><button type="button" class="wl-up">' + t.up + '</button><input type="file" id="wlFile" accept=".csv,.txt,text/csv,text/plain" hidden><small><svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg> ' + t.priv + '</small><span class="wl-dz">' + t.drop + '</span></div>' +
      '<p class="wl-msg' + (msg === "got" ? " ok" : "") + '" aria-live="polite">' + (msg ? (t[msg] || msg).replace("{n}", impN).replace("{k}", impSkip) : "") + '</p>' +
      (list.length ? '<ul class="wl-list">' + list.map(function (s) {
        return '<li><b>' + s.replace(/^[A-Z]+:/, "") + '</b><small>' + (s.indexOf(":") > 0 ? s.split(":")[0] : "") + '</small><button type="button" data-c="' + s + '">' + t.chart + '</button><button type="button" class="rm" data-r="' + s + '" aria-label="' + t.rm + " " + s + '">×</button></li>';
      }).join("") + '</ul><div class="wl-quotes" id="wlQ"></div>'
        : '<p class="wl-empty">' + t.empty + ' ' + STARTER.map(function (s) { return s.split(":")[1]; }).join(", ") + '. <button type="button" class="wl-start">' + t.start + '</button></p>');
    if (list.length) {
      var key = list.join(",") + (es() ? "es" : "en");
      var q = document.getElementById("wlQ");
      if (key !== lastQuotes || !q.firstChild) {
        lastQuotes = key;
        widget(q, "embed-widget-market-quotes.js", { width: "100%", height: "100%", symbolsGroups: [{ name: t.h, symbols: list.map(function (s) { return { name: s }; }) }], showSymbolLogo: true, isTransparent: true, colorTheme: "light", locale: es() ? "es" : "en" });
      }
    }
  }
  box.addEventListener("submit", function (e) {
    e.preventDefault();
    var inp = document.getElementById("wlIn"), v = (inp.value || "").trim().toUpperCase().replace(/\s+/g, "");
    var list = get();
    if (!ok(v)) { msg = "bad"; render(); return; }
    if (list.length >= 20) { msg = "full"; render(); return; }
    msg = "";
    if (list.indexOf(v) < 0) list.push(v);
    put(list); lastQuotes = ""; render();
    var n = document.getElementById("wlIn"); if (n) n.focus();
  });
  box.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    if (b.classList.contains("wl-up")) { var f = document.getElementById("wlFile"); if (f) f.click(); return; }
    if (b.classList.contains("wl-start")) { put(STARTER.slice()); lastQuotes = ""; render(); return; }
    if (b.dataset.r) { put(get().filter(function (s) { return s !== b.dataset.r; })); lastQuotes = ""; render(); return; }
    if (b.dataset.c) {
      var chart = document.querySelector('script[src*="advanced-chart"]');
      var holder = chart ? chart.closest(".box") : document.getElementById("wlChart");
      if (!holder) return;
      holder.style.height = "520px";
      widget(holder, "embed-widget-advanced-chart.js", { autosize: true, symbol: b.dataset.c, interval: "D", timezone: "America/New_York", theme: "light", style: "1", locale: es() ? "es" : "en", allow_symbol_change: true, hide_side_toolbar: true, withdateranges: true, calendar: false, support_host: "https://www.tradingview.com" });
      holder.id = "wlChart";
      try { holder.scrollIntoView({ behavior: "smooth", block: "center" }); } catch (x) {}
    }
  });
  box.addEventListener("change", function (e) {
    var f = e.target.files && e.target.files[0]; if (!f || e.target.id !== "wlFile") return;
    if (f.size > 2000000) { msg = "none"; render(); return; }
    var r = new FileReader(); r.onload = function () { importText(r.result); }; r.readAsText(f);
  });
  ["dragenter", "dragover"].forEach(function (ev) { box.addEventListener(ev, function (e) { var d = document.getElementById("wlDrop"); if (!d || !e.dataTransfer || [].indexOf.call(e.dataTransfer.types || [], "Files") < 0) return; e.preventDefault(); d.classList.add("on"); }); });
  box.addEventListener("dragleave", function (e) { var d = document.getElementById("wlDrop"); if (d && !d.contains(e.relatedTarget)) d.classList.remove("on"); });
  box.addEventListener("drop", function (e) {
    var d = document.getElementById("wlDrop"); if (!d || !e.dataTransfer || !e.dataTransfer.files.length) return;
    e.preventDefault(); d.classList.remove("on");
    var f = e.dataTransfer.files[0]; if (f.size > 2000000) { msg = "none"; render(); return; }
    var r = new FileReader(); r.onload = function () { importText(r.result); }; r.readAsText(f);
  });
  var css = document.createElement("style");
  css.textContent = "#watch{margin:10px 0 8px}.wl-msg.ok{color:var(--green)}.wl-imp{position:relative;margin:14px 0 4px;max-width:620px;padding:16px 18px;border:2px dashed #9cc4ad;border-radius:16px;background:#f2f8f3;color:#11181c;transition:border-color .15s,background .15s}.wl-imp.on{border-color:#14623f;background:#e3f1e7}.wl-ih{display:flex;align-items:center;gap:8px;color:#0d3f29}.wl-ih b{font-size:18px}.wl-imp p{margin:4px 0 10px;font-size:15px;color:#4a5a55}.wl-apps{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px;padding:0}.wl-apps li{font-size:13px;font-weight:700;color:#0d3f29;background:#fff;border:1px solid #cfe0d5;border-radius:999px;padding:4px 10px}.wl-up{font:inherit;font-size:16px;font-weight:800;background:#c8102e;color:#fff;border:0;border-radius:999px;padding:11px 22px;cursor:pointer;min-height:46px}.wl-up:hover{background:#a50d26}.wl-imp small{display:flex;align-items:center;gap:5px;font-size:13px;color:#4a5a55;margin-top:10px}.wl-dz{display:none;position:absolute;inset:0;border-radius:14px;align-items:center;justify-content:center;font-weight:800;font-size:18px;color:#0d3f29;background:rgba(227,241,231,.92)}.wl-imp.on .wl-dz{display:flex}@media (prefers-color-scheme:dark){.wl-imp{background:#14241c;border-color:#2e5a43;color:#e8efeb}.wl-ih{color:#bfe3cd}.wl-imp p,.wl-imp small{color:#a9bbb3}.wl-apps li{background:#0e1512;color:#bfe3cd;border-color:#25392f}.wl-dz{background:rgba(20,36,28,.95);color:#bfe3cd}.wl-msg.ok{color:#7fd1a0}}.wl-add{display:flex;gap:8px;max-width:520px}.wl-add input{flex:1;min-width:0;font:inherit;font-size:16px;padding:10px 14px;border:1.5px solid var(--rule);border-radius:12px;background:transparent;color:inherit;text-transform:uppercase}.wl-add input::placeholder{text-transform:none}.wl-add button,.wl-start{font:inherit;font-size:15px;font-weight:700;background:var(--green);color:#fff;border:0;border-radius:999px;padding:10px 20px;cursor:pointer}.wl-msg{min-height:1em;margin:6px 2px;font-size:14px;color:#c8102e}.wl-list{list-style:none;margin:0 0 12px;padding:0;display:flex;flex-wrap:wrap;gap:8px}.wl-list li{display:flex;align-items:center;gap:6px;border:1.5px solid var(--rule);border-radius:999px;padding:4px 6px 4px 14px}.wl-list small{font-size:11px;color:var(--soft)}.wl-list button{font:inherit;font-size:13px;font-weight:700;border:0;background:var(--green2);color:var(--green);border-radius:999px;padding:4px 10px;cursor:pointer}.wl-list .rm{background:none;color:var(--soft);font-size:18px;padding:0 6px;line-height:1}.wl-quotes{height:" + 420 + "px;border:1.5px solid var(--rule);border-radius:16px;overflow:hidden}.wl-empty{color:var(--soft)}";
  document.head.appendChild(css);
  render();
  new MutationObserver(function () { lastQuotes = ""; render(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
})();
