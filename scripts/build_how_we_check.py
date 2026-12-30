"""Builder for /how-we-check-our-numbers (EN + ES text): the 2027 rules we checked, each with its official source.
Only add a row after opening the source and reading the number there. Then set CHECKED, add a line to LOG, update checked.js, and run:
python3 scripts/build_how_we_check.py && python3 scripts/build_spanish_pages.py how-we-check-our-numbers"""
import html, json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
SLUG = "how-we-check-our-numbers"
CHECKED, CHECKED_EN, CHECKED_ES = "2026-12-27", "December 27, 2026", "27 de diciembre de 2026"

IRS_TAX = "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts"
IRS_RET = "https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500"
IRS_MI = "https://www.irs.gov/newsroom/irs-sets-an-increase-in-the-business-standard-mileage-rate-to-76-point-5-cents-per-mile-for-2027"
IRS_15 = "https://www.irs.gov/pub/irs-pdf/p15.pdf"
SSA = "https://www.ssa.gov/news/en/cola/factsheets/2027.html"
NJ_WAGE = "https://www.nj.gov/labor/lwdhome/press/2026/20260929_min_wage.shtml"
NJ_RATE = "https://www.nj.gov/labor/ea/employer-services/rate-info/"
# rule EN, rule ES, 2026, 2027, source name EN, ES, source URL, our page EN, link text EN, our page ES, link text ES
ROWS = [
    ("Standard deduction, single", "Deducción estándar, soltero", "$16,100", "$16,600", "IRS", "IRS", IRS_TAX, "/2027-tax-brackets", "2027 brackets", "/es/tramos-de-impuestos-2027", "tramos 2027"),
    ("Standard deduction, married filing jointly", "Deducción estándar, casados en conjunto", "$32,200", "$33,200", "IRS", "IRS", IRS_TAX, "/2027-paycheck-calculator", "paycheck calculator", "/es/calculadora-de-sueldo-neto-2027", "calculadora de sueldo"),
    ("Pay that Social Security tax applies to", "Sueldo que paga impuesto del Seguro Social", "$184,500", "$192,300", "Social Security", "Seguro Social", SSA, "/tax-calculator", "tax calculator", "/es/calculadora-de-impuestos-trabajador-independiente", "calculadora de impuestos"),
    ("401(k) limit, under age 50", "Límite del 401(k), menores de 50", "$24,500", "$25,500", "IRS", "IRS", IRS_RET, "/2027-401k-ira-limits", "all the limits", "/es/limites-401k-ira-2027", "todos los límites"),
    ("IRA limit, under age 50", "Límite de la IRA, menores de 50", "$7,500", "$7,500", "IRS", "IRS", IRS_RET, "/2027-401k-ira-limits", "all the limits", "/es/limites-401k-ira-2027", "todos los límites"),
    ("Pay a contractor this much, send a 1099-NEC", "Si le paga esto a un contratista, manda un 1099-NEC", "$2,000", "$2,100", "IRS Publication 15", "Publicación 15 del IRS", IRS_15, "/1099-checker", "1099 checker for 2026 pay", "/1099-checker?lang=es", "revisor de 1099 para pagos de 2026"),
    ("Business miles, IRS rate per mile (2026 changed on July 1)", "Millas de negocio, tarifa del IRS por milla (2026 cambió el 1 de julio)", "72.5¢ / 76¢", "76.5¢", "IRS", "IRS", IRS_MI, "/mileage-calculator", "mileage calculator", "/es/calculadora-deduccion-de-millas", "calculadora de millas"),
    ("New Jersey minimum wage, most workers", "Salario mínimo de Nueva Jersey, la mayoría", "$15.92", "$16.48", "NJ Labor", "Trabajo de NJ", NJ_WAGE, "/nj-minimum-wage-calculator", "wage calculator", "/es/salario-minimo-nueva-jersey-2027", "calculadora de salario"),
    ("NJ disability and family leave, from your check (2027: on pay up to $177,100)", "Incapacidad y licencia familiar de NJ, de su cheque (2027: hasta $177,100 de sueldo)", "0.42%", "0.48%", "NJ Labor", "Trabajo de NJ", NJ_RATE, "/new-jersey-money-changes-2027", "NJ changes", "/es/cambios-de-dinero-en-nueva-jersey-2027", "cambios en NJ"),
    ("Pay that NJ unemployment tax applies to", "Sueldo que paga impuesto de desempleo de NJ", "$44,800", "$46,400", "NJ Labor", "Trabajo de NJ", NJ_RATE, "/nj-employee-cost-calculator", "cost of an employee", "/es/costo-de-un-empleado-nueva-jersey", "costo de un empleado"),
]
# What changed on the site, newest first. True changes only.
LOG = [
    ("Dec 30, 2026", "30 de dic. de 2026", 'The IRS set the 2027 mileage rate: 76.5¢ a mile. The <a href="/mileage-calculator">mileage calculator</a> has it now, and does 2026 with both of its rates.', 'El IRS fijó la tarifa de millas de 2027: 76.5¢ por milla. La <a href="/es/calculadora-deduccion-de-millas">calculadora de millas</a> ya la tiene, y hace 2026 con sus dos tarifas.'),
    ("Dec 30, 2026", "30 de dic. de 2026", 'The <a href="/mileage-log-template">Mileage Log</a> on Gumroad now comes with the 2027 rate. Type 2026 as the year and it uses the 2026 rates.', 'El <a href="/es/plantilla-registro-de-millas">Registro de Millas</a> en Gumroad ya trae la tarifa de 2027. Escriba 2026 como año y usa las tarifas de 2026.'),
    ("Dec 27, 2026", "27 de dic. de 2026", 'The <a href="/self-employed-tax-tracker-template">Tax Set-Aside Tracker</a> on Gumroad now comes with 2027 rates.', 'El <a href="/es/control-de-impuestos-trabajador-independiente">control de impuestos</a> en Gumroad ya trae las tasas de 2027.'),
    ("Dec 27, 2026", "27 de dic. de 2026", 'Fixed: the <a href="/nj-employee-cost-calculator">employee cost calculator</a> and the <a href="/nj-minimum-wage-calculator">minimum wage calculator</a> now count hours over 40 at time and a half.', 'Corregido: la <a href="/es/costo-de-un-empleado-nueva-jersey">calculadora de costo de un empleado</a> y la de <a href="/es/salario-minimo-nueva-jersey-2027">salario mínimo</a> ya cuentan las horas después de 40 a tiempo y medio.'),
    ("Dec 27, 2026", "27 de dic. de 2026", 'Fixed: the <a href="/tax-calculator">self-employed tax calculator</a> showed a small New Jersey income tax at $10,000 or less a year. Single filers owe none.', 'Corregido: la <a href="/es/calculadora-de-impuestos-trabajador-independiente">calculadora de impuestos</a> mostraba un pequeño impuesto de Nueva Jersey con $10,000 o menos al año. Un soltero no debe nada.'),
    ("Dec 27, 2026", "27 de dic. de 2026", 'The <a href="/tax-calculator">self-employed tax calculator</a> now does 2027. You can still switch to 2026.', 'La <a href="/es/calculadora-de-impuestos-trabajador-independiente">calculadora de impuestos</a> ya hace 2027. Todavía puede cambiar a 2026.'),
    ("Dec 27, 2026", "27 de dic. de 2026", "The 1099 pages now show the $2,100 line for payments made in 2027.", "Las páginas del 1099 ya muestran el mínimo de $2,100 para pagos hechos en 2027."),
    ("Dec 27, 2026", "27 de dic. de 2026", 'Fixed: the <a href="/mileage-calculator">mileage pages</a> showed one rate for all of 2026. There are two: 72.5¢ a mile through June 30 and 76¢ from July 1.', 'Corregido: las <a href="/es/calculadora-deduccion-de-millas">páginas de millas</a> mostraban una sola tarifa para todo 2026. Son dos: 72.5¢ por milla hasta el 30 de junio y 76¢ desde el 1 de julio.'),
]

