"""Builder for /custom-spreadsheet (made-to-order Excel service).
Requests post to the site feedback Worker (task feedback, message starts with [Custom Sheet]); read them in the feedback inbox.
Edit the prices or text here, then: python3 scripts/build_custom_sheet.py && python3 scripts/build_spanish_pages.py custom-spreadsheet"""
import json, re, html, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
SLUG = "custom-spreadsheet"
PRICES = {"simple": 79, "tracker": 149, "full": 299}

src = open(R + "ask-nick.html", encoding="utf-8").read()
head = src[:src.index("<main>")]
foot = src[src.index("<footer", src.index("</main>")):]
old_es = json.loads(re.search(r"const ES=(\{.*?\});\n", foot, re.S).group(1))
ES = {k: old_es[k] for k in ("nav", "nav2", "nav3")}
foot = foot[:foot.index("<script>(function(){var f=document.getElementById('askf')")]  # shared footer only, not Ask Nick's form code

title = "Custom Excel Spreadsheet, Built for You: From $%d | Cuccio &amp; Co." % PRICES["simple"]
og = "Custom Excel Spreadsheets, Built for You"
desc = "Tell us what you need to track. We build the Excel file for a set price: $%d, $%d or $%d. You see the price in writing before you pay. English or Spanish." % tuple(PRICES.values())
url = "https://cuccioandco.com/" + SLUG
head = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % title, head, count=1, flags=re.S)
for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*'):
    head = re.sub(pat, lambda m: m.group(1) + html.escape(desc), head)
for pat in (r'(<meta property="og:title" content=")[^"]*', r'(<meta name="twitter:title" content=")[^"]*'):
    head = re.sub(pat, lambda m: m.group(1) + og, head)
head = head.replace("https://cuccioandco.com/ask-nick", url)
head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)


def T(k, en, es, tag="span", attrs=""):
    ES[k] = es
    return '<%s data-t="%s"%s>%s</%s>' % (tag, k, attrs, en, tag)


