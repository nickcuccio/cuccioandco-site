/* buildit.js: "We'll build it for you." box. What the visitor types is carried to the
   request form on /custom-spreadsheet (this tab only, sessionStorage "cc-build"; never sent to analytics).
   Add to a page: <script src="/buildit.js" data-topic="debt" defer></script>, before /buybar.js if it has one.
   data-topic picks the example in the box (see TOPICS). It lands in <div id="buildit"> if the page has one,
   else right after the calculator, else in the middle of the article. <div id="buildit" data-plain> drops the
   box's own heading (the homepage headline already says it). Price lives here and in scripts/build_custom_sheet.py. */
(function () {
  var d = document, w = window;
  if (w.self !== w.top || d.querySelector(".bif")) return;
  var tag = d.currentScript, FROM = "$79";
  var TOPICS = {
    bills: ["My bills, their due dates, and what's left after each payday", "Mis cuentas, cuándo vencen y lo que queda después de cada cheque"],
    debt: ["My four credit cards, and which one to pay first", "Mis cuatro tarjetas de crédito y cuál pagar primero"],
    pay: ["My pay changes every week. How much goes to bills, savings and spending", "Mi sueldo cambia cada semana. Cuánto va a cuentas, ahorro y gastos"],
    price: ["What each cake costs me to make, and what to charge", "Lo que me cuesta hacer cada pastel y cuánto cobrar"],
    food: ["What each dish costs me, and the price that keeps food at 30%", "Lo que me cuesta cada plato y el precio para que la comida quede en 30%"],
    spend: ["What I buy for the business each week, by category, and what I can deduct", "Lo que compro para el negocio cada semana, por categoría, y lo que puedo deducir"],
    miles: ["My work trips, the miles, and the total for each month", "Mis viajes de trabajo, las millas y el total de cada mes"],
    cash: ["What I sell each day, cash and card, and the month's total", "Lo que vendo cada día, efectivo y tarjeta, y el total del mes"],
    save: ["What I've saved so far, my goal, and how much to add each month", "Lo que llevo ahorrado, mi meta y cuánto agregar cada mes"],
    house: ["Two houses side by side, with every monthly cost", "Dos casas lado a lado, con todos los gastos del mes"],
    loan: ["Two car loans side by side, and what each one really costs", "Dos préstamos de carro lado a lado y lo que cuesta cada uno de verdad"],
    tax: ["What I earn on my own, and how much to set aside for taxes", "Lo que gano por mi cuenta y cuánto apartar para impuestos"],
    owed: ["Who owes me, how much, and how late they are", "Quién me debe, cuánto y desde cuándo"],
    crew: ["Everyone's hours and pay, and the total cost each week", "Las horas y el pago de cada persona, y el costo total por semana"],
    gifts: ["Everyone on my list, what I've spent, and what's left", "Todos en mi lista, lo que llevo gastado y lo que queda"],
    trades: ["Every trade I make, and what I really made this month", "Cada operación que hago y lo que gané de verdad este mes"]
  };
  var topic = tag && TOPICS[tag.getAttribute("data-topic")] ? tag.getAttribute("data-topic") : "bills";
  var L = {
    en: { h: "We'll build it for you.", q: "What do you want to track?", b: "Get My Price", eg: "Like: ", n: "From " + FROM + ". Price by email in 2 business days.", to: "/custom-spreadsheet#request" },
    es: { h: "Lo hacemos por usted.", q: "¿Qué quiere controlar?", b: "Pedir Mi Precio", eg: "Por ejemplo: ", n: "Desde " + FROM + ". Precio por correo en 2 días hábiles.", to: "/es/hoja-de-excel-a-la-medida#request" }
  };
  function lang() { return (d.documentElement.lang || "").slice(0, 2) === "es" ? "es" : "en"; }
  function track(name, place) { var o = { topic: topic, page: location.pathname, lang: lang() }; if (place) o.place = place; try { if (w.gtag) w.gtag("event", name, o); } catch (e) {} }

  var css = d.createElement("style");
  css.textContent = ".bif{box-sizing:border-box;display:block;max-width:none;margin:34px 0;padding:0!important;background:#fff;color:#11181c;border:1px solid #b9cfc2;border-radius:12px;overflow:hidden;box-shadow:0 24px 48px -30px rgba(15,81,53,.5);text-align:left}" +
    ".bif *{box-sizing:border-box}.bif .bif-h{margin:0;padding:18px 20px 16px;font-family:Georgia,'Times New Roman',serif;font-size:clamp(24px,3.4vw,34px);line-height:1.15;letter-spacing:-.01em;color:#fff;background:#0d3f29}" +
    ".bif-g{display:grid;grid-template-columns:40px 1fr;gap:0;margin:0}.bif-g>*{border-bottom:1px solid #dbe6df}.bif-c{background:#f3f7f4;color:#4a5a55;font-size:13px;font-weight:600;text-align:center;padding:4px 0;border-right:1px solid #dbe6df}.bif-c+.bif-c{border-right:0}.bif-n{display:flex;align-items:center;justify-content:center}" +
    ".bif label{display:block;margin:0;padding:11px 14px;font-size:17px;font-weight:700;color:#0d3f29}" +
    ".bif textarea{display:block;width:100%;min-height:100px;margin:0;padding:12px 14px;border:0;border-radius:0;background:#fff6c9;color:#11181c;font-family:inherit;font-size:17px;font-weight:500;line-height:1.45;resize:vertical}.bif textarea::placeholder{color:#5f5a3c;opacity:1}.bif textarea:focus-visible{outline:3px solid #14623f;outline-offset:-3px}" +
    ".bif-f{display:flex;align-items:center;gap:12px 20px;padding:16px 20px 18px}.bif .bif-f p{flex:1;margin:0;font-size:15px;line-height:1.45;color:#33453d}" +
    ".bif button{flex:none;min-height:50px;margin:0;padding:10px 26px;border:0;border-radius:999px;background:#c8102e;color:#fff;font-family:inherit;font-size:17px;font-weight:800;line-height:1.2;cursor:pointer}.bif button:hover{background:#a90d26}.bif button:focus-visible{outline:3px solid #0d3f29;outline-offset:3px}" +
    "@media(max-width:600px){.bif-f{flex-direction:column;align-items:stretch}.bif .bif-f p{flex:none}.bif-g{grid-template-columns:30px 1fr}}@media print{.bif{display:none}}";
  d.head.appendChild(css);

  var f = d.createElement("form");
  f.className = "bif"; f.noValidate = true;
  f.innerHTML = '<h2 class="bif-h" id="bifH"></h2><div class="bif-g"><span class="bif-c" aria-hidden="true">&nbsp;</span><span class="bif-c" aria-hidden="true">A</span>' +
    '<span class="bif-c bif-n" aria-hidden="true">1</span><label for="bifQ"></label><span class="bif-c bif-n" aria-hidden="true">2</span><textarea id="bifQ" rows="2" maxlength="600" autocomplete="off"></textarea></div>' +
    '<div class="bif-f"><p></p><button type="submit"></button></div>';
  f.setAttribute("aria-labelledby", "bifH");
  var home = d.getElementById("buildit");
  if (home && home.hasAttribute("data-plain")) { f.querySelector("h2").remove(); f.querySelector("label").id = "bifH"; }
  var q = f.querySelector("textarea");
  function paint() {
    var l = lang(), t = L[l];
    var h = f.querySelector("h2"); if (h) h.textContent = t.h;
    f.querySelector("label").textContent = t.q;
    q.placeholder = t.eg + TOPICS[topic][l === "es" ? 1 : 0];
    f.querySelector("p").textContent = t.n; f.querySelector("button").textContent = t.b;
    [].forEach.call(d.querySelectorAll("a[data-cs]"), function (x) { x.setAttribute("href", t.to); }); // page links to the form follow the language
  }
  function save() { try { sessionStorage.setItem("cc-build", JSON.stringify({ q: q.value.trim(), topic: topic, from: location.pathname })); } catch (e) {} }
  // Other links to the form (menu, phone bar, sticky bar) keep the words already typed in the box
  d.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href$="#request"]');
    if (!a) return;
    if (q.value.trim()) save();
    if (a.dataset.cs) track("build_link_click", a.dataset.cs);
  });
  f.addEventListener("submit", function (ev) {
    ev.preventDefault();
    save();
    track("build_box_click");
    location.href = L[lang()].to;
  });

  function place() {
    var slot = d.getElementById("buildit"), calc = d.querySelector("main .calc"), main = d.querySelector("main");
    if (slot) { slot.textContent = ""; slot.appendChild(f); return true; }
    if (calc) { calc.parentNode.insertBefore(f, calc.nextSibling); return true; }
    if (!main) return false;
    var hs = Array.prototype.filter.call(main.children, function (e) { return e.tagName === "H2"; });
    if (hs.length > 1) main.insertBefore(f, hs[Math.floor(hs.length / 2)]);
    else main.insertBefore(f, main.querySelector(":scope > .readnext"));
    return true;
  }
  paint();
  if (!place()) return;
  new MutationObserver(paint).observe(d.documentElement, { attributes: true, attributeFilter: ["lang"] });
  if (w.IntersectionObserver) {
    var io = new IntersectionObserver(function (es) { if (es.some(function (x) { return x.isIntersecting; })) { io.disconnect(); track("build_box_view"); } }, { threshold: .5 });
    io.observe(f);
  }
})();