src = open(R + "ask-nick.html", encoding="utf-8").read()
head = src[:src.index("<main>")]
foot = src[src.index("<footer", src.index("</main>")):]
old_es = json.loads(re.search(r"const ES=(\{.*?\});\n", foot, re.S).group(1))
ES = {k: old_es[k] for k in ("nav", "nav2", "nav3")}
foot = foot[:foot.index("<script>(function(){var f=document.getElementById('askf')")]  # shared footer only

title = "How We Check Our Numbers: 2027 Tax and Pay Rules, With Sources | Cuccio &amp; Co."
og = "How We Check Our Numbers"
desc = "The 2027 tax and pay numbers we've checked, each with its link to the IRS, Social Security or New Jersey."
url = "https://cuccioandco.com/" + SLUG
head = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % title, head, count=1, flags=re.S)
for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*'):
    head = re.sub(pat, lambda m: m.group(1) + html.escape(desc), head)
for pat in (r'(<meta property="og:title" content=")[^"]*', r'(<meta name="twitter:title" content=")[^"]*'):
    head = re.sub(pat, lambda m: m.group(1) + og, head)
head = head.replace("https://cuccioandco.com/ask-nick", url)
head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)
schema = {"@context": "https://schema.org", "@type": "WebPage", "name": og, "description": desc, "url": url, "dateModified": "2026-12-30",
          "publisher": {"@type": "Organization", "name": "Cuccio & Co.", "url": "https://cuccioandco.com"}}