CSS = """<style>
.k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:light-dark(#c8102e,#ff8d9b);margin:0 0 8px}
.ex{margin:30px 0 0}
.ex-p{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.ex-p button{font:700 15px "Public Sans",sans-serif;min-height:44px;padding:0 16px;border-radius:999px;border:1.5px solid var(--rule);background:transparent;color:var(--ink);cursor:pointer}
.ex-p button[aria-pressed=true]{background:#0d3f29;border-color:#0d3f29;color:#fff}
.ask{font-size:20px;line-height:1.45;margin:0 0 14px;padding-left:16px;border-left:4px solid #c8102e;min-height:3em}
.xl{border:1px solid #b9cfc2;border-radius:12px;overflow:hidden;background:#fff;color:#11181c;box-shadow:0 24px 48px -30px rgba(15,81,53,.5)}
.xl-f{display:flex;align-items:center;gap:10px;background:#f3f7f4;border-bottom:1px solid #cfded5;padding:9px 12px;font:14px/1.4 ui-monospace,Menlo,Consolas,monospace}
.xl-f b{color:#14623f}.xl-f span{overflow-wrap:anywhere}
.xl table{width:100%;border-collapse:collapse;font-size:16px}
.xl th{background:#f3f7f4;color:#4a5a55;font-weight:600;font-size:13px;border:1px solid #dbe6df;padding:3px 8px;text-align:center}
.xl tbody th{width:34px}
.xl td{border:1px solid #dbe6df;padding:0 10px;height:46px}
.xl td:last-child{width:38%;padding:0}
.xl input{width:100%;height:46px;border:0;border-radius:0;background:#fff6c9;color:#11181c;font:600 17px "Public Sans",sans-serif;text-align:right;padding:0 12px}
.xl .r td{background:#edf5ee;font-weight:800;color:#0d3f29}.xl .r output{display:block;text-align:right;padding:0 12px;font-size:20px}
.hint{font-size:14px;color:var(--soft);margin:10px 0 0}
.pr{list-style:none;padding:0;margin:14px 0 0;border-top:2px solid #0d3f29}
.pr li{display:grid;grid-template-columns:104px 1fr;gap:4px 18px;padding:18px 0;border-bottom:1px solid var(--rule)}
.pr .n{font:800 36px/1 "Source Serif 4",Georgia,serif;color:light-dark(#0d3f29,#8fd3ae);grid-row:span 2}
.pr b{font-size:19px}.pr p{margin:0;color:var(--soft);font-size:16px;line-height:1.5}
.inc{margin:16px 0 0;font-size:16px}
.steps{list-style:none;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;font-size:16px}.steps li{border-top:3px solid light-dark(#14623f,#8fd3ae);padding-top:8px}.steps b{display:block}
.askf{border:1px solid var(--rule);border-radius:14px;padding:20px;margin:14px 0 0}.askf label{display:block;font-weight:700;font-size:15px;margin:16px 0 6px}.askf label:first-child{margin-top:0}
.askf textarea,.askf input[type=text],.askf input[type=email],.askf select{width:100%;font:17px/1.5 "Public Sans",sans-serif;padding:12px;border:1px solid var(--rule);border-radius:10px;background:var(--bg);color:var(--ink);min-height:48px}.askf textarea{min-height:150px;resize:vertical}
.askf .two{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}
.askf .two label:first-child{margin-top:16px}
.askf button{display:block;width:100%;background:#c8102e;color:#fff;font:800 18px "Public Sans",sans-serif;border:0;border-radius:999px;padding:15px;margin-top:20px;cursor:pointer;min-height:52px}.askf button:disabled{opacity:.6}
.askf .more{margin:16px 0 0}.askf summary{cursor:pointer;font-weight:700;font-size:15px;min-height:44px;display:flex;align-items:center;text-decoration:underline;text-underline-offset:3px}
.pl{margin:0 0 4px;font-weight:700}#request{scroll-margin-top:90px;margin-top:26px!important}
.askf .hp{position:absolute;left:-9999px}.askf .err{color:light-dark(#c8102e,#ff8d9b);font-weight:600;min-height:1.2em;margin:8px 0 0}
.done{background:var(--green2);border-radius:14px;padding:22px;margin:14px 0 0}.done h2{margin-top:0}
.fq details{border-top:1px solid var(--rule);padding:12px 0}.fq summary{font-weight:700;cursor:pointer;min-height:28px}.fq p{margin:8px 0 0}
.src{font-size:14px;color:var(--soft)}
main h2{font-size:28px;margin:52px 0 6px}
/* The request form is the one move here: no pop-up bar over it, and no Contact button over it on phones */
#nlxbar{display:none!important}@media(max-width:760px){#cfab,.fbw-btn{display:none!important}}
@media(max-width:600px){.steps,.askf .two{grid-template-columns:1fr}.pr li{grid-template-columns:84px 1fr}.pr .n{font-size:30px}.ask{font-size:18px}}
</style>"""

# Live examples: [label, starting value, kind]; f = the result formula shown in the bar. The page's script does the same math.
EX_EN = [
    {"b": "Price a cake", "q": "“I sell cakes from home. I want to type in my costs and see what to charge.”",
     "r": [["Ingredients", 14, "$"], ["Hours of work", 3, ""], ["Pay per hour", 20, "$"], ["Box and delivery", 4, "$"], ["Profit I want", 20, "%"]], "out": "Charge", "f": "=(B1+B2*B3+B4)/(1-B5/100)"},
    {"b": "Split the rent", "q": "“Three of us share a place. I want one number each of us pays, every month.”",
     "r": [["Rent", 2700, "$"], ["Electric and gas", 240, "$"], ["Internet", 60, "$"], ["People", 3, ""]], "out": "Each person pays", "f": "=(B1+B2+B3)/B4"},
    {"b": "Track creator pay", "q": "“I get paid by sponsors, YouTube and tips. How much of it is really mine after I set some aside?”",
     "r": [["Sponsors", 800, "$"], ["YouTube", 350, "$"], ["Tips", 90, "$"], ["Set aside for taxes", 25, "%"]], "out": "Mine to spend", "f": "=(B1+B2+B3)*(1-B4/100)"},
]
EX_ES = [
    {"b": "Precio de un pastel", "q": "“Vendo pasteles desde mi casa. Quiero escribir mis costos y ver cuánto cobrar.”",
     "r": [["Ingredientes"], ["Horas de trabajo"], ["Pago por hora"], ["Caja y entrega"], ["Ganancia que quiero"]], "out": "Cobrar"},
    {"b": "Dividir la renta", "q": "“Somos tres en el apartamento. Quiero un solo número: lo que paga cada uno al mes.”",
     "r": [["Renta"], ["Luz y gas"], ["Internet"], ["Personas"]], "out": "Paga cada uno"},
    {"b": "Ingresos de creador", "q": "“Me pagan patrocinadores, YouTube y propinas. ¿Cuánto es mío de verdad después de apartar una parte?”",
     "r": [["Patrocinadores"], ["YouTube"], ["Propinas"], ["Apartar para impuestos"]], "out": "Mío para gastar"},
]

