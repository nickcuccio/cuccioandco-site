"""NJ Gas Prices: /nj-gas-prices (+ /es/precios-de-gasolina-en-nueva-jersey).
Data: scripts/prices/nj_gas.json (BLS Average Price Data, monthly). Monthly refresh after each CPI release:
in a browser on api.bls.gov, POST /publicAPI/v1/timeseries/data/ with SERIES below (startyear = this year),
add the new month to each series (key "YY-MM"), set "next", then: python3 scripts/build_nj_gas.py"""
import json, re, html, os, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
SLUG = "nj-gas-prices"
D = json.load(open(R + "scripts/prices/nj_gas.json"))
S = D["s"]
SERIES = list(S)
N, SO, US = "APUS12A74714", "APUS12B74714", "APU000074714"
last = max(S[N]); y, m = last.split("-"); ya = "%02d-%s" % (int(y) - 1, m)
MON_EN = "January February March April May June July August September October November December".split()
MON_ES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
mi = int(m) - 1; full_y = "20" + y
when_en = "%s %s" % (MON_EN[mi], full_y); when_es = "%s de %s" % (MON_ES[mi], full_y)

src = open(R + "inflation-tracker.html", encoding="utf-8").read()
head = src[:src.index("<main>")]
foot = src[src.index("<footer", src.index("</main>")):]
old_es = json.loads(re.search(r"const ES=(\{.*?\});\n", foot, re.S).group(1))
ES = {k: old_es[k] for k in set(re.findall(r'data-t="([^"]+)"', head + foot[:foot.index("<script>\nconst ES=")])) if k in old_es}
foot = re.sub(r'<script src="/(odds|article)\.js[^"]*" defer></script>\n?', "", foot)

def money(v): return "$%.2f" % v
def pct(a, b): return (a / b - 1) * 100
n, so, us = S[N][last], S[SO][last], S[US][last]
pn, ps, pu = pct(n, S[N][ya]), pct(so, S[SO][ya]), pct(us, S[US][ya])
title = "New Jersey Gas Prices: North vs South Jersey vs the U.S. | Cuccio &amp; Co."
desc = "Average gas prices in North Jersey (Newark area) and South Jersey (Camden area) vs the U.S.: regular, mid-grade and premium and the change in a year, from BLS data. %s." % when_en
head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, head, count=1, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(desc), head, count=1)
head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://cuccioandco.com/%s">' % SLUG, head, count=1)
og = "NJ Gas Prices: North vs South Jersey"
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
def chg(v):
    c = "up" if v > 0 else "dn"
    return '<b class="%s">%s%.0f%%</b>' % (c, "+" if v > 0 else "", v)

CSS = """<style>
.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:20px 0}@media(max-width:620px){.tiles{grid-template-columns:1fr}}
.tile{border:1px solid var(--rule);border-radius:14px;padding:16px}.tile .n{font-size:14px;font-weight:700;color:var(--soft)}.tile .v{font:800 36px "Public Sans",sans-serif;margin:4px 0}.tile .c{font-size:15px}
.up{color:#c8102e}.dn{color:#14623f}
.tw{overflow-x:auto}table.gp{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;min-width:460px}.gp th,.gp td{padding:10px 8px;border-bottom:1px solid var(--rule);text-align:right}.gp th:first-child,.gp td:first-child{text-align:left}
.chart{width:100%;height:auto;margin:10px 0}.lg{display:flex;gap:16px;flex-wrap:wrap;font-size:14px}.lg i{display:inline-block;width:14px;height:4px;border-radius:2px;vertical-align:middle;margin-right:6px}
.fill{border:1px solid var(--rule);border-radius:14px;padding:16px;margin:16px 0}.fill label{font-weight:700}.fill input{font:17px "Public Sans",sans-serif;width:110px;padding:10px;border:1px solid var(--rule);border-radius:10px;background:var(--bg);color:var(--ink);margin:0 8px}
.fill ul{list-style:none;padding:0;margin:12px 0 0}.fill li{padding:4px 0}
.src{font-size:14px;color:var(--soft)}
</style>"""

