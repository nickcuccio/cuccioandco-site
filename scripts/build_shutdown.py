"""Builder for /shutdown-watch (+ ES twin /es/cierre-del-gobierno). Data: scripts/shutdown.json (its _doc says how to update).
Run: python3 scripts/build_shutdown.py   (rebuilds page, homepage <!--SHUTDOWN--> line, then the Spanish twin)."""
import json, re, html, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
SLUG = "shutdown-watch"
D = json.load(open(R + "scripts/shutdown.json", encoding="utf-8"))
src = open(R + "inflation-tracker.html", encoding="utf-8").read()
head = src[:src.index("<main>")]
foot = src[src.index("<footer", src.index("</main>")):]
old_es = json.loads(re.search(r"const ES=(\{.*?\});\n", foot, re.S).group(1))
ES = {}
for k in set(re.findall(r'data-t="([^"]+)"', head + foot[:foot.index("<script>\nconst ES=")])):
    if k in old_es:
        ES[k] = old_es[k]
foot = re.sub(r'<script src="/(odds|article)\.js[^"]*" defer></script>\n?', "", foot)

title = "Shutdown Watch: Will the Government Shut Down? | Cuccio &amp; Co."
desc = "Government funding runs out Friday, Dec. 11 at midnight. Where the stopgap stands in Congress, and what a shutdown would mean for paychecks, benefits, travel and markets."
og = "Shutdown Watch: What It Means for Your Money"
head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, head, count=1, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(desc), head, count=1)
head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://cuccioandco.com/%s">' % SLUG, head, count=1)
head = re.sub(r"<!--og-->.*?<!--/og-->", lambda m: (
    '<!--og--><meta property="og:type" content="article"><meta property="og:site_name" content="Cuccio &amp; Co.">'
    '<meta property="og:title" content="{o}"><meta property="og:description" content="{d}"><meta property="og:url" content="https://cuccioandco.com/{s}">'
    '<meta property="og:image" content="https://cuccioandco.com/img/share/default.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
    '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{o}"><meta name="twitter:description" content="{d}">'
    '<meta name="twitter:image" content="https://cuccioandco.com/img/share/default.jpg"><!--/og-->').format(o=og, d=html.escape(desc), s=SLUG), head, count=1, flags=re.S)
head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)

def T(k, en, es, tag="span", attrs=""):
    ES[k] = es
    return '<%s data-t="%s"%s>%s</%s>' % (tag, k, attrs, en, tag)

ST = {"pending": ("#b8860b", "Deadline Friday", "Plazo: viernes"),
      "passed": ("#14623f", "Funded: no shutdown", "Con fondos: no hay cierre"),
      "shutdown": ("#c8102e", "Government shut down", "Gobierno cerrado"),
      "ended": ("#14623f", "Shutdown over", "Cierre terminado")}
col, sen, ses = ST[D["state"]]

CSS = """<style>
.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}
.sw{border:2px solid %s;border-radius:14px;padding:18px 20px;margin:22px 0}.sw .pill{display:inline-block;background:%s;color:#fff;font-weight:800;font-size:13px;letter-spacing:.06em;text-transform:uppercase;border-radius:999px;padding:5px 12px}
.sw h2{margin:10px 0 6px;font-size:24px}.sw .upd{font-size:14px;color:var(--soft);margin:0}
.cd{display:flex;gap:10px;margin:14px 0 4px;flex-wrap:wrap}.cd div{background:var(--green2);border-radius:10px;padding:8px 12px;min-width:68px;text-align:center}.cd b{display:block;font:800 28px "Public Sans",sans-serif;font-variant-numeric:tabular-nums}.cd span{font-size:12px;color:var(--soft);text-transform:uppercase;letter-spacing:.06em}
.tl{list-style:none;padding:0;margin:0;border-left:3px solid var(--rule)}.tl li{padding:0 0 18px 16px;position:relative}.tl li:before{content:"";position:absolute;left:-8px;top:4px;width:13px;height:13px;border-radius:50%%;background:var(--green)}.tl li.nx:before{background:#c8102e}
.tl .dt{font-weight:800;font-size:14px;display:block}.tl .s{font-size:13px;color:var(--soft)}
.mg{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin:14px 0}@media(max-width:620px){.mg{grid-template-columns:1fr}}
.mg div{border:1px solid var(--rule);border-radius:12px;padding:14px 16px}.mg h3{margin:0 0 6px;font-size:18px}.mg p{margin:0;font-size:16px}
.ok{color:#14623f;font-weight:800}.no{color:#c8102e;font-weight:800}
.src{font-size:14px;color:var(--soft)}
</style>""" % (col, col)

tl = []
for i, it in enumerate(D["timeline"]):
    tl.append('<li%s>%s%s <span class="s">(<a href="%s" target="_blank" rel="noopener">%s</a>)</span></li>' % (
        ' class="nx"' if it.get("next") else "", T("t%dd" % i, it["d"][0], it["d"][1], "span", ' class="dt"'),
        T("t%d" % i, it["en"], it["es"]), it["src"], it["sn"]))