faq = [
    ("What if I don't know which size I need?", "Pick “Not sure.” Tell us what you want to see, and we'll tell you the smallest one that does the job. If a template we already sell does it for less, we'll send you that instead.",
     "¿Y si no sé qué tamaño necesito?", "Escoge “No sé”. Cuéntanos qué quieres ver y te decimos el más pequeño que lo resuelve. Si una plantilla que ya vendemos lo hace por menos, te mandamos esa."),
    ("When do I pay?", "After you see the price and exactly what's in the file, in writing, and say yes. Sending a request costs nothing. We email you a secure checkout link.",
     "¿Cuándo pago?", "Cuando ya viste por escrito el precio y todo lo que trae el archivo, y dijiste que sí. Enviar la solicitud no cuesta nada. Te mandamos por correo un enlace de pago seguro."),
    ("What if it isn't right?", "You get two rounds of changes in the first 14 days. If the file still doesn't do what we agreed in writing, you get your money back.",
     "¿Y si no queda bien?", "Tienes dos rondas de cambios en los primeros 14 días. Si el archivo todavía no hace lo que acordamos por escrito, te devolvemos tu dinero."),
    ("Does it work in Google Sheets?", "Yes. Tell us which one you use and we'll build it for that. No macros, so it opens on a phone too.",
     "¿Funciona en Google Sheets?", "Sí. Dinos cuál usas y lo hacemos para ese. Sin macros, así que también abre en el teléfono."),
    ("What don't you build?", "Tax returns, payroll filings, anything with medical records, and trading signals. We build the sheet. Your CPA handles the filing.",
     "¿Qué no hacen?", "Declaraciones de impuestos, trámites de nómina, nada con expedientes médicos ni señales de trading. Nosotros hacemos la hoja. Tu contador hace la declaración."),
]
faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (T("q%d" % i, q, qe), T("a%d" % i, a, ae)) for i, (q, a, qe, ae) in enumerate(faq))

tiers = [
    ("simple", "One Sheet", "One tab that answers one question, like the ones above. Ready in 3 business days.",
     "Una Hoja", "Una pestaña que contesta una pregunta, como las de arriba. Lista en 3 días hábiles."),
    ("tracker", "Tracker", "Up to 3 tabs. Log things as they happen and get a monthly summary that adds itself up. Ready in 5 business days.",
     "Control", "Hasta 3 pestañas. Anotas las cosas cuando pasan y el resumen del mes se suma solo. Listo en 5 días hábiles."),
    ("full", "Full Workbook", "Up to 6 tabs that feed one dashboard with charts. For a whole side hustle, shop or household. Ready in 10 business days.",
     "Libro Completo", "Hasta 6 pestañas que alimentan un tablero con gráficas. Para todo un negocio, una tienda o una casa. Listo en 10 días hábiles."),
]
tiers_html = "".join('<li><span class="n">$%d</span><b>%s</b><p>%s</p></li>' % (PRICES[k], T("t%dn" % i, n, ne), T("t%dd" % i, d, de)) for i, (k, n, d, ne, de) in enumerate(tiers))
size_opts = '<option value="Not sure" data-t="z0">Not sure</option>' + "".join('<option value="%s $%d" data-t="z%d">%s, $%d</option>' % (n, PRICES[k], i + 1, n, PRICES[k]) for i, (k, n, d, ne, de) in enumerate(tiers))
ES["z0"] = "No sé"
for i, (k, n, d, ne, de) in enumerate(tiers):
    ES["z%d" % (i + 1)] = "%s, $%d" % (ne, PRICES[k])

