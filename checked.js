/* checked.js: one line on tax and pay pages with the date we last checked the numbers and who published them.
   Each page has its own date. Change one only after checking that page's numbers against the source again. */
(function () {
  var IRS = ["the IRS", "el IRS"], SSA = ["Social Security", "el Seguro Social"], NJ = ["New Jersey", "Nueva Jersey"];
  var P = {
    "tax-calculator": ["2026-12-27", IRS, SSA, NJ], "calculadora-de-impuestos-trabajador-independiente": ["2026-12-27", IRS, SSA, NJ],
    "2027-paycheck-calculator": ["2026-12-27", IRS, SSA], "calculadora-de-sueldo-neto-2027": ["2026-12-27", IRS, SSA],
    "nj-employee-cost-calculator": ["2026-12-27", SSA, NJ], "costo-de-un-empleado-nueva-jersey": ["2026-12-27", SSA, NJ],
    "nj-minimum-wage-calculator": ["2026-12-27", NJ], "salario-minimo-nueva-jersey-2027": ["2026-12-27", NJ],
    "2027-tax-brackets": ["2026-12-27", IRS], "tramos-de-impuestos-2027": ["2026-12-27", IRS],
    "2027-401k-ira-limits": ["2026-12-27", IRS], "limites-401k-ira-2027": ["2026-12-27", IRS],
    "1099-checker": ["2026-12-27", IRS],
    "mileage-calculator": ["2026-12-30", IRS], "calculadora-deduccion-de-millas": ["2026-12-30", IRS], "como-deducir-millas-negocio": ["2026-12-30", IRS]
  };
  var c = P[location.pathname.replace(/\/$/, "").split("/").pop().replace(/\.html$/, "")];
  if (!c) return;
  var at = document.querySelector("main .calc") || document.querySelector("main .lede, main h1");
  if (!at) return;
  var p = document.createElement("p");
  p.className = "ckd";
  p.style.cssText = "font-size:15px;line-height:1.5;margin:12px 0 0";
  function draw() {
    var es = document.documentElement.lang === "es", n = c.slice(1).map(function (x) { return x[es ? 1 : 0]; });
    var who = n.length > 1 ? n.slice(0, -1).join(", ") + (es ? " y " : " and ") + n[n.length - 1] : n[0];
    var d = new Date(c[0] + "T12:00:00").toLocaleDateString(es ? "es-US" : "en-US", { month: "long", day: "numeric", year: "numeric" });
    p.innerHTML = "✓ " + (es ? "Revisado el " + d + " con los números que publica" + (n.length > 1 ? "n " : " ") + who + '. <a href="/es/como-revisamos-los-numeros">Vea cómo</a>'
      : "Checked " + d + " against the numbers published by " + who + '. <a href="/how-we-check-our-numbers">See how</a>');
  }
  draw();
  at.insertAdjacentElement("afterend", p);
  new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
})();
