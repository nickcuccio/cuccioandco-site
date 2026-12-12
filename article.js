/* Article pages: reading time and share buttons under the headline, and "Read Next" links at the end. English and Spanish.
   New article? Add one line to A below: slug, topic, English title, Spanish title (use "" when the page has only one language). */
(function () {
  var A = [
    ["market-week-2026-12-11", "markets", "A Fed Rate Hike and Stubborn Inflation Knock Stocks Down 3% for the Week", "Un Alza de Tasas de la Fed y una Inflación Persistente Tumban 3% a las Acciones en la Semana"],
    ["market-week-2026-12-04", "markets", "Stocks Finish Flat After a Friday AI Sell-Off as Hiring Stalls", "Las Acciones Terminan Planas Tras la Caída de la IA del Viernes y el Empleo se Frena"],
    ["money-brief/2026-12-11", "markets", "The Fed Decides, Then Inflation", "La Fed Decide, Luego la Inflación"],
    ["new-jersey-money-changes-2027", "money", "What Changes for Your Money in New Jersey in 2027", "Lo que Cambia en su Dinero en Nueva Jersey en 2027"],
    ["debt-snowball-vs-avalanche", "money", "Debt Snowball vs. Avalanche: Which Is Better?", "Método Bola de Nieve vs. Avalancha: ¿Cuál Es Mejor para Pagar Deudas?"],
    ["excel-for-beginners", "money", "Excel for Beginners: Use Any Template in 5 Minutes", "Excel para Principiantes: Use Cualquier Plantilla en 5 Minutos"],
    ["how-much-should-my-emergency-fund-be", "money", "How Much Should My Emergency Fund Be? Find Your Number", "¿De Cuánto Debe Ser su Fondo de Emergencia? Saque su Número"],
    ["how-much-to-save-from-each-paycheck", "money", "How Much Should I Save From Each Paycheck? Simple Math for 2027", "¿Cuánto Debo Ahorrar de Cada Cheque? Cuentas Simples para 2027"],
    ["new-year-money-reset-5-steps", "money", "New Year Money Reset: 5 Steps to Start 2027 Strong", "Reinicio de Dinero de Año Nuevo: 5 Pasos para Empezar 2027"],
    ["when-will-i-get-my-tax-refund-2027", "tax", "When Will I Get My Tax Refund in 2027? Dates and Timeline", "¿Cuándo Llega Mi Reembolso de Impuestos en 2027? Fechas y Plazos"],
    ["did-jensen-huang-resign-again", "markets", "Did Jensen Huang Resign Again? What Happened at Nvidia, Date by Date", "¿Renunció Otra Vez Jensen Huang? Lo Que Pasó en Nvidia, Fecha por Fecha"],
    ["the-math-behind-your-money", "money", "The Math Behind Your Money", "Las Matemáticas Detrás de su Dinero"],
    ["2026-year-in-money", "markets", "2026: The Year in Money", "2026: El Año en Dinero"],
    ["how-much-does-a-quinceanera-cost", "money", "How Much Does a Quinceañera Cost?", "¿Cuánto Cuesta una Quinceañera en EE. UU.?"],
    ["three-kings-day-2027", "money", "Three Kings Day 2027: Date and How Much to Spend", "Día de Reyes 2027: Fecha y Cuánto Gastar"],
    ["how-much-to-spend-on-christmas-per-person", "money", "How Much to Spend on Christmas, Per Person", "¿Cuánto Gastar en Navidad? Regalos por Persona"],
    ["how-much-does-christmas-dinner-cost-2026", "money", "How Much Does Christmas Dinner Cost in 2026?", "¿Cuánto Cuesta la Cena de Navidad en 2026?"],
    ["inflation-report-november-2026", "markets", "What Today's Inflation Report Means for Your Money", "Qué Significa el Informe de Inflación de Hoy para su Dinero"],
    ["fed-decision-december-2026", "markets", "The Fed Raised Rates to 4%–4.25%. Here's What Changes for Your Money", "La Fed Subió las Tasas a 4%–4.25%. Esto Es lo que Cambia en su Dinero"],
    ["what-a-fed-rate-hike-means-for-you", "markets", "What a Fed Rate Hike Means for You", "¿Qué Pasa Cuando la Fed Sube las Tasas de Interés?"],
    ["economic-calendar", "markets", "Economic Calendar 2027: Fed Meetings, Jobs Report, Inflation and Market Holidays", "Calendario Económico 2027: Fed, Empleo, Inflación y Feriados del Mercado"],
    ["1099-nec-guide-2026", "tax", "1099-NEC for 2026: Who Gets One, the New $2,000 Rule and the Deadline", "1099-NEC para 2026: Quién lo Recibe, la Nueva Regla de $2,000 y la Fecha Límite"],
    ["tips-before-tax-season", "tax", "5 Things to Do Before Tax Season", "5 Cosas que Hacer Antes de la Temporada de Impuestos"],
    ["year-end-checklist", "tax", "Close Out 2026: Year-End Checklist for Business Owners", "Cierre su 2026: Lista de Fin de Año para Negocios"],
    ["how-long-to-keep-business-records", "tax", "How Long Should You Keep Business Receipts and Records?", "¿Cuánto Tiempo Debe Guardar los Recibos y Registros de su Negocio?"],
    ["new-jersey-sales-tax-basics", "tax", "New Jersey Sales Tax Basics for Shops, Restaurants and Service Businesses", "Lo Básico del Impuesto de Ventas de Nueva Jersey"],
    ["cuanto-apartar-para-impuestos-nj", "tax", "", "¿Cuánto Debo Apartar para Impuestos si Trabajo por mi Cuenta en Nueva Jersey?"],
    ["como-deducir-millas-negocio", "tax", "", "Cómo Deducir las Millas de su Carro de Negocio en 2026"],
    ["employee-or-contractor-new-jersey", "people", "Employee or Independent Contractor? How to Tell in New Jersey", "¿Empleado o Contratista Independiente? Cómo Saberlo en Nueva Jersey"],
    ["how-to-pay-yourself-single-member-llc", "money", "How Do You Pay Yourself From a Single-Member LLC?", "¿Cómo se Paga a sí Mismo Desde una LLC de un Solo Dueño?"],
    ["bookkeeping-vs-accounting", "money", "Bookkeeping vs. Accounting: What's the Difference?", "Contabilidad Diaria vs. Contaduría: ¿Cuál es la Diferencia?"],
    ["what-is-a-profit-and-loss-statement", "money", "What Is a Profit and Loss Statement?", "¿Qué es un Estado de Ganancias y Pérdidas?"],
    ["where-does-100-go", "money", "Where Does $100 of Sales Go?", "¿A Dónde se Van $100 de Ventas?"],
    ["tips-separate-business-account", "money", "Why Your Business Needs Its Own Bank Account", "Por Qué su Negocio Necesita su Propia Cuenta de Banco"],
    ["how-to-track-cash-sales", "money", "How to Keep Track of Cash Sales", "Cómo Llevar el Control de las Ventas en Efectivo"],
    ["how-to-price-a-job", "money", "How to Price a Job So It Actually Makes Money", "Cómo Ponerle Precio a un Trabajo para que Deje Ganancia"]
  ];
  var NEAR = { tax: ["people", "money"], people: ["tax", "money"], money: ["tax", "markets"], markets: ["money", "tax"] };
  var slug = location.pathname.replace(/^\/+|\/+$/g, "").replace(/\.html$/, "");
  var me = null;
  A.forEach(function (a) { if (a[0] === slug) me = a; });
  var main = document.querySelector("main"), h1 = main && main.querySelector("h1");
  if (!me || !h1) return;

  var es = function () { return (document.documentElement.lang || "").slice(0, 2) === "es"; };
  var L = {
    en: { min: " min read", share: "Share", copy: "Copy Link", copied: "Link copied", email: "Email", next: "Read Next", all: "All guides →" },
    es: { min: " min de lectura", share: "Compartir", copy: "Copiar Enlace", copied: "Enlace copiado", email: "Correo", next: "Lea También", all: "Todas las guías →" }
  };
  var url = location.origin + "/" + slug;

  var css = document.createElement("style");
  css.textContent = ".artbar{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;margin:6px 0 18px;font-size:14px}@media(max-width:600px){.artbar{padding-right:40px}}" +
    ".artbar .rt{color:var(--muted,#5d6b62);margin-right:6px}" +
    ".artbar a,.artbar button{font:inherit;font-size:13px;font-weight:700;color:var(--green,#14623f);background:transparent;border:1px solid var(--rule,#cfdccf);border-radius:999px;padding:6px 12px;cursor:pointer;text-decoration:none;line-height:1.2}" +
    ".artbar a:hover,.artbar button:hover{border-color:var(--green,#14623f)}" +
    ".artbar .sh{background:var(--green,#14623f);color:#fff;border-color:var(--green,#14623f)}" +
    ".readnext{margin:34px 0 10px;padding-top:18px;border-top:2px solid var(--green,#14623f)}" +
    ".readnext h2{font-size:20px;margin:0 0 12px}" +
    ".readnext ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}" +
    ".readnext li a{display:block;padding:12px 14px;border:1px solid var(--rule,#cfdccf);border-radius:14px;text-decoration:none;color:inherit;font-weight:600;background:var(--card,#fff)}" +
    ".readnext li a:hover{border-color:var(--green,#14623f)}" +
    ".readnext li small{display:block;font-weight:400;font-size:12px;color:var(--red,#c8102e);text-transform:uppercase;letter-spacing:.04em;margin-bottom:2px}" +
    ".readnext .all{display:inline-block;margin-top:12px;font-weight:700;color:var(--green,#14623f)}" +
    "@media print{.artbar,.readnext{display:none}}";
  document.head.appendChild(css);

  var bar = document.createElement("div");
  bar.className = "artbar";
  h1.parentNode.insertBefore(bar, h1.nextSibling);
  var rn = document.createElement("section");
  rn.className = "readnext";
  main.appendChild(rn);

  var TOPIC = { en: { tax: "Taxes", people: "Hiring", money: "Money Basics", markets: "Markets" }, es: { tax: "Impuestos", people: "Contratar", money: "Finanzas Básicas", markets: "Mercados" } };

  var hasRT = /min read|min de lectura/i.test(main.textContent.slice(0, main.textContent.indexOf(h1.textContent)));
  function words() {
    var t = 0;
    Array.prototype.forEach.call(main.children, function (c) { if (c !== bar && c !== rn) t += (c.innerText || "").split(/\s+/).filter(Boolean).length; });
    return t;
  }
  function picks(lang) {
    var col = lang === "es" ? 3 : 2;
    var pool = A.filter(function (a) { return a[0] !== slug && a[col]; });
    var order = [me[1]].concat(NEAR[me[1]] || []);
    pool.sort(function (x, y) {
      var dx = order.indexOf(x[1]), dy = order.indexOf(y[1]);
      return (dx < 0 ? 9 : dx) - (dy < 0 ? 9 : dy);
    });
    // start at this page's spot so neighbouring articles don't all point to the same three
    var same = pool.filter(function (a) { return a[1] === me[1]; }), rest = pool.filter(function (a) { return a[1] !== me[1]; });
    var i = A.indexOf(me) % (same.length || 1);
    same = same.slice(i).concat(same.slice(0, i));
    return same.slice(0, 2).concat(rest.slice(0, 1), same.slice(2), rest.slice(1)).slice(0, 3);
  }
  function render() {
    var lang = es() ? "es" : "en", t = L[lang];
    var title = (h1.innerText || h1.textContent || "").trim();
    var mins = Math.max(1, Math.round(words() / 230));
    var enc = encodeURIComponent, u = url + (lang === "es" && me[2] ? "?lang=es" : "");
    bar.innerHTML = (hasRT ? "" : '<span class="rt">' + mins + t.min + "</span>") +
      (navigator.share ? '<button type="button" class="sh">' + t.share + "</button>" : "") +
      '<button type="button" class="cp">' + t.copy + "</button>" +
      '<a target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url=' + enc(u) + '">LinkedIn</a>' +
      '<a target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u=' + enc(u) + '">Facebook</a>' +
      '<a target="_blank" rel="noopener" href="https://x.com/intent/post?url=' + enc(u) + "&text=" + enc(title) + '">X</a>' +
      '<a href="mailto:?subject=' + enc(title) + "&body=" + enc(u) + '">' + t.email + "</a>";
    var sh = bar.querySelector(".sh");
    if (sh) sh.addEventListener("click", function () { navigator.share({ title: title, url: u }).catch(function () {}); });
    var cp = bar.querySelector(".cp");
    cp.addEventListener("click", function () {
      if (navigator.clipboard) navigator.clipboard.writeText(u).then(function () { cp.textContent = t.copied; setTimeout(function () { cp.textContent = t.copy; }, 1800); });
      else prompt("", u);
    });
    var items = picks(lang);
    rn.innerHTML = "<h2>" + t.next + "</h2><ul>" + items.map(function (a) {
      var href = "/" + a[0] + (lang === "es" && a[2] ? "?lang=es" : "");
      return '<li><a href="' + href + '"><small>' + TOPIC[lang][a[1]] + "</small>" + (lang === "es" ? a[3] : a[2]) + "</a></li>";
    }).join("") + '</ul><a class="all" href="/blog' + (lang === "es" ? "?lang=es" : "") + '">' + t.all + "</a>";
  }
  render();
  new MutationObserver(function () { setTimeout(render, 0); }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
})();

/* Dec 12, 2026: reading line. A thin stock line along the top of the screen climbs as you read and turns gold at the end. */
(function () {
  if (window.self !== window.top) return;
  var W = 1000, pts = [], y = 15, i;
  for (i = 0; i <= 40; i++) { y = Math.max(2, Math.min(15, 15 - i * 0.32 + (i % 3 === 1 ? 2.2 : i % 4 === 2 ? -1.4 : 0.6))); pts.push((i * W / 40).toFixed(0) + ',' + y.toFixed(1)); }
  var css = document.createElement('style');
  css.textContent = '#rdline{position:fixed;left:0;top:0;width:100%;height:20px;z-index:9000;pointer-events:none;opacity:0;transition:opacity .3s;background:rgba(255,252,246,.94);box-shadow:0 1px 0 rgba(10,42,28,.12)}#rdline.on{opacity:1}' +
    '#rdline polyline{fill:none;stroke:#1a8a57;stroke-width:2.6;stroke-linejoin:round;stroke-linecap:round;vector-effect:non-scaling-stroke;transition:stroke .4s}#rdline.done polyline{stroke:#d4a72c}' +
    '@media print{#rdline{display:none}}';
  document.head.appendChild(css);
  var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.id = 'rdline'; svg.setAttribute('viewBox', '0 0 ' + W + ' 18'); svg.setAttribute('preserveAspectRatio', 'none'); svg.setAttribute('aria-hidden', 'true');
  svg.innerHTML = '<polyline points="' + pts.join(' ') + '"/>';
  document.body.appendChild(svg);
  var line = svg.firstChild, L = 0;
  function measure() { L = line.getTotalLength(); line.style.strokeDasharray = L; }
  function paint() {
    var max = document.documentElement.scrollHeight - innerHeight, k = max > 0 ? Math.min(scrollY / max, 1) : 0;
    if (!L) measure();
    line.style.strokeDashoffset = (L * (1 - k)).toFixed(1);
    svg.classList.toggle('on', scrollY > 120); svg.classList.toggle('done', k > 0.98);
  }
  addEventListener('scroll', paint, { passive: true }); addEventListener('resize', paint);
  measure(); paint();
})();
