"""Rent vs. Buy in North Jersey: /rent-vs-buy-north-jersey (+ /es/alquilar-o-comprar-en-el-norte-de-nueva-jersey).
Data: scripts/rent_vs_buy.json (county medians, tax rates, mortgage rate, each with its source).
Refresh: mortgage rate from Freddie Mac PMMS (weekly, Thursdays); county medians once a year when the
ACS 1-year comes out (Sept., censusreporter tables B25077, B25031); tax rates each spring (NJ Treasury
"General Tax Rates by County and Municipality", simple average of each town's effective rate).
Then: python3 scripts/build_rent_vs_buy.py"""
import json, re, html, os, subprocess, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
SLUG = "rent-vs-buy-north-jersey"
D = json.load(open(R + "scripts/rent_vs_buy.json"))
C = D["counties"]

src = open(R + "inflation-tracker.html", encoding="utf-8").read()
head = src[:src.index("<main>")]
foot = src[src.index("<footer", src.index("</main>")):]
old_es = json.loads(re.search(r"const ES=(\{.*?\});\n", foot, re.S).group(1))
ES = {k: old_es[k] for k in set(re.findall(r'data-t="([^"]+)"', head + foot[:foot.index("<script>\nconst ES=")])) if k in old_es}
foot = re.sub(r'<script src="/(odds|article)\.js[^"]*" defer></script>\n?', "", foot)

title = "Rent vs. Buy in North Jersey Calculator: Bergen, Essex, Hudson, Passaic | Cuccio &amp; Co."
desc = ("Should you rent or buy in North Jersey? Calculator preloaded with Bergen, Essex, Hudson and Passaic home prices, "
        "rents and property tax rates, at today's %s%% mortgage rate. See the year buying pulls ahead." % D["rate"]["v"])
head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, head, count=1, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(desc), head, count=1)
head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://cuccioandco.com/%s">' % SLUG, head, count=1)
og = "Rent vs. Buy in North Jersey"
head = re.sub(r"<!--og-->.*?<!--/og-->", lambda _: (
    '<!--og--><meta property="og:type" content="website"><meta property="og:site_name" content="Cuccio &amp; Co.">'
    '<meta property="og:title" content="{o}"><meta property="og:description" content="{d}"><meta property="og:url" content="https://cuccioandco.com/{s}">'
    '<meta property="og:image" content="https://cuccioandco.com/img/share/default.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
    '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{o}"><meta name="twitter:description" content="{d}">'
    '<meta name="twitter:image" content="https://cuccioandco.com/img/share/default.jpg"><!--/og-->').format(o=og, d=html.escape(desc), s=SLUG), head, count=1, flags=re.S)
head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)

def T(k, en, es, tag="span", attrs=""):
    ES[k] = es
    return '<%s data-t="%s"%s>%s</%s>' % (tag, k, attrs, en, tag)
def usd(v): return "${:,.0f}".format(v)

CSS = """<style>
.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}
.rv{border:1px solid var(--rule);border-radius:14px;padding:18px;margin:20px 0}
.rv .grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px 14px}@media(max-width:700px){.rv .grid{grid-template-columns:1fr 1fr}}@media(max-width:420px){.rv .grid{grid-template-columns:1fr}}
.rv label{display:block;font-size:14px;font-weight:700;margin-bottom:4px}
.rv input,.rv select{font:17px "Public Sans",sans-serif;width:100%;box-sizing:border-box;padding:10px;border:1px solid var(--rule);border-radius:10px;background:var(--bg);color:var(--ink)}
.rv details{margin-top:14px}.rv h2{margin-top:22px}.rv summary{cursor:pointer;font-weight:700}.rv details .grid{margin-top:12px}
.verdict{border-radius:14px;padding:18px;margin:18px 0;background:#0d3f29;color:#fff}.verdict .big{font:800 30px "Public Sans",sans-serif;line-height:1.15}.verdict p{margin:8px 0 0;color:#e8f0eb}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0}@media(max-width:560px){.cmp{grid-template-columns:1fr}}
.cmp>div{border:1px solid var(--rule);border-radius:14px;padding:14px}.cmp h3{margin:0 0 8px;font-size:17px}.cmp ul{list-style:none;padding:0;margin:0}.cmp li{display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px dashed var(--rule)}.cmp li:last-child{border:0;font-weight:800}
.chart{width:100%;height:auto;margin:6px 0}.lg{display:flex;gap:16px;flex-wrap:wrap;font-size:14px}.lg i{display:inline-block;width:14px;height:4px;border-radius:2px;vertical-align:middle;margin-right:6px}
.tw{overflow-x:auto}table.ct{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;min-width:520px}.ct th,.ct td{padding:10px 8px;border-bottom:1px solid var(--rule);text-align:right}.ct th:first-child,.ct td:first-child{text-align:left}
.src{font-size:14px;color:var(--soft)}
.take{border-left:4px solid #c8102e;margin:18px 0;padding:6px 0 6px 16px}.take p:last-child{font-size:19px;font-weight:600;margin:4px 0 0}
</style>"""

