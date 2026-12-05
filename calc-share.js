/* Calculators: remember your last numbers on this device, and copy a link that opens the calculator with the same numbers. */
(function () {
  var calc = document.querySelector(".calc");
  if (!calc) return;
  var KEY = "calc:" + location.pathname.replace(/\/es\//, "/").replace(/\.html$/, "");
  function fields() {
    return Array.prototype.filter.call(calc.querySelectorAll("input[id],select[id]"), function (el) {
      return el.id !== "langSel" && !el.closest("form") && (el.tagName === "SELECT" || el.type === "number");
    });
  }
  function state() {
    var o = {};
    fields().forEach(function (el) { if (el.value !== "") o[el.id] = el.value; });
    return o;
  }
  function apply(o) {
    var any = false;
    fields().forEach(function (el) {
      if (!Object.prototype.hasOwnProperty.call(o, el.id)) return;
      var v = String(o[el.id]).slice(0, 20);
      if (el.tagName === "SELECT") {
        if (!Array.prototype.some.call(el.options, function (op) { return op.value === v; })) return;
      } else if (!/^-?\d*\.?\d*$/.test(v)) return;
      el.value = v; any = true;
      el.dispatchEvent(new Event("input", { bubbles: true }));
      el.dispatchEvent(new Event("change", { bubbles: true }));
    });
    return any;
  }
  function fromHash() {
    if (location.hash.indexOf("=") < 0) return null;
    var o = {}, p = new URLSearchParams(location.hash.slice(1));
    p.forEach(function (v, k) { o[k] = v; });
    return o;
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state())); } catch (e) {} }

  var es = function () { return (document.documentElement.lang || "").slice(0, 2) === "es"; };
  var T = {
    en: { copy: "Copy Link to These Numbers", copied: "Link copied. Anyone with it sees these numbers.", reset: "Start Over", kept: "Your last numbers are back. They stay on this device only." },
    es: { copy: "Copiar Enlace con Estos Números", copied: "Enlace copiado. Quien lo abra verá estos números.", reset: "Empezar de Nuevo", kept: "Volvieron tus últimos números. Solo se guardan en este dispositivo." }
  };
  var bar = document.createElement("div");
  bar.className = "calcshare";
  bar.innerHTML = '<button type="button" class="cs-copy"></button> <button type="button" class="cs-reset"></button><p class="cs-note" aria-live="polite"></p>';
  calc.appendChild(bar);
  var bCopy = bar.querySelector(".cs-copy"), bReset = bar.querySelector(".cs-reset"), note = bar.querySelector(".cs-note");
  var noteKey = "";
  function label() {
    var t = es() ? T.es : T.en;
    bCopy.textContent = t.copy; bReset.textContent = t.reset;
    if (noteKey) note.textContent = t[noteKey];
  }
  function say(k) { noteKey = k; label(); }
  label();
  new MutationObserver(label).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });

  var defaults = {};
  fields().forEach(function (el) { defaults[el.id] = el.defaultValue !== undefined && el.tagName !== "SELECT" ? el.defaultValue : (el.querySelector("option[selected]") || el.options[0] || {}).value; });

  bCopy.addEventListener("click", function () {
    var p = new URLSearchParams(), s = state();
    Object.keys(s).forEach(function (k) { p.set(k, s[k]); });
    var url = location.origin + location.pathname + (es() ? "?lang=es" : "") + "#" + p.toString();
    function done() { say("copied"); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () { prompt("", url); });
    else prompt("", url);
    try { history.replaceState(null, "", location.pathname + location.search + "#" + p.toString()); } catch (e) {}
  });
  bReset.addEventListener("click", function () {
    try { localStorage.removeItem(KEY); } catch (e) {}
    try { history.replaceState(null, "", location.pathname + location.search); } catch (e) {}
    apply(defaults); noteKey = ""; note.textContent = "";
  });

  var css = document.createElement("style");
  css.textContent = ".calcshare{margin-top:16px;padding-top:14px;border-top:1px solid var(--rule,#dfe7df)}" +
    ".calcshare button{font:inherit;font-size:14px;font-weight:700;border-radius:999px;padding:9px 16px;cursor:pointer;margin:0 6px 6px 0}" +
    ".cs-copy{background:var(--green,#14623f);color:#fff;border:1px solid var(--green,#14623f)}" +
    ".cs-reset{background:transparent;color:var(--green,#14623f);border:1px solid var(--rule,#cfdccf)}" +
    ".cs-note{margin:4px 2px 0;font-size:13px;opacity:.8;min-height:1em}";
  document.head.appendChild(css);

  function start() {
    var h = fromHash(), stored = null;
    if (!h) { try { stored = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) {} }
    if (h) apply(h);
    else if (stored && Object.keys(stored).some(function (k) { return String(stored[k]) !== String(defaults[k]); }) && apply(stored)) say("kept");
    calc.addEventListener("input", save);
    calc.addEventListener("change", save);
  }
  if (document.readyState === "complete") setTimeout(start, 0); else window.addEventListener("load", function () { setTimeout(start, 0); });
})();
