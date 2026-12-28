/* Cuccio & Co. cookie consent + Google Analytics 4 (Consent Mode v2).
   - EEA, UK and Switzerland: analytics off until the visitor accepts.
   - Everywhere else: analytics on, the visitor can decline at any time.
   - Global Privacy Control (browser "do not sell or share") is always honored as Only Necessary.
   - No ads cookies, ever. Choice is kept in localStorage "cc-consent".
   - Reopen the banner with any element that has [data-cookie-settings] or window.ccCookieSettings(). */
(function () {
  "use strict";
  if (window.__ccConsent) return; window.__ccConsent = 1;
  var GA = "G-97C2L36150", KEY = "cc-consent";
  var EU = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE","IS","LI","NO","GB","CH"];
  var path = location.pathname;
  /* Calculators embedded on other sites stay untracked. */
  var skip = /^\/embed\//.test(path);

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;
  var off = { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" };
  function d(o, extra) { var r = {}; for (var k in off) r[k] = off[k]; for (k in o) r[k] = o[k]; for (k in extra || {}) r[k] = extra[k]; return r; }
  var gpc = navigator.globalPrivacyControl === true;
  gtag("consent", "default", d({ analytics_storage: "denied" }, { region: EU, wait_for_update: 500 }));
  gtag("consent", "default", d({ analytics_storage: gpc ? "denied" : "granted" }));

  var saved = null; try { saved = localStorage.getItem(KEY); } catch (e) {}
  if (saved === "granted" || saved === "denied") gtag("consent", "update", d({ analytics_storage: saved }));

  if (!skip) {
    /* Send only the page path (plus campaign tags), never query strings like sign-in links. */
    var q = new URLSearchParams(location.search), keep = new URLSearchParams();
    q.forEach(function (v, k) { if (/^utm_|^lang$/.test(k)) keep.set(k, v); });
    var loc = location.origin + path + (keep.toString() ? "?" + keep.toString() : "");
    gtag("js", new Date());
    gtag("config", GA, { page_location: loc, page_referrer: document.referrer ? document.referrer.split("?")[0] : "", allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA;
    document.head.appendChild(s);
  }

  var T = {
    en: { msg: "We use cookies to see which pages help people most. No ads, no selling.", yes: "Accept", no: "Only Necessary", more: "Cookie Policy", url: "/cookies", set: "Cookie settings", label: "Cookie choice", priv: "Privacy", ck: "Cookies" },
    es: { msg: "Usamos cookies para ver qué páginas ayudan más. Sin anuncios, sin vender datos.", yes: "Aceptar", no: "Solo Necesarias", more: "Política de Cookies", url: "/cookies?lang=es", set: "Configurar cookies", label: "Preferencia de cookies", priv: "Privacidad", ck: "Cookies" }
  };
  function lang() { return (document.documentElement.lang || "en").slice(0, 2) === "es" ? "es" : "en"; }

  var box;
  function css() {
    if (document.getElementById("ccck-css")) return;
    var st = document.createElement("style"); st.id = "ccck-css";
    st.textContent =
      "#ccck{position:fixed;z-index:9995;left:50%;bottom:18px;transform:translateX(-50%);width:min(620px,calc(100vw - 360px));min-width:420px;background:#0a2f1f;color:#e8efeb;border-radius:18px;padding:12px 14px 12px 18px;display:flex;align-items:center;gap:14px;font:14px/1.45 'Public Sans',system-ui,sans-serif;box-shadow:0 10px 30px rgba(10,47,31,.3)}" +
      "#ccck p{margin:0;flex:1}#ccck a{color:#e8efeb;text-decoration:underline;text-underline-offset:2px;white-space:nowrap}" +
      "#ccck .b{display:flex;gap:8px;flex:none}#ccck .b button{min-width:150px}" +
      "#ccck button{font:600 14px 'Public Sans',system-ui,sans-serif;border-radius:999px;padding:9px 16px;min-height:40px;cursor:pointer;border:1px solid #cfe3d8}" +
      "#ccck .y{background:#fff;border-color:#fff;color:#0d3f29}#ccck .n{background:transparent;color:#e8efeb}" +
      "#ccck button:focus-visible,#ccck a:focus-visible{outline:2px solid #fff;outline-offset:2px}" +
      "@media (max-width:1100px) and (min-width:641px){#ccck{bottom:84px;width:min(620px,calc(100vw - 48px));min-width:0}}" +
      /* Phone: slim bar at the top, away from the thumb zone and the Contact and reading-options buttons. */
      "@media (max-width:640px){#ccck{top:0;bottom:auto;left:0;right:0;transform:none;width:auto;min-width:0;border-radius:0 0 16px 16px;padding:10px 12px;gap:10px;font-size:13px;flex-wrap:wrap}#ccck p{flex:1 1 100%}#ccck .b{flex:1 1 100%}#ccck .b button{flex:1 1 0;min-width:0;min-height:38px;padding:7px 10px;font-size:13px}}" +
      "@media (prefers-reduced-motion:no-preference){#ccck{animation:ccckIn .25s ease-out}}@keyframes ccckIn{from{opacity:0}to{opacity:1}}" +
      ".ccck-line{font-size:13px;margin:10px 0 0;opacity:.9}.ccck-line a{color:inherit}.ccck-set{background:none;border:0;padding:0;font:inherit;color:inherit;cursor:pointer;text-decoration:underline}";
    document.head.appendChild(st);
  }
  function render() {
    if (!box) return;
    var t = T[lang()];
    box.setAttribute("aria-label", t.label);
    box.innerHTML = '<p>' + t.msg + ' <a href="' + t.url + '">' + t.more + '</a></p><div class="b"><button type="button" class="n">' + t.no + '</button><button type="button" class="y">' + t.yes + '</button></div>';
    box.querySelector(".y").onclick = function () { choose("granted"); };
    box.querySelector(".n").onclick = function () { choose("denied"); };
  }
  function show() {
    css();
    if (box) { box.querySelector(".y").focus(); return; }
    box = document.createElement("div"); box.id = "ccck"; box.setAttribute("role", "region");
    render(); document.body.appendChild(box);
  }
  function hide() { if (box) { box.remove(); box = null; } }
  function choose(v) {
    try { localStorage.setItem(KEY, v); } catch (e) {}
    gtag("consent", "update", d({ analytics_storage: v }));
    if (v === "denied") clearGa();
    hide();
  }
  function clearGa() {
    var host = location.hostname.replace(/^www\./, "");
    document.cookie.split(";").forEach(function (c) {
      var n = c.split("=")[0].trim();
      if (/^_ga/.test(n)) ["", ";domain=." + host, ";domain=" + host].forEach(function (dm) { document.cookie = n + "=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/" + dm; });
    });
  }
  window.ccCookieSettings = function () { show(); };

  function footerLink() {
    var f = document.querySelector("footer"); if (!f || f.querySelector(".ccck-line")) return;
    var t = T[lang()], p = document.createElement("p"); p.className = "ccck-line";
    p.innerHTML = '<a href="/privacy">' + t.priv + '</a> · <a href="' + t.url + '">' + t.ck + '</a> · <button type="button" class="ccck-set" data-cookie-settings>' + t.set + '</button>';
    var w = f.querySelector(".wrap") || f; var lg = w.querySelector(".langsel");
    if (lg) w.insertBefore(p, lg); else w.appendChild(p);
  }
  function ready() {
    css(); footerLink();
    document.addEventListener("click", function (e) {
      var t = e.target.closest && e.target.closest("[data-cookie-settings]");
      if (t) { e.preventDefault(); show(); }
    });
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href]");
      if (!a || skip || !window.gtag) return;
      var u; try { u = new URL(a.href, location.href); } catch (err) { return; }
      var host = u.hostname.toLowerCase(), merchant = "";
      if (host === "gumroad.com" || /\.gumroad\.com$/.test(host)) merchant = "gumroad";
      else if (host === "etsy.com" || /\.etsy\.com$/.test(host)) merchant = "etsy";
      if (merchant) {
        var match = merchant === "gumroad" ? u.pathname.match(/^\/l\/([a-zA-Z0-9_-]+)\/?$/) : u.pathname.match(/^\/listing\/(\d+)(?:\/|$)/);
        var params = { merchant: merchant, page_path: path, lang: lang() };
        if (match) params.product_slug = match[1];
        gtag("event", "store_outbound_click", params);
      }
    });
    if (!skip && saved !== "granted" && saved !== "denied" && !gpc) show();
    new MutationObserver(function () { render(); var l = document.querySelector(".ccck-line"); if (l) { l.remove(); footerLink(); } })
      .observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", ready); else ready();
})();
