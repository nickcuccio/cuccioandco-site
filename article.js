/* Article pages: reading time and share buttons under the headline, and "Read Next" links at the end. English and Spanish.
   New article? Add one line to A below: slug, topic, English title, Spanish title (use "" when the page has only one language). */
(function () {
  var A = [
    ["market-week-2026-12-31", "markets", "Stocks Fall 4 Days Straight to Close Out 2026 as Iran Fears Send Oil Up 7%", "La Bolsa Cae 4 Días Seguidos para Cerrar 2026 y el Petróleo Salta 7% por Temor a Irán"],
    ["market-week-2026-12-24", "markets", "Dow Tops 50,000 Again in a Christmas Week of Trade Truce and Stubborn Inflation", "El Dow Vuelve a Superar los 50,000 en una Semana Navideña de Tregua Comercial e Inflación Persistente"],
    ["market-week-2026-12-18", "markets", "Nvidia Leads a Three-Day Comeback That Lifts Stocks 3.3% for the Week", "Nvidia Encabeza una Remontada de Tres Días y la Bolsa Sube 3.3% en la Semana"],
    ["market-week-2026-12-11", "markets", "A Fed Rate Hike and Stubborn Inflation Knock Stocks Down 3% for the Week", "Un Alza de Tasas de la Fed y una Inflación Persistente Tumban 3% a las Acciones en la Semana"],
    ["market-week-2026-12-04", "markets", "Stocks Finish Flat After a Friday AI Sell-Off as Hiring Stalls", "Las Acciones Terminan Planas Tras la Caída de la IA del Viernes y el Empleo se Frena"],
    ["money-brief/2027-01-01", "markets", "Mortgage Rates End 2026 at 7.25%. Card Rates Are Triple.", "Las Tasas Hipotecarias Cierran 2026 en 7.25%. Las de Tarjetas, el Triple."],
    ["money-brief/2026-12-11", "markets", "The Fed Decides, Then Inflation", "La Fed Decide, Luego la Inflación"],
    ["how-to-track-business-expenses-for-taxes", "tax", "How to Track Business Expenses for Taxes", "Cómo Llevar el Control de Gastos de un Negocio"],
    ["how-to-calculate-food-cost-percentage", "money", "How to Calculate Food Cost Percentage", "Cómo Calcular el Costo de un Plato de Comida"],
    ["how-to-save-10000-in-6-months", "money", "How to Save $10,000 in 6 Months", "Cómo Ahorrar $10,000 en 6 Meses"],
    ["52-week-money-challenge", "money", "52-Week Money Challenge 2027: Save $1,378, $5,000 or $10,000", "Reto de las 52 Semanas de Ahorro 2027: $1,378, $5,000 o $10,000"],
    ["how-to-make-a-budget-in-excel", "money", "How to Make a Budget in Excel", "Cómo Hacer un Presupuesto en Excel"],
    ["how-to-lower-credit-card-interest-rate", "money", "How to Lower Your Credit Card Interest Rate", "Cómo Bajar la Tasa de Interés de su Tarjeta de Crédito"],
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

/* Money words (Dec 12, 2026): the first time a money term shows up in an article it gets a dotted underline.
   Tap or hover it and a short meaning pops up beside it. Popover API + CSS anchor positioning, with a JS fallback for older browsers. */
(function () {
  var es = /^es/.test(document.documentElement.lang || '');
  var EN = [
    ['APR', 'The yearly cost of borrowing, fees included. 24% APR on a $1,000 balance is about $240 a year.'],
    ['APY', 'What savings really earn in a year once interest compounds. 4.5% APY on $10,000 is $450.'],
    ['compound interest', 'Interest that earns interest. $10,000 at 7% grows to about $19,700 in 10 years without adding a dollar.'],
    ['emergency fund', 'Cash for what you can’t plan: a layoff, a car repair, an ER bill. Most people aim for 3 to 6 months of bills.'],
    ['inflation', 'Prices rising over time. At 3.7%, a $100 grocery run costs $103.70 a year later.'],
    ['CPI', 'Consumer Price Index: the government’s monthly price check on everyday stuff. It’s the main inflation number.'],
    ['federal funds rate', 'The overnight rate banks charge each other, set by the Fed. Credit cards, car loans and savings rates follow it.'],
    ['index fund', 'One fund that buys a whole market, like all 500 companies in the S&P 500. Low fees, no stock picking.'],
    ['S&P 500', 'The 500 biggest US companies rolled into one number. When people say “the market,” they usually mean this.'],
    ['401(k)', 'A retirement account through work. Money goes in before taxes, and a lot of jobs match part of it.'],
    ['Roth IRA', 'A retirement account you fund with money already taxed. The growth and withdrawals in retirement owe no tax.'],
    ['debt snowball', 'Pay the smallest balance first for a quick win, then roll that payment into the next one.'],
    ['debt avalanche', 'Pay the highest interest rate first. It saves the most money.'],
    ['credit score', 'A 300 to 850 number lenders use to size you up. Higher score, cheaper loans.'],
    ['recession', 'When the economy shrinks for a while: fewer jobs, less spending. A common rule is two quarters of falling GDP.'],
    ['net worth', 'Everything you own minus everything you owe.']
  ];
  var ES = [
    ['interés compuesto', 'Interés que gana interés. $10,000 al 7% crecen a unos $19,700 en 10 años sin agregar un dólar.'],
    ['fondo de emergencia', 'Efectivo para lo que no se planea: un despido, un arreglo del carro, una cuenta del hospital. La meta común es de 3 a 6 meses de gastos.'],
    ['inflación', 'Los precios subiendo con el tiempo. Al 3.7%, una compra de $100 cuesta $103.70 un año después.'],
    ['puntaje de crédito', 'Un número de 300 a 850 que usan los prestamistas. Más alto, préstamos más baratos.'],
    ['fondo indexado', 'Un fondo que compra todo un mercado, como las 500 empresas del S&P 500. Comisiones bajas, sin escoger acciones.'],
    ['patrimonio neto', 'Todo lo que tiene menos todo lo que debe.'],
    ['recesión', 'Cuando la economía se achica por un tiempo: menos empleos, menos gasto.']
  ];
  var list = es ? ES : EN, root = document.querySelector('main'); if (!root) return;
  var pop = 'popover' in HTMLElement.prototype, anchor = window.CSS && CSS.supports && CSS.supports('position-area', 'top');
  var st = document.createElement('style');
  st.textContent = '.mw{all:unset;cursor:help;color:inherit;font:inherit;border-bottom:1.5px dotted currentColor;text-decoration:none;transition:background .2s}.mw:hover,.mw[aria-expanded="true"]{background:rgba(255,216,77,.35)}.mw:focus-visible{outline:2px solid #1a8a57;outline-offset:2px}' +
    '.mw-pop{inset:auto;margin:0 0 8px;max-width:min(300px,86vw);padding:12px 14px;border:0;border-top:3px solid #ffd84d;border-radius:6px;background:#0a2a1c;color:#e8f2ec;font:400 15px/1.45 "Public Sans",system-ui,sans-serif;text-align:left;box-shadow:0 14px 36px -10px rgba(0,0,0,.45);position-area:top;position-try-fallbacks:flip-block;opacity:1;translate:0 0;transition:opacity .18s,translate .18s,display .18s allow-discrete,overlay .18s allow-discrete}' +
    '.mw-pop b{display:block;color:#ffd84d;font-weight:700;margin-bottom:3px}.mw-pop b::first-letter{text-transform:uppercase}' +
    '@starting-style{.mw-pop:popover-open{opacity:0;translate:0 6px}}' +
    '.mw-pop.js{position:fixed;margin:0}' +
    '@media (prefers-reduced-motion:reduce){.mw-pop{transition:none}}';
  document.head.appendChild(st);
  var SKIP = 'a,button,h1,h2,h3,h4,h5,h6,nav,label,input,textarea,select,code,pre,script,style,table,figcaption,.mw,.mw-pop,[aria-hidden="true"],.nlbox,form,footer';
  function esc(t) { return t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
  var used = 0, n = 0;
  list.forEach(function (pair) {
    if (used >= 8) return;
    var re = new RegExp('(^|[^\\w])(' + esc(pair[0]) + ')(?![\\w])', pair[0] === pair[0].toUpperCase() ? '' : 'i');
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: function (t) { return t.parentElement && !t.parentElement.closest(SKIP) && re.test(t.nodeValue) ? 1 : 3; } });
    var node = w.nextNode(); if (!node) return;
    var m = re.exec(node.nodeValue), at = m.index + m[1].length, word = node.nodeValue.substr(at, m[2].length);
    var after = node.splitText(at); after.nodeValue = after.nodeValue.slice(word.length);
    var id = 'mw-' + (++n), b = document.createElement('button');
    b.type = 'button'; b.className = 'mw'; b.textContent = word; b.setAttribute('aria-expanded', 'false');
    var p = document.createElement('div'); p.id = id; p.className = 'mw-pop' + (anchor ? '' : ' js'); p.setAttribute('role', 'tooltip');
    p.innerHTML = '<b></b><span></span>'; p.firstChild.textContent = pair[0]; p.lastChild.textContent = pair[1];
    node.parentNode.insertBefore(b, after);
    if (anchor) { b.style.setProperty('anchor-name', '--' + id); p.style.setProperty('position-anchor', '--' + id); }
    if (!pop) { b.title = pair[1]; used++; return; }
    p.popover = 'auto'; b.popoverTargetElement = p; b.setAttribute('aria-describedby', id);
    document.body.appendChild(p);
    function place() { // fallback for browsers without CSS anchor positioning
      if (anchor) return; var r = b.getBoundingClientRect(), pr = p.getBoundingClientRect();
      var x = Math.max(8, Math.min(innerWidth - pr.width - 8, r.left + r.width / 2 - pr.width / 2)), y = r.top - pr.height - 8; if (y < 8) y = r.bottom + 8;
      p.style.left = x + 'px'; p.style.top = y + 'px';
    }
    p.addEventListener('toggle', function (e) { var o = e.newState === 'open'; b.setAttribute('aria-expanded', o); if (o) place(); });
    if (!b.popoverTargetElement) b.addEventListener('click', function () { p.togglePopover(); });
    var ht = 0; // hover opens it too on a mouse
    b.addEventListener('pointerenter', function (e) { if (e.pointerType !== 'mouse') return; clearTimeout(ht); ht = setTimeout(function () { if (!p.matches(':popover-open')) p.showPopover({ source: b }); }, 260); });
    b.addEventListener('pointerleave', function (e) { if (e.pointerType !== 'mouse') return; clearTimeout(ht); ht = setTimeout(function () { if (p.matches(':popover-open')) p.hidePopover(); }, 200); });
    p.addEventListener('pointerenter', function () { clearTimeout(ht); }); p.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') ht = setTimeout(function () { p.hidePopover(); }, 200); });
    used++;
  });
  addEventListener('scroll', function () { document.querySelectorAll('.mw-pop.js:popover-open').forEach(function (p) { p.hidePopover(); }); }, { passive: true });
})();
