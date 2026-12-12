"""North Jersey Money hub: /north-jersey-money (+ /es/dinero-en-el-norte-de-nueva-jersey).
County facts come from scripts/rent_vs_buy.json (same data as the Rent vs. Buy calculator), so refresh that
file and run both builders. New NJ page: add a card to SECTIONS. New NJ video: add "/north-jersey-money" and
"/es/dinero-en-el-norte-de-nueva-jersey" to its p list in vids.js.
Run: python3 scripts/build_nj_hub.py"""
import json, re, html, os, subprocess, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
SLUG, ES_SLUG = "north-jersey-money", "dinero-en-el-norte-de-nueva-jersey"
D = json.load(open(R + "scripts/rent_vs_buy.json"))
C = D["counties"]

src = open(R + "inflation-tracker.html", encoding="utf-8").read()
head = src[:src.index("<main>")]
foot = src[src.index("<footer", src.index("</main>")):]
old_es = json.loads(re.search(r"const ES=(\{.*?\});\n", foot, re.S).group(1))
ES = {k: old_es[k] for k in set(re.findall(r'data-t="([^"]+)"', head + foot[:foot.index("<script>\nconst ES=")])) if k in old_es}
foot = re.sub(r'<script src="/(odds|article)\.js[^"]*" defer></script>\n?', "", foot)

title = "North Jersey Money: Bergen, Essex, Hudson and Passaic | Cuccio &amp; Co."
desc = "Money in North Jersey: home prices, rents and property taxes for Bergen, Essex, Hudson and Passaic, plus 2027 NJ changes, gas prices, minimum wage, taxes and calculators. English and Spanish."
head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, head, count=1, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(desc), head, count=1)
head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://cuccioandco.com/%s">' % SLUG, head, count=1)
og = "North Jersey Money"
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

# (en href, es href, en title, es title, en blurb, es blurb)
SECTIONS = [
  (("Start Here", "Empiece Aquí"), [
    ("/new-jersey-money-changes-2027", "/es/cambios-de-dinero-en-nueva-jersey-2027", "What Changes in NJ in 2027", "Lo Que Cambia en NJ en 2027", "Minimum wage, paycheck deductions, tolls, PATH, gas tax and the child tax credit, with dates.", "Salario mínimo, descuentos del cheque, peajes, PATH, impuesto a la gasolina y crédito por hijos, con fechas."),
    ("/rent-vs-buy-north-jersey", "/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey", "Rent vs. Buy in North Jersey", "¿Alquilar o Comprar en el Norte de NJ?", "Your county's prices, rents and taxes: the year buying pulls ahead.", "Precios, rentas e impuestos de su condado: el año en que comprar gana."),
    ("/stay-or-leave-new-jersey", "/es/quedarse-o-irse-de-nueva-jersey", "Stay in NJ or Leave?", "¿Quedarse en NJ o Irse?", "Property tax, income tax and pay vs Florida, Pennsylvania and North Carolina.", "Impuesto a la propiedad, impuesto sobre el ingreso y sueldo contra Florida, Pensilvania y Carolina del Norte."),
  ]),
  (("Prices", "Precios"), [
    ("/nj-gas-prices", "/es/precios-de-gasolina-en-nueva-jersey", "NJ Gas Prices", "Precios de la Gasolina en NJ", "North vs South Jersey vs the U.S., updated monthly.", "Norte vs sur de NJ vs EE. UU., cada mes."),
    ("/grocery-prices", "/es/precios-de-comida-y-gasolina", "What Things Cost", "Lo Que Cuestan las Cosas", "Eggs, milk, coffee, beef and power: U.S. average prices.", "Huevos, leche, café, carne y luz: precios promedio en EE. UU."),
    ("/mortgage-calculator", "/es/calculadora-de-hipoteca", "Mortgage Calculator", "Calculadora de Hipoteca", "The full monthly payment with property tax and insurance.", "El pago mensual completo con impuestos y seguro."),
  ]),
  (("Paychecks and Taxes", "Sueldo e Impuestos"), [
    ("/nj-minimum-wage-calculator", "/es/salario-minimo-nueva-jersey-2027", "2027 NJ Minimum Wage", "Salario Mínimo NJ 2027", "$16.48 an hour: what the raise means by week and year.", "$16.48 la hora: lo que significa el aumento por semana y año."),
    ("/2027-paycheck-calculator", "/es/calculadora-de-sueldo-neto-2027", "2027 Paycheck Calculator", "Calculadora de Sueldo Neto 2027", "Take-home pay after taxes and your 401(k).", "Su pago neto después de impuestos y su 401(k)."),
    ("/new-jersey-sales-tax-basics", "/es/impuesto-de-ventas-nueva-jersey", "NJ Sales Tax Basics", "Impuesto de Ventas de NJ", "The 6.625% rate, what's taxable and when to file.", "La tasa de 6.625%, qué paga impuesto y cuándo declarar."),
    ("/cuanto-apartar-para-impuestos-nj", "/cuanto-apartar-para-impuestos-nj", "Self-Employed Tax Set-Aside (in Spanish)", "¿Cuánto Apartar para Impuestos en NJ?", "How much to save each month if you work for yourself in NJ.", "Cuánto apartar cada mes si trabaja por su cuenta en NJ."),
  ]),
  (("For Business Owners", "Para Dueños de Negocios"), [
    ("/nj-employee-cost-calculator", "/es/costo-de-un-empleado-nueva-jersey", "True Cost of an Employee (NJ 2027)", "Costo Real de un Empleado (NJ 2027)", "Pay plus every employer tax, per year and per hour.", "La paga más los impuestos del empleador, al año y por hora."),
    ("/employee-or-contractor-new-jersey", "/es/empleado-o-contratista-nueva-jersey", "Employee or Contractor in NJ?", "¿Empleado o Contratista en NJ?", "New Jersey's strict ABC test, in plain words.", "La estricta prueba ABC de Nueva Jersey, en palabras sencillas."),
    ("/nj-business-news", "/nj-business-news", "This Week for NJ Business Owners", "Esta Semana para Negocios en NJ", "New rules, deadlines and grants, every Monday.", "Reglas nuevas, fechas límite y subsidios, cada lunes."),
  ]),
]

