/* "What the Markets Expect": live prediction market odds (Polymarket public data) for the next Fed decision,
   the next US inflation report and a US recession. Put <div data-odds="fed,cpi,recession"></div> on a page.
   Data only: no links to trade. If the data can't load, the box removes itself. EN + ES. */
(function () {
  var spots = document.querySelectorAll("[data-odds]");
  if (!spots.length || !window.fetch) return;
  var API = "https://gamma-api.polymarket.com/events?closed=false&tag_slug=economy&limit=100&order=volume24hr&ascending=false";
  var CK = "cc-odds-v1";
  var MES = { January: "enero", February: "febrero", March: "marzo", April: "abril", May: "mayo", June: "junio", July: "julio", August: "agosto", September: "septiembre", October: "octubre", November: "noviembre", December: "diciembre" };
  var T = {
    en: { k: "Live odds", h: "What the Markets Expect", fed: "Next Fed decision ({m})", cpi: "{m} inflation, yearly", rec: "US recession by end of {y}", yes: "chance", src: "Odds from Polymarket traders, refreshed every few minutes. Not a Cuccio & Co. forecast and not advice.", upd: "Updated" },
    es: { k: "Probabilidades en vivo", h: "Lo Que Espera el Mercado", fed: "Próxima decisión de la Fed ({m})", cpi: "Inflación anual de {m}", rec: "Recesión en EE. UU. antes de fin de {y}", yes: "de probabilidad", src: "Probabilidades de quienes operan en Polymarket, actualizadas cada pocos minutos. No es un pronóstico de Cuccio & Co. ni una asesoría.", upd: "Actualizado" }
  };
  function es() { return (document.documentElement.lang || "").slice(0, 2) === "es"; }
  function fedLabel(s, e) {
    var m = /^(\d+)\+?\s*bps\s+(increase|decrease)$/i.exec(s.trim());
    if (/no change/i.test(s)) return e ? "Sin cambio" : "Hold";
    if (!m) return s;
    var pts = (+m[1] / 100).toFixed(2).replace(/0$/, ""), plus = /\+/.test(s);
    if (e) return (/increase/i.test(m[2]) ? "Subir " : "Bajar ") + pts + (plus ? " punto o más" : " punto");
    return (/increase/i.test(m[2]) ? "Raise " : "Cut ") + pts + (plus ? " point or more" : " point");
  }
  function yes(m) { try { return +JSON.parse(m.outcomePrices)[0]; } catch (x) { return NaN; } }
  function pick(evs, re) {
    var now = Date.now();
    return evs.filter(function (e) { return re.test(e.title || "") && Date.parse(e.endDate || 0) > now - 864e5; })
      .sort(function (a, b) { return Date.parse(a.endDate) - Date.parse(b.endDate); })[0];
  }
  function build(evs) {
    var out = {};
    var f = pick(evs, /^Fed Decision in \w+\??$/i);
    if (f) out.fed = { m: (/in (\w+)/i.exec(f.title) || [])[1], rows: f.markets.filter(function (m) { return !m.closed; }).map(function (m) { return [m.groupItemTitle || m.question, yes(m)]; }) };
    var c = pick(evs, /^\w+ Inflation US - Annual$/i);
    if (c) out.cpi = { m: c.title.split(" ")[0], rows: c.markets.filter(function (m) { return !m.closed; }).map(function (m) { return [m.groupItemTitle, yes(m)]; }) };
    var r = pick(evs, /^US recession by end of \d{4}\??$/i);
    if (r && r.markets[0]) out.recession = { y: (/(\d{4})/.exec(r.title) || [])[1], p: yes(r.markets[0]) };
    out.t = Date.now();
    return out;
  }
  function pct(p) { var v = p * 100; return (v < 1 ? "<1" : v > 99 ? ">99" : Math.round(v)) + "%"; }
  function card(kind, d, t, e) {
    if (kind === "recession") {
      if (!d || !isFinite(d.p)) return "";
      return '<div class="od-c"><p class="od-q">' + t.rec.replace("{y}", d.y) + '</p><p class="od-big">' + pct(d.p) + ' <span>' + t.yes + '</span></p><div class="od-bar"><i style="width:' + Math.max(2, d.p * 100) + '%"></i></div></div>';
    }
    if (!d || !d.rows || !d.rows.length) return "";
    var rows = d.rows.filter(function (x) { return isFinite(x[1]); }).sort(function (a, b) { return b[1] - a[1]; }).slice(0, 3);
    var mon = e ? (MES[d.m] || d.m) : d.m;
    var q = kind === "fed" ? t.fed.replace("{m}", mon) : t.cpi.replace("{m}", mon);
    return '<div class="od-c"><p class="od-q">' + q + '</p>' + rows.map(function (x, i) {
      var lab = kind === "fed" ? fedLabel(x[0], e) : x[0];
      return '<div class="od-r' + (i ? "" : " top") + '"><span>' + lab + '</span><b>' + pct(x[1]) + '</b><div class="od-bar"><i style="width:' + Math.max(2, x[1] * 100) + '%"></i></div></div>';
    }).join("") + '</div>';
  }
  var data = null;
  function render() {
    if (!data) return;
    var e = es(), t = e ? T.es : T.en;
    spots.forEach(function (s) {
      var html = s.getAttribute("data-odds").split(",").map(function (k) { k = k.trim(); return card(k, data[k], t, e); }).join("");
      if (!html) { s.remove(); return; }
      s.className = "odds";
      s.innerHTML = '<p class="od-k"><i></i>' + t.k + '</p><h2>' + t.h + '</h2><div class="od-g">' + html + '</div><p class="od-s">' + t.src + ' ' + t.upd + ' ' + new Date(data.t).toLocaleTimeString(e ? "es-US" : "en-US", { hour: "numeric", minute: "2-digit" }).replace(/\.$/, "") + '.</p>';
    });
  }
  var css = document.createElement("style");
  css.textContent = ".odds{margin:28px 0;padding:20px 20px 16px;border-radius:18px;background:#0d3f29;color:#fff}" +
    ".odds h2{margin:0 0 14px!important;color:#fff!important;font-size:clamp(22px,3.4vw,28px);border:0!important;padding:0!important}" +
    ".od-k{margin:0 0 4px;font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#ffb3bf;display:flex;align-items:center;gap:7px}" +
    ".od-k i{width:8px;height:8px;border-radius:50%;background:#ff4d6a;box-shadow:0 0 0 0 rgba(255,77,106,.7);animation:odp 1.8s infinite}" +
    "@keyframes odp{70%{box-shadow:0 0 0 8px rgba(255,77,106,0)}100%{box-shadow:0 0 0 0 rgba(255,77,106,0)}}" +
    ".od-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}" +
    ".od-c{background:rgba(255,255,255,.07);border-radius:14px;padding:14px 16px}" +
    ".od-q{margin:0 0 10px!important;font-weight:800;font-size:16px;color:#fff}" +
    ".od-r{display:grid;grid-template-columns:1fr auto;gap:2px 10px;margin:0 0 10px;font-size:15px;color:#d6e7dd}" +
    ".od-r b{color:#fff}.od-r.top span,.od-r.top b{color:#fff;font-weight:800}" +
    ".od-bar{grid-column:1/-1;height:7px;border-radius:999px;background:rgba(255,255,255,.12);overflow:hidden}" +
    ".od-bar i{display:block;height:100%;border-radius:999px;background:#7fd1a0}.od-r.top .od-bar i{background:#c8102e}" +
    ".od-big{margin:4px 0 10px!important;font-size:40px;font-weight:800;line-height:1;color:#fff}.od-big span{font-size:15px;font-weight:600;color:#d6e7dd}" +
    ".od-c>.od-bar i{background:#c8102e}" +
    ".od-s{margin:12px 0 0!important;font-size:13px;color:#b9d2c4}" +
    "@media (prefers-reduced-motion:reduce){.od-k i{animation:none}}@media print{.odds{display:none}}";
  document.head.appendChild(css);
  try { var c = JSON.parse(sessionStorage.getItem(CK) || "null"); if (c && Date.now() - c.t < 3e5) data = c; } catch (x) {}
  if (data) render();
  else fetch(API).then(function (r) { return r.json(); }).then(function (evs) {
    data = build(Array.isArray(evs) ? evs : []);
    try { sessionStorage.setItem(CK, JSON.stringify(data)); } catch (x) {}
    render();
  }).catch(function () { spots.forEach(function (s) { s.remove(); }); });
  new MutationObserver(render).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
})();