# chart: regular gas, Jan 2024 -> last
keys = sorted(k for k in S[N] if not k.startswith("20"))
W, H, P = 640, 240, 34
vals = [S[k][x] for k in (N, SO, US) for x in keys]
lo, hi = min(vals) - .1, max(vals) + .1
def pts(sid): return " ".join("%.1f,%.1f" % (P + i * (W - P - 8) / (len(keys) - 1), H - 24 - (S[sid][x] - lo) / (hi - lo) * (H - 40)) for i, x in enumerate(keys))
grid = "".join('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="currentColor" opacity=".12"/><text x="0" y="%.1f" font-size="12" fill="currentColor" opacity=".7">$%.2f</text>' % (P, W - 8, yy, yy, yy + 4, v)
               for v in [round(lo + (hi - lo) * f, 2) for f in (0, .5, 1)] for yy in [H - 24 - (v - lo) / (hi - lo) * (H - 40)])
xl = "".join('<text x="%.1f" y="%d" font-size="12" fill="currentColor" opacity=".7" text-anchor="middle">20%s</text>' % (P + i * (W - P - 8) / (len(keys) - 1), H - 4, x[:2]) for i, x in enumerate(keys) if x.endswith("-01"))
svg = ('<svg class="chart" viewBox="0 0 %d %d" role="img" aria-label="Regular gas price per gallon since January 2024">%s%s'
       '<polyline fill="none" stroke="#0d3f29" stroke-width="3" points="%s"/><polyline fill="none" stroke="#c8102e" stroke-width="3" stroke-dasharray="7 4" points="%s"/>'
       '<polyline fill="none" stroke="#8a8a8a" stroke-width="2" points="%s"/></svg>') % (W, H, grid, xl, pts(N), pts(SO), pts(US))

rows = ""
for i, (en, es, g) in enumerate([("Regular", "Regular", "4"), ("Mid-grade", "Intermedia", "5"), ("Premium", "Premium", "6")]):
    a, b, c = "APUS12A7471" + g, "APUS12B7471" + g, "APU00007471" + g
    rows += "<tr><td>%s</td>%s</tr>" % (T("g%d" % i, en, es), "".join("<td>%s<br><small>%s</small></td>" % (money(S[s][last]), chg(pct(S[s][last], S[s][ya]))) for s in (a, b, c)))