CSS = """<style>
.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}
.cty{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0}@media(max-width:520px){.cty{grid-template-columns:1fr}}
.cty>div{border:1px solid var(--rule);border-radius:14px;padding:14px}.cty h3{margin:0 0 8px;font-size:19px}.cty dl{margin:0;display:grid;grid-template-columns:auto auto;gap:4px 10px;font-size:15px}.cty dt{color:var(--soft)}.cty dd{margin:0;text-align:right;font-weight:700;font-variant-numeric:tabular-nums}
.hub{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;margin:12px 0 8px}
.hub a{display:block;border:1px solid var(--rule);border-radius:14px;padding:14px;text-decoration:none;color:inherit;height:100%;box-sizing:border-box}.hub a:hover{border-color:#0d3f29}.hub b{display:block;color:#0d3f29;margin-bottom:4px}.hub span{font-size:15px;color:var(--soft)}
.faq h3{font-size:18px;margin:18px 0 4px}.faq p{margin:0}
.src{font-size:14px;color:var(--soft)}
</style>"""

def fact_card(k, c):
    yearly = c["home"] * c["tax"] / 100
    chg = (c["list26"] / c["list19"] - 1) * 100
    rows = [("home", "Median home value", "Valor mediano de casa", usd(c["home"])),
            ("rent", "3-bedroom rent", "Renta de 3 recámaras", usd(c["rent3"]) + T("umo", "/mo", "/mes")),
            ("tax", "Property tax rate", "Tasa de impuesto", "%.2f%%" % c["tax"]),
            ("bill", "Tax on that home", "Impuesto de esa casa", usd(round(yearly, -1)) + T("uyr", "/yr", "/año")),
            ("grow", "Prices, last 10 yrs", "Precios, últimos 10 años", "+%.1f%%" % c["hg10"] + T("uyr", "/yr", "/año")),
            ("list", "Homes for sale vs 2019", "Casas a la venta vs 2019", "%.0f%%" % chg)]
    dl = "".join("<dt>%s</dt><dd>%s</dd>" % (T("f%s_%s" % (k, r[0]), r[1], r[2]), r[3]) for r in rows)
    return '<div><h3>%s</h3><dl>%s</dl></div>' % (c["name"], dl)

