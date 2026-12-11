"""One-time builder for /ask-nick (Ask Nick reader questions). Questions post to the site feedback Worker (task feedback, message starts with [Ask Nick]); read them in the feedback inbox. Re-run, then: python3 scripts/build_spanish_pages.py ask-nick"""
import json, re, html, sys
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
SLUG = "ask-nick"
src = open(R + "inflation-tracker.html", encoding="utf-8").read()
head = src[:src.index("<main>")]
foot = src[src.index("<footer", src.index("</main>")):]
old_es = json.loads(re.search(r"const ES=(\{.*?\});\n", foot, re.S).group(1))
ES = {}
for k in set(re.findall(r'data-t="([^"]+)"', head + foot[:foot.index("<script>\nconst ES=")])):
    if k in old_es:
        ES[k] = old_es[k]
foot = re.sub(r'<script src="/(odds|article)\.js[^"]*" defer></script>\n?', "", foot)

title = "Ask Nick: Send Your Money Question | Cuccio &amp; Co."
desc = "Send Nick your money question: budgets, debt, saving, taxes, prices, the Fed or the markets. Answers run in the Weekly Money Brief and here, in English and Spanish."
head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, head, count=1, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(desc), head, count=1)
head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://cuccioandco.com/%s">' % SLUG, head, count=1)
head = re.sub(r"<!--og-->.*?<!--/og-->", lambda m: (
    '<!--og--><meta property="og:type" content="website"><meta property="og:site_name" content="Cuccio &amp; Co.">'
    '<meta property="og:title" content="Ask Nick: Your Money Question"><meta property="og:description" content="{d}"><meta property="og:url" content="https://cuccioandco.com/{s}">'
    '<meta property="og:image" content="https://cuccioandco.com/img/share/default.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
    '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="Ask Nick: Your Money Question"><meta name="twitter:description" content="{d}">'
    '<meta name="twitter:image" content="https://cuccioandco.com/img/share/default.jpg"><!--/og-->').format(d=html.escape(desc), s=SLUG), head, count=1, flags=re.S)
head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)

def T(k, en, es, tag="span", attrs=""):
    ES[k] = es
    return '<%s data-t="%s"%s>%s</%s>' % (tag, k, attrs, en, tag)

CSS = """<style>
.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}
.askf{border:1px solid var(--rule);border-radius:14px;padding:20px;margin:22px 0}.askf label{display:block;font-weight:700;font-size:15px;margin:14px 0 6px}.askf label:first-child{margin-top:0}
.askf textarea,.askf input[type=text],.askf input[type=email]{width:100%;font:17px/1.5 "Public Sans",sans-serif;padding:12px;border:1px solid var(--rule);border-radius:10px;background:var(--bg);color:var(--ink);min-height:48px}.askf textarea{min-height:130px;resize:vertical}
.askf .two{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}@media(max-width:520px){.askf .two{grid-template-columns:1fr}}
.askf .ck{display:flex;gap:10px;align-items:flex-start;font-weight:500;font-size:15px;color:var(--soft)}.askf .ck input{width:22px;height:22px;margin-top:2px;flex:none}
.askf button{display:block;width:100%;background:#c8102e;color:#fff;font:800 18px "Public Sans",sans-serif;border:0;border-radius:999px;padding:15px;margin-top:18px;cursor:pointer;min-height:52px}.askf button:disabled{opacity:.6}
.askf .hp{position:absolute;left:-9999px}.askf .err{color:#c8102e;font-weight:600;min-height:1.2em;margin:8px 0 0}.askf .cnt{font-size:13px;color:var(--soft);text-align:right}
.done{background:var(--green2);border-radius:14px;padding:22px;margin:22px 0}.done h2{margin-top:0}
.steps{list-style:none;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.steps li{border-top:3px solid var(--green);padding-top:8px}.steps b{display:block}@media(max-width:560px){.steps{grid-template-columns:1fr}}
.src{font-size:14px;color:var(--soft)}
.qa{border-left:4px solid #c8102e;padding:4px 0 4px 16px;margin:14px 0 24px}.qa h3{margin:4px 0 8px;font-size:21px}.qa .qd{font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--soft);margin:0}.qa blockquote{margin:0 0 10px;font-size:19px;line-height:1.5}.qa cite{font-style:normal;font-weight:700;white-space:nowrap}
</style>"""

topics_en = ["Budget", "Debt", "Saving", "Taxes", "Prices", "The Fed", "Markets", "Business", "Other"]
topics_es = ["Presupuesto", "Deudas", "Ahorro", "Impuestos", "Precios", "La Fed", "Mercados", "Negocio", "Otro"]
opts = "".join('<option value="%s" data-t="o%d">%s</option>' % (e, i, e) for i, e in enumerate(topics_en))
for i, s in enumerate(topics_es):
    ES["o%d" % i] = s

