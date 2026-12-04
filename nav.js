/* Cuccio & Co. grouped menu: turns Services, Tools, Learn and Companies into dropdowns. */
(function () {
  var M = {
    "/services": { en: "Services", es: "Servicios", groups: [
      { en: "Bookkeeping", es: "Contabilidad", links: [["/services", "Monthly Bookkeeping", "Contabilidad Mensual"], ["/cleanup", "Clean Up Your Books", "Ponga sus Libros al Día"], ["/business-setup", "Business Setup", "Abra su Negocio"], ["/payroll", "Payroll", "Nómina"], ["/start", "Get Started", "Empiece Aquí"]] },
      { en: "Grow", es: "Crezca", links: [["/advisory", "Advisory", "Consultoría"], ["/capital", "Capital & Loans", "Capital y Préstamos"], ["/real-estate", "Real Estate", "Bienes Raíces"]] },
      { en: "Design", es: "Diseño", links: [["/websites", "Websites", "Sitios Web"], ["/google-listing", "Google Listing", "Perfil de Google"], ["/translation", "Translation", "Traducción"]] }] },
    "/tools": { en: "Tools", es: "Herramientas", groups: [
      { en: "Calculators", es: "Calculadoras", links: [["/pricing-calculator", "Pricing Calculator", "Calculadora de Precios"], ["/margin-calculator", "Margin & Markup", "Margen y Recargo"], ["/loan-calculator", "Loan Calculator", "Calculadora de Préstamos"], ["/tax-calculator", "Tax Set-Aside", "Apartado para Impuestos"], ["/nj-minimum-wage-calculator", "2027 NJ Minimum Wage", "Salario Mínimo NJ 2027"], ["/nj-employee-cost-calculator", "True Cost of an Employee", "Costo Real de un Empleado"], ["/break-even-calculator", "Break-Even Calculator", "Punto de Equilibrio"]] },
      { en: "Paperwork", es: "Papeleo", links: [["/invoice-maker", "Free Invoice Maker", "Facturas Gratis"], ["/get-paid", "Payment Reminders", "Recordatorios de Pago"], ["/1099-checker", "1099 Checker", "Revisor de 1099"], ["/w9-request", "W-9 Request Message", "Mensaje para Pedir el W-9"], ["/year-end-checklist", "Year-End Checklist", "Lista de Fin de Año"], ["/tax-dates-2027", "2027 Tax Dates", "Fechas de Impuestos 2027"]] },
      { en: "Markets", es: "Mercados", links: [["/live", "Live Now", "En Vivo"], ["/stock-market-tracker", "Live Stock Market Tracker", "Bolsa en Vivo"], ["/market-recap", "Daily Market Recap", "Resumen Diario del Mercado"], ["/nj-business-news", "NJ Business News", "Noticias de Negocios NJ"], ["/markets", "Markets Today", "Mercados Hoy"], ["/ai-powered-trading", "AI & Trading", "IA y Trading"]] },
      { en: "Shop", es: "Tienda", links: [["/templates", "Excel Templates", "Plantillas de Excel"], ["/tools", "All Free Tools", "Todas las Herramientas Gratis"]] }] },
    "/learn": { en: "Learn", es: "Aprenda", groups: [
      { en: "Guides", es: "Guías", links: [["/tips", "All Guides", "Todas las Guías"], ["/1099-nec-guide-2026", "1099-NEC for 2026", "1099-NEC para 2026"], ["/new-jersey-sales-tax-basics", "NJ Sales Tax Basics", "Impuesto de Ventas de NJ"], ["/how-to-price-a-job", "How to Price a Job", "Cómo Poner Precio"]] },
      { en: "Media", es: "Medios", links: [["/blog", "Blog", "Blog"], ["/videos", "Videos", "Videos"], ["/money-quiz", "Money Quiz", "Quiz de Dinero"], ["/dictionary", "Money Dictionary", "Diccionario"]] }] },
    "/companies": { en: "Companies", es: "Empresas", groups: [
      { en: "The Cuccio & Co. Group", es: "El Grupo Cuccio & Co.", links: [["/services", "Cuccio Books", "Cuccio Books"], ["/advisory", "Cuccio Advisory", "Cuccio Advisory"], ["/capital", "Cuccio Capital", "Cuccio Capital"]] },
      { en: " ", es: " ", links: [["/real-estate", "Cuccio Properties", "Cuccio Properties"], ["/markets", "Cuccio Markets", "Cuccio Markets"], ["/websites", "Cuccio Studio", "Cuccio Studio"], ["/templates", "Cuccio Shop", "Cuccio Shop"]] },
      { en: "All", es: "Todas", links: [["/companies", "All Companies", "Todas las Empresas"]] }] }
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
    if (learn) { var c = document.createElement("a"); c.href = "/companies"; c.textContent = "Companies"; learn.insertAdjacentElement("afterend", c); learn.insertAdjacentText("afterend", "  "); }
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