cards = [
 ("pay", "Paychecks", "Cheques de pago",
  "Federal workers would be split: some keep working without pay, others are sent home. By law (2019), federal employees get back pay when it ends. Federal <b>contractors</b> often don't.",
  "Los empleados federales se dividirían: unos siguen trabajando sin sueldo y otros se van a casa. Por ley (2019), los empleados federales reciben el pago atrasado al terminar. Los <b>contratistas</b> federales muchas veces no."),
 ("ben", "Social Security, Medicare, Medicaid", "Seguro Social, Medicare, Medicaid",
  '<span class="ok">Keep paying.</span> These checks are funded outside yearly spending bills. Some office services (new cards, letters) can slow down.',
  '<span class="ok">Siguen pagando.</span> Estos pagos no dependen de las leyes de gasto anuales. Algunos servicios de oficina (tarjetas nuevas, cartas) pueden ir más lentos.'),
 ("snap", "SNAP (food stamps) and WIC", "SNAP (cupones de comida) y WIC",
  '<span class="no">At risk in a long shutdown.</span> In November 2025, SNAP benefits weren\'t issued on time during the last long shutdown. A short one usually doesn\'t touch them.',
  '<span class="no">En riesgo si el cierre es largo.</span> En noviembre de 2025 los beneficios de SNAP no se pagaron a tiempo durante el último cierre largo. Uno corto normalmente no los afecta.'),
 ("tr", "Travel", "Viajes",
  "TSA officers and air traffic controllers work without pay. In the 2025 shutdown that meant 9,000+ delayed or canceled flights for about 6 million travelers. National parks and passport offices can close or slow down.",
  "Los agentes de la TSA y los controladores aéreos trabajan sin sueldo. En el cierre de 2025 hubo más de 9,000 vuelos retrasados o cancelados para unos 6 millones de viajeros. Los parques nacionales y las oficinas de pasaportes pueden cerrar o ir más lentos."),
 ("mk", "Markets and data", "Mercados y datos",
  'Past shutdowns moved stocks little. The bigger effect is missing data: the 2025 shutdown wiped out October 2025 price data (you can see the gap on our <a href="/grocery-prices">What Things Cost</a> page).',
  'Los cierres pasados movieron poco las acciones. El efecto mayor es la falta de datos: el cierre de 2025 borró los datos de precios de octubre de 2025 (se ve el hueco en nuestra página <a href="/es/precios-de-comida-y-gasolina">Lo Que Cuestan las Cosas</a>).'),
 ("ml", "Mail, taxes, loans", "Correo, impuestos, préstamos",
  "The Postal Service keeps delivering (it pays its own way). IRS phone help and some small business and home loans backed by federal agencies can stall.",
  "El Correo sigue entregando (se paga solo). La ayuda por teléfono del IRS y algunos préstamos de vivienda o de negocio respaldados por agencias federales pueden detenerse."),
]
cg = "".join("<div>%s%s</div>" % (T("c%sh" % k, h, hs, "h3"), T("c%s" % k, b, bs, "p")) for k, h, hs, b, bs in cards)