head = head.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(schema), 1)


def T(k, en, es, tag="span", attrs=""):
    ES[k] = es
    return '<%s data-t="%s"%s>%s</%s>' % (tag, k, attrs, en, tag)


CSS = """<style>
.xl{border:1px solid #b9cfc2;border-radius:12px;overflow:hidden;background:#fff;color:#11181c;margin:16px 0 0}
.xl table{width:100%;border-collapse:collapse;font-size:16px}
.xl th,.xl td{border-top:1px solid #dbe6df;padding:12px 14px;text-align:left;vertical-align:top}
.xl thead th{background:#f3f7f4;color:#4a5a55;font-size:14px;border-top:0}
.xl tbody th{font-weight:700;line-height:1.35}
.xl .s{display:block;font-weight:400;font-size:15px;margin-top:4px;color:#4a5a55}.xl .s a{color:#14623f;display:inline-block;padding:3px 0}
.xl td,.xl thead th+th{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.xl td:last-child{background:#edf5ee;font-weight:800;color:#0d3f29}.xl thead th:last-child{color:#0d3f29}
.log{list-style:none;padding:0;margin:14px 0 0}.log li{padding:12px 0;border-top:1px solid var(--rule)}.log b{display:block;font-size:14px;color:var(--soft)}
main h2{font-size:28px;margin:46px 0 6px}
@media(max-width:600px){.xl .s i{display:none}.xl .s a{display:flex!important;align-items:center;min-height:40px;padding:0!important;margin:0!important}.xl th,.xl td{padding:10px 9px}.xl table{font-size:15px}}
</style>"""
rows = "".join('<tr><th scope="row">%s<span class="s">%s</span></th><td>%s</td><td>%s</td></tr>' % (
    T("r%d" % i, en, es),
    T("s%d" % i, '<a href="%s" target="_blank" rel="noopener">%s</a><i> · </i><a href="%s">%s</a>' % (u, sn, pe, le), '<a href="%s" target="_blank" rel="noopener">%s</a><i> · </i><a href="%s">%s</a>' % (u, ss, ps, ls)),
    a, b) for i, (en, es, a, b, sn, ss, u, pe, le, ps, ls) in enumerate(ROWS))
log = "".join("<li>%s%s</li>" % (T("d%d" % i, d, de, "b"), T("g%d" % i, t, te)) for i, (d, de, t, te) in enumerate(LOG))

