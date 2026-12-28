/* Cuccio & Co. grouped menu: turns Services, Tools, Learn and Companies into dropdowns. */
(function () {
  var M = {
    "/services": { en: "Shop", es: "Tienda", groups: [
      { en: "Excel Templates", es: "Plantillas de Excel", links: [["/templates", "All Templates", "Todas las Plantillas"], ["/excel-for-beginners", "New to Excel? Start Here", "¿Nuevo en Excel? Empiece Aquí"], ["https://cuccio.gumroad.com/l/money-kit", "Business Money Kit · $29", "Kit de Dinero · $29"], ["https://cuccio.gumroad.com/l/2027-money-pack", "2027 Money Pack · $59", "Paquete de Dinero 2027 · $59"], ["https://cuccio.gumroad.com/l/year-end-kit", "Close Out Your Year Kit · $19", "Kit de Cierre de Año · $19"]] },
      { en: "Single Trackers", es: "Hojas Sueltas", links: [["https://cuccio.gumroad.com/l/cash-log", "Daily Cash & Sales Log · $9", "Registro Diario de Caja · $9"], ["https://cuccio.gumroad.com/l/mileage-log", "Mileage Log · $9", "Registro de Millas · $9"], ["https://cuccio.gumroad.com/l/tax-tracker", "Tax Set-Aside Tracker · $7", "Apartado para Impuestos · $7"], ["https://cuccio.gumroad.com/l/contractor-job-costing", "Job & Project Costing · $9", "Costos por Trabajo · $9"], ["https://cuccio.gumroad.com/l/free-planner", "12-Month Cash-Flow Planner", "Planificador de Flujo de Caja"]] }] },
    "/tools": { en: "Tools", es: "Herramientas", groups: [
      { en: "Calculators", es: "Calculadoras", links: [["/pricing-calculator", "Pricing Calculator", "Calculadora de Precios"], ["/margin-calculator", "Margin & Markup", "Margen y Recargo"], ["/mortgage-calculator", "Mortgage Calculator", "Calculadora de Hipoteca"], ["/rent-vs-buy-north-jersey", "Rent vs. Buy (North Jersey)", "¿Alquilar o Comprar? (Norte de NJ)"], ["/debt-payoff-calculator", "Debt Payoff", "Pagar Deudas"], ["/compound-interest-calculator", "Compound Interest", "Interés Compuesto"], ["/budget-calculator", "50/30/20 Budget", "Presupuesto 50/30/20"], ["/2027-paycheck-calculator", "2027 Paycheck Calculator", "Sueldo Neto 2027"], ["/retirement-calculator", "Retirement Calculator", "Calculadora de Jubilación"], ["/holiday-gift-budget-calculator", "Holiday Gift Budget", "Presupuesto de Regalos"], ["/net-worth-calculator", "Net Worth Tracker", "Patrimonio Neto"], ["/cost-of-doing-business-calculator", "Cost of Doing Business", "Costo de Hacer Negocio"], ["/loan-calculator", "Loan Calculator", "Calculadora de Préstamos"], ["/tax-calculator", "Tax Set-Aside", "Apartado para Impuestos"], ["/mileage-calculator", "Mileage Deduction", "Deducción por Millas"], ["/nj-minimum-wage-calculator", "2027 NJ Minimum Wage", "Salario Mínimo NJ 2027"], ["/nj-employee-cost-calculator", "True Cost of an Employee", "Costo Real de un Empleado"], ["/break-even-calculator", "Break-Even Calculator", "Punto de Equilibrio"]] },
      { en: "Paperwork", es: "Papeleo", links: [["/invoice-maker", "Invoice Maker", "Facturas"], ["/get-paid", "Payment Reminders", "Recordatorios de Pago"], ["/1099-checker", "1099 Checker", "Revisor de 1099"], ["/w9-request", "W-9 Request Message", "Mensaje para Pedir el W-9"], ["/year-end-checklist", "Year-End Checklist", "Lista de Fin de Año"], ["/tax-dates-2027", "2027 Tax Dates", "Fechas de Impuestos 2027"]] },
      { en: "Markets", es: "Mercados", links: [["/north-jersey-money", "North Jersey Money", "Dinero en el Norte de NJ"], ["/watch", "Watch Live", "Véanos en Vivo"], ["/live", "Live Now", "En Vivo"], ["/morning-brief", "The Morning Brief", "El Informe de la Mañana"], ["/stock-market-tracker", "Live Stock Market Tracker", "Bolsa en Vivo"], ["/market-recap", "Daily Market Recap", "Resumen Diario del Mercado"], ["/market-week", "Week in the Markets", "La Semana en los Mercados"], ["/fed-tracker", "Fed Rate Tracker", "Rastreador de la Fed"], ["/inflation-tracker", "Inflation Tracker", "Rastreador de Inflación"], ["/grocery-prices", "What Things Cost", "Lo Que Cuestan las Cosas"], ["/nj-gas-prices", "NJ Gas Prices", "Gasolina en NJ"], ["/nj-business-news", "NJ Business News", "Noticias de Negocios NJ"], ["/markets", "Markets Today", "Mercados Hoy"], ["/ai-powered-trading", "AI & Trading", "IA y Trading"]] },
      { en: "Shop", es: "Tienda", links: [["/custom-spreadsheet", "Custom Spreadsheets", "Hojas a la Medida"], ["/templates", "Excel Templates", "Plantillas de Excel"], ["/tools", "All Tools", "Todas las Herramientas"]] }] },
    "/learn": { en: "Learn", es: "Aprenda", groups: [
      { en: "Guides", es: "Guías", links: [["/tips", "All Guides", "Todas las Guías"], ["/1099-nec-guide-2026", "1099-NEC for 2026", "1099-NEC para 2026"], ["/new-jersey-sales-tax-basics", "NJ Sales Tax Basics", "Impuesto de Ventas de NJ"], ["/how-to-price-a-job", "How to Price a Job", "Cómo Poner Precio"]] },
      { en: "Media", es: "Medios", links: [["/blog", "Blog", "Blog"], ["/videos", "Videos", "Videos"], ["/ask-nick", "Ask Nick", "Pregúntele a Nick"], ["/how-we-check-our-numbers", "How We Check Our Numbers", "Cómo Revisamos los Números"], ["/money-quiz", "Money Quiz", "Quiz de Dinero"], ["/dictionary", "Money Dictionary", "Diccionario"]] }] },
    "/companies": { en: "What We Do", es: "Lo Que Hacemos", groups: [
      { en: "Cuccio & Co.", es: "Cuccio & Co.", links: [["/custom-spreadsheet", "Custom Spreadsheets", "Hojas a la Medida"], ["/templates", "Excel Templates", "Plantillas de Excel"], ["/tools", "Calculators & Tools", "Calculadoras y Herramientas"], ["/tips", "Money Guides", "Guías de Dinero"], ["/dictionary", "Money Dictionary", "Diccionario"]] },
      { en: "News", es: "Noticias", links: [["/live", "Live Now", "En Vivo"], ["/morning-brief", "The Morning Brief", "El Informe de la Mañana"], ["/es/noticias", "Noticias en Español", "Noticias en Español"], ["/market-recap", "Daily Market Recap", "Resumen Diario del Mercado"], ["/market-week", "Week in the Markets", "La Semana en los Mercados"], ["/nj-business-news", "NJ Business News", "Noticias de Negocios NJ"], ["/videos", "Videos", "Videos"]] }] }
  };
  var css = ".ddw{position:relative;display:inline-block}" +
    ".ddb{font:inherit;color:inherit;background:none;border:0;cursor:pointer;padding:6px 4px;font-weight:inherit}" +
    ".ddb:after{content:'';display:inline-block;width:6px;height:6px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);margin:0 0 3px 7px}" +
    ".ddm{display:none;position:absolute;left:0;top:100%;z-index:60;background:#fff;color:#14231c;border:1px solid #d9e6de;border-radius:14px;box-shadow:0 14px 40px rgba(13,63,41,.16);padding:16px 18px;min-width:560px;gap:6px 26px;grid-template-columns:repeat(2,minmax(200px,1fr));text-align:left}" +
    ".ddw.open .ddm{display:grid}" +
    ".ddm h4{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:6px 0 4px;font-weight:800;min-height:1em}" +
    ".ddm a{display:block;padding:5px 0;color:#0d3f29!important;text-decoration:none;font-weight:600;font-size:15px;white-space:nowrap}" +
    ".ddm a:hover,.ddm a:focus-visible{text-decoration:underline}" +
    "@media(max-width:760px){.ddb{font-size:15px;padding:4px 2px}.ddb:after{margin-left:5px}.ddm{position:fixed;left:8px;right:8px;top:64px;min-width:0;grid-template-columns:1fr 1fr;max-height:75vh;overflow:auto}}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  var nav = document.querySelector("nav"); if (!nav) return;
  var hasCompanies = !!nav.querySelector('a[href="/companies"]');
  if (!hasCompanies) {
    var learn = nav.querySelector('a[href="/learn"]');
    if (learn) { var c = document.createElement("a"); c.href = "/companies"; c.textContent = "What We Do"; learn.insertAdjacentElement("afterend", c); learn.insertAdjacentText("afterend", "  "); }
  }
  var L = function () { return document.documentElement.lang === "es" ? "es" : "en"; };
  var built = [];
  Object.keys(M).forEach(function (href) {
    var a = nav.querySelector('a[href="' + href + '"]'); if (!a) return;
    var d = M[href], w = document.createElement("span"); w.className = "ddw";
    var b = document.createElement("button"); b.type = "button"; b.className = "ddb"; b.setAttribute("aria-expanded", "false");
    var menu = document.createElement("div"); menu.className = "ddm"; menu.id = "dd" + href.slice(1);
    b.setAttribute("aria-controls", menu.id);
    w.appendChild(b); w.appendChild(menu);
    var keep = a.getAttribute("data-t") || a.getAttribute("data-k");
    a.replaceWith(w);
    function fill() {
      var l = L(); b.textContent = d[l];
      menu.innerHTML = "";
      d.groups.forEach(function (g) {
        var col = document.createElement("div"); var h = document.createElement("h4"); h.textContent = g[l]; col.appendChild(h);
        g.links.forEach(function (x) { var k = document.createElement("a"); k.href = x[0]; k.textContent = l === "es" ? x[2] : x[1]; col.appendChild(k); });
        menu.appendChild(col);
      });
    }
    fill(); built.push(fill);
    function close() { w.classList.remove("open"); b.setAttribute("aria-expanded", "false"); }
    function openIt() { document.querySelectorAll(".ddw.open").forEach(function (o) { if (o !== w) { o.classList.remove("open"); o.querySelector(".ddb").setAttribute("aria-expanded", "false"); } }); w.classList.add("open"); b.setAttribute("aria-expanded", "true"); menu.style.left = ""; menu.style.right = ""; if (window.innerWidth > 760) { var r = menu.getBoundingClientRect(); if (r.right > window.innerWidth - 8) { menu.style.left = "auto"; menu.style.right = "0"; } } }
    var hov = false;
    b.addEventListener("click", function (e) { e.stopPropagation(); if (w.classList.contains("open") && !hov) close(); else openIt(); hov = false; });
    menu.addEventListener("click", function (e) { e.stopPropagation(); });
    if (window.matchMedia("(hover:hover)").matches) {
      var t; w.addEventListener("mouseenter", function () { clearTimeout(t); if (!w.classList.contains("open")) hov = true; openIt(); });
      w.addEventListener("mouseleave", function () { hov = false; t = setTimeout(close, 180); });
    }
    w.addEventListener("keydown", function (e) { if (e.key === "Escape") { close(); b.focus(); } });
    w.addEventListener("focusout", function (e) { if (!w.contains(e.relatedTarget)) close(); });
  });
  document.addEventListener("click", function () { document.querySelectorAll(".ddw.open").forEach(function (o) { o.classList.remove("open"); o.querySelector(".ddb").setAttribute("aria-expanded", "false"); }); });
  new MutationObserver(function () { built.forEach(function (f) { f(); }); }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
})();

/* Cuccio & Co. site search: a button in the menu opens a bilingual search over /search-index.json. */
(function () {
  var nav = document.querySelector("nav"); if (!nav || document.getElementById("ccs-btn")) return;
  var ES = function () { return (document.documentElement.lang || "").slice(0, 2) === "es"; };
  var T = { en: { b: "Search", ph: "Search tools, guides and services", none: "No matches. Try another word, or ask our assistant below.", hint: "Try: taxes, payroll, invoice, loan, 1099", ask: "Ask our assistant", askS: "Get an answer in seconds" },
            es: { b: "Buscar", ph: "Busque herramientas, guías y servicios", none: "Nada encontrado. Pruebe otra palabra, o pregunte a nuestro asistente abajo.", hint: "Pruebe: impuestos, nómina, factura, préstamo, 1099", ask: "Pregunte a nuestro asistente", askS: "Respuesta en segundos" } };
  var css = "#ccs-btn{font:inherit;background:none;border:0;cursor:pointer;padding:6px 6px;color:inherit;display:inline-flex;align-items:center;vertical-align:middle}" +
    "#ccs-btn svg{width:19px;height:19px}" +
    "#ccs{position:fixed;inset:0;z-index:200;background:rgba(13,63,41,.45);display:none;align-items:flex-start;justify-content:center;padding:70px 12px 12px}" +
    "#ccs.on{display:flex}" +
    "#ccs .bx{background:#fffaf3;width:100%;max-width:620px;border-radius:18px;box-shadow:0 20px 60px rgba(0,0,0,.25);overflow:hidden;color:#14231c}" +
    "#ccs input{width:100%;box-sizing:border-box;border:0;border-bottom:2px solid #14623f;padding:18px 20px;font:inherit;font-size:19px;background:#fff;color:#14231c;outline:none}" +
    "#ccs ul{list-style:none;margin:0;padding:6px 0;max-height:60vh;overflow:auto}" +
    "#ccs li a{display:block;padding:11px 20px;text-decoration:none;color:#14231c}" +
    "#ccs li a b{display:block;color:#0d3f29;font-size:16px}#ccs li a span{font-size:13px;color:#5b6b62}" +
    "#ccs li a:hover,#ccs li a.sel{background:#edf5ee}" +
    "#ccs .msg{padding:14px 20px;color:#5b6b62;font-size:14px}" +
    "#ccs li a.ccs-ask{border-top:1px solid #e4ede8}#ccs li a.ccs-ask b{color:#c8102e}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  var btn = document.createElement("button"); btn.id = "ccs-btn"; btn.type = "button";
  btn.innerHTML = "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2.2' stroke-linecap='round'><circle cx='11' cy='11' r='7'/><path d='M20 20l-4-4'/></svg>";
  var navUl = nav.querySelector("ul");
  if (navUl) { var li = document.createElement("li"); li.appendChild(btn); var before = navUl.querySelector(".navcta") || navUl.querySelector("#lang") && navUl.querySelector("#lang").closest("li"); if (before) navUl.insertBefore(li, before); else navUl.appendChild(li); }
  else { var holder = nav.querySelector(".wrap") || nav; var last = holder.lastElementChild; if (last && last.tagName !== "A" && holder === nav.querySelector(".wrap")) last.appendChild(btn); else holder.appendChild(btn); }
  var ov = document.createElement("div"); ov.id = "ccs"; ov.setAttribute("role", "dialog"); ov.setAttribute("aria-modal", "true");
  ov.innerHTML = "<div class='bx'><input type='search' autocomplete='off' spellcheck='false'><div class='msg'></div><ul></ul></div>";
  document.body.appendChild(ov);
  var inp = ov.querySelector("input"), ul = ov.querySelector("ul"), msg = ov.querySelector(".msg"), idx = null, sel = 0, hits = [];
  function lab() { var l = ES() ? "es" : "en"; btn.setAttribute("aria-label", T[l].b); btn.title = T[l].b; inp.placeholder = T[l].ph; inp.setAttribute("aria-label", T[l].b); }
  lab(); new MutationObserver(function () { lab(); if (ov.classList.contains("on")) run(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  var norm = function (s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9$ ]+/g, " "); };
  function load(cb) { if (idx) return cb(); fetch("/search-index.json").then(function (r) { return r.json(); }).then(function (d) { idx = d.map(function (e) { e.T = norm(e.t + " " + e.te); e.D = norm(e.d + " " + e.de + " " + e.k + " " + e.u.replace(/[-\/]/g, " ")); return e; }); cb(); }).catch(function () {}); }
  function run() {
    var l = ES() ? "es" : "en", q = norm(inp.value).split(" ").filter(function (w) { return w.length > 1 || /\d/.test(w); });
    ul.innerHTML = ""; sel = 0;
    if (!q.length) { msg.textContent = T[l].hint; hits = []; return; }
    hits = idx.map(function (e) {
      var sc = 0, all = true;
      q.forEach(function (w) { var a = 0; if (e.T.indexOf(w) > -1) a = 5; else if (e.D.indexOf(w) > -1) a = 2; else if (w.length > 4 && (e.T + " " + e.D).indexOf(w.slice(0, w.length - 1)) > -1) a = 1; if (!a) all = false; sc += a; });
      return { e: e, s: all ? sc + 3 : sc, all: all };
    });
    var anyAll = hits.some(function (h) { return h.all; });
    hits = hits.filter(function (h) { return h.s > 0 && (!anyAll || h.all); }).sort(function (a, b) { return b.s - a.s; }).slice(0, 8);
    msg.textContent = hits.length ? "" : T[l].none; msg.style.display = hits.length ? "none" : "block";
    hits.forEach(function (h, i) {
      var e = h.e, li = document.createElement("li"), a = document.createElement("a"), b = document.createElement("b"), s = document.createElement("span");
      a.href = e.u + (l === "es" ? "?lang=es" : ""); b.textContent = l === "es" && e.te ? e.te : e.t; var dd = l === "es" && e.de ? e.de : e.d; s.textContent = dd.length > 110 ? dd.slice(0, 110).replace(/\s+\S*$/, "") + "…" : dd;
      a.appendChild(b); a.appendChild(s); if (i === 0) a.className = "sel"; li.appendChild(a); ul.appendChild(li);
    });
    if (window.CCAssistant) {
      var li2 = document.createElement("li"), a2 = document.createElement("a"), b2 = document.createElement("b"), s2 = document.createElement("span"), qq = inp.value.trim();
      a2.href = "#ask"; a2.className = "ccs-ask" + (hits.length ? "" : " sel"); b2.textContent = T[l].ask + ": \u201c" + qq.slice(0, 60) + "\u201d"; s2.textContent = T[l].askS;
      a2.appendChild(b2); a2.appendChild(s2); a2.addEventListener("click", function (ev) { ev.preventDefault(); ev.stopPropagation(); askAI(); });
      li2.appendChild(a2); ul.appendChild(li2);
    }
  }
  function askAI() { var q = inp.value.trim(); if (!q || !window.CCAssistant) return; ov.classList.remove("on"); window.CCAssistant.ask(q); }
  function mark() { [].forEach.call(ul.querySelectorAll("a"), function (a, i) { a.classList.toggle("sel", i === sel); if (i === sel) a.scrollIntoView({ block: "nearest" }); }); }
  function open() { ov.classList.add("on"); inp.value = ""; msg.style.display = "block"; msg.textContent = T[ES() ? "es" : "en"].hint; ul.innerHTML = ""; load(function () {}); setTimeout(function () { inp.focus(); }, 30); }
  function close() { ov.classList.remove("on"); btn.focus(); }
  btn.addEventListener("click", function (e) { e.stopPropagation(); open(); });
  ov.addEventListener("click", function (e) { if (e.target === ov) close(); });
  inp.addEventListener("input", function () { load(run); });
  inp.addEventListener("keydown", function (e) {
    var n = ul.querySelectorAll("a").length;
    if (e.key === "Escape") close();
    else if (e.key === "ArrowDown" && n) { e.preventDefault(); sel = (sel + 1) % n; mark(); }
    else if (e.key === "ArrowUp" && n) { e.preventDefault(); sel = (sel - 1 + n) % n; mark(); }
    else if (e.key === "Enter" && n) { e.preventDefault(); var t = ul.querySelectorAll("a")[sel]; if (t.className.indexOf("ccs-ask") > -1) askAI(); else location.href = t.href; }
  });
  document.addEventListener("keydown", function (e) { if (e.key === "/" && !/input|textarea|select/i.test((document.activeElement || {}).tagName || "") && !ov.classList.contains("on")) { e.preventDefault(); open(); } });
})();

/* Cuccio & Co. assistant (chat), opened from the Contact button. */
(function () {
  function go() { if (document.getElementById("ccA-loader")) return; var s = document.createElement("script"); s.id = "ccA-loader"; s.src = "/assistant.js?v=4"; s.defer = true; document.body.appendChild(s); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();

/* Feedback tab on every page (the /feedback page shows the form inline instead). */
(function () {
  function go() { if (document.querySelector('script[src*="feedback.js"]')) return; var s = document.createElement("script"); s.src = "/feedback.js?v=1"; s.defer = true; document.body.appendChild(s); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();