def inp(k, en, es, id_, val, step="any"):
    return '<div><label for="%s">%s</label><input type="number" id="%s" value="%s" step="%s" min="0" inputmode="decimal"></div>' % (id_, T(k, en, es), id_, val, step)

opts = "".join('<option value="%s"%s>%s</option>' % (k, " selected" if i == 0 else "", c["name"]) for i, (k, c) in enumerate(C.items()))
first = list(C.values())[0]
rate = D["rate"]
A = D["assume"]
rows = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%.2f%%</td><td>%.1f%%</td><td>%.1f%%</td></tr>" % (c["name"], usd(c["home"]), usd(c["rent3"]), c["tax"], c["hg30"], c["hg10"]) for c in C.values())
lrows = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%.0f%%</td></tr>" % (c["name"], "{:,}".format(c["list19"]), "{:,}".format(c["list26"]), (c["list26"] / c["list19"] - 1) * 100) for c in C.values())
t19 = sum(c["list19"] for c in C.values()); t26 = sum(c["list26"] for c in C.values()); lchg = round((1 - t26 / t19) * 100)

main = "<main>" + CSS + """
<p class="wk-k">%s</p>
<h1>%s</h1>
<p class="lede">%s</p>
<div id="vidslot"></div>
<div class="rv calc" data-nl="calc">
<div class="grid">
<div><label for="county">%s</label><select id="county">%s</select></div>
%s%s%s%s%s%s
</div>
<details><summary>%s</summary><div class="grid">
%s%s%s%s%s%s%s%s
</div></details>
<div class="verdict" aria-live="polite"><div class="big" id="vbig"></div><p id="vsub"></p></div>
<div class="cmp">
<div><h3>%s</h3><ul id="buyl"></ul></div>
<div><h3>%s</h3><ul id="rentl"></ul></div>
</div>
<h2>%s</h2>
<div class="lg"><span><i style="background:#0d3f29"></i>%s</span><span><i style="background:#c8102e"></i>%s</span></div>
<svg class="chart" id="chart" viewBox="0 0 640 260" role="img" aria-label="Wealth from buying vs renting by year"></svg>
<p class="src">%s</p>
</div>
<h2>%s</h2>
<div class="tw"><table class="ct"><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>
<p class="src">%s</p>
<h2>%s</h2>
<p>%s</p>
<div class="tw"><table class="ct"><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>
<p>%s</p>
<blockquote class="take"><p class="wk-k">%s</p><p>%s</p></blockquote>
<p class="src">%s</p>
<h2>%s</h2>
<p>%s</p>
<p>%s</p>
<p>%s</p>
<p class="src">%s</p>
<p class="src">%s</p>
</main>
""" % (
    T("k", "North Jersey", "Norte de Nueva Jersey"),
    T("h", "Rent vs. Buy in North Jersey", "¿Alquilar o Comprar en el Norte de Nueva Jersey?"),
    T("l", "Pick your county and see when buying pulls ahead of renting, with real Bergen, Essex, Hudson and Passaic numbers and today's %s%% mortgage rate. Change any number to match your place." % rate["v"],
      "Elija su condado y vea cuándo comprar le gana a alquilar, con cifras reales de Bergen, Essex, Hudson y Passaic y la tasa de hipoteca de hoy, %s%%. Cambie cualquier número para que sea su caso." % rate["v"]),
    T("lc", "County", "Condado"), opts,
    inp("lp", "Home price ($)", "Precio de la casa ($)", "price", first["home"], "1000"),
    inp("lr", "Rent for a similar place ($/mo)", "Renta de un lugar parecido ($/mes)", "rent", first["rent3"], "25"),
    inp("ld", "Down payment (%)", "Pago inicial (%)", "down", A["down"]),
    inp("lm", "Mortgage rate (%)", "Tasa de hipoteca (%)", "rate", rate["v"], "0.01"),
    inp("ly", "Years you'd stay", "Años que se quedaría", "stay", A["stay"], "1"),
    inp("lg", "Home price growth (%/yr)", "Subida del precio de la casa (%/año)", "hg", first["hg30"], "0.1"),
    T("adv", "More numbers (our starting guesses)", "Más números (nuestros supuestos)", "span"),
    inp("lt", "Property tax (% of value a year)", "Impuesto a la propiedad (% del valor al año)", "tax", first["tax"], "0.01"),
    inp("li", "Home insurance ($/yr)", "Seguro de casa ($/año)", "ins", A["ins"], "50"),
    inp("lk", "Upkeep (% of value a year)", "Mantenimiento (% del valor al año)", "maint", A["maint"], "0.1"),
    inp("lrg", "Rent growth (%/yr)", "Subida de la renta (%/año)", "rg", A["rg"], "0.1"),
    inp("lv", "Return on savings you invest (%/yr)", "Rendimiento de lo que invierte (%/año)", "inv", A["inv"], "0.1"),
    inp("lb", "Buying costs (% of price)", "Gastos de compra (% del precio)", "cb", A["cb"], "0.1"),
    inp("ls", "Selling costs (% of price)", "Gastos de venta (% del precio)", "cs", A["cs"], "0.1"),
    inp("lx", "Tax on investment gains (%)", "Impuesto sobre ganancias de inversión (%)", "ct", A["ct"], "1"),
    T("hb", "Buying: first month", "Comprar: primer mes"),
    T("hr", "Renting: first month", "Alquilar: primer mes"),
    T("h2a", "What You'd Have, Year by Year", "Lo Que Tendría, Año por Año"),
    T("l1", "Buying: home equity after selling costs, plus savings", "Comprar: lo suyo de la casa después de venderla, más ahorros"),
    T("l2", "Renting: down payment and monthly savings, invested", "Alquilar: el pago inicial y lo que ahorra cada mes, invertidos"),
    T("cn", "Whoever pays less each month invests the difference, so both sides spend the same. The dotted line is the year you'd move.",
      "Quien paga menos cada mes invierte la diferencia, así que los dos gastan lo mismo. La línea punteada es el año en que se mudaría."),
    T("h2b", "The County Numbers", "Las Cifras por Condado"),
    T("th0", "County", "Condado"), T("th1", "Median home value", "Valor mediano de casa"), T("th2", "3-bedroom rent", "Renta de 3 recámaras"),
    T("th4", "Property tax rate", "Tasa de impuesto"), T("th5", "Price growth, 30 yrs", "Subida de precio, 30 años"), T("th6", "Last 10 yrs", "Últimos 10 años"), rows,
    T("cs1", 'Home values and rents: <a href="%s" target="_blank" rel="noopener">U.S. Census Bureau, American Community Survey %s</a> (median value of owner homes; median gross rent, which includes utilities). Tax rates: <a href="%s" target="_blank" rel="noopener">NJ Treasury, %s</a>, the average of each town\'s effective rate. Mortgage rate: <a href="%s" target="_blank" rel="noopener">Freddie Mac</a> 30-year fixed average, %s. Price growth: <a href="%s" target="_blank" rel="noopener">FHFA House Price Index</a> by county, 1995–2025 and 2015–2025. Rent growth: <a href="%s" target="_blank" rel="noopener">BLS rent index for the New York-Newark area</a>, 3.5%% a year since 1995.'
      % (D["src"]["acs_url"], D["src"]["acs"], D["src"]["tax_url"], D["src"]["tax"], rate["url"], rate["date_en"], D["src"]["hpi_url"], D["src"]["rent_url"]),
      'Valores de casas y rentas: <a href="%s" target="_blank" rel="noopener">Oficina del Censo de EE. UU., American Community Survey %s</a> (valor mediano de casas de dueños; renta bruta mediana, que incluye servicios). Tasas de impuesto: <a href="%s" target="_blank" rel="noopener">Tesoro de NJ, %s</a>, el promedio de la tasa efectiva de cada pueblo. Tasa de hipoteca: <a href="%s" target="_blank" rel="noopener">Freddie Mac</a>, promedio a 30 años fijo, %s. Subida de precios: <a href="%s" target="_blank" rel="noopener">Índice de Precios de Viviendas de la FHFA</a> por condado, 1995–2025 y 2015–2025. Subida de rentas: <a href="%s" target="_blank" rel="noopener">índice de rentas del BLS para el área de Nueva York-Newark</a>, 3.5%% al año desde 1995.'
      % (D["src"]["acs_url"], D["src"]["acs"], D["src"]["tax_url"], D["src"]["tax"], rate["url"], rate["date_es"], D["src"]["hpi_url"], D["src"]["rent_url"])),
    T("h2s", "North Jersey Is Short on Homes", "Al Norte de NJ le Faltan Casas"),
    T("sh1", 'New Jersey needs 35,000 to 41,000 new homes a year for the next 10 years, the state said in its <a href="%s" target="_blank" rel="noopener">housing plan</a> this October. From 2010 to 2020 it built about 21,000 a year. In these four counties, the number of homes for sale is down %d%% from before the pandemic:' % (D["src"]["plan_url"], lchg),
      'Nueva Jersey necesita de 35,000 a 41,000 casas nuevas al año durante los próximos 10 años, dijo el estado en su <a href="%s" target="_blank" rel="noopener">plan de vivienda</a> de octubre. De 2010 a 2020 construyó unas 21,000 al año. En estos cuatro condados, las casas a la venta bajaron %d%% frente a antes de la pandemia:' % (D["src"]["plan_url"], lchg)),
    T("lt0", "County", "Condado"), T("lt1", "For sale, Sept. 2019", "A la venta, sept. 2019"), T("lt2", "Sept. 2026", "Sept. 2026"), T("lt3", "Change", "Cambio"), lrows,
    T("sh2", "Few homes and many buyers is what pushed prices up 5.7% to 7.5% a year here over the last 10 years, faster than the 30-year pace. If the shortage keeps prices rising like that, buying pulls ahead much sooner. Put the last-10-years number in Home price growth to see it. The same shortage pushes rents up too, which the rent growth number covers.",
      "Pocas casas y muchos compradores es lo que subió los precios aquí de 5.7% a 7.5% al año en los últimos 10 años, más rápido que el ritmo de 30 años. Si la escasez sigue subiendo los precios así, comprar gana mucho antes. Ponga la cifra de los últimos 10 años en Subida del precio de la casa para verlo. La misma escasez sube las rentas, y eso lo cubre la subida de la renta."),
    T("tk", "Nick's take", "La opinión de Nick"),
    T("tq", "&ldquo;The issue is there aren't enough homes for everybody. It doesn't mean you should just go with the flow and rent because everyone is doing it.&rdquo;",
      "&ldquo;El problema es que no hay suficientes casas para todos. Eso no quiere decir que deba seguir la corriente y alquilar porque todos lo hacen.&rdquo;"),
    T("lsrc", 'Homes for sale: <a href="%s" target="_blank" rel="noopener">Realtor.com active listings by county, via FRED</a>.' % D["src"]["list_url"],
      'Casas a la venta: <a href="%s" target="_blank" rel="noopener">anuncios activos de Realtor.com por condado, vía FRED</a>.' % D["src"]["list_url"]),
    T("h2c", "How the Math Works", "Cómo Se Hacen las Cuentas"),
    T("p1", "Buying costs the down payment and closing costs up front, then the mortgage, property tax, insurance and upkeep each month (plus mortgage insurance, PMI, until you owe less than 80% of the price if you put down under 20%). Renting costs the rent. Each year, we compare what you'd walk away with: the home's value minus selling costs and what you still owe, against the renter's invested savings." ,
      "Comprar cuesta el pago inicial y los gastos de cierre al principio, y luego la hipoteca, el impuesto a la propiedad, el seguro y el mantenimiento cada mes (más el seguro hipotecario, PMI, hasta deber menos del 80% del precio, si da menos del 20%). Alquilar cuesta la renta. Cada año comparamos con cuánto se quedaría: el valor de la casa menos los gastos de venta y lo que todavía debe, contra los ahorros invertidos de quien alquila."),
    T("p2", "The county rent we start with is the median for a 3-bedroom, closer to the median house than the all-rentals median, which is mostly apartments. Home price growth starts at each county's 30-year pace. Property tax and upkeep grow with the home's value, insurance with rent. At the end, the renter pays tax on investment gains; the buyer doesn't on the home (up to $250,000 of gain, $500,000 for a married couple).",
      "La renta del condado con la que empezamos es la mediana de 3 recámaras, más parecida a la casa mediana que la mediana de todas las rentas, que en su mayoría son apartamentos. La subida del precio de la casa empieza con el ritmo de 30 años de cada condado. El impuesto a la propiedad y el mantenimiento suben con el valor de la casa, el seguro con la renta. Al final, quien alquila paga impuesto sobre sus ganancias de inversión; quien compra no lo paga sobre la casa (hasta $250,000 de ganancia, $500,000 para un matrimonio)."),
    T("p3", 'Not counted: the mortgage interest deduction (most people take the standard deduction) and senior property tax help like <a href="/new-jersey-money-changes-2027">Stay NJ</a>. For the full monthly payment on one home, use the <a href="/mortgage-calculator">mortgage calculator</a>.',
      'No se cuenta: la deducción por intereses de hipoteca (la mayoría usa la deducción estándar) y la ayuda de impuestos para personas mayores como <a href="/es/cambios-de-dinero-en-nueva-jersey-2027">Stay NJ</a>. Para el pago mensual completo de una casa, use la <a href="/es/calculadora-de-hipoteca">calculadora de hipoteca</a>.'),
    T("upd", "Mortgage rate updated %s. County numbers are the latest released." % rate["date_en"], "Tasa de hipoteca actualizada el %s. Las cifras por condado son las más recientes publicadas." % rate["date_es"]),
    T("disc", "General information, not financial advice. Your home, loan and taxes will differ.", "Información general, no asesoría financiera. Su casa, su préstamo y sus impuestos serán distintos."),
)
ES["rv"] = {
    "mort": "Hipoteca (capital e interés)", "tax": "Impuesto a la propiedad", "ins": "Seguro de casa", "maint": "Mantenimiento", "pmi": "PMI",
    "tot": "Total al mes", "rent": "Renta", "up": "Efectivo al principio", "inv": "Ahorros invertidos al principio",
    "be": "Comprar gana en el año {y}", "never": "Alquilar sale mejor los {n} años",
    "sub": "Si se queda {s} años: comprar le deja {b}, alquilar le deja {r}.",
    "rate": " A una tasa de {x}%, comprar ganaría para el año 10.",
    "alt": "Si los precios siguen subiendo como en los últimos 10 años ({g}% al año), comprar gana en el año {y}.",
    "altn": "Aun al ritmo de los últimos 10 años ({g}% al año), alquilar sale mejor.",
    "yr": "Año"}