main = "<main>" + CSS + """
<p class="wk-k">%s</p>
<h1>%s</h1>
<p class="lede">%s</p>
<div class="tiles">
<div class="tile"><div class="n">%s</div><div class="v">%s</div><div class="c">%s %s</div></div>
<div class="tile"><div class="n">%s</div><div class="v">%s</div><div class="c">%s %s</div></div>
<div class="tile"><div class="n">%s</div><div class="v">%s</div><div class="c">%s %s</div></div>
</div>
<h2>%s</h2>
<div class="lg"><span><i style="background:#0d3f29"></i>%s</span><span><i style="background:#c8102e"></i>%s</span><span><i style="background:#8a8a8a"></i>%s</span></div>
%s
<h2>%s</h2>
<div class="tw"><table class="gp"><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div>
<p class="src">%s</p>
<h2>%s</h2>
<div class="fill calc" id="fill"><label for="gal">%s</label><input type="number" id="gal" value="14" min="1" max="60" inputmode="decimal"><ul id="fillout"></ul></div>
<h2>%s</h2>
<p>%s</p>
<p>%s</p>
<p class="src">%s</p>
<p class="src">%s</p>
</main>
""" % (
    T("k", "New Jersey", "Nueva Jersey"),
    T("h", "New Jersey Gas Prices", "Precios de la Gasolina en Nueva Jersey"),
    T("l", "Average price of a gallon of regular in North and South Jersey vs the U.S., from the government's monthly price survey. %s." % when_en,
      "Precio promedio de un galón de regular en el norte y el sur de Nueva Jersey frente a EE. UU., de la encuesta mensual de precios del gobierno. %s." % when_es.capitalize()),
    T("t1", "North Jersey", "Norte de NJ"), money(n), chg(pn), T("ya1", "in a year", "en un año"),
    T("t2", "South Jersey", "Sur de NJ"), money(so), chg(ps), T("ya2", "in a year", "en un año"),
    T("t3", "U.S. average", "Promedio de EE. UU."), money(us), chg(pu), T("ya3", "in a year", "en un año"),
    T("h2a", "Regular Gas Since 2024", "Gasolina Regular Desde 2024"),
    T("l1", "North Jersey", "Norte de NJ"), T("l2", "South Jersey", "Sur de NJ"), T("l3", "U.S.", "EE. UU."), svg,
    T("h2b", "By Grade, %s" % when_en, "Por Tipo, %s" % when_es),
    T("th0", "Per gallon", "Por galón"), T("th1", "North Jersey", "Norte de NJ"), T("th2", "South Jersey", "Sur de NJ"), T("th3", "U.S.", "EE. UU."), rows,
    T("chg", "Change is against the same month a year earlier.", "El cambio es frente al mismo mes de un año antes."),
    T("h2c", "What a Fill-Up Costs", "Lo Que Cuesta Llenar el Tanque"),
    T("gl", "Gallons in your tank", "Galones de su tanque"),
    T("h2d", "Where These Numbers Come From", "De Dónde Salen Estas Cifras"),
    T("p1", "North Jersey is the government's New York-Newark-Jersey City survey area, which takes in Bergen, Essex, Hudson, Hunterdon, Middlesex, Monmouth, Morris, Ocean, Passaic, Somerset, Sussex and Union counties. South Jersey is the Philadelphia-Camden-Wilmington area, which takes in Burlington, Camden, Gloucester and Salem. Atlantic, Cape May, Cumberland, Mercer and Warren are in neither.",
      "El norte de NJ es el área de encuesta Nueva York-Newark-Jersey City del gobierno, que incluye los condados de Bergen, Essex, Hudson, Hunterdon, Middlesex, Monmouth, Morris, Ocean, Passaic, Somerset, Sussex y Union. El sur de NJ es el área Filadelfia-Camden-Wilmington, que incluye Burlington, Camden, Gloucester y Salem. Atlantic, Cape May, Cumberland, Mercer y Warren no están en ninguna."),
    T("p2", 'Both areas also include parts of New York, Pennsylvania and Delaware, so read them as regional averages. Groceries, coffee and power are on <a href="/grocery-prices">What Things Cost</a>.',
      'Las dos áreas también incluyen partes de Nueva York, Pensilvania y Delaware, así que son promedios regionales. La comida, el café y la electricidad están en <a href="/es/precios-de-comida-y-gasolina">Lo Que Cuestan las Cosas</a>.'),
    T("srcs", 'Source: <a href="https://www.bls.gov/cpi/factsheets/average-prices.htm" target="_blank" rel="noopener">U.S. Bureau of Labor Statistics, Average Price Data</a>, series APUS12A7471x, APUS12B7471x and APU00007471x. Next update after the %s inflation report.' % D["next"][1],
      'Fuente: <a href="https://www.bls.gov/cpi/factsheets/average-prices.htm" target="_blank" rel="noopener">Oficina de Estadísticas Laborales de EE. UU., Average Price Data</a>, series APUS12A7471x, APUS12B7471x y APU00007471x. Próxima actualización después del informe de inflación del %s.' % D["next"][2]),
    T("disc", "General information, not financial advice. Prices at your station will differ.", "Información general, no asesoría financiera. Los precios de su gasolinera serán distintos."),
)
ES["fo"] = ["Norte de NJ", "Sur de NJ", "EE. UU."]
JS = """<script>(function(){var g=document.getElementById('gal'),o=document.getElementById('fillout'),P=[%.3f,%.3f,%.3f],L=['North Jersey','South Jersey','U.S.'];
function f(){var n=parseFloat(g.value)||0,es=document.documentElement.lang==='es',lb=es?ES.fo:L;o.innerHTML=P.map(function(p,i){return '<li>'+lb[i]+': <b>$'+(n*p).toFixed(2)+'</b></li>'}).join('')}
g.addEventListener('input',f);f();new MutationObserver(f).observe(document.documentElement,{attributes:true,attributeFilter:['lang']})})();</script>
""" % (n, so, us)
es_js = "<script>\nconst ES=%s;\n" % json.dumps(ES, ensure_ascii=False)
foot = re.sub(r"<script>\nconst ES=\{.*?\};\n", lambda _: es_js, foot, count=1, flags=re.S)
foot = foot.replace("</body>", JS + "</body>", 1)
open(R + SLUG + ".html", "w", encoding="utf-8").write(head + main + foot)
sm = open(R + "sitemap.xml", encoding="utf-8").read()
import datetime
today = datetime.date.today().isoformat()
if "/%s<" % SLUG not in sm:
    sm = sm.replace("</urlset>", "  <url><loc>https://cuccioandco.com/%s</loc><lastmod>%s</lastmod></url>\n</urlset>" % (SLUG, today))
else:
    sm = re.sub(r"(/%s</loc><lastmod>)[^<]*" % SLUG, r"\g<1>" + today, sm)
open(R + "sitemap.xml", "w", encoding="utf-8").write(sm)
subprocess.run(["python3", R + "scripts/build_spanish_pages.py", SLUG], check=True)
print("built", SLUG, when_en)