main = "<main>" + CSS + """
<p class="wk-k">%s</p>
<h1>%s</h1>
<p class="lede">%s</p>
<div class="sw" id="sw"><span class="pill">%s</span><h2>%s</h2>
<div class="cd" id="cd" data-end="%s"><div><b id="cdd">0</b><span>%s</span></div><div><b id="cdh">0</b><span>%s</span></div><div><b id="cdm">0</b><span>%s</span></div></div>
<p class="upd">%s %s</p></div>
<h2>%s</h2>
<ol class="tl">%s</ol>
<h2>%s</h2>
<div class="mg">%s</div>
<h2>%s</h2>
<ol><li>%s</li><li>%s</li><li>%s</li></ol>
<p class="src">%s</p>
<p class="src">%s</p>
</main>
""" % (
    T("k", "Shutdown Watch", "Cierre del Gobierno"),
    T("h", "Will the Government Shut Down Friday?", "¿Cerrará el Gobierno el Viernes?"),
    T("l", "Federal funding runs out at midnight Friday, Dec. 11. Here is where Congress stands, and what a shutdown would mean for your money.",
      "Los fondos federales se acaban a la medianoche del viernes 11 de diciembre. Aquí está dónde va el Congreso y qué significaría un cierre para su dinero."),
    T("st", sen, ses), T("hd", D["headline"][0], D["headline"][1]),
    D["deadline"], T("cdd_l", "days", "días"), T("cdh_l", "hours", "horas"), T("cdm_l", "min", "min"),
    T("up", "Updated", "Actualizado"), T("upd", D["updated"][0], D["updated"][1]),
    T("h2a", "Latest", "Lo Último"), "".join(tl),
    T("h2b", "What a Shutdown Means for Your Money", "Qué Significa un Cierre para Su Dinero"), cg,
    T("h2c", "What You Can Do Now", "Qué Puede Hacer Ahora"),
    T("d1", 'Federal worker or contractor? Check how many weeks of bills your savings cover with the <a href="/how-much-should-my-emergency-fund-be">emergency fund guide</a>.',
      '¿Empleado o contratista federal? Vea cuántas semanas de cuentas cubren sus ahorros con la <a href="/how-much-should-my-emergency-fund-be">guía del fondo de emergencia</a>.'),
    T("d2", 'Flying soon? Get to the airport early and check your flight status the day before.',
      '¿Viaja pronto? Llegue temprano al aeropuerto y revise su vuelo el día antes.'),
    T("d3", 'Plan the month with the <a href="/budget-calculator">budget calculator</a> so a late check doesn\'t become a late fee.',
      'Planee el mes con la <a href="/budget-calculator">calculadora de presupuesto</a> para que un pago tarde no se vuelva un cargo por mora.'),
    T("srcs", 'Sources: <a href="https://rollcall.com/2026/12/10/shutdown-risk-ebbs-as-senate-turns-to-house-passed-funding-bill" target="_blank" rel="noopener">Roll Call</a>, <a href="https://www.govexec.com/management/2026/12/house-passes-stopgap-spending-bill-avert-government-shutdown/417676/" target="_blank" rel="noopener">Government Executive</a>, <a href="https://www.cnbc.com/2026/12/09/house-senate-government-shutdown.html" target="_blank" rel="noopener">CNBC</a>, <a href="https://www.npr.org/2026/12/09/nx-s1-6070659/government-funding-congress-shutdown" target="_blank" rel="noopener">NPR</a>, <a href="https://qz.com/what-a-government-shutdown-would-hit-from-tsa-lines-to-snap-and-what-keeps-running" target="_blank" rel="noopener">Quartz</a>, <a href="https://www.ketv.com/article/what-happens-during-government-shutdown-friday-deadline/74656365" target="_blank" rel="noopener">KETV</a>, U.S. Travel Association.',
      'Fuentes: <a href="https://rollcall.com/2026/12/10/shutdown-risk-ebbs-as-senate-turns-to-house-passed-funding-bill" target="_blank" rel="noopener">Roll Call</a>, <a href="https://www.govexec.com/management/2026/12/house-passes-stopgap-spending-bill-avert-government-shutdown/417676/" target="_blank" rel="noopener">Government Executive</a>, <a href="https://www.cnbc.com/2026/12/09/house-senate-government-shutdown.html" target="_blank" rel="noopener">CNBC</a>, <a href="https://www.npr.org/2026/12/09/nx-s1-6070659/government-funding-congress-shutdown" target="_blank" rel="noopener">NPR</a>, <a href="https://qz.com/what-a-government-shutdown-would-hit-from-tsa-lines-to-snap-and-what-keeps-running" target="_blank" rel="noopener">Quartz</a>, <a href="https://www.ketv.com/article/what-happens-during-government-shutdown-friday-deadline/74656365" target="_blank" rel="noopener">KETV</a>, U.S. Travel Association.'),
    T("disc", "General information, not financial, tax or legal advice. We update this page as news lands through the deadline.",
      "Información general, no asesoría financiera, de impuestos ni legal. Actualizamos esta página a medida que haya noticias hasta el plazo."),
)
JS = """<script>(function(){var c=document.getElementById('cd'),e=Date.parse(c.dataset.end);function f(){var s=Math.max(0,e-Date.now())/1000;
if(s<=0){c.hidden=true;return}document.getElementById('cdd').textContent=Math.floor(s/86400);document.getElementById('cdh').textContent=Math.floor(s%%86400/3600);document.getElementById('cdm').textContent=Math.floor(s%%3600/60)}
%sf();setInterval(f,30000)})();</script>
""" % ("" if D["state"] == "pending" else "c.hidden=true;return;")
es_js = "<script>\nconst ES=%s;\n" % json.dumps(ES, ensure_ascii=False)
foot = re.sub(r"<script>\nconst ES=\{.*?\};\n", lambda m: es_js, foot, count=1, flags=re.S)
foot = foot.replace("</body>", JS + "</body>", 1)
open(R + SLUG + ".html", "w", encoding="utf-8").write(head + main + foot)

# homepage line
ix = open(R + "index.html", encoding="utf-8").read()
line = '<!--SHUTDOWN--><a class="lmk" href="/shutdown-watch" style="color:%s"><span class="en">%s</span><span class="es">%s</span></a><!--/SHUTDOWN-->' % ("#0d6b3a" if D["state"] == "passed" else "#c8102e", html.escape(D["home"][0]), html.escape(D["home"][1]))
if D["state"] == "ended":
    line = "<!--SHUTDOWN--><!--/SHUTDOWN-->"
if "<!--SHUTDOWN-->" in ix:
    ix = re.sub(r"<!--SHUTDOWN-->.*?<!--/SHUTDOWN-->", lambda m: line, ix, count=1, flags=re.S)
else:
    ix = ix.replace('<a class="lmk" href="/stock-market-tracker"', line + '<a class="lmk" href="/stock-market-tracker"', 1)
open(R + "index.html", "w", encoding="utf-8").write(ix)
subprocess.run(["python3", R + "scripts/build_spanish_pages.py", SLUG], check=True)
print("ok")
