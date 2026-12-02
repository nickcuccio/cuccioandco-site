/* Cuccio & Co. slogans. Add new ones to both lists (same order). */
(function () {
  var S = {
    en: [
      "Clean Books. Clear Numbers. Made Simple.",
      "The Future of Business, Made Easy.",
      "Business Made Easy.",
      "Money Made Easy.",
      "Bookkeeping Made Easy.",
      "AI Made Easy.",
      "Markets Made Easy.",
      "Take Off With AI.",
      "Lift Off Your Business.",
      "Getting Paid Made Easy.",
      "AI Does the Work. You Work With a Person.",
      "Every Dollar, Accounted For.",
      "Good Books. Good Business.",
      "The Future Is Autonomous.",
      "Pre-Automated From Day One.",
      "Your Business, In Your Language."
    ],
    es: [
      "Libros Limpios. Números Claros. Así de Simple.",
      "El Futuro de los Negocios, Fácil.",
      "Los Negocios, Fácil.",
      "El Dinero, Fácil.",
      "La Contabilidad, Fácil.",
      "La IA, Fácil.",
      "Los Mercados, Fácil.",
      "Despegue con IA.",
      "Haga Despegar su Negocio.",
      "Cobrar, Fácil.",
      "La IA Hace el Trabajo. Usted Trabaja con una Persona.",
      "Cada Dólar, en su Lugar.",
      "Buenos Libros. Buen Negocio.",
      "El Futuro Es Autónomo.",
      "Pre-Automatizado Desde el Primer Día.",
      "Su Negocio, en su Idioma."
    ]
  };
  var css = ".slogan{font-weight:800;letter-spacing:.01em;margin:0 0 10px;min-height:1.4em;transition:opacity .4s}" +
    ".slogan.fade{opacity:0}@media (prefers-reduced-motion:reduce){.slogan{transition:none}}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  var els = document.querySelectorAll(".slogan"), i = /automation|ai-/.test(location.pathname) ? S.en.indexOf("AI Made Easy.") : 0;
  function lang() { return document.documentElement.lang === "es" ? "es" : "en"; }
  function show() { var t = S[lang()][i % S.en.length]; els.forEach(function (e) { e.textContent = t; }); }
  show();
  new MutationObserver(show).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  setInterval(function () {
    els.forEach(function (e) { e.classList.add("fade"); });
    setTimeout(function () { i++; show(); els.forEach(function (e) { e.classList.remove("fade"); }); }, 400);
  }, 4500);
})();
