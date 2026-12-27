/* checked.js: one line on tax and pay pages with the date we last checked the numbers and who published them.
   Change a date here only after checking that page's numbers against the source again. */
(function () {
  var D = "2026-12-27", IRS = ["the IRS", "el IRS"], SSA = ["Social Security", "el Seguro Social"], NJ = ["New Jersey", "Nueva Jersey"];
  var P = {
    "tax-calculator": [D, IRS, SSA, NJ], "calculadora-de-impuestos-trabajador-independiente": [D, IRS, SSA, NJ],
    "2027-paycheck-calculator": [D, IRS, SSA], "calculadora-de-sueldo-neto-2027": [D, IRS, SSA],
    "nj-employee-cost-calculator": [D, SSA, NJ], "costo-de-un-empleado-nueva-jersey": [D, SSA, NJ],
    "nj-minimum-wage-calculator": [D, NJ], "salario-minimo-nueva-jersey-2027": [D, NJ],
    "2027-tax-brackets": [D, IRS], "tramos-de-impuestos-2027": [D, IRS],
    "2027-401k-ira-limits": [D, IRS], "limites-401k-ira-2027": [D, IRS],
    "1099-checker": [D, IRS]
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
