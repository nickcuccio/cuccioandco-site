/* Weekly Money Brief sign-up box for article, news and calculator pages (EN + ES).
   Calculator pages (.calc): right under the calculator, with a headline that fits the tool.
   Other pages: before "Read Next" when the page has it, else at the end of <main>. Skipped on pages that already have #newsletter.
   A sign-up sends a GA4 "sign_up" event (method money_brief); consent.js decides what GA may store. */
(function () {
  // share links (ref.js) ride along with every sign-up box
  if (!window.CCRef && !document.querySelector('script[src^="/ref.js"]')) { var rs = document.createElement("script"); rs.src = "/ref.js?v=1"; rs.defer = true; document.head.appendChild(rs); }
  if (document.getElementById("newsletter") || document.querySelector(".nlx")) return;
  var main = document.querySelector("main");
  if (!main) return;
  var css = document.createElement("style");
  css.textContent = "html[lang^='es'] .nlx .en,html:not([lang^='es']) .nlx .es{display:none!important}" +
    ".nlx{margin:40px 0 8px;padding:24px 24px 20px;border-radius:18px;background:#0d3f29;color:#fff;text-align:left}" +
    ".nlx .k{margin:0 0 6px;font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#ffb3bf}" +
    ".nlx h2{margin:0 0 6px;font-size:clamp(22px,3.4vw,28px);line-height:1.2;color:#fff;border:0;padding:0}" +
    ".nlx p.d{margin:0 0 14px;color:#d6e7dd;font-size:16px;line-height:1.5}" +
    ".nlx form{display:flex;gap:10px;flex-wrap:wrap;margin:0}" +
    ".nlx input{flex:1 1 220px;min-height:48px;padding:12px 14px;border:0;border-radius:10px;font:inherit;font-size:16px;background:#fff;color:#11181c}" +
    ".nlx button{min-height:48px;padding:12px 22px;border:0;border-radius:10px;background:#c8102e;color:#fff;font:inherit;font-size:16px;font-weight:800;cursor:pointer}" +
    ".nlx button:hover{background:#a50d26}" +
    ".nlx small{display:block;margin-top:10px;color:#b9d2c4;font-size:13px}" +
    ".nlx .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}" +
    "@media print{.nlx{display:none}}";
  document.head.appendChild(css);
  // Calculator pages: a headline that fits the tool (EN and ES slugs)
  var calc = main.querySelector(".calc");
  var slug = location.pathname.replace(/^\/(es\/)?/, "").replace(/\.html$/, "").replace(/\/$/, "");
  var H = {
    mortgage: ["Mortgage Rates Move Every Week.", "Las Tasas Hipotecarias Cambian Cada Semana."],
    loan: ["Loan Rates Follow the Fed. Know Before They Move.", "Las Tasas de Préstamos Siguen a la Fed. Sépalo Antes."],
    debt: ["Card Rates Follow the Fed. So Does Your Payoff Date.", "Las Tasas de Tarjetas Siguen a la Fed. Su Fecha Final También."],
    grow: ["Rates Change. So Does This Number.", "Las Tasas Cambian. Este Número También."],
    budget: ["Prices Change Every Month. Stay Ahead of Them.", "Los Precios Cambian Cada Mes. Adelántese."],
    tax: ["Tax Season Moves Fast. Keep Up Every Friday.", "Los Impuestos Cambian Rápido. Manténgase al Día Cada Viernes."]
  };
  var map = { "mortgage-calculator": "mortgage", "calculadora-de-hipoteca": "mortgage", "loan-calculator": "loan", "calculadora-de-prestamos": "loan",
    "debt-payoff-calculator": "debt", "calculadora-para-pagar-deudas": "debt", "compound-interest-calculator": "grow", "calculadora-de-interes-compuesto": "grow",
    "budget-calculator": "budget", "calculadora-de-presupuesto": "budget", "tax-calculator": "tax", "calculadora-de-impuestos-trabajador-independiente": "tax" };
  var head = (calc && H[map[slug]]) || ["What Moved Your Money This Week", "Lo Que Movió Su Dinero Esta Semana"];
  var s = document.createElement("section");
  s.className = "nlx";
  s.id = "newsletter";
  s.setAttribute("aria-label", "Weekly Money Brief");
  s.innerHTML =
    '<p class="k"><span class="en">Every Friday</span><span class="es">Cada viernes</span></p>' +
    '<h2><span class="en">' + head[0] + '</span><span class="es">' + head[1] + '</span></h2>' +
    '<p class="d"><span class="en">' + (calc ? 'Rates, prices and markets that move numbers like these, every Friday in five minutes. English and Spanish. Join and get the 2027 Money Checklist.' : 'The week’s markets and money news in five minutes, in English and Spanish. Join and get the 2027 Money Checklist.') + '</span>' +
    '<span class="es">' + (calc ? 'Las tasas, precios y mercados que mueven números como estos, cada viernes en cinco minutos. En español e inglés. Suscríbase y reciba la Lista de Dinero 2027.' : 'Los mercados y el dinero de la semana en cinco minutos, en español e inglés. Suscríbase y reciba la Lista de Dinero 2027.') + '</span></p>' +
    '<form action="https://app.kit.com/forms/10289646/subscriptions" method="post" target="_blank">' +
    '<label class="sr" for="nlx-email"><span class="en">Email address</span><span class="es">Correo electrónico</span></label>' +
    '<input id="nlx-email" type="email" name="email_address" required placeholder="you@email.com" autocomplete="email">' +
    '<button type="submit"><span class="en">Send Me Friday\'s Brief</span><span class="es">Quiero el Resumen</span></button></form>' +
    '<small><span class="en">Once a week. Unsubscribe any time.</span><span class="es">Una vez por semana. Cancele cuando quiera.</span></small>';
  var spot = main.querySelector("[data-nl]");
  // the calculator's own block (a direct child of <main>), so the box sits right under the results
  var calcTop = calc;
  while (calcTop && calcTop.parentNode !== main) calcTop = calcTop.parentNode;
  function place() {
    if (spot) { spot.appendChild(s); return; }
    if (calcTop) { main.insertBefore(s, calcTop.nextSibling); return; }
    var rn = main.querySelector(".readnext");
    if (rn) main.insertBefore(s, rn); else main.appendChild(s);
  }
  place();
  if (window.CCRef) window.CCRef.scan();
  // GA4: count sign-ups (no email or query string is sent)
  s.querySelector("form").addEventListener("submit", function () {
    if (/^\/embed\//.test(location.pathname) || !window.gtag) return;
    window.gtag("event", "sign_up", { method: "money_brief", box: calc ? "calculator" : "page", page_path: location.pathname, transport_type: "beacon" });
  });
  // article.js may add "Read Next" after this runs: keep the box above it
  if (!spot && !calcTop && !main.querySelector(".readnext")) {
    new MutationObserver(function (m, o) { var rn = main.querySelector(".readnext"); if (rn) { main.insertBefore(s, rn); o.disconnect(); } })
      .observe(main, { childList: true });
  }
})();
