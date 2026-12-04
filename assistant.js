/* Cuccio & Co. assistant: a chat panel opened from the Contact button (or its own button). */
(function () {
  "use strict";
  if (window.__ccAssistant) return; window.__ccAssistant = 1;
  var RELAY = "https://ovel.cuccio-nicholas.workers.dev";
  var KEY = "cc-assistant-chat";
  var T = {
    en: { item: "Ask our assistant", itemSub: "Answers in seconds", title: "Cuccio & Co. Assistant", sub: "Questions about bookkeeping, payroll, prices", hi: "Hi! I'm the Cuccio & Co. assistant. Ask me about bookkeeping, payroll, starting a business or our prices.", ph: "Type your question…", send: "Send", close: "Close", fresh: "New chat", wa: "Message Nicholas on WhatsApp", err: "Sorry, I can't answer right now. Message us on WhatsApp: (551) 245-8522.", limit: "You've reached today's limit. Message us on WhatsApp: (551) 245-8522.", chips: ["How much is bookkeeping?", "I'm behind on my books", "Help me start an LLC"], btn: "Ask us", hand: "Want Nicholas to take it from here? Send him this chat and he'll reply in writing, usually within one business day.", handWa: "Send on WhatsApp", handEm: "Send by email", waHi: "Hi Nicholas! I was chatting with your website assistant.", waQ: "My question: ", emSub: "Question from the website" },
    es: { item: "Pregunte a nuestro asistente", itemSub: "Respuestas en segundos", title: "Asistente de Cuccio & Co.", sub: "Preguntas sobre contabilidad, nómina, precios", hi: "¡Hola! Soy el asistente de Cuccio & Co. Pregúnteme sobre contabilidad, nómina, cómo abrir un negocio o nuestros precios.", ph: "Escriba su pregunta…", send: "Enviar", close: "Cerrar", fresh: "Nuevo chat", wa: "Escríbale a Nicholas por WhatsApp", err: "Perdón, no puedo responder ahora. Escríbanos por WhatsApp: (551) 245-8522.", limit: "Llegó al límite de hoy. Escríbanos por WhatsApp: (551) 245-8522.", chips: ["¿Cuánto cuesta la contabilidad?", "Estoy atrasado con mis cuentas", "Quiero abrir una LLC"], btn: "Pregúntenos", hand: "¿Quiere que Nicholas siga desde aquí? Envíele este chat y le responderá por escrito, normalmente en un día hábil.", handWa: "Enviar por WhatsApp", handEm: "Enviar por correo", waHi: "¡Hola Nicholas! Estaba hablando con el asistente de su sitio web.", waQ: "Mi pregunta: ", emSub: "Pregunta desde el sitio web" }
  };
  var PAGE = {
    payroll: [["How much is payroll for 5 people?", "What do I need to start payroll?"], ["¿Cuánto cuesta la nómina para 5 personas?", "¿Qué necesito para empezar la nómina?"]],
    cleanup: [["I'm a year behind. What does it cost?", "What do you need from me?"], ["Tengo un año atrasado. ¿Cuánto cuesta?", "¿Qué necesita de mí?"]],
    "business-setup": [["Should I form an LLC?", "How much is setup?"], ["¿Debo formar una LLC?", "¿Cuánto cuesta abrir el negocio?"]],
    "real-estate": [["I have 3 rentals. Which plan fits?", "What is the Deal Check?"], ["Tengo 3 rentas. ¿Qué plan me conviene?", "¿Qué es el Deal Check?"]],
    capital: [["How do I get loan-ready?", "Can you review a loan offer?"], ["¿Cómo me preparo para un préstamo?", "¿Pueden revisar una oferta de préstamo?"]],
    websites: [["What comes with a website?", "Can you fix my Google listing?"], ["¿Qué incluye un sitio web?", "¿Pueden arreglar mi perfil de Google?"]],
    advisory: [["Are my prices too low?", "What is the 90-Day Growth Plan?"], ["¿Mis precios están muy bajos?", "¿Qué es el plan de 90 días?"]],
    checkup: [["What happens in a Money Check-Up?"], ["¿Qué incluye el chequeo de dinero?"]],
    templates: [["Which template should I start with?"], ["¿Con qué plantilla empiezo?"]],
    "tax-calculator": [["How much should I set aside for taxes?"], ["¿Cuánto debo apartar para impuestos?"]]
  };
  function pageChips(i) {
    var k = location.pathname.replace(/^\/|\.html$|\/$/g, "");
    if (/calculator|checker|maker|planner/.test(k) && !PAGE[k]) return i ? ["¿Me ayuda a entender mi resultado?"] : ["Can you help me read my result?"];
    return PAGE[k] ? PAGE[k][i] : null;
  }
  function lang() { return (document.documentElement.lang || "en").slice(0, 2) === "es" ? "es" : "en"; }
  function t() { return T[lang()]; }
  var css = document.createElement("style");
  css.textContent =
    "#ccA{position:fixed;right:18px;bottom:76px;z-index:60;width:min(380px,calc(100vw - 24px));height:min(560px,calc(100vh - 110px));background:#fffaf3;border:1px solid #dde7e2;border-radius:20px;box-shadow:0 20px 50px rgba(13,63,41,.25);display:none;flex-direction:column;overflow:hidden;font:15px/1.5 'Public Sans',system-ui,sans-serif;color:#11181c}" +
    "#ccA.on{display:flex}" +
    "#ccA .h{display:flex;align-items:center;gap:10px;background:#0d3f29;color:#fff;padding:12px 14px}" +
    "#ccA .h b{display:block;font-size:15.5px}#ccA .h small{display:block;opacity:.8;font-size:12.5px}" +
    "#ccA .av{width:34px;height:34px;border-radius:50%;background:#fffaf3;color:#0d3f29;display:grid;place-items:center;font:800 13px 'Public Sans',sans-serif;flex:none;border:2px solid #c8102e}" +
    "#ccA .x{margin-left:auto;background:none;border:0;color:#fff;font-size:24px;line-height:1;cursor:pointer;padding:4px 6px}" +
    "#ccA .log{flex:1;overflow:auto;padding:14px;display:flex;flex-direction:column;gap:10px}" +
    "#ccA .m{max-width:86%;padding:10px 13px;border-radius:16px;white-space:pre-wrap;word-break:break-word}" +
    "#ccA .m.a{background:#edf5ee;align-self:flex-start;border-bottom-left-radius:5px}" +
    "#ccA .m.u{background:#14623f;color:#fff;align-self:flex-end;border-bottom-right-radius:5px}" +
    "#ccA .m a{color:#14623f;font-weight:700}" +
    "#ccA .chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 8px}" +
    "#ccA .chip{border:1px solid #cfe0d6;background:#fff;color:#0d3f29;border-radius:999px;padding:7px 12px;font:600 13px inherit;cursor:pointer}" +
    "#ccA .chip:hover{border-color:#14623f}" +
    "#ccA form{display:flex;gap:8px;padding:10px 12px;border-top:1px solid #e4ede8;background:#fff}" +
    "#ccA input{flex:1;min-width:0;border:1.5px solid #cfe0d6;border-radius:999px;padding:10px 14px;font:16px inherit;background:#fffaf3;color:#11181c}" +
    "#ccA input:focus{outline:2px solid #14623f;border-color:transparent}" +
    "#ccA form button{border:0;border-radius:999px;background:#0d3f29;color:#fff;font:700 14px inherit;padding:0 16px;cursor:pointer}" +
    "#ccA .f{display:flex;justify-content:space-between;gap:8px;padding:6px 14px 10px;background:#fff;font-size:12.5px}" +
    "#ccA .f a,#ccA .f button{color:#14623f;font:600 12.5px inherit;background:none;border:0;padding:0;cursor:pointer;text-decoration:underline}" +
    "#ccA .dots span{display:inline-block;width:7px;height:7px;margin:0 2px;border-radius:50%;background:#14623f;animation:ccd 1s infinite}" +
    "#ccA .dots span:nth-child(2){animation-delay:.15s}#ccA .dots span:nth-child(3){animation-delay:.3s}" +
    "@keyframes ccd{0%,100%{opacity:.25}50%{opacity:1}}" +
    "#ccAbtn{position:fixed;right:18px;bottom:18px;z-index:50;background:#0d3f29;color:#fff;border:0;border-radius:999px;padding:11px 16px;font:600 15px 'Public Sans',sans-serif;cursor:pointer;box-shadow:0 6px 18px rgba(0,0,0,.2)}" +
    "#cfabm a.ccai b{color:#0d3f29}#cfabm a.ccai{background:#edf5ee}" +
    "#ccA .hand{align-self:stretch;background:#fff;border:1px solid #cfe0d6;border-left:4px solid #c8102e;border-radius:14px;padding:11px 12px;font-size:14px}" +
    "#ccA .hand p{margin:0 0 8px}#ccA .hand .r{display:flex;gap:8px;flex-wrap:wrap}" +
    "#ccA .hand a{border-radius:999px;padding:8px 14px;font:700 13.5px inherit;text-decoration:none}" +
    "#ccA .hand a.w{background:#14623f;color:#fff}#ccA .hand a.e{border:1.5px solid #14623f;color:#14623f}" +
    "@media print{#ccA,#ccAbtn{display:none!important}}";
  document.head.appendChild(css);

  var box = document.createElement("div"); box.id = "ccA"; box.setAttribute("role", "dialog");
  box.innerHTML = '<div class="h"><span class="av">C&amp;Co</span><span><b class="tt"></b><small class="ts"></small></span><button type="button" class="x" aria-label="Close">×</button></div>' +
    '<div class="log" aria-live="polite"></div><div class="chips"></div>' +
    '<form><input maxlength="1000" autocomplete="off"><button type="submit"></button></form>' +
    '<div class="f"><a class="wa" target="_blank" rel="noopener" href="https://wa.me/15512458522"></a><button type="button" class="nw"></button></div>';
  document.body.appendChild(box);
  var log = box.querySelector(".log"), input = box.querySelector("input"), chips = box.querySelector(".chips");
  var msgs = []; try { msgs = JSON.parse(localStorage.getItem(KEY) || "[]") || []; } catch (e) {}
  var busy = false;
  function save() { try { localStorage.setItem(KEY, JSON.stringify(msgs.slice(-20))); } catch (e) {} }
  function summary() {
    var L = t(), qs = msgs.filter(function (m) { return m.role === "user"; }).map(function (m) { return m.content; });
    var body = L.waHi + (qs.length ? "\n\n" + L.waQ + qs.slice(-3).join(" / ") : "") + "\n\n(" + location.pathname + ")";
    return body.slice(0, 1500);
  }
  function waUrl() { return "https://wa.me/15512458522?text=" + encodeURIComponent(summary()); }
  function emUrl() { return "mailto:nick@cuccioandco.com?subject=" + encodeURIComponent("Cuccio & Co. — " + t().emSub) + "&body=" + encodeURIComponent(summary()); }
  function screen() {
    try {
      var root = document.querySelector("main") || document.body, skip = "#ccA,#ccs,#cfab,nav,header,footer";
      var f = [].filter.call(root.querySelectorAll("input,select,textarea"), function (el) { return !el.closest(skip) && el.type !== "hidden" && el.type !== "search" && el.offsetParent; });
      var out = [];
      f.slice(0, 30).forEach(function (el) {
        var lb = (el.id && document.querySelector('label[for="' + el.id + '"]')) || el.closest("label"), name = "";
        if (lb) { var c = lb.cloneNode(true); [].forEach.call(c.querySelectorAll("input,select,textarea,option"), function (x) { x.remove(); }); name = c.textContent; }
        if (!name.trim()) name = el.getAttribute("aria-label") || el.name || el.placeholder || el.id || "";
        var v = el.tagName === "SELECT" ? (el.options[el.selectedIndex] || {}).text : (el.type === "checkbox" || el.type === "radio") ? (el.checked ? "yes" : "no") : el.value;
        out.push(name.replace(/\s+/g, " ").trim().slice(0, 60) + ": " + String(v || "").slice(0, 80));
      });
      var box = f.length ? f[0].parentNode : null;
      while (box && box !== root && f.some(function (el) { return !box.contains(el); })) box = box.parentNode;
      while (box && box !== root && box.parentNode && box.parentNode !== root && box.parentNode.innerText.length < 1800) box = box.parentNode;
      var txt = ((box && box.innerText) || ((document.querySelector("h1") || {}).innerText || "") + "\n" + root.innerText.slice(0, 900)).replace(/\n{2,}/g, "\n");
      return ((out.length ? "Inputs:\n" + out.join("\n") + "\n\nOn screen:\n" : "") + txt).slice(0, 2000);
    } catch (e) { return ""; }
  }
  var handShown = false;
  function handCard() {
    if (handShown) return; handShown = true; var L = t();
    var c = document.createElement("div"); c.className = "hand";
    c.innerHTML = "<p>" + esc(L.hand) + '</p><div class="r"><a class="w" target="_blank" rel="noopener"></a><a class="e"></a></div>';
    c.querySelector(".w").textContent = L.handWa; c.querySelector(".w").href = waUrl();
    c.querySelector(".e").textContent = L.handEm; c.querySelector(".e").href = emUrl();
    log.appendChild(c); log.scrollTop = log.scrollHeight;
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function linkify(s) {
    return esc(s).replace(/(https?:\/\/[^\s)<]+)|(^|[\s(])(\/[a-z0-9\-\/.#?=]*[a-z0-9\/#])/gi, function (m, full, lead, path) {
      if (path) return lead + '<a href="' + path + '">' + path + "</a>";
      return /^https:\/\/((www\.)?cuccioandco\.com|wa\.me|cuccio\.gumroad\.com)\//.test(full) ? '<a href="' + full + '" target="_blank" rel="noopener">' + full + "</a>" : full;
    }).replace(/\(551\) 245-8522/g, '<a href="https://wa.me/15512458522" target="_blank" rel="noopener">(551) 245-8522</a>');
  }
  function bubble(role, text) { var d = document.createElement("div"); d.className = "m " + (role === "user" ? "u" : "a"); if (role === "user") d.textContent = text; else d.innerHTML = linkify(text); log.appendChild(d); log.scrollTop = log.scrollHeight; return d; }
  function draw() {
    var L = t();
    box.querySelector(".tt").textContent = L.title; box.querySelector(".ts").textContent = L.sub;
    box.querySelector(".x").setAttribute("aria-label", L.close); box.setAttribute("aria-label", L.title);
    input.placeholder = L.ph; input.setAttribute("aria-label", L.ph);
    box.querySelector("form button").textContent = L.send;
    box.querySelector(".wa").textContent = L.wa; box.querySelector(".nw").textContent = L.fresh;
    log.innerHTML = ""; handShown = false; bubble("assistant", L.hi); msgs.forEach(function (m) { bubble(m.role, m.content); });
    var pc = pageChips(lang() === "es" ? 1 : 0), list = pc ? pc.concat(L.chips).slice(0, 3) : L.chips;
    chips.innerHTML = ""; if (!msgs.length) list.forEach(function (c) { var b = document.createElement("button"); b.type = "button"; b.className = "chip"; b.textContent = c; b.onclick = function () { ask(c); }; chips.appendChild(b); });
    var it = document.querySelector("#cfabm a.ccai"); if (it) { it.querySelector("b").textContent = L.item; it.querySelector("span").textContent = L.itemSub; }
    if (btn) btn.textContent = L.btn;
  }
  function ask(q) {
    q = (q || "").trim(); if (!q || busy) return; busy = true; input.value = ""; chips.innerHTML = "";
    msgs.push({ role: "user", content: q }); save(); bubble("user", q);
    var w = bubble("assistant", ""); w.innerHTML = '<span class="dots"><span></span><span></span><span></span></span>';
    fetch(RELAY, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ task: "chat", messages: msgs.slice(-12), page: location.pathname, title: document.title + (lang() === "es" ? " (visitor reading in Spanish)" : ""), screen: screen() }) })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) {
        if (res.ok && res.j.text) {
          msgs.push({ role: "assistant", content: res.j.text }); save(); w.innerHTML = linkify(res.j.text);
          var nu = msgs.filter(function (m) { return m.role === "user"; }).length;
          if (nu >= 2 || /price|cost|how much|start|sign up|hire|behind|catch up|setup|set up|llc|payroll|precio|cuesta|cu[aá]nto|empez|contratar|atrasad|abrir|n[oó]mina/i.test(q)) handCard();
        }
        else { msgs.pop(); save(); w.innerHTML = linkify(res.j && res.j.error === "limit_user" ? t().limit : t().err); }
      })
      .catch(function () { msgs.pop(); save(); w.innerHTML = linkify(t().err); })
      .then(function () { busy = false; log.scrollTop = log.scrollHeight; });
  }
  function open() { box.classList.add("on"); var m = document.getElementById("cfabm"); if (m) { m.hidden = true; var b = document.getElementById("cfabb"); if (b) b.setAttribute("aria-expanded", "false"); } setTimeout(function () { input.focus(); }, 50); }
  function close() { box.classList.remove("on"); }
  box.querySelector(".x").onclick = close;
  box.querySelector("form").onsubmit = function (e) { e.preventDefault(); ask(input.value); };
  box.querySelector(".nw").onclick = function () { msgs = []; save(); handShown = false; draw(); };
  box.querySelector(".wa").addEventListener("click", function () { this.href = msgs.length ? waUrl() : "https://wa.me/15512458522"; });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && box.classList.contains("on")) close(); });

  var btn = null, menu = document.getElementById("cfabm");
  if (menu) {
    var a = document.createElement("a"); a.href = "#ask"; a.className = "ccai"; a.innerHTML = "<b></b><span></span>";
    a.addEventListener("click", function (e) { e.preventDefault(); open(); });
    menu.insertBefore(a, menu.firstChild);
  } else {
    btn = document.createElement("button"); btn.type = "button"; btn.id = "ccAbtn"; btn.onclick = function () { box.classList.contains("on") ? close() : open(); };
    document.body.appendChild(btn);
  }
  document.addEventListener("click", function (e) { var l = e.target.closest && e.target.closest('a[href$="#ask"]'); if (l && !l.classList.contains("ccai")) { e.preventDefault(); open(); } });
  new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  draw();
  window.CCAssistant = { open: open, ask: function (q) { open(); ask(q); } };
  if (location.hash === "#ask") setTimeout(open, 300);
})();