e0 = EX_EN[0]
main = "<main>" + CSS + '<p class="k">' + T("k", "Made to Order", "Hecho a la Medida") + "</p><h1>" + \
    T("h", "Tell Us What to Track. We'll Build the Spreadsheet.", "Dinos Qué Quieres Controlar. Nosotros Hacemos la Hoja.") + '</h1><p class="lede">' + \
    T("l", "Set price, from $%d. You see it in writing before you pay, and the file is yours to keep." % PRICES["simple"],
      "Precio fijo, desde $%d. Lo ves por escrito antes de pagar, y el archivo es tuyo para siempre." % PRICES["simple"]) + \
    '</p><p class="pl"><a href="#prices">' + T("pl", "One Sheet $%d · Tracker $%d · Full Workbook $%d" % tuple(PRICES.values()), "Una Hoja $%d · Control $%d · Libro Completo $%d" % tuple(PRICES.values())) + "</a></p>" + \
    '<h2 id="request">' + T("fh", "What Do You Want to Track?", "¿Qué Quieres Controlar?") + """</h2>
<form class="askf" id="csf" novalidate><label for="cq">""" + T("fq", "Tell us in your own words", "Cuéntanos con tus palabras") + """</label><textarea id="cq" maxlength="1500" required aria-describedby="cqh"></textarea><p class="hint" id="cqh">""" + \
    T("fqh", "What do you write down now, and what number do you wish you could see? Leave out passwords, account numbers and Social Security numbers.",
      "¿Qué anotas hoy y qué número te gustaría ver? No incluyas contraseñas, números de cuenta ni de Seguro Social.") + \
    '</p><label for="ce">' + T("fe", "Email", "Correo") + '</label><input type="email" id="ce" maxlength="120" autocomplete="email" required>' + \
    '<details class="more"><summary>' + T("mo", "Add your name, size, or Excel or Google Sheets (optional)", "Agrega tu nombre, el tamaño o si usas Excel o Google Sheets (opcional)") + '</summary><div class="two"><div><label for="cs">' + T("fs", "Size", "Tamaño") + '</label><select id="cs">' + size_opts + '</select></div><div><label for="cp">' + T("fp", "Where will you use it?", "¿Dónde lo vas a usar?") + \
    '</label><select id="cp"><option value="Not sure" data-t="p2">Not sure</option><option value="Excel">Excel</option><option value="Google Sheets">Google Sheets</option></select></div>' + \
    '<div><label for="cn">' + T("fn", "First name", "Nombre") + '</label><input type="text" id="cn" maxlength="40" autocomplete="given-name"></div></div></details><input class="hp" type="text" id="cw" tabindex="-1" autocomplete="off" aria-hidden="true"><button type="submit" id="cgo">' + \
    T("go", "Get My Price", "Pedir Mi Precio") + '</button><p class="err" id="cerr" role="alert"></p><p class="src" style="margin:0">' + \
    T("pv", 'No payment now. We only use your email to answer this request. <a href="/privacy">Privacy</a>.', 'No pagas nada ahora. Solo usamos tu correo para contestar esta solicitud. <a href="/privacy">Privacidad</a>.') + \
    '</p></form><div class="done" id="cdone" role="status" tabindex="-1" hidden><h2>' + T("dh", "Got It. Your Price Is Next.", "Recibido. Ahora Va Tu Precio.") + "</h2><p>" + \
    T("dp", "We'll email you within 2 business days with the price and what's in the file. Need to add something? Write to nick@cuccioandco.com.",
      "Te escribimos en 2 días hábiles con el precio y lo que trae el archivo. ¿Quieres agregar algo? Escribe a nick@cuccioandco.com.") + "</p></div>" + \
    '<section class="ex" aria-label="Examples"><div class="ex-p" id="exp"></div><p class="ask" id="exq">' + e0["q"] + '</p><div class="xl"><div class="xl-f"><b id="exc"></b><span id="exf"></span></div><table><thead><tr><th></th><th>A</th><th>B</th></tr></thead><tbody id="exb"></tbody></table></div><p class="hint">' + \
    T("hi", "Example requests. Type in the yellow cells.", "Solicitudes de ejemplo. Escribe en las celdas amarillas.") + "</p></section>" + \
    '<h2 id="prices">' + T("ph", "Three Sizes, Three Prices", "Tres Tamaños, Tres Precios") + '</h2><ul class="pr">' + tiers_html + '</ul><p class="inc">' + \
    T("inc", "Every one comes in English, Spanish or both, with two rounds of changes. Nick checks each file before it goes out.",
      "Todos vienen en español, inglés o los dos, con dos rondas de cambios. Nick revisa cada archivo antes de enviarlo.") + "</p>" + \
    "<h2>" + T("hw", "How It Works", "Cómo Funciona") + '</h2><ol class="steps"><li>' + \
    T("s1", "<b>1. You tell us</b>A few plain sentences. No Excel words needed.", "<b>1. Nos cuentas</b>Unas frases sencillas. No hace falta saber de Excel.") + "</li><li>" + \
    T("s2", "<b>2. We send a price</b>Within 2 business days, with a list of what's in the file.", "<b>2. Te mandamos el precio</b>En 2 días hábiles, con la lista de lo que trae el archivo.") + "</li><li>" + \
    T("s3", "<b>3. You say yes, we build</b>Your file lands in your inbox, ready to use.", "<b>3. Dices que sí y lo hacemos</b>Tu archivo llega a tu correo, listo para usar.") + "</li></ol>" + \
    '<section class="fq"><h2>' + T("qh", "Good Questions", "Buenas Preguntas") + "</h2>" + faq_html + "</section>" + \
    '<p class="note">' + T("tm", 'Want something today? <a href="/templates">Our ready-made templates</a> start at $7.', '¿Lo quieres hoy? <a href="/templates">Nuestras plantillas listas</a> empiezan en $7.') + "</p></main>\n"
