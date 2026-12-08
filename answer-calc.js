/* Calculators for the "answer" pages (one page per money question, EN + ES).
   The page's .calc[data-k] picks the math; inputs carry ids. Text language = <html lang>.
   Math matches scripts/build_answer_pages.py, which bakes the same answers into the HTML for search. */
(function () {
  var c = document.querySelector(".calc[data-k]");
  if (!c) return;
  var k = c.getAttribute("data-k"), es = (document.documentElement.lang || "").slice(0, 2) === "es";
  var $ = function (id) { return document.getElementById(id); };
  var num = function (id) { var v = +($(id) || {}).value; return isFinite(v) ? Math.max(0, v) : 0; };
  var usd0 = function (v) { return "$" + Math.round(isFinite(v) ? Math.max(0, v) : 0).toLocaleString("en-US"); };
  var T = es ? { y: ["año", "años"], m: ["mes", "meses"], never: "Nunca con este pago", need: "Pague más de ", mo: " al mes para bajar el saldo." }
             : { y: ["year", "years"], m: ["month", "months"], never: "Never at this payment", need: "Pay more than ", mo: " a month to cut the balance." };
  function pf(rate, n) { var r = rate / 1200; return r === 0 ? 1 / n : r / (1 - Math.pow(1 + r, -n)); }
  function span(n) { var y = Math.floor(n / 12), m = n % 12, o = []; if (y) o.push(y + " " + T.y[y > 1 ? 1 : 0]); if (m || !y) o.push(m + " " + T.m[m === 1 ? 0 : 1]); return o.join(" "); }
  function payoff(b, apr, p) { var r = apr / 1200; if (b <= 0) return { n: 0, i: 0 }; if (p <= b * r + 0.005) return null; var n = 0, i = 0; while (b > 0.005 && n < 1200) { var x = b * r; i += x; b = b + x - p; n++; } return { n: n, i: i }; }
  function fv(start, monthly, rate, years) { var r = rate / 1200, n = Math.round(years * 12); if (r === 0) return start + monthly * n; var g = Math.pow(1 + r, n); return start * g + monthly * (g - 1) / r; }
  var out = $("out"), sub = $("sub");
  function run() {
    if (k === "afford") {
      var inc = num("inc"), debt = num("debt"), d = Math.min(num("down"), 100) / 100, rate = num("rate"), tax = num("tax") / 100, ins = num("ins");
      var h = Math.max(0, Math.min(0.28 * inc / 12, 0.36 * inc / 12 - debt)), pmi = d < 0.2 ? 0.005 : 0;
      var den = (1 - d) * (pf(rate, 360) + pmi / 12) + tax / 12, P = den > 0 ? Math.max(0, (h - ins) / den) : 0;
      out.textContent = usd0(Math.round(P / 1000) * 1000);
      sub.textContent = es ? "Pago de vivienda de " + usd0(h) + " al mes, préstamo de " + usd0(P * (1 - d)) + ", enganche de " + usd0(P * d) + "."
                           : "A " + usd0(h) + " monthly housing payment, a " + usd0(P * (1 - d)) + " loan and " + usd0(P * d) + " down.";
    } else if (k === "payoff") {
      var a = payoff(num("bal"), num("apr"), num("pay"));
      if (!a) { out.textContent = T.never; sub.textContent = T.need + usd0(num("bal") * num("apr") / 1200 + 1) + T.mo; }
      else { out.textContent = span(a.n); sub.textContent = (es ? "Interés total: " : "Total interest: ") + usd0(a.i); }
    } else if (k === "mpay") {
      var L = num("loan"), n = num("yrs") * 12 || 360, pi = L * pf(num("rate"), n), ex = num("tax") / 12 + num("ins");
      out.textContent = usd0(pi);
      sub.textContent = es ? "Capital e interés. Con impuesto y seguro: " + usd0(pi + ex) + " al mes. Interés total: " + usd0(pi * n - L) + "."
                           : "Principal and interest. With tax and insurance: " + usd0(pi + ex) + " a month. Total interest: " + usd0(pi * n - L) + ".";
    } else if (k === "grow") {
      var s = num("start"), mo = num("monthly"), y = num("yrs"), f = fv(s, mo, num("rate"), y), put = s + mo * Math.round(y * 12);
      out.textContent = usd0(f);
      sub.textContent = es ? "Usted pone " + usd0(put) + ". Crecimiento: " + usd0(f - put) + "." : "You put in " + usd0(put) + ". Growth: " + usd0(f - put) + ".";
    } else if (k === "save") {
      var goal = num("goal"), yy = num("yrs"), r = num("rate"), st = num("start"), nn = Math.round(yy * 12), rr = r / 1200;
      var left = goal - st * (rr === 0 ? 1 : Math.pow(1 + rr, nn)), need = nn ? (rr === 0 ? left / nn : left * rr / (Math.pow(1 + rr, nn) - 1)) : 0;
      out.textContent = usd0(need) + (es ? " al mes" : " a month");
      sub.textContent = es ? "Usted pone " + usd0(st + Math.max(0, need) * nn) + ". El resto es crecimiento." : "You put in " + usd0(st + Math.max(0, need) * nn) + ". The rest is growth.";
    }
  }
  c.querySelectorAll("input").forEach(function (i) { i.addEventListener("input", run); });
  run();
})();