def section(i, sec):
    (en, es), cards = sec
    out = '<h2>%s</h2><div class="hub">' % T("s%d" % i, en, es)
    for j, (he, hs, te, ts, be, bs) in enumerate(cards):
        k = "c%d_%d" % (i, j)
        ES[k] = '<a href="%s"><b>%s</b><span>%s</span></a>' % (hs, ts, bs)
        out += '<div data-t="%s"><a href="%s"><b>%s</b><span>%s</span></a></div>' % (k, he, te, be)
    return out + "</div>"

bg, ex, hu, pa = C["bergen"], C["essex"], C["hudson"], C["passaic"]
lo = min(C.values(), key=lambda c: c["tax"]); hi = max(C.values(), key=lambda c: c["tax"])
t19 = sum(c["list19"] for c in C.values()); t26 = sum(c["list26"] for c in C.values()); lchg = round((1 - t26 / t19) * 100)
FAQ = [
  ("q1", "What is the property tax rate in North Jersey?", "¿Cuál es la tasa de impuesto a la propiedad en el norte de NJ?",
   "Averaged across each county's towns for 2025: %s %.2f%%, %s %.2f%%, %s %.2f%% and %s %.2f%% of a home's value a year. %s is the highest and %s the lowest of the four." % (bg["name"], bg["tax"], ex["name"], ex["tax"], hu["name"], hu["tax"], pa["name"], pa["tax"], hi["name"], lo["name"]),
   "Promedio de los pueblos de cada condado en 2025: %s %.2f%%, %s %.2f%%, %s %.2f%% y %s %.2f%% del valor de la casa al año. %s es el más alto y %s el más bajo de los cuatro." % (bg["name"], bg["tax"], ex["name"], ex["tax"], hu["name"], hu["tax"], pa["name"], pa["tax"], hi["name"], lo["name"])),
  ("q2", "How much does a home cost in Bergen County?", "¿Cuánto cuesta una casa en el condado de Bergen?",
   "The median owner-occupied home in Bergen County was worth %s in the Census Bureau's 2024 survey, the highest of the four North Jersey counties. Prices there rose about %.1f%% a year over the last 10 years." % (usd(bg["home"]), bg["hg10"]),
   "La casa mediana de dueño en Bergen valía %s en la encuesta de 2024 de la Oficina del Censo, la más alta de los cuatro condados del norte de NJ. Los precios subieron cerca de %.1f%% al año en los últimos 10 años." % (usd(bg["home"]), bg["hg10"])),
  ("q3", "What is the average rent in North Jersey?", "¿Cuánto es la renta promedio en el norte de NJ?",
   "Median gross rent for a 3-bedroom, utilities included: %s in Bergen, %s in Hudson, %s in Passaic and %s in Essex (Census Bureau, 2024)." % (usd(bg["rent3"]), usd(hu["rent3"]), usd(pa["rent3"]), usd(ex["rent3"])),
   "Renta bruta mediana de 3 recámaras, con servicios: %s en Bergen, %s en Hudson, %s en Passaic y %s en Essex (Oficina del Censo, 2024)." % (usd(bg["rent3"]), usd(hu["rent3"]), usd(pa["rent3"]), usd(ex["rent3"]))),
  ("q4", "Is there a housing shortage in North Jersey?", "¿Hay escasez de vivienda en el norte de NJ?",
   "Yes. Homes for sale in Bergen, Essex, Hudson and Passaic were down %d%% in September 2026 from September 2019, and the state says New Jersey needs 35,000 to 41,000 new homes a year, against about 21,000 a year built from 2010 to 2020." % lchg,
   "Sí. Las casas a la venta en Bergen, Essex, Hudson y Passaic bajaron %d%% en septiembre de 2026 frente a septiembre de 2019, y el estado dice que Nueva Jersey necesita de 35,000 a 41,000 casas nuevas al año, contra unas 21,000 al año construidas de 2010 a 2020." % lchg),
  ("q5", "What is the New Jersey minimum wage in 2027?", "¿Cuál es el salario mínimo de Nueva Jersey en 2027?",
   "$16.48 an hour for most workers from January 1, 2027, up 56 cents. Employers with fewer than six workers and seasonal employers pay at least $16.25.",
   "$16.48 la hora para la mayoría desde el 1 de enero de 2027, 56 centavos más. Los empleadores con menos de seis trabajadores y los de temporada pagan al menos $16.25."),
]
faq_html = '<div class="faq">' + "".join("<h3>%s</h3><p>%s</p>" % (T(k + "q", qe, qs), T(k + "a", ae, as_)) for k, qe, qs, ae, as_ in FAQ) + "</div>"