main = "<main>" + CSS + """
<p class="wk-k">%s</p>
<h1>%s</h1>
<p class="lede">%s</p>
<form class="askf" id="askf" novalidate>
<label for="aq">%s</label>
<textarea id="aq" maxlength="1000" required></textarea><div class="cnt"><span id="acnt">0</span>/1000</div>
<label for="at">%s</label><select id="at" style="width:100%%;font:17px 'Public Sans',sans-serif;padding:12px;border:1px solid var(--rule);border-radius:10px;background:var(--bg);color:var(--ink);min-height:48px">%s</select>
<div class="two"><div><label for="an">%s</label><input type="text" id="an" maxlength="40" autocomplete="given-name"></div><div><label for="ac">%s</label><input type="text" id="ac" maxlength="60" autocomplete="address-level2"></div></div>
<label for="ae">%s</label><input type="email" id="ae" maxlength="120" autocomplete="email">
<input class="hp" type="text" id="aw" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="ck"><input type="checkbox" id="ap" checked> %s</label>
<button type="submit" id="ago">%s</button>
<p class="err" id="aerr" role="alert"></p>
</form>
<div class="done" id="adone" hidden><h2>%s</h2><p>%s</p><a class="btn" href="/newsletter">%s</a></div>
<section class="ans" id="answers"><h2>%s</h2>
<article class="qa" id="favorite-money-habit"><p class="qd">%s</p><h3>%s</h3><blockquote>%s</blockquote><p>%s</p><p class="src">%s</p><div id="vidslot"></div></article></section>
<h2>%s</h2>
<ol class="steps"><li>%s</li><li>%s</li><li>%s</li></ol>
<p class="src">%s</p>
</main>
""" % (
    T("k", "Ask Nick", "Pregúntele a Nick"),
    T("h", "Your Money Question, Answered", "Su Pregunta de Dinero, Respondida"),
    T("l", "Budgets, debt, saving, taxes, prices, the Fed, the markets. Send it in English or Spanish. The best questions get answered in the Weekly Money Brief.",
      "Presupuesto, deudas, ahorro, impuestos, precios, la Fed, la bolsa. Escriba en español o en inglés. Las mejores preguntas se responden en el Resumen Semanal de Dinero."),
    T("q", "Your question", "Su pregunta"), T("tp", "Topic", "Tema"), opts,
    T("n", "First name (optional)", "Nombre de pila (opcional)"), T("c", "City or state (optional)", "Ciudad o estado (opcional)"),
    T("e", "Email (optional, so we can tell you when it's answered)", "Correo (opcional, para avisarle cuando esté respondida)"),
    T("pm", "You may print my first name and city with the answer.", "Pueden publicar mi nombre de pila y ciudad con la respuesta."),
    T("go", "Send My Question", "Enviar Mi Pregunta"),
    T("dh", "Got It. Thank You!", "¡Recibida, Gracias!"),
    T("dp", "Answers run in the Weekly Money Brief every Friday. Get it in your inbox so you don't miss yours.",
      "Las respuestas salen en el Resumen Semanal de Dinero cada viernes. Recíbalo en su correo para no perderse la suya."),
    T("db", "Get the Money Brief", "Reciba el Resumen"),
    T("ah", "Answered", "Respondidas"),
    T("a1d", "Dec. 10, 2026 · Ask Nick #1", "10 de dic. de 2026 · Pregúntele a Nick #1"),
    T("a1q", "What's your favorite money habit?", "¿Cuál es su hábito de dinero favorito?"),
    T("a1a", "\u201cMy favorite money habit is skipping out on a bacon, egg and cheese in the morning. With inflation rising, it's no surprise that the cost of sandwiches is rising in the country. Stick to a coffee. It will do you right.\u201d <cite>— Nick</cite>",
      "\u201cMi hábito de dinero favorito es saltarme el sándwich de tocino, huevo y queso en la mañana. Con la inflación subiendo, no sorprende que el precio de los sándwiches esté subiendo en todo el país. Quédese con un café. Le hará bien.\u201d <cite>— Nick</cite>"),
    T("a1n", "<b>The numbers:</b> prices at restaurants and delis were up 4.0% in October 2026 from a year earlier. If your sandwich costs $6, skipping it on workdays keeps about $1,500 a year in your pocket ($6 × 5 days × 50 weeks). See what eggs, coffee and more cost now on <a href=\"/grocery-prices\">What Things Cost</a>.",
      "<b>Las cifras:</b> los precios en restaurantes y delis subieron 4.0% en octubre de 2026 frente a un año antes. Si su sándwich cuesta $6, saltárselo los días de trabajo le deja unos $1,500 al año en el bolsillo ($6 × 5 días × 50 semanas). Vea cuánto cuestan hoy los huevos, el café y más en <a href=\"/es/precios-de-comida-y-gasolina\">Lo Que Cuestan las Cosas</a>."),
    T("a1s", "Source: <a href=\"https://www.ers.usda.gov/data-products/food-price-outlook/summary-findings\" target=\"_blank\" rel=\"noopener\">USDA Food Price Outlook</a> (October 2026 compared with September 2025, since October 2025 data were not collected).",
      "Fuente: <a href=\"https://www.ers.usda.gov/data-products/food-price-outlook/summary-findings\" target=\"_blank\" rel=\"noopener\">USDA Food Price Outlook</a> (octubre de 2026 frente a septiembre de 2025, porque no se recolectaron datos de octubre de 2025)."),
    T("h2a", "How It Works", "Cómo Funciona"),
    T("s1", "<b>1. You ask</b>One question, any money topic.", "<b>1. Usted pregunta</b>Una pregunta, cualquier tema de dinero."),
    T("s2", "<b>2. Nick picks</b>The questions most people share go first.", "<b>2. Nick escoge</b>Primero van las preguntas que más gente comparte."),
    T("s3", "<b>3. The answer runs</b>In the Friday Money Brief, with the numbers and sources.", "<b>3. Sale la respuesta</b>En el Resumen del viernes, con las cifras y las fuentes."),
    T("disc", "Answers are general information, not personal investment, tax or legal advice. We never print last names or emails, and we don't share them. <a href=\"/privacy\">Privacy</a>.",
      "Las respuestas son información general, no asesoría personal de inversión, impuestos ni legal. Nunca publicamos apellidos ni correos, y no los compartimos. <a href=\"/privacy\">Privacidad</a>."),
)
ES["need"] = "Escriba su pregunta (al menos 10 letras)."
ES["err"] = "No se pudo enviar. Inténtelo de nuevo en un minuto o escriba a nick@cuccioandco.com."
ES["lim"] = "Gracias, ya recibimos varias preguntas suyas hoy."
ES["sending"] = "Enviando…"
JS = """<script>(function(){var f=document.getElementById('askf'),q=document.getElementById('aq'),c=document.getElementById('acnt'),er=document.getElementById('aerr'),go=document.getElementById('ago');
var M={en:{need:'Write your question first (at least 10 letters).',err:"Couldn't send. Please try again in a minute, or email nick@cuccioandco.com.",lim:'Thanks, we already got several questions from you today.',sending:'Sending…'}};
function t(k){return document.documentElement.lang==='es'?ES[k]:M.en[k]}
q.addEventListener('input',function(){c.textContent=q.value.length});
f.addEventListener('submit',function(e){e.preventDefault();var v=q.value.trim();if(v.length<10){er.textContent=t('need');q.focus();return}
er.textContent='';var lbl=go.innerHTML;go.disabled=true;go.textContent=t('sending');
var g=function(id){return document.getElementById(id).value.trim()},city=g('ac'),pub=document.getElementById('ap').checked,lang=document.documentElement.lang==='es'?'es':'en';
fetch('https://ovel.cuccio-nicholas.workers.dev/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({task:'feedback',rating:0,kind:'general',
message:'[Ask Nick] ['+g('at')+'] '+v+(city?' | City: '+city:'')+' | Print name+city: '+(pub?'yes':'no'),page:location.pathname,lang:lang,name:g('an'),email:g('ae'),website:g('aw'),contact_ok:!!g('ae'),quote_ok:pub})})
.then(function(r){if(r.status===429)throw 'limit';if(!r.ok)throw 'err';f.hidden=true;var d=document.getElementById('adone');d.hidden=false;d.scrollIntoView({behavior:'smooth',block:'center'});
try{window.gtag&&gtag('event','ask_question',{topic:g('at'),lang:lang})}catch(x){}})
.catch(function(k){go.disabled=false;go.innerHTML=lbl;er.textContent=k==='limit'?t('lim'):t('err')})});})();</script>
"""
es_js = "<script>\nconst ES=%s;\n" % json.dumps(ES, ensure_ascii=False)
foot = re.sub(r"<script>\nconst ES=\{.*?\};\n", lambda m: es_js, foot, count=1, flags=re.S)
# JS needs ES, which is declared in foot: put the form script after it
foot = foot.replace("</body>", JS + '<script src="/vids.js?v=1" defer></script>\n</body>', 1)
open(R + SLUG + ".html", "w", encoding="utf-8").write(head + main + foot)
print("ok")
