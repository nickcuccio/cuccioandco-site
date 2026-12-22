/* Weekly Money Brief sign-up box for article, news and calculator pages (EN + ES).
   Calculator pages (.calc): right under the calculator, with a headline that fits the tool.
   Other pages: before "Read Next" when the page has it, else at the end of <main>. Skipped on pages that already have #newsletter.
   A sign-up sends a GA4 "sign_up" event (method money_brief); consent.js decides what GA may store. */
(function () {
  // Until Feb. 1, 2027 every box leads with the bonus: the 2027 Money Checklist (landing page /2027-money-checklist).
  var S27 = Date.now() < Date.parse("2027-02-01T05:00:00Z");
  // share links (ref.js) ride along with every sign-up box
  if (!window.CCRef && !document.querySelector('script[src^="/ref.js"]')) { var rs = document.createElement("script"); rs.src = "/ref.js?v=1"; rs.defer = true; document.head.appendChild(rs); }
  // Every Kit form on the page signs up in place: no new tab, a "check your inbox" note instead.
  // Kit answers JSON with CORS (checked Dec 7, 2026). If the call fails, the form posts the old way.
  var KIT = 'form[action*="app.kit.com/forms/"]';
  function done(f) {
    try { localStorage.setItem("nlxDone", "1"); } catch (e) {}
    var b = document.getElementById("nlxbar"); if (b && !b.contains(f)) b.remove();
    var n = document.createElement("p");
    n.className = "nlx-ok"; n.setAttribute("role", "status");
    n.style.cssText = "margin:0;padding:14px 16px;border-radius:10px;background:#e8f5ec;color:#0d3f29;font-weight:700;font-size:16px;line-height:1.45";
    n.innerHTML = '<span class="en">Almost done: check your inbox and tap Confirm. Your 2027 Money Checklist comes right after.</span><span class="es">Casi listo: revise su correo y toque Confirmar. Su Lista de Dinero 2027 llega justo después.</span>';
    if (!document.getElementById("nlx-okcss")) { var c = document.createElement("style"); c.id = "nlx-okcss"; c.textContent = "html[lang^='es'] .nlx-ok .en,html:not([lang^='es']) .nlx-ok .es{display:none!important}"; document.head.appendChild(c); }
    f.parentNode.replaceChild(n, f);
  }
  // Spanish readers join the Spanish edition: same sign-up, the Spanish Kit form (10320399, Spanish confirm email,
  // welcome?lang=es). Picked at submit time because any page can switch to Spanish.
  var ES_FORM = "10320399";
  function kitUrl(f) {
    var a = f.action;
    if ((document.documentElement.lang || "").indexOf("es") === 0) a = a.replace(/\/forms\/\d+\//, "/forms/" + ES_FORM + "/");
    return a;
  }
  function hook(f) {
    if (f.dataset.nlxHooked) return; f.dataset.nlxHooked = "1"; tagSource(f);
    f.addEventListener("submit", function (ev) {
      if (!window.fetch || !window.URLSearchParams) return;
      ev.preventDefault();
      var btn = f.querySelector("button"); if (btn) btn.disabled = true;
      var body = new URLSearchParams(new FormData(f));
      fetch(kitUrl(f), { method: "POST", headers: { Accept: "application/json" }, body: body })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          if (j && j.status === "failed") {
            if (btn) btn.disabled = false;
            var i = f.querySelector("input[type=email]"); if (i) { i.setCustomValidity(document.documentElement.lang.indexOf("es") === 0 ? "Revise su correo electrónico." : "Please check your email address."); i.reportValidity(); i.addEventListener("input", function () { i.setCustomValidity(""); }, { once: true }); }
            return;
          }
          done(f);
        })
        .catch(function () { f.removeAttribute("target"); f.action = kitUrl(f); HTMLFormElement.prototype.submit.call(f); });
    });
  }
  function tagSource(f) {
    if (f.querySelector('input[name="referrer"]')) return;
    var r = document.createElement("input"); r.type = "hidden"; r.name = "referrer"; var us = ""; try { us = new URLSearchParams(location.search).get("utm_source") || sessionStorage.getItem("nlSrc") || ""; if (us) sessionStorage.setItem("nlSrc", us); } catch (e) {} r.value = location.origin + location.pathname + (us ? "?utm_source=" + encodeURIComponent(us) : "");
    f.appendChild(r);
  }
  function hookAll() { document.querySelectorAll(KIT).forEach(hook); }
  window.CCNLHook = hookAll; // vids.js adds a sign-up box under videos after load
  hookAll();
  document.addEventListener("DOMContentLoaded", hookAll);

  // Slim bottom bar for readers who scroll past the fold without reaching a sign-up box.
  // Shows once a reader is 35% down the page, never on /newsletter, /welcome or embeds,
  // never after a sign-up, and stays closed 14 days after the reader closes it.
  function bar() {
    var path = location.pathname;
    if (/^\/(embed\/|newsletter|welcome|planner-thanks|404)/.test(path)) return;
    try { if (localStorage.getItem("nlxDone") || Date.now() - (+localStorage.getItem("nlxBarClosed") || 0) < 14 * 864e5) return; } catch (e) { return; }
    var shown = false;
    function inView(el) { var r = el.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; }
    function check() {
      if (shown) return;
      var box = document.getElementById("newsletter");
      var h = document.documentElement.scrollHeight - innerHeight;
      if (h < 400 || scrollY / h < 0.35) return;
      if (box && inView(box)) return;
      if (document.getElementById("ccck")) return; // wait until the cookie banner is answered
      shown = true; removeEventListener("scroll", check);
      var mb = document.querySelector(".mbar"), off = mb && getComputedStyle(mb).display !== "none" ? mb.offsetHeight : 0;
      var d = document.createElement("div");
      d.id = "nlxbar"; d.setAttribute("role", "region"); d.setAttribute("aria-label", "Weekly Money Brief");
      d.innerHTML = '<style>html[lang^="es"] #nlxbar .en,html:not([lang^="es"]) #nlxbar .es{display:none!important}#nlxbar{position:fixed;left:0;right:0;z-index:60;background:#0d3f29;color:#fff;box-shadow:0 -6px 24px rgba(0,0,0,.25);padding:12px 16px;transform:translateY(110%);transition:transform .35s}#nlxbar.on{transform:none}#nlxbar .w{max-width:980px;margin:0 auto;display:flex;gap:10px 14px;align-items:center;flex-wrap:wrap}#nlxbar b{font-size:16px;line-height:1.3;flex:1 1 260px;padding-right:34px}#nlxbar b small{display:block;font-weight:500;color:#cfe3d7;font-size:13px;margin-top:2px}#nlxbar form{display:flex;gap:8px;flex:1 1 280px;max-width:100%;margin:0}#nlxbar input{flex:1;min-width:0;min-height:44px;padding:10px 12px;border:0;border-radius:9px;font:inherit;font-size:16px;color:#11181c}#nlxbar button[type=submit]{min-height:44px;padding:10px 16px;border:0;border-radius:9px;background:#c8102e;color:#fff;font:inherit;font-weight:800;cursor:pointer;white-space:nowrap}#nlxbar .x{position:absolute;top:6px;right:6px;width:36px;height:36px;border:0;background:none;color:#fff;font-size:22px;cursor:pointer}#nlxbar .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}body.nlx-on #cfab,body.nlx-on #ccAbtn{bottom:calc(var(--nlxh,0px) + 12px)!important}@media print{#nlxbar{display:none}}@media(prefers-reduced-motion:reduce){#nlxbar{transition:none}}</style>' +
        (S27 ? '<div class="w"><b><span class="en">Get the 2027 Money Checklist.</span><span class="es">Reciba la Lista de Dinero 2027.</span><small><span class="en">12 moves for January. Comes with the Friday Brief, English and Spanish.</span><span class="es">12 pasos para enero. Viene con el Boletín del viernes, en español.</span></small></b>'
          : '<div class="w"><b><span class="en">What moved your money this week, every Friday.</span><span class="es">Lo que movió su dinero esta semana, cada viernes.</span><small><span class="en">Five minutes, English and Spanish. Plus the 2027 Money Checklist.</span><span class="es">Cinco minutos, edición en español. Más la Lista de Dinero 2027.</span></small></b>') +
        '<form action="https://app.kit.com/forms/10289646/subscriptions" method="post" target="_blank"><label class="sr" for="nlxbar-email">Email</label><input id="nlxbar-email" type="email" name="email_address" required placeholder="you@email.com" autocomplete="email"><button type="submit">' + (S27 ? '<span class="en">Send It</span><span class="es">Enviar</span>' : '<span class="en">Sign Me Up</span><span class="es">Suscribirme</span>') + '</button></form></div>' +
        '<button type="button" class="x" aria-label="Close">×</button>';
      d.style.bottom = off + "px";
      document.body.appendChild(d);
      hook(d.querySelector("form"));
      d.querySelector("form").addEventListener("submit", function () { if (window.gtag) window.gtag("event", "sign_up", { method: "money_brief", box: "bar", page_path: location.pathname, transport_type: "beacon" }); });
      d.querySelector(".x").onclick = function () { try { localStorage.setItem("nlxBarClosed", String(Date.now())); } catch (e) {} d.remove(); };
      requestAnimationFrame(function () { requestAnimationFrame(function () { d.classList.add("on"); document.body.style.setProperty("--nlxh", (d.offsetHeight + off) + "px"); document.body.classList.add("nlx-on"); }); });
    }
    addEventListener("scroll", check, { passive: true });
  }
  if (document.body) bar(); else document.addEventListener("DOMContentLoaded", bar);

  // One-number teaser + sign-up at the TOP of calculator and recap pages (under the headline).
  // UPDATE these numbers when they change (Fed tracker, inflation tracker, Freddie Mac on Thursdays).
  var NUM = {
    mortgage: ["7.23%", "30-year mortgage rate this week (Freddie Mac).", "tasa hipotecaria a 30 años esta semana (Freddie Mac)."],
    fed: ["4%–4.25%", "the Fed's rate after the Dec. 9 hike. Card and loan rates follow it.", "la tasa de la Fed tras la subida del 9 de dic. Las tarjetas y préstamos la siguen."],
    cpi: ["3.7%", "how much prices rose in a year (November).", "cuánto subieron los precios en un año (noviembre)."],
    wage: ["$16.48", "NJ minimum wage an hour from Jan. 1, 2027.", "salario mínimo de NJ por hora desde el 1 de enero de 2027."]
  };
  function topTeaser() {
    var m = document.querySelector("main"); if (!m) return;
    var p = location.pathname.replace(/\.html$/, "");
    var recap = /^\/(es\/)?(market-recap|morning-brief|market-week|money-brief|noticias|stock-market-tracker)/.test(p);
    var isCalc = !!m.querySelector(".calc");
    if (!(recap || isCalc) || /^\/(embed\/|newsletter|welcome)/.test(p) || document.getElementById("nltop")) return;
    try { if (localStorage.getItem("nlxDone")) return; } catch (e) {}
    var sl = p.replace(/^\/(es\/)?/, "");
    var k = /mortgage|hipoteca|rent-vs-buy|alquilar-o-comprar/.test(sl) ? "mortgage" : /loan|prestamo|debt|deuda|interest|interes|retire|jubilacion|worth|patrimonio/.test(sl) ? "fed" : /minimum-wage|salario-minimo|employee-cost|costo-de-un-empleado|paycheck|sueldo/.test(sl) ? "wage" : "cpi";
    var n = NUM[k], h1 = m.querySelector("h1"); if (!h1) return;
    var after = h1.nextElementSibling && /lede|dek|sub/.test(h1.nextElementSibling.className) ? h1.nextElementSibling : h1;
    var d = document.createElement("aside");
    d.id = "nltop"; d.setAttribute("aria-label", "Weekly Money Brief");
    d.innerHTML = '<style>html[lang^="es"] #nltop .en,html:not([lang^="es"]) #nltop .es{display:none!important}#nltop{margin:14px 0 18px;padding:12px 14px;border:1px solid #cfe3d7;border-left:5px solid #c8102e;border-radius:12px;background:#f3f9f5;color:#14231c;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}#nltop p{margin:0;flex:1 1 280px;font-size:15px;line-height:1.4}#nltop p b{font:800 22px "Public Sans",sans-serif;color:#0d3f29;margin-right:6px}#nltop form{display:flex;flex-wrap:wrap;gap:8px;flex:1 1 260px;min-width:0;margin:0}#nltop input{flex:1 1 170px;min-width:0;min-height:42px;padding:8px 12px;border:1px solid #cfe3d7;border-radius:9px;font:inherit;font-size:16px;background:#fff;color:#11181c}#nltop button{min-height:42px;padding:8px 14px;border:0;border-radius:9px;background:#0d3f29;color:#fff;font:inherit;font-weight:800;cursor:pointer;white-space:nowrap}#nltop .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}@media print{#nltop{display:none}}</style>' +
      '<p><b>' + n[0] + '</b><span class="en">' + n[1] + ' Get the numbers that move your money every Friday' + (S27 ? ', plus the 2027 Money Checklist.' : '.') + '</span><span class="es">' + n[2] + ' Reciba las cifras que mueven su dinero cada viernes' + (S27 ? ', más la Lista de Dinero 2027.' : '.') + '</span></p>' +
      '<form action="https://app.kit.com/forms/10289646/subscriptions" method="post" target="_blank"><label class="sr" for="nltop-email">Email</label><input id="nltop-email" type="email" name="email_address" required placeholder="you@email.com" autocomplete="email"><button type="submit"><span class="en">Get the Brief</span><span class="es">Suscribirme</span></button></form>';
    after.parentNode.insertBefore(d, after.nextSibling);
    hook(d.querySelector("form"));
    if (window.gtag) window.gtag("event", "nl_top_view", { tool: k, page_path: location.pathname });
    d.querySelector("form").addEventListener("submit", function () { if (window.gtag) window.gtag("event", "sign_up", { method: "money_brief", box: "top", tool: k, page_path: location.pathname, transport_type: "beacon" }); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", topTeaser); else topTeaser();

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
    ".nlx input{flex:1 1 220px;min-width:0;min-height:48px;padding:12px 14px;border:0;border-radius:10px;font:inherit;font-size:16px;background:#fff;color:#11181c}" +
    ".nlx button{min-height:48px;padding:12px 22px;border:0;border-radius:10px;background:#c8102e;color:#fff;font:inherit;font-size:16px;font-weight:800;cursor:pointer}" +
    ".nlx button:hover{background:#a50d26}" +
    ".nlx small{display:block;margin-top:10px;color:#b9d2c4;font-size:13px}" +
    ".nlx .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}" +
    ".nlx.pv{display:grid;grid-template-columns:96px 1fr;gap:6px 22px;align-items:start}.nlx.pv>*{grid-column:2}.nlx.pv>.nlpg{grid-column:1;grid-row:1/span 6}" +
    ".nlpg{display:block;width:96px;aspect-ratio:8.5/11;background:#fff;border-radius:5px;padding:9px 8px;transform:rotate(-3deg);box-shadow:0 8px 20px rgba(0,0,0,.3);color:#0d3f29;text-decoration:none;margin-top:4px}" +
    ".nlpg b{display:block;font-size:8.5px;line-height:1.15;font-weight:800;color:#0d3f29}.nlpg small{display:block;font-size:6.5px;color:#c8102e;font-weight:800;margin:2px 0 6px}" +
    ".nlpg i{display:flex;gap:4px;align-items:center;margin:0 0 5px}.nlpg i:before{content:'';flex:0 0 7px;height:7px;border:1.3px solid #14623f;border-radius:2px}.nlpg i.y:before{background:#14623f}.nlpg i:after{content:'';flex:1;height:3px;border-radius:2px;background:#dfe9e3}" +
    ".nlx p.d a{color:#fff;font-weight:700}" +
    "@media(max-width:520px){.nlx.pv{grid-template-columns:64px 1fr;gap:6px 14px}.nlpg{width:64px;padding:6px 5px}.nlpg b{font-size:6px}.nlpg small{display:none}.nlpg i{margin-bottom:4px}.nlx.pv form,.nlx.pv>small,.nlx.pv .nlx-follow{grid-column:1/-1}}" +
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
    tax: ["Tax Season Moves Fast. Keep Up Every Friday.", "Los Impuestos Cambian Rápido. Manténgase al Día Cada Viernes."],
    quiz: ["Put Your Money Style to Work Every Friday.", "Ponga Su Estilo a Trabajar Cada Viernes."],
    pay: ["Your 2027 Paycheck Moves With Taxes and Prices.", "Su Sueldo 2027 Cambia con los Impuestos y los Precios."],
    retire: ["Markets Move Your Retirement Number. Track Them Every Friday.", "Los Mercados Mueven Su Número de Jubilación. Sígalos Cada Viernes."],
    gift: ["Prices Move Your Gift Budget. Stay Ahead of Them.", "Los Precios Mueven Su Presupuesto de Regalos. Adelántese."],
    worth: ["Markets Move Your Net Worth. Know Why, Every Friday.", "Los Mercados Mueven Su Patrimonio. Sepa Por Qué, Cada Viernes."],
    prices: ["Prices Move Every Month. See What Moved, Every Friday.", "Los Precios Cambian Cada Mes. Vea Qué Cambió, Cada Viernes."],
    ask: ["Answers Run in the Friday Brief. Don't Miss Yours.", "Las Respuestas Salen en el Resumen del Viernes. No Se Pierda la Suya."],
    y2027: ["The 2027 Numbers Keep Changing. Get Every Update Friday.", "Las Cifras de 2027 Siguen Cambiando. Reciba Cada Novedad el Viernes."]
  };
  var map = { "mortgage-calculator": "mortgage", "calculadora-de-hipoteca": "mortgage", "loan-calculator": "loan", "calculadora-de-prestamos": "loan",
    "debt-payoff-calculator": "debt", "calculadora-para-pagar-deudas": "debt", "compound-interest-calculator": "grow", "calculadora-de-interes-compuesto": "grow",
    "budget-calculator": "budget", "calculadora-de-presupuesto": "budget", "tax-calculator": "tax", "calculadora-de-impuestos-trabajador-independiente": "tax",
    "2027-paycheck-calculator": "pay", "calculadora-de-sueldo-neto-2027": "pay", "retirement-calculator": "retire", "calculadora-de-jubilacion": "retire",
    "holiday-gift-budget-calculator": "gift", "calculadora-de-presupuesto-de-regalos": "gift", "net-worth-calculator": "worth", "calculadora-de-patrimonio-neto": "worth",
    "2027-money-reset": "y2027", "reinicio-de-dinero-2027": "y2027", "2027-401k-ira-limits": "y2027", "limites-401k-ira-2027": "y2027",
    "2027-tax-brackets": "y2027", "tramos-de-impuestos-2027": "y2027", "2027-social-security-changes": "y2027", "cambios-seguro-social-2027": "y2027",
    "2027-goal-planner": "y2027", "planificador-de-metas-2027": "y2027", "tax-dates-2027": "y2027",
    "grocery-prices": "prices", "precios-de-comida-y-gasolina": "prices", "ask-nick": "ask", "preguntele-a-nick": "ask" };
  // a page can ask for its own headline with <div data-nl="key"> (key in H), e.g. the money quiz
  var spotKey = (main.querySelector("[data-nl]") || {}).getAttribute ? main.querySelector("[data-nl]").getAttribute("data-nl") : "";
  var head = H[map[slug]] || (spotKey && H[spotKey]) || (S27 ? ["Start 2027 With the 12-Move Money Checklist", "Empiece 2027 con la Lista de Dinero de 12 Pasos"] : ["What Moved Your Money This Week", "Lo Que Movió Su Dinero Esta Semana"]);
  var CKL = '<a href="/2027-money-checklist" class="en">2027 Money Checklist</a>', CKLES = '<a href="/es/lista-de-dinero-2027">Lista de Dinero 2027</a>';
  var s = document.createElement("section");
  s.className = S27 ? "nlx pv" : "nlx";
  s.id = "newsletter";
  s.setAttribute("aria-label", "Weekly Money Brief");
  s.innerHTML = (S27 ? '<a class="nlpg" href="/2027-money-checklist" aria-hidden="true" tabindex="-1"><b class="en">2027 Money Checklist</b><b class="es">Lista de Dinero 2027</b><small>12 · EN + ES</small><i class="y"></i><i class="y"></i><i class="y"></i><i></i><i></i><i></i><i></i></a>' : '') +
    '<p class="k"><span class="en">Every Friday</span><span class="es">Cada viernes</span></p>' +
    '<h2><span class="en">' + head[0] + '</span><span class="es">' + head[1] + '</span></h2>' +
    '<p class="d"><span class="en">' + (calc ? 'Rates, prices and markets that move numbers like these, every Friday in five minutes. English and Spanish. Join and get the ' + CKL.replace(' class="en"', '') + '.' : 'The week’s markets and money news in five minutes, in English and Spanish. Join and get the ' + CKL.replace(' class="en"', '') + (S27 ? ': 12 moves for January, two printable pages.' : '.')) + '</span>' +
    '<span class="es">' + (calc ? 'Las tasas, precios y mercados que mueven números como estos, cada viernes en cinco minutos, en español. Suscríbase y reciba la ' + CKLES + '.' : 'Los mercados y el dinero de la semana en cinco minutos, en español. Suscríbase y reciba la ' + CKLES + (S27 ? ': 12 pasos para enero, dos páginas para imprimir.' : '.')) + '</span></p>' +
    '<form action="https://app.kit.com/forms/10289646/subscriptions" method="post" target="_blank">' +
    '<label class="sr" for="nlx-email"><span class="en">Email address</span><span class="es">Correo electrónico</span></label>' +
    '<input id="nlx-email" type="email" name="email_address" required placeholder="you@email.com" autocomplete="email">' +
    '<button type="submit">' + (S27 ? '<span class="en">Send Me the Checklist</span><span class="es">Envíenme la Lista</span>' : '<span class="en">Send Me Friday\'s Brief</span><span class="es">Quiero el Resumen</span>') + '</button></form>' +
    '<small><span class="en">Once a week. Unsubscribe any time.</span><span class="es">Una vez por semana. Cancele cuando quiera.</span></small>' +
    '<p class="nlx-follow" style="margin:12px 0 0;font-size:14px;line-height:1.6"><span class="en">Or follow for one money number a day:</span><span class="es">O síganos para un número de dinero al día:</span> ' +
    [["YouTube","https://www.youtube.com/@cuccioandco"],["TikTok","https://www.tiktok.com/@cuccioandco"]].map(function (x) { return '<a href="' + x[1] + '" target="_blank" rel="noopener" style="font-weight:700;margin-right:12px;white-space:nowrap;color:#fff;text-decoration:underline" onclick="window.gtag&&gtag(\'event\',\'follow_click\',{platform:\'' + x[0] + '\'})">' + x[0] + '</a>'; }).join(" ") + '</p>';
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
  hook(s.querySelector("form"));
  if (window.CCRef) window.CCRef.scan();
  // GA4: count sign-ups (no email or query string is sent)
  s.querySelector("form").addEventListener("submit", function () {
    if (/^\/embed\//.test(location.pathname) || !window.gtag) return;
    window.gtag("event", "sign_up", { method: "money_brief", box: calc ? "calculator" : (spotKey && H[spotKey] ? spotKey : "page"), tool: map[slug] || "", page_path: location.pathname, transport_type: "beacon" });
  });
  // article.js may add "Read Next" after this runs: keep the box above it
  if (!spot && !calcTop && !main.querySelector(".readnext")) {
    new MutationObserver(function (m, o) { var rn = main.querySelector(".readnext"); if (rn) { main.insertBefore(s, rn); o.disconnect(); } })
      .observe(main, { childList: true });
  }
})();