def ld(lang):
    i = 1 if lang == "en" else 2
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f[i], "acceptedAnswer": {"@type": "Answer", "text": f[i + 2]}} for f in FAQ]}
    biz = {"@type": "ProfessionalService", "name": "Cuccio & Co.", "url": "https://cuccioandco.com/", "logo": "https://cuccioandco.com/img/logo.png",
           "address": {"@type": "PostalAddress", "addressLocality": "Hasbrouck Heights", "addressRegion": "NJ", "addressCountry": "US"},
           "areaServed": [{"@type": "AdministrativeArea", "name": "%s County, NJ" % c["name"]} for c in C.values()],
           "availableLanguage": ["English", "Spanish"]}
    return '<!--ldhub--><script type="application/ld+json">%s</script><!--/ldhub-->' % json.dumps({"@context": "https://schema.org", "@graph": [biz, faq]}, ensure_ascii=False)

main = "<main>" + CSS + """
<p class="wk-k">%s</p>
<h1>%s</h1>
<p class="lede">%s</p>
<h2>%s</h2>
<div class="cty">%s</div>
<p class="src">%s</p>
%s
<div id="vidslot"></div>
<h2>%s</h2>
%s
<p class="src">%s</p>
%s
</main>
""" % (
    T("k", "Bergen · Essex · Hudson · Passaic", "Bergen · Essex · Hudson · Passaic"),
    T("h", "North Jersey Money", "Dinero en el Norte de Nueva Jersey"),
    T("l", "Home prices, rents, taxes, paychecks and prices for the four counties closest to the city, with every number sourced.",
      "Precios de casas, rentas, impuestos, sueldos y precios de los cuatro condados más cerca de la ciudad, con la fuente de cada cifra."),
    T("hq", "County Quick Facts", "Datos Rápidos por Condado"),
    "".join(fact_card(k, c) for k, c in C.items()),
    T("qs", 'Home values and 3-bedroom rents: <a href="%s" target="_blank" rel="noopener">Census Bureau, ACS %s</a>. Tax rates: <a href="%s" target="_blank" rel="noopener">NJ Treasury, %s</a> (average of each town\'s effective rate); the yearly tax is that rate on the median home. Price growth: <a href="%s" target="_blank" rel="noopener">FHFA House Price Index</a>, 2015–2025. Homes for sale: <a href="%s" target="_blank" rel="noopener">Realtor.com via FRED</a>, Sept. 2019 vs Sept. 2026.'
      % (D["src"]["acs_url"], D["src"]["acs"], D["src"]["tax_url"], D["src"]["tax"], D["src"]["hpi_url"], D["src"]["list_url"]),
      'Valores de casas y rentas de 3 recámaras: <a href="%s" target="_blank" rel="noopener">Oficina del Censo, ACS %s</a>. Tasas de impuesto: <a href="%s" target="_blank" rel="noopener">Tesoro de NJ, %s</a> (promedio de la tasa efectiva de cada pueblo); el impuesto anual es esa tasa sobre la casa mediana. Subida de precios: <a href="%s" target="_blank" rel="noopener">Índice de Precios de Viviendas de la FHFA</a>, 2015–2025. Casas a la venta: <a href="%s" target="_blank" rel="noopener">Realtor.com vía FRED</a>, sept. 2019 vs sept. 2026.'
      % (D["src"]["acs_url"], D["src"]["acs"], D["src"]["tax_url"], D["src"]["tax"], D["src"]["hpi_url"], D["src"]["list_url"])),
    "".join(section(i, s) for i, s in enumerate(SECTIONS)),
    T("hf", "North Jersey Money Questions", "Preguntas de Dinero del Norte de NJ"),
    faq_html,
    T("disc", "General information, not financial, tax or legal advice.", "Información general, no asesoría financiera, fiscal ni legal."),
    ld("en"),
)
JS = '<script src="/vids.js?v=1" defer></script>\n'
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
# Spanish twin: Spanish FAQ schema
p = R + "es/%s.html" % ES_SLUG
s = open(p, encoding="utf-8").read()
s = re.sub(r"<!--ldhub-->.*?<!--/ldhub-->", lambda _: ld("es"), s, count=1, flags=re.S)
open(p, "w", encoding="utf-8").write(s)
print("built", SLUG)
