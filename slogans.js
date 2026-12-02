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

/* Social links row under the footer slogan (all pages). */
(function () {
  function add() {
    var p = document.querySelector("footer .slogan");
    if (!p || document.querySelector(".socials")) return;
    var L = [
      ["YouTube", "https://www.youtube.com/@cuccioandco", '<path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1c.3-1.2.4-2.5.4-3.8s-.1-2.6-.4-3.8zM10 15V9l5.2 3z"/>'],
      ["TikTok", "https://www.tiktok.com/@cuccioandco", '<path d="M16.6 2h-3.4v13.4a2.9 2.9 0 1 1-2-2.8V9.1a6.3 6.3 0 1 0 5.4 6.3V8.6a7.6 7.6 0 0 0 4.4 1.4V6.6a4.4 4.4 0 0 1-4.4-4.6z"/>'],
      ["Instagram", "https://www.instagram.com/cuccio.and.co", '<path d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm4.9-8.9a1.1 1.1 0 1 1 0 2.2 1.1 1.1 0 0 1 0-2.2zM12 2c-2.7 0-3.1 0-4.1.1C3.7 2.3 2.3 3.7 2.1 7.9 2 8.9 2 9.3 2 12s0 3.1.1 4.1c.2 4.2 1.6 5.6 5.8 5.8 1 .1 1.4.1 4.1.1s3.1 0 4.1-.1c4.2-.2 5.6-1.6 5.8-5.8.1-1 .1-1.4.1-4.1s0-3.1-.1-4.1c-.2-4.2-1.6-5.6-5.8-5.8C15.1 2 14.7 2 12 2zm0 1.8c2.7 0 3 0 4 .1 3 .1 4 1.1 4.1 4.1.1 1 .1 1.3.1 4s0 3-.1 4c-.1 3-1.1 4-4.1 4.1-1 .1-1.3.1-4 .1s-3 0-4-.1c-3-.1-4-1.1-4.1-4.1-.1-1-.1-1.3-.1-4s0-3 .1-4C3.9 5 4.9 4 7.9 3.9c1-.1 1.3-.1 4.1-.1z"/>'],
      ["LinkedIn", "https://www.linkedin.com/company/cuccioandco/", '<path d="M20.4 2H3.6A1.6 1.6 0 0 0 2 3.6v16.8A1.6 1.6 0 0 0 3.6 22h16.8a1.6 1.6 0 0 0 1.6-1.6V3.6A1.6 1.6 0 0 0 20.4 2zM8 19H5V9.5h3zM6.5 8.2a1.7 1.7 0 1 1 0-3.5 1.7 1.7 0 0 1 0 3.5zM19 19h-3v-4.6c0-1.1 0-2.5-1.5-2.5s-1.8 1.2-1.8 2.4V19h-3V9.5h2.9v1.3a3.1 3.1 0 0 1 2.8-1.6c3 0 3.6 2 3.6 4.6z"/>']
    ];
    var d = document.createElement("div");
    d.className = "socials";
    d.innerHTML = L.map(function (x) {
      return '<a href="' + x[1] + '" target="_blank" rel="noopener" aria-label="' + x[0] + '" title="' + x[0] + '"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true">' + x[2] + "</svg></a>";
    }).join("");
    var s = document.createElement("style");
    s.textContent = ".socials{display:flex;gap:10px;margin:0 0 14px}.socials a{display:inline-flex!important;padding:0!important;margin:0!important;line-height:0!important;align-items:center;justify-content:center;width:38px;height:38px;border:1px solid currentColor;border-radius:50%;color:inherit;opacity:.85;transition:opacity .2s}.socials a:hover{opacity:1}";
    document.head.appendChild(s);
    var ta = getComputedStyle(p).textAlign;
    if (ta === "center") d.style.justifyContent = "center";
    p.parentNode.insertBefore(d, p.nextSibling);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", add); else add();
})();
