/* Cuccio & Co. assistant: a chat panel opened from the Contact button (or its own button). */
(function () {
  "use strict";
  if (window.__ccAssistant) return; window.__ccAssistant = 1;
  var RELAY = "https://ovel.cuccio-nicholas.workers.dev";
  var KEY = "cc-assistant-chat";
  var T = {
    en: { item: "Ask our assistant", itemSub: "Answers in seconds", title: "Cuccio & Co. Assistant", sub: "Questions about templates, tools and money", privacy: "Do not share passwords, account numbers or other sensitive information. Chat history is stored in this tab; messages go to our AI service.", include: "Include numeric calculator inputs with my question", hi: "Hi! I'm the Cuccio & Co. assistant. Ask me about our Excel templates, our calculators or any money question for your business.", ph: "Type your question…", send: "Send", close: "Close", fresh: "New chat", wa: "See the Templates", err: "Sorry, I can't answer right now. Please try again in a little while.", limit: "You've reached today's limit. Please come back tomorrow.", chips: ["Which template should I start with?", "What's in the Money Kit?", "How much should I save for taxes?"], btn: "Ask us", hand: "Ready to get organized? Our Excel templates do the math for you, in English and Spanish.", handWa: "Get the Money Kit ($29)", handEm: "See all templates", waHi: "Hi Nicholas! I was chatting with your website assistant.", waQ: "My question: ", emSub: "Question from the website" },
    es: { item: "Pregunte a nuestro asistente", itemSub: "Respuestas en segundos", title: "Asistente de Cuccio & Co.", sub: "Preguntas sobre plantillas, herramientas y dinero", privacy: "No comparta contraseñas, números de cuenta ni otros datos confidenciales. El historial se guarda en esta pestaña; los mensajes se envían a nuestro servicio de IA.", include: "Incluir los datos numéricos de la calculadora con mi pregunta", hi: "¡Hola! Soy el asistente de Cuccio & Co. Pregúnteme sobre nuestras plantillas de Excel, nuestras calculadoras o cualquier pregunta de dinero para su negocio.", ph: "Escriba su pregunta…", send: "Enviar", close: "Cerrar", fresh: "Nuevo chat", wa: "Ver las Plantillas", err: "Perdón, no puedo responder ahora. Intente de nuevo en un rato.", limit: "Llegó al límite de hoy. Vuelva mañana.", chips: ["¿Con qué plantilla empiezo?", "¿Qué trae el Kit de Dinero?", "¿Cuánto guardo para impuestos?"], btn: "Pregúntenos", hand: "¿Listo para organizarse? Nuestras plantillas de Excel hacen las cuentas por usted, en inglés y español.", handWa: "Comprar el Kit de Dinero ($29)", handEm: "Ver todas las plantillas", waHi: "¡Hola Nicholas! Estaba hablando con el asistente de su sitio web.", waQ: "Mi pregunta: ", emSub: "Pregunta desde el sitio web" }
  };
  var PAGE = {
    templates: [["Which template should I start with?", "What's the difference between Simple and Pro?"], ["¿Con qué plantilla empiezo?", "¿Cuál es la diferencia entre Simple y Pro?"]],
    "tax-calculator": [["Can you help me read my result?", "How much should I set aside for taxes?"], ["¿Me ayuda a entender mi resultado?", "¿Cuánto debo apartar para impuestos?"]],
    checkup: [["What does my score mean?"], ["¿Qué significa mi puntaje?"]]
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
    "#ccA .privacy{margin:0;padding:7px 14px;background:#fff;color:#333;font-size:12px;line-height:1.4}#ccA .share-inputs{display:flex;align-items:center;gap:8px;padding:5px 14px;background:#fff;color:#333;font-size:13px}#ccA .share-inputs input{flex:none;width:20px;height:20px;padding:0;accent-color:#14623f}#ccA .f a,#ccA .f button{color:#14623f;font:600 12.5px inherit;background:none;border:0;padding:0;cursor:pointer;text-decoration:underline}" +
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
    '<p class="privacy"></p><label class="share-inputs"><input type="checkbox" autocomplete="off"><span></span></label>' +
    '<form><input maxlength="1000" autocomplete="off"><button type="submit"></button></form>' +
    '<div class="f"><a class="wa" href="/templates"></a><button type="button" class="nw"></button></div>';
  document.body.appendChild(box);
  var log = box.querySelector(".log"), input = box.querySelector("form input"), include = box.querySelector(".share-inputs input"), chips = box.querySelector(".chips");
  var msgs = []; try { localStorage.removeItem(KEY); } catch (e) {}
  try { var saved = JSON.parse(sessionStorage.getItem(KEY) || "[]"); if (Array.isArray(saved)) msgs = saved.filter(function (m) { return m && (m.role === "user" || m.role === "assistant") && typeof m.content === "string"; }).slice(-20); } catch (e) {}
  var busy = false;
  function save() { try { sessionStorage.setItem(KEY, JSON.stringify(msgs.slice(-20))); } catch (e) {} }
  function summary() {
    var L = t(), qs = msgs.filter(function (m) { return m.role === "user"; }).map(function (m) { return m.content; });
    var body = L.waHi + (qs.length ? "\n\n" + L.waQ + qs.slice(-3).join(" / ") : "") + "\n\n(" + location.pathname + ")";
    return body.slice(0, 1500);
  }
  function waUrl() { return "https://wa.me/15512458522?text=" + encodeURIComponent(summary()); }
  function emUrl() { return "mailto:nick@cuccioandco.com?subject=" + encodeURIComponent("Cuccio & Co. — " + t().emSub) + "&body=" + encodeURIComponent(summary()); }
  // Only share visible numeric inputs, and only when the visitor opts in for this question.
  function screen() {
    if (!include.checked) return "";
    include.checked = false;
    try {
      var main = document.querySelector("main") || document.body, out = [];
      main.querySelectorAll('input[type="number"],input[inputmode="decimal"],input[inputmode="numeric"]').forEach(function (el) {
        if (!el.offsetParent || el.closest("#ccA,nav,header,footer") || out.length >= 30) return;
        var label = (el.labels && el.labels[0]) || el.closest("label");
        var name = label ? label.textContent : (el.getAttribute("aria-label") || el.placeholder || "");
        if (!name.trim() || /password|pin\b|ssn|routing|account\s*(number|no\.?|#)|card\s*(number|no\.?|#)|phone|email|social security|contrase|cuenta|tarjeta|teléfono|correo/i.test(name + " " + el.name + " " + el.id)) return;
        var value = String(el.value || "").trim();
        if (value && /^[-+]?\d+(?:[.,]\d+)?$/.test(value) && value.length <= 20) out.push(name.replace(/\s+/g," ").trim().slice(0,60) + ": " + value);
      });
      return out.length ? "Calculator inputs shared by the visitor:\n" + out.join("\n") : "";
    } catch (e) { return ""; }
  }
  var handShown = false;
  function handCard() {
    if (handShown) return; handShown = true; var L = t();
    var c = document.createElement("div"); c.className = "hand";
    c.innerHTML = "<p>" + esc(L.hand) + '</p><div class="r"><a class="w" target="_blank" rel="noopener"></a><a class="e"></a></div>';
    c.querySelector(".w").textContent = L.handWa; c.querySelector(".w").href = "https://cuccio.gumroad.com/l/money-kit";
    c.querySelector(".e").textContent = L.handEm; c.querySelector(".e").href = "/templates";
    log.appendChild(c); log.scrollTop = log.scrollHeight;
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function linkify(s) {
    var text = String(s == null ? "" : s), out = "", end = 0, m;
    var tokens = /(https?:\/\/[^\s)<>"']+)|(^|[\s(])(\/[a-z0-9\-\/.#?=]*[a-z0-9\/#])|(\(551\) 245-8522)/gi;
    while ((m = tokens.exec(text))) {
      out += esc(text.slice(end, m.index));
      if (m[4]) {
        out += '<a href="https://wa.me/15512458522" target="_blank" rel="noopener">' + esc(m[4]) + '</a>';
      } else if (m[3] && !m[3].startsWith("//")) {
        out += esc(m[2]) + '<a href="' + esc(m[3]) + '">' + esc(m[3]) + '</a>';
      } else if (m[1]) {
        var u = null;
        try { u = new URL(m[1]); } catch (e) {}
        var trusted = u && u.protocol === "https:" && !u.username && !u.password && !u.port &&
          ["cuccioandco.com", "www.cuccioandco.com", "wa.me", "cuccio.gumroad.com"].includes(u.hostname);
        out += trusted ? '<a href="' + esc(u.href) + '" target="_blank" rel="noopener">' + esc(m[1]) + '</a>' : esc(m[0]);
      } else { out += esc(m[0]); }
      end = tokens.lastIndex;
    }
    return out + esc(text.slice(end));
  }
  function bubble(role, text) { var d = document.createElement("div"); d.className = "m " + (role === "user" ? "u" : "a"); if (role === "user") d.textContent = text; else d.innerHTML = linkify(text); log.appendChild(d); log.scrollTop = log.scrollHeight; return d; }
  function draw() {
    var L = t();
    box.querySelector(".tt").textContent = L.title; box.querySelector(".ts").textContent = L.sub;
    box.querySelector(".privacy").textContent = L.privacy; box.querySelector(".share-inputs span").textContent = L.include;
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
    q = (q || "").trim(); if (!q || busy) return; busy = true; box.querySelector(".nw").disabled = true; input.value = ""; chips.innerHTML = "";
    msgs.push({ role: "user", content: q }); save(); bubble("user", q);
    var w = bubble("assistant", ""); w.innerHTML = '<span class="dots"><span></span><span></span><span></span></span>';
    fetch(RELAY, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ task: "chat", messages: msgs.slice(-12), page: location.pathname, title: document.title + (lang() === "es" ? " (visitor reading in Spanish)" : ""), screen: screen() }) })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (res) {
        if (res.ok && res.j.text) {
          msgs.push({ role: "assistant", content: res.j.text }); save(); w.innerHTML = linkify(res.j.text);
          var nu = msgs.filter(function (m) { return m.role === "user"; }).length;
          if (nu >= 3 || /price|cost|how much|template|excel|kit|track|organi[sz]|buy|start|precio|cuesta|cu[aá]nto|plantilla|kit|comprar|empez|organiz/i.test(q)) handCard();
        }
        else { msgs.pop(); save(); w.innerHTML = linkify(res.j && res.j.error === "limit_user" ? t().limit : t().err); }
      })
      .catch(function () { msgs.pop(); save(); w.innerHTML = linkify(t().err); })
      .then(function () { busy = false; box.querySelector(".nw").disabled = false; log.scrollTop = log.scrollHeight; });
  }
  function open() { box.classList.add("on"); var m = document.getElementById("cfabm"); if (m) { m.hidden = true; var b = document.getElementById("cfabb"); if (b) b.setAttribute("aria-expanded", "false"); } setTimeout(function () { input.focus(); }, 50); }
  function close() { box.classList.remove("on"); }
  box.querySelector(".x").onclick = close;
  box.querySelector("form").onsubmit = function (e) { e.preventDefault(); ask(input.value); };
  box.querySelector(".nw").onclick = function () { if (busy) return; msgs = []; try { sessionStorage.removeItem(KEY); } catch(e) {} include.checked = false; handShown = false; draw(); };
  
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