main = "<main>" + CSS + "<h1>" + T("h", "How We Check Our Numbers", "Cómo Revisamos los Números") + '</h1><p class="lede">' + \
    T("l", "Tax and pay rules change every January. These are the 2027 numbers we've already checked, with the link to whoever sets them. Go look for yourself.",
      "Las reglas de impuestos y sueldos cambian cada enero. Estos son los números de 2027 que ya revisamos, con el enlace de quien los pone. Véalos usted mismo.") + "</p>" + \
    "<h2>" + T("h1", "Ready for 2027", "Listos para 2027") + "</h2><p>" + T("c", "Checked " + CHECKED_EN + ". Mileage rate checked December 30, 2026.", "Revisado el " + CHECKED_ES + ". Tarifa de millas revisada el 30 de diciembre de 2026.") + \
    '</p><div class="xl"><table><thead><tr><th scope="col">' + T("th", "The rule", "La regla") + '</th><th scope="col">2026</th><th scope="col">2027</th></tr></thead><tbody>' + rows + "</tbody></table></div><p>" + \
    T("y", "Filing a return in early 2027? That one is for 2026, so use the 2026 numbers. The 2027 column is for money you earn and miles you drive from January 1.",
      "¿Va a declarar a principios de 2027? Esa declaración es de 2026, así que use los números de 2026. La columna de 2027 es para lo que gane y las millas que maneje desde el 1 de enero.") + "</p>" + \
    "<h2>" + T("h3", "What We Do Before a Number Goes Up", "Lo Que Hacemos Antes de Publicar un Número") + "</h2><ul><li>" + \
    T("a1", "<b>Go to the source.</b> For tax and pay rules, that's the IRS, Social Security or the State of New Jersey.", "<b>Vamos a la fuente.</b> Para impuestos y sueldos, es el IRS, el Seguro Social o el Estado de Nueva Jersey.") + "</li><li>" + \
    T("a2", "<b>Run the math.</b> We test a calculator against examples worked out separately.", "<b>Hacemos la cuenta.</b> Probamos la calculadora con ejemplos resueltos aparte.") + "</li><li>" + \
    T("a3", "<b>Date it.</b> The pages in the list above carry the day we checked them or the year they're for.", "<b>Le ponemos fecha.</b> Las páginas de la lista de arriba llevan el día en que las revisamos o el año al que corresponden.") + "</li></ul>" + \
    "<h2>" + T("h4", "What We've Updated", "Lo Que Hemos Actualizado") + '</h2><ul class="log">' + log + "</ul>" + \
    "<h2>" + T("h5", "See Something Off?", "¿Ve Algo Mal?") + "</h2><p>" + \
    T("m", 'Email <a href="mailto:nick@cuccioandco.com?subject=Check%20this%20number">nick@cuccioandco.com</a> with the page and the number. If it\'s wrong, we fix it and list it here.',
      'Escriba a <a href="mailto:nick@cuccioandco.com?subject=Revise%20este%20n%C3%BAmero">nick@cuccioandco.com</a> con la página y el número. Si está mal, lo corregimos y lo ponemos en esta lista.') + "</p>" + \
    "<h2>" + T("h6", "Plan Your 2027", "Planee su 2027") + "</h2><p>" + \
    T("b", '<a class="btn" href="/2027-paycheck-calculator">See Your 2027 Paycheck</a>', '<a class="btn" href="/es/calculadora-de-sueldo-neto-2027">Vea su Cheque de 2027</a>') + "</p><p>" + \
    T("pl", 'Then set up the year: <a href="/2027-money-reset">2027 Money Reset</a> · <a href="/tax-dates-2027">2027 tax dates</a> · <a href="/templates">Excel templates</a>',
      'Después prepare el año: <a href="/es/reinicio-de-dinero-2027">Reinicio de Dinero 2027</a> · <a href="/es/fechas-de-impuestos-2027">fechas de impuestos 2027</a> · <a href="/es/plantillas">plantillas de Excel</a>') + '</p><p class="note">' + \
    T("disc", "General information, not tax or legal advice. For your own situation, talk to a CPA or tax professional.", "Información general, no es asesoría fiscal ni legal. Para su caso, hable con un contador (CPA) o profesional de impuestos.") + "</p></main>\n"
foot = re.sub(r"const ES=\{.*?\};\n", lambda m: "const ES=" + json.dumps(ES, ensure_ascii=False) + ";\n", foot, count=1, flags=re.S)
if "</body>" not in foot:
    foot += "</body>\n</html>\n"
open(R + SLUG + ".html", "w", encoding="utf-8").write(head + main + foot)

sm = open(R + "sitemap.xml", encoding="utf-8").read()
if url + "<" not in sm:
    sm = sm.replace("</urlset>", "  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n</urlset>" % (url, CHECKED))
    open(R + "sitemap.xml", "w", encoding="utf-8").write(sm)
ix = json.load(open(R + "search-index.json", encoding="utf-8"))
ix = [x for x in ix if x["u"] != "/" + SLUG] + [{"u": "/" + SLUG, "t": og, "d": desc, "te": ES["h"], "de": ES["l"], "k": "fact check sources 2027 rules law updates corrections IRS Social Security New Jersey verificar fuentes ley"}]
json.dump(ix, open(R + "search-index.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("built", SLUG)
