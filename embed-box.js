/* Embeddable calculators: one place for the embed code (EN + ES).
   - On /embed: wires up every .wg section (preview iframe, language pick, code box, copy button).
   - On a calculator page: adds a small "Add this calculator to your site" box before the templates box.
   The code is an iframe of /embed/<slug> plus a plain credit link to the full calculator page.
   A copy sends GA4 event "embed_code_copy" (calculator, lang, place); consent.js decides what GA may store. */
(function () {
  var B = "https://cuccioandco.com/";
  // slug: [full EN page, Spanish page, height, EN name, ES name]
  var C = {
    "mortgage": ["mortgage-calculator", "es/calculadora-de-hipoteca", 765, "Mortgage calculator", "Calculadora de hipoteca"],
    "budget": ["budget-calculator", "es/calculadora-de-presupuesto", 660, "Budget calculator", "Calculadora de presupuesto"],
    "debt-payoff": ["debt-payoff-calculator", "es/calculadora-para-pagar-deudas", 600, "Debt payoff calculator", "Calculadora para pagar deudas"],
    "compound-interest": ["compound-interest-calculator", "es/calculadora-de-interes-compuesto", 685, "Compound interest calculator", "Calculadora de interés compuesto"],
    "tax-set-aside": ["tax-calculator", "es/calculadora-de-impuestos-trabajador-independiente", 610, "Tax set-aside calculator", "Calculadora de impuestos"],
    "break-even": ["break-even-calculator", "es/calculadora-punto-de-equilibrio", 815, "Break-even calculator", "Calculadora de punto de equilibrio"],
    "networth": ["net-worth-calculator", "es/calculadora-de-patrimonio-neto", 640, "Net worth calculator", "Calculadora de patrimonio neto"],
    "gifts": ["holiday-gift-budget-calculator", "es/calculadora-de-presupuesto-de-regalos", 775, "Holiday gift budget calculator", "Calculadora de presupuesto de regalos"],
    "retirement": ["retirement-calculator", "es/calculadora-de-jubilacion", 625, "Retirement calculator", "Calculadora de jubilación"],
    "paycheck": ["2027-paycheck-calculator", "es/calculadora-de-sueldo-neto-2027", 695, "2027 paycheck calculator", "Calculadora de sueldo neto 2027"],
    "pricing": ["pricing-calculator", "es/calculadora-de-precios", 800, "Pricing calculator", "Calculadora de precios"]
  };
  var amp = function (t) { return t.replace(/&/g, "&amp;").replace(/"/g, "&quot;"); };
  function code(slug, l) {
    var c = C[slug], es = l === "es", name = es ? c[4] : c[3];
    return '<iframe src="' + B + "embed/" + slug + (es ? "?lang=es" : "") + '" title="' + amp(name) + (es ? ' de' : ' by') + ' Cuccio &amp; Co." width="100%" height="' + c[2] +
      '" style="max-width:600px;border:0" loading="lazy"></iframe>\n<p style="font-size:13px;margin:4px 0 0">' + name + (es ? " de " : " by ") +
      '<a href="' + B + (es ? c[1] : c[0]) + '">Cuccio &amp; Co.</a></p>';
  }
  var isEs = function () { return document.documentElement.lang === "es"; };
  function copy(btn, ta, slug, l, place) {
    var done = function (ok) {
      var es = isEs();
      btn.textContent = ok ? (es ? "¡Copiado!" : "Copied!") : (es ? "Seleccione y copie" : "Select and copy");
      btn.classList.toggle("ok", ok);
      if (!ok) { ta.focus(); ta.select(); }
      setTimeout(function () { btn.textContent = es ? "Copiar código" : "Copy code"; btn.classList.remove("ok"); }, 2000);
      if (ok && window.gtag) window.gtag("event", "embed_code_copy", { calculator: slug, lang: l, place: place, page_path: location.pathname });
    };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(ta.value).then(function () { done(true); }, function () { fallback(); });
    else fallback();
    function fallback() { var ok = false; try { ta.focus(); ta.select(); ok = document.execCommand("copy"); } catch (e) {} done(ok); }
  }
  window.CCEmbed = { code: code, list: C };

  // /embed page
  var ws = document.querySelectorAll(".wg[id]");
  if (ws.length) {
    ws.forEach(function (w) {
      var slug = w.id, sel = w.querySelector(".ls"), ta = w.querySelector("textarea"), fr = w.querySelector("iframe"), btn = w.querySelector(".cp");
      if (!C[slug]) return;
      var upd = function () {
        ta.value = code(slug, sel.value);
        var src = "/embed/" + slug + (sel.value === "es" ? "?lang=es" : "");
        if (fr.getAttribute("src") !== src) fr.setAttribute("src", src);
        fr.height = C[slug][2];
      };
      sel.addEventListener("change", upd);
      w._set = function (l) { sel.value = l; upd(); };
      btn.addEventListener("click", function () { copy(btn, ta, slug, sel.value, "embed_page"); });
    });
    var sync = function () { var l = isEs() ? "es" : "en"; ws.forEach(function (w) { if (w._set) w._set(l); }); };
    sync();
    new MutationObserver(sync).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
    return;
  }

  // Calculator page
  var path = location.pathname.replace(/^\//, "").replace(/\.html$/, "").replace(/\/$/, ""), slug = null;
  Object.keys(C).forEach(function (k) { if (C[k][0] === path || C[k][1] === path) slug = k; });
  var main = document.querySelector("main");
  if (!slug || !main || document.querySelector(".embx")) return;
  var css = document.createElement("style");
  css.textContent = ".embx{border:1px solid var(--rule,#e8ddcc);border-radius:14px;padding:4px 18px;margin:28px 0}" +
    ".embx summary{cursor:pointer;font-weight:700;padding:10px 0;color:var(--green,#14623f)}" +
    ".embx p{margin:0 0 10px;font-size:15px;color:var(--soft,#4a5a55)}" +
    ".embx textarea{display:block;width:100%;height:104px;font:12.5px/1.45 ui-monospace,Menlo,Consolas,monospace;padding:10px 12px;border:1.5px solid var(--rule,#e8ddcc);border-radius:10px;background:var(--green2,#edf5ee);color:var(--ink,#11181c);resize:vertical}" +
    ".embx .row{display:flex;align-items:center;gap:8px 16px;flex-wrap:wrap;margin:10px 0 14px;font-size:15px}" +
    ".embx button{background:#0d3f29;color:#fff;border:0;border-radius:999px;padding:9px 18px;font:inherit;font-weight:700;font-size:15px;cursor:pointer}.embx button:hover,.embx button.ok{background:#14623f}" +
    "@media print{.embx{display:none}}";
  document.head.appendChild(css);
  var d = document.createElement("details");
  d.className = "embx";
  d.innerHTML = '<summary></summary><p></p><textarea readonly aria-label="Embed code"></textarea><div class="row"><button type="button"></button><a href="/embed"></a></div>';
  var box = main.querySelector(":scope > .box");
  if (box) main.insertBefore(d, box); else main.appendChild(d);
  var ta = d.querySelector("textarea"), btn = d.querySelector("button");
  var T = {
    en: ["Add this calculator to your site", "Paste this code into any web page. It fits phones, sidebars and articles, in English or Spanish.", "Copy code", "More calculators to embed →"],
    es: ["Ponga esta calculadora en su sitio", "Pegue este código en cualquier página web. Cabe en teléfonos, barras laterales y artículos, en inglés o español.", "Copiar código", "Más calculadoras para su sitio →"]
  };
  var fill = function () {
    var l = isEs() ? "es" : "en", t = T[l];
    d.querySelector("summary").textContent = t[0]; d.querySelector("p").textContent = t[1];
    btn.textContent = t[2]; d.querySelector("a").textContent = t[3];
    ta.value = code(slug, l);
  };
  fill();
  new MutationObserver(fill).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  d.addEventListener("toggle", function () { if (d.open && window.gtag) window.gtag("event", "embed_box_open", { calculator: slug, page_path: location.pathname }); });
  btn.addEventListener("click", function () { copy(btn, ta, slug, isEs() ? "es" : "en", "calculator_page"); });
})();