LJ = json.dumps({k: {"home": c["home"], "rent3": c["rent3"], "tax": c["tax"], "hg30": c["hg30"], "hg10": c["hg10"]} for k, c in C.items()})
JS = """<script>(function(){var C=%s,$=function(i){return document.getElementById(i)};
var EN={mort:'Mortgage (principal and interest)',tax:'Property tax',ins:'Home insurance',maint:'Upkeep',pmi:'PMI',tot:'Total a month',rent:'Rent',up:'Cash up front',inv:'Savings invested up front',
be:'Buying pulls ahead in year {y}',never:'Renting stays ahead for all {n} years',sub:'If you stay {s} years: buying leaves you {b}, renting leaves you {r}.',rate:' At a {x}%% rate, buying would pull ahead by year 10.',alt:'If prices keep rising like the last 10 years ({g}%% a year), buying pulls ahead in year {y}.',altn:'Even at the last-10-years pace ({g}%% a year), renting stays ahead.',yr:'Year'};
function L(){return document.documentElement.lang==='es'?ES.rv:EN}
function m(v){return '$'+Math.round(v).toLocaleString('en-US')}
function n(i){return parseFloat($(i).value)||0}
function sim(o){var Y=30,loan=o.price*(1-o.down/100),i=o.rate/1200,pmt=i?loan*i/(1-Math.pow(1+i,-360)):loan/360,bal=loan,val=o.price,R=o.rent*12,I=o.ins,
rp=o.price*(o.down+o.cb)/100,rc=rp,bp=0,bc=0,out=[],pmi=o.down<20?loan*0.005:0,first=null;
for(var t=1;t<=Y;t++){var tx=val*o.tax/100,mt=val*o.maint/100,pm=bal>0.8*o.price?pmi:0;
if(t===1)first={mort:pmt,tax:tx/12,ins:I/12,maint:mt/12,pmi:pm/12};
for(var k=0;k<12;k++)bal=Math.max(0,bal*(1+i)-pmt);
var B=pmt*12+tx+I+mt+pm;rp*=1+o.inv/100;bp*=1+o.inv/100;if(B>R){rp+=B-R;rc+=B-R}else{bp+=R-B;bc+=R-B}
val*=1+o.hg/100;R*=1+o.rg/100;I*=1+o.rg/100;out.push([val*(1-o.cs/100)-bal+bp-Math.max(0,bp-bc)*o.ct/100,rp-Math.max(0,rp-rc)*o.ct/100])}
var be=0;for(t=0;t<Y;t++){if(out[t][0]>=out[t][1]){be=t+1;break}}return {out:out,be:be,first:first}}
function get(){return {price:n('price'),rent:n('rent'),down:n('down'),rate:n('rate'),stay:Math.min(30,Math.max(1,Math.round(n('stay')))),tax:n('tax'),ins:n('ins'),maint:n('maint'),hg:n('hg'),rg:n('rg'),inv:n('inv'),cb:n('cb'),cs:n('cs'),ct:n('ct')}}
function li(a,b){return '<li><span>'+a+'</span><b>'+b+'</b></li>'}
function draw(out,stay){var W=640,H=260,P=56,max=0,min=0;out.forEach(function(r){max=Math.max(max,r[0],r[1]);min=Math.min(min,r[0],r[1])});
function x(t){return P+(t-1)*(W-P-10)/29}function y(v){return H-26-(v-min)/((max-min)||1)*(H-44)}
var s='';[min,(min+max)/2,max].forEach(function(v){s+='<line x1="'+P+'" x2="'+(W-10)+'" y1="'+y(v)+'" y2="'+y(v)+'" stroke="currentColor" opacity=".12"/><text x="0" y="'+(y(v)+4)+'" font-size="12" fill="currentColor" opacity=".7">'+(Math.abs(v)>=1e6?'$'+(v/1e6).toFixed(1)+'M':Math.abs(v)<500?'$0':'$'+Math.round(v/1e3)+'K')+'</text>'});
[1,5,10,15,20,25,30].forEach(function(t){s+='<text x="'+x(t)+'" y="'+(H-6)+'" font-size="12" fill="currentColor" opacity=".7" text-anchor="middle">'+t+'</text>'});
s+='<line x1="'+x(stay)+'" x2="'+x(stay)+'" y1="10" y2="'+(H-26)+'" stroke="currentColor" opacity=".5" stroke-dasharray="4 4"/>';
[[0,'#0d3f29',''],[1,'#c8102e',' stroke-dasharray="7 4"']].forEach(function(z){s+='<polyline fill="none" stroke="'+z[1]+'" stroke-width="3"'+z[2]+' points="'+out.map(function(r,t){return x(t+1).toFixed(1)+','+y(r[z[0]]).toFixed(1)}).join(' ')+'"/>'});
$('chart').innerHTML=s}
function run(){var o=get(),r=sim(o),t=L(),f=r.first,S=r.out[o.stay-1];
$('vbig').textContent=r.be?t.be.replace('{y}',r.be):t.never.replace('{n}',30);
var sub=t.sub.replace('{s}',o.stay).replace('{b}',m(S[0])).replace('{r}',m(S[1]));
if(!r.be||r.be>10){var lo=0,hi=o.rate,ok=null;for(var k=0;k<20;k++){var mid=(lo+hi)/2,q=sim(Object.assign({},o,{rate:mid}));if(q.be&&q.be<=10){ok=mid;lo=mid}else hi=mid}
if(ok!==null&&ok>0.5)sub+=t.rate.replace('{x}',(Math.floor(ok*4)/4).toFixed(2))}
var cc=C[$('county').value];if(cc&&o.hg<cc.hg10){var a=sim(Object.assign({},o,{hg:cc.hg10}));sub+=' '+(a.be?t.alt.replace('{g}',cc.hg10).replace('{y}',a.be):t.altn.replace('{g}',cc.hg10))}
$('vsub').textContent=sub;
var tot=f.mort+f.tax+f.ins+f.maint+f.pmi;
$('buyl').innerHTML=li(t.up,m(o.price*(o.down+o.cb)/100))+li(t.mort,m(f.mort))+li(t.tax,m(f.tax))+li(t.ins,m(f.ins))+li(t.maint,m(f.maint))+(f.pmi?li(t.pmi,m(f.pmi)):'')+li(t.tot,m(tot));
$('rentl').innerHTML=li(t.inv,m(o.price*(o.down+o.cb)/100))+li(t.rent,m(o.rent))+li(t.tot,m(o.rent));
draw(r.out,o.stay)}
$('county').addEventListener('change',function(){var c=C[this.value];$('price').value=c.home;$('rent').value=c.rent3;$('tax').value=c.tax;$('hg').value=c.hg30;run()});
document.querySelectorAll('.rv input').forEach(function(e){e.addEventListener('input',run)});
run();new MutationObserver(run).observe(document.documentElement,{attributes:true,attributeFilter:['lang']})})();</script>
<script src="/calc-share.js?v=1" defer></script>
<script src="/vids.js?v=1" defer></script>
""" % LJ
es_js = "<script>\nconst ES=%s;\n" % json.dumps(ES, ensure_ascii=False)
foot = re.sub(r"<script>\nconst ES=\{.*?\};\n", lambda _: es_js, foot, count=1, flags=re.S)
foot = foot.replace("</body>", JS + "</body>", 1)
open(R + SLUG + ".html", "w", encoding="utf-8").write(head + main + foot)
sm = open(R + "sitemap.xml", encoding="utf-8").read()
today = datetime.date.today().isoformat()
if "/%s<" % SLUG not in sm:
    sm = sm.replace("</urlset>", "  <url><loc>https://cuccioandco.com/%s</loc><lastmod>%s</lastmod></url>\n</urlset>" % (SLUG, today))
else:
    sm = re.sub(r"(/%s</loc><lastmod>)[^<]*" % SLUG, r"\g<1>" + today, sm)
open(R + "sitemap.xml", "w", encoding="utf-8").write(sm)
subprocess.run(["python3", R + "scripts/build_spanish_pages.py", SLUG], check=True)
print("built", SLUG, rate["date_en"])