ES["p2"] = "No sé"
ES.update(need="Cuéntanos un poco más (al menos 20 letras).", mail="Revisa tu correo electrónico para poder contestarte.", err="No se pudo enviar. Inténtalo de nuevo en un minuto o escribe a nick@cuccioandco.com.",
          lim="Ya recibimos varias solicitudes tuyas hoy. Escribe a nick@cuccioandco.com.", sending="Enviando…")

schema = {"@context": "https://schema.org", "@type": "Service", "name": "Custom Excel Spreadsheet", "serviceType": "Custom spreadsheet design", "description": desc, "url": url, "areaServed": "US",
          "provider": {"@type": "Organization", "name": "Cuccio & Co.", "url": "https://cuccioandco.com"},
          "offers": [{"@type": "Offer", "name": n, "price": str(PRICES[k]), "priceCurrency": "USD", "url": url} for k, n, *_ in tiers]}
head = head.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(schema), 1)

JS = """<script>(function(){
var X={en:%s,es:%s},cur=0,$=function(i){return document.getElementById(i)},es=function(){return document.documentElement.lang==='es'};
X.es.forEach(function(e,i){e.f=X.en[i].f;e.r=e.r.map(function(r,j){return [r[0],X.en[i].r[j][1],X.en[i].r[j][2]]})});
var vals=X.en.map(function(e){return e.r.map(function(r){return String(r[1])})});
function readNumber(s){
 var raw=String(s).trim().replace(/^[$] */,'');if(/^[0-9]{1,3}(?:,[0-9]{3})+(?:[.][0-9]{0,2})?$/.test(raw))raw=raw.replace(/,/g,'');
 if(!/^(?:[0-9]+(?:[.,][0-9]{0,2})?|[.,][0-9]{1,2})$/.test(raw))return NaN;
 var n=Number(raw.replace(',','.'));return Number.isFinite(n)&&n>=0?n:NaN
}
function exampleTotal(kind,raw){
 var v=raw.map(readNumber);if(!v.every(Number.isFinite))return NaN;
 if(kind===0)return v[4]<100?(v[0]+v[1]*v[2]+v[3])/(1-v[4]/100):NaN;
 if(kind===1)return Number.isInteger(v[3])&&v[3]>0?(v[0]+v[1]+v[2])/v[3]:NaN;
 return v[3]<=100?(v[0]+v[1]+v[2])*(1-v[3]/100):NaN
}
function calc(){var a=exampleTotal(cur,vals[cur]),o=$('exo');
 o.textContent=Number.isFinite(a)?a.toLocaleString(es()?'es-US':'en-US',{style:'currency',currency:'USD'}):'–';
 o.title=Number.isFinite(a)?'':(es()?'Revisa los valores: escribe solo números; personas enteras y porcentajes válidos.':'Check the values: enter numbers only, whole people and valid percentages.')}
function draw(){var L=X[es()?'es':'en'],e=L[cur],n=e.r.length+1;
 $('exp').innerHTML=L.map(function(x,i){return '<button type="button" aria-pressed="'+(i===cur)+'" data-i="'+i+'">'+x.b+'</button>'}).join('');
 $('exq').textContent=e.q;$('exc').textContent='B'+n;$('exf').textContent=e.f;
 $('exb').innerHTML=e.r.map(function(r,j){return '<tr><th>'+(j+1)+'</th><td><label for="x'+j+'">'+r[0]+(r[2]?' ('+r[2]+')':'')+'</label></td><td><input id="x'+j+'" data-j="'+j+'" inputmode="decimal" maxlength="9" autocomplete="off"></td></tr>'}).join('')+'<tr class="r"><th>'+n+'</th><td>'+e.out+'</td><td><output id="exo" aria-live="polite"></output></td></tr>';
 e.r.forEach(function(r,j){$('x'+j).value=vals[cur][j]});calc()}
$('exp').addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;cur=+b.dataset.i;draw();$('exp').children[cur].focus()});
$('exb').addEventListener('input',function(ev){vals[cur][+ev.target.dataset.j]=ev.target.value;calc()});
draw();new MutationObserver(draw).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
var M={need:'Tell us a little more (at least 20 letters).',mail:'Check your email address so we can answer you.',err:"Couldn't send. Please try again in a minute, or email nick@cuccioandco.com.",lim:'We already got several requests from you today. Email nick@cuccioandco.com.',sending:'Sending…'};
function t(k){return es()?ES[k]:M[k]}
var f=$('csf'),go=$('cgo'),er=$('cerr');
/* Words typed in the "We'll build your spreadsheet" box on another page (buildit.js) land here */
var from='';try{var B=JSON.parse(sessionStorage.getItem('cc-build')||'null'); if(B){from=B.from||'';$('cq').value=String(B.q||'').slice(0,1500);var go2=$(B.q&&B.q.length>=20?'ce':'cq');addEventListener('load',function(){setTimeout(function(){go2.focus({preventScroll:true})},60)})}}catch(x){}
addEventListener('pagehide',function(){try{var v=$('cq').value.trim();if(v&&!f.hidden)sessionStorage.setItem('cc-build',JSON.stringify({q:v,from:from}));else sessionStorage.removeItem('cc-build')}catch(x){}}); // survives the EN/ES switch
f.addEventListener('submit',function(ev){ev.preventDefault();var g=function(i){return $(i).value.trim()},q=g('cq'),m=g('ce');
 if(q.length<20){er.textContent=t('need');$('cq').focus();return}
 if(!/^[^\\s@]+@[^\\s@]+\\.[a-z]{2,}$/i.test(m)){er.textContent=t('mail');$('ce').focus();return}
 er.textContent='';var lbl=go.innerHTML,lang=es()?'es':'en';go.disabled=true;go.textContent=t('sending');
 fetch('https://ovel.cuccio-nicholas.workers.dev/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({task:'feedback',rating:0,kind:'general',message:'[Custom Sheet] ['+g('cs')+'] ['+g('cp')+'] '+q,page:location.pathname,lang:lang,name:g('cn'),email:m,website:g('cw'),contact_ok:true,quote_ok:false})})
 .then(function(r){if(r.status===429)throw 'limit';if(!r.ok)throw 'err';f.hidden=true;try{sessionStorage.removeItem('cc-build')}catch(x){}var d=$('cdone');d.hidden=false;d.focus({preventScroll:true});d.scrollIntoView({behavior:'smooth',block:'center'});
  try{window.gtag&&gtag('event','custom_sheet_request',{size:g('cs'),lang:lang,from:from})}catch(x){}})
 .catch(function(k){go.disabled=false;go.innerHTML=lbl;er.textContent=k==='limit'?t('lim'):t('err')})});
})();</script>
</body>
</html>
""" % (json.dumps(EX_EN, ensure_ascii=False), json.dumps(EX_ES, ensure_ascii=False))

foot = re.sub(r"const ES=\{.*?\};\n", lambda m: "const ES=" + json.dumps(ES, ensure_ascii=False) + ";\n", foot, count=1, flags=re.S)
open(R + SLUG + ".html", "w", encoding="utf-8").write(head + main + foot + JS)
print("built", SLUG)
