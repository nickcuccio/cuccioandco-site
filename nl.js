/* Weekly Money Brief sign-up box for article, news and calculator pages (EN + ES).
   Goes before "Read Next" when the page has it, else at the end of <main>. Skipped on pages that already have #newsletter. */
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
  var s = document.createElement("section");
  s.className = "nlx";
  s.id = "newsletter";
  s.setAttribute("aria-label", "Weekly Money Brief");
  s.innerHTML =
    '<p class="k"><span class="en">Every Friday</span><span class="es">Cada viernes</span></p>' +
    '<h2><span class="en">What Moved Your Money This Week</span><span class="es">Lo Que Movió Su Dinero Esta Semana</span></h2>' +
    '<p class="d"><span class="en">The week’s markets and money news in five minutes, in English and Spanish. Join and get the 2027 Money Checklist.</span>' +
    '<span class="es">Los mercados y el dinero de la semana en cinco minutos, en español e inglés. Suscríbase y reciba la Lista de Dinero 2027.</span></p>' +
    '<form action="https://app.kit.com/forms/10289646/subscriptions" method="post" target="_blank">' +
    '<label class="sr" for="nlx-email"><span class="en">Email address</span><span class="es">Correo electrónico</span></label>' +
    '<input id="nlx-email" type="email" name="email_address" required placeholder="you@email.com" autocomplete="email">' +
    '<button type="submit"><span class="en">Send Me Friday\'s Brief</span><span class="es">Quiero el Resumen</span></button></form>' +
    '<small><span class="en">Once a week. Unsubscribe any time.</span><span class="es">Una vez por semana. Cancele cuando quiera.</span></small>';
  var spot = main.querySelector("[data-nl]");
  function place() {
    if (spot) { spot.appendChild(s); return; }
    var rn = main.querySelector(".readnext");
    if (rn) main.insertBefore(s, rn); else main.appendChild(s);
  }
  place();
  if (window.CCRef) window.CCRef.scan();
  // article.js may add "Read Next" after this runs: keep the box above it
  if (!spot && !main.querySelector(".readnext")) {
    new MutationObserver(function (m, o) { var rn = main.querySelector(".readnext"); if (rn) { main.insertBefore(s, rn); o.disconnect(); } })
      .observe(main, { childList: true });
  }
})();
