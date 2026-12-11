"""What Things Cost: /grocery-prices (+ Spanish twin /es/precios-de-comida-y-gasolina).
US average prices for groceries, gas and power from the BLS Average Price Data (CPI survey).

MONTHLY REFRESH (after each CPI release, 8:30 a.m. ET; dates in economic-calendar.html):
1. In a browser, open https://api.bls.gov/publicAPI/v1/timeseries/data/APU0000708111 and run in that page:
   const ids=[...ITEMS series ids below...];
   const r=await fetch("/publicAPI/v1/timeseries/data/",{method:"POST",headers:{"Content-Type":"application/json"},
     body:JSON.stringify({seriesid:ids,startyear:"2024",endyear:"<this year>"})}).then(r=>r.json());
   (keep jan20 values from the old file; m = monthly values from Jan 2024 on, oldest first, null where BLS shows "-")
2. Paste the new "m" arrays into scripts/prices/bls.json and set "next" to the next CPI date [iso, EN, ES].
3. python3 scripts/build_prices.py   (rebuilds both pages, the homepage teaser line and the sitemap date)
4. Same day: refresh NJ gas too (scripts/build_nj_gas.py docstring).
Numbers only, no advice. The Sep 2025 fallback note covers BLS's missing Oct 2025 (shutdown)."""
import json, os, re, html, subprocess, sys, datetime

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
D = json.load(open(R + "scripts/prices/bls.json"))
SLUG = "grocery-prices"

# key, BLS series, EN name, ES name, EN unit, ES unit, default amount per month in the basket (0 = not in basket), group
ITEMS = [
    ("eggs", "APU0000708111", "Eggs", "Huevos", "dozen", "docena", 2, "food"),
    ("milk", "APU0000709112", "Milk", "Leche", "gallon", "galón", 4, "food"),
    ("bread", "APU0000702111", "White bread", "Pan blanco", "lb", "libra", 4, "food"),
    ("beef", "APU0000703112", "Ground beef", "Carne molida", "lb", "libra", 4, "food"),
    ("chicken", "APU0000FF1101", "Chicken breast", "Pechuga de pollo", "lb", "libra", 4, "food"),
    ("coffee", "APU0000717311", "Ground coffee", "Café molido", "lb", "libra", 2, "food"),
    ("bananas", "APU0000711211", "Bananas", "Bananas", "lb", "libra", 6, "food"),
    ("tomatoes", "APU0000712311", "Tomatoes", "Tomates", "lb", "libra", 3, "food"),
    ("cheese", "APU0000710212", "Cheddar cheese", "Queso cheddar", "lb", "libra", 1, "food"),
    ("butter", "APU0000FS1101", "Butter", "Mantequilla", "lb", "libra", 1, "food"),
    ("sugar", "APU0000715211", "Sugar", "Azúcar", "lb", "libra", 1, "food"),
    ("gas", "APU000074714", "Regular gas", "Gasolina regular", "gallon", "galón", 40, "home"),
    ("power", "APU000072610", "Electricity", "Electricidad", "kWh", "kWh", 0, "home"),
    ("natgas", "APU000072620", "Natural gas (home)", "Gas natural (casa)", "therm", "termia", 0, "home"),
]
MON_EN = ["Jan.", "Feb.", "March", "April", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]
MON_EN_FULL = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
MON_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

y0, m0 = map(int, D["start"].split("-"))
N = len(D[ITEMS[0][1]]["m"])
def ym(i):  # index -> (year, month 1-12)
    t = (y0 * 12 + m0 - 1) + i
    return t // 12, t % 12 + 1
LY, LM = ym(N - 1)
NOW_EN, NOW_ES = "%s %d" % (MON_EN_FULL[LM - 1], LY), "%s de %d" % (MON_ES[LM - 1], LY)

rows = []
for key, sid, en, es, ue, us, amt, grp in ITEMS:
    s = D[sid]["m"]
    now = s[-1]
    ya_i, fb = N - 13, False
    if s[ya_i] is None:
        ya_i, fb = N - 14, True
    ya = s[ya_i]
    rows.append(dict(key=key, sid=sid, en=en, es=es, ue=ue, us=us, amt=amt, grp=grp, now=now, ya=ya, fb=fb,
                     j20=D[sid]["jan20"], s=s, p1=(now / ya - 1) * 100, p20=(now / D[sid]["jan20"] - 1) * 100))
FB = any(r["fb"] for r in rows)

def money(v, unit):
    return ("%.1f¢" % (v * 100)) if unit == "kWh" else "$%.2f" % v
def pct(p):
    return ("+" if p > 0 else "−" if p < 0 else "") + "%.0f%%" % abs(p)
def pct_es(p):
    return pct(p)

def spark(s):
    v = [x for x in s if x is not None]
    lo, hi = min(v), max(v)
    w, h, pts = 120, 32, []
    for i, x in enumerate(s):
        if x is None:
            continue
        pts.append("%.1f,%.1f" % (i * w / (len(s) - 1), h - 3 - (x - lo) / ((hi - lo) or 1) * (h - 6)))
    lx, ly = pts[-1].split(",")
    return ('<svg class="sp" viewBox="0 0 120 32" width="120" height="32" aria-hidden="true"><polyline points="%s"/>'
            '<circle cx="%s" cy="%s" r="2.6"/></svg>') % (" ".join(pts), lx, ly)

up = max(rows, key=lambda r: r["p1"]); dn = min(rows, key=lambda r: r["p1"]); lng = max(rows, key=lambda r: r["p20"])
food = [r for r in rows if r["grp"] == "food"]
n_up = sum(1 for r in food if r["p1"] > 0)
avg20 = sum(r["p20"] for r in food) / len(food)
gas = next(r for r in rows if r["key"] == "gas")
eggs = next(r for r in rows if r["key"] == "eggs")

ES = {}
def T(k, en, es, tag="span", attrs=""):
    ES[k] = es
    return '<%s data-t="%s"%s>%s</%s>' % (tag, k, attrs, en, tag)

def tile(k, r, which, big=False):
    p = r["p1"] if which == "1y" else r["p20"]
    sen = ("in a year" if which == "1y" else "since Jan. 2020")
    ses = ("en un año" if which == "1y" else "desde ene. 2020")
    return ('<div class="tile%s"><div class="k">%s</div><div class="v">%s <small>%s</small></div><div class="s">%s</div></div>' % (
        " big" if big else "", T(k + "n", "%s, %s" % (r["en"], r["ue"]), "%s, %s" % (r["es"], r["us"])),
        money(r["now"], r["ue"]), pct(p), T(k + "s", "%s %s" % (pct(p), sen), "%s %s" % (pct(p), ses))))

table = []
for r in rows:
    table.append('<tr data-k="%s"><th scope="row">%s</th><td class="n">%s</td><td class="n %s">%s%s</td><td class="n %s">%s</td><td class="sx">%s</td></tr>' % (
        r["key"], T("i_" + r["key"], "%s <small>per %s</small>" % (r["en"], r["ue"]), "%s <small>por %s</small>" % (r["es"], r["us"])),
        money(r["now"], r["ue"]), "u" if r["p1"] > 0 else "d", pct(r["p1"]), "<sup>*</sup>" if r["fb"] else "",
        "u" if r["p20"] > 0 else "d", pct(r["p20"]), spark(r["s"])))

basket = []
for r in rows:
    if not r["amt"]:
        continue
    basket.append('<label class="bk"><span>%s</span><input type="number" id="b_%s" min="0" max="999" step="1" value="%d" inputmode="numeric"> <em>%s</em></label>' % (
        T("bn_" + r["key"], r["en"], r["es"]), r["key"], r["amt"], T("bu_" + r["key"], r["ue"], r["us"])))
JS_DATA = {r["key"]: [r["now"], r["ya"], r["j20"]] for r in rows if r["amt"]}

src = open(R + "inflation-tracker.html", encoding="utf-8").read()
head = src[:src.index("<main>")]
foot = src[src.index("<footer", src.index("</main>")):]
old_es = json.loads(re.search(r"const ES=(\{.*?\});\n", foot, re.S).group(1))
foot_keys = set(re.findall(r'data-t="([^"]+)"', head + foot[:foot.index("<script>\nconst ES=")]))
for k in foot_keys:
    if k in old_es:
        ES.setdefault(k, old_es[k])
foot = re.sub(r'<script src="/(odds|article)\.js[^"]*" defer></script>\n?', "", foot)
foot = foot.replace('<script src="/nl.js?v=2" defer></script>', '<script src="/nl.js?v=2" defer></script><script src="/calc-share.js" defer></script>')

title = "Grocery and Gas Prices Today: What Things Cost (%s) | Cuccio &amp; Co." % NOW_EN
desc = ("What eggs, milk, beef, coffee, gas and electricity cost in the US now: %s average prices, the change in a year and since 2020, "
        "and a basket calculator. Updated monthly.") % NOW_EN
head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % title, head, count=1, flags=re.S)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(desc), head, count=1)
head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://cuccioandco.com/%s">' % SLUG, head, count=1)
ogt = "What Things Cost: %s %s, gas %s" % (eggs["en"], money(eggs["now"], "dozen"), money(gas["now"], "gallon"))
head = re.sub(r"<!--og-->.*?<!--/og-->", lambda m: (
    '<!--og--><meta property="og:type" content="website"><meta property="og:site_name" content="Cuccio &amp; Co.">'
    '<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="https://cuccioandco.com/{s}">'
    '<meta property="og:image" content="https://cuccioandco.com/img/share/default.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
    '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}">'
    '<meta name="twitter:image" content="https://cuccioandco.com/img/share/default.jpg"><!--/og-->').format(t=html.escape(ogt), d=html.escape(desc), s=SLUG), head, count=1, flags=re.S)
head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)
LD = {"@context": "https://schema.org", "@type": "Dataset", "name": "What Things Cost: US average prices (%s)" % NOW_EN,
      "description": desc, "url": "https://cuccioandco.com/" + SLUG, "inLanguage": ["en", "es"],
      "creator": {"@type": "Organization", "name": "Cuccio & Co.", "url": "https://cuccioandco.com/"},
      "isBasedOn": "https://www.bls.gov/cpi/data.htm", "temporalCoverage": "2020-01/%d-%02d" % (LY, LM),
      "spatialCoverage": "United States", "dateModified": datetime.date.today().isoformat()}
head = head.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(LD, ensure_ascii=False), 1)

CSS = """<style>
.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}
.hero{display:grid;grid-template-columns:1.3fr 1fr;gap:12px;margin:20px 0 8px}.tile{border:1px solid var(--rule);border-radius:14px;padding:16px 18px}.tile .k{font-size:13px;font-weight:700;color:var(--soft);text-transform:uppercase;letter-spacing:.05em}.tile .v{font-size:32px;font-weight:800;line-height:1.1;font-variant-numeric:tabular-nums}.tile .v small{display:none}.tile .s{font-size:15px;font-weight:700;color:var(--soft)}.tile.big{grid-row:span 2;background:var(--green2);border-color:transparent}.tile.big .v{font-size:clamp(48px,8vw,68px);color:var(--green)}@media(max-width:560px){.hero{grid-template-columns:1fr}.tile.big{grid-row:auto}}
.pt{width:100%;border-collapse:collapse;margin:12px 0 4px;font-size:16px}.pt th,.pt td{padding:9px 6px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:middle}.pt thead th{font-size:13px;color:var(--soft);text-transform:uppercase;letter-spacing:.04em}.pt th small{display:block;color:var(--soft);font-weight:400;font-size:13px}.pt .n{text-align:right;font-variant-numeric:tabular-nums;font-weight:700;white-space:nowrap}.pt .u{color:#c8102e}.pt .d{color:var(--green)}.pt tbody th{font-weight:600}
.sp{display:block}.sp polyline{fill:none;stroke:var(--green);stroke-width:2;stroke-linejoin:round}.sp circle{fill:#c8102e}@media(max-width:520px){.pt .sx{display:none}.pt{font-size:15px}}
.calc{border:1px solid var(--rule);border-radius:14px;padding:18px 18px 8px;margin-top:12px}.bks{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:6px 16px}.bk{display:grid;grid-template-columns:1fr 70px auto;align-items:center;gap:8px;font-size:16px}.bk input{width:70px;font:600 17px "Public Sans",sans-serif;padding:8px;border:1px solid var(--rule);border-radius:8px;background:var(--bg);color:var(--ink);min-height:44px}.bk em{font-style:normal;color:var(--soft);font-size:13px;min-width:44px}
.bres{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:16px 0 8px}.bres div{background:var(--green2);border-radius:12px;padding:12px}.bres b{display:block;font-size:26px;font-variant-numeric:tabular-nums}.bres span{font-size:13px;color:var(--soft);font-weight:700}.bres .now b{color:var(--green);font-size:30px}@media(max-width:520px){.bres{grid-template-columns:1fr}}
.bsum{font-weight:600;margin:4px 0 12px}.src{font-size:14px;color:var(--soft)}
</style>"""

ES.update({"k": "Precios", "h": "Lo Que Cuestan las Cosas Hoy",
           "l": "Precios promedio en Estados Unidos de comida, gasolina y electricidad, de la encuesta mensual del gobierno. %s." % NOW_ES.capitalize(),
           "th0": "Artículo", "th1": "Ahora", "th2": "En un año", "th3": "Desde 2020", "th4": "Desde 2024",
           "h2a": "Los Precios", "h2b": "Su Canasta del Mes", "h2c": "Lo Que Significa para su Dinero", "h2d": "Fuentes",
           "bl": "Cambie las cantidades a lo que compra en un mes.", "bk0": "Ahora", "bk1": "Hace un año", "bk2": "Enero de 2020",
           "nx": "Próxima actualización: después del informe de inflación del %s." % D["next"][2]})
L_EN = "Average US prices for groceries, gas and power, from the government's monthly survey. %s." % NOW_EN
fbn_en = "<sup>*</sup> The government didn't publish October 2025 prices for most items (2025 shutdown), so these compare with September 2025."
fbn_es = "<sup>*</sup> El gobierno no publicó precios de octubre de 2025 para la mayoría de los artículos (cierre de 2025), así que se comparan con septiembre de 2025."
ES["fbn"] = fbn_es

w_en = [
    "<b>Gas:</b> A 40-gallon month of regular gas costs %s now, against %s a year ago. Plan it with the <a href=\"/budget-calculator\">budget calculator</a>." % (
        "$%.0f" % (gas["now"] * 40), "$%.0f" % (gas["ya"] * 40)),
    "<b>Groceries:</b> %d of %d foods here cost more than a year ago. Since 2020 the average one is up %s. The full picture is in the <a href=\"/inflation-tracker\">inflation tracker</a>. Hosting? See <a href=\"/how-much-does-christmas-dinner-cost-2026\">what Christmas dinner costs</a>." % (
        n_up, len(food), pct(avg20)),
    "<b>Pay:</b> If your pay rose less than your basket since 2020, you can buy less with it. See what you take home with the <a href=\"/2027-paycheck-calculator\">2027 paycheck calculator</a>.",
]
w_es = [
    "<b>Gasolina:</b> Un mes de 40 galones de gasolina regular cuesta %s hoy, frente a %s hace un año. Planéelo con la <a href=\"/budget-calculator\">calculadora de presupuesto</a>." % (
        "$%.0f" % (gas["now"] * 40), "$%.0f" % (gas["ya"] * 40)),
    "<b>Comida:</b> %d de %d alimentos aquí cuestan más que hace un año. Desde 2020 el promedio subió %s. El cuadro completo está en el <a href=\"/inflation-tracker\">rastreador de inflación</a>. ¿Va a recibir invitados? Vea <a href=\"/es/cuanto-cuesta-la-cena-de-navidad-2026\">cuánto cuesta la cena de Navidad</a>." % (
        n_up, len(food), pct(avg20)),
    "<b>Sueldo:</b> Si su pago subió menos que su canasta desde 2020, ahora compra menos con él. Vea lo que recibe con la <a href=\"/2027-paycheck-calculator\">calculadora de sueldo neto 2027</a>.",
]
for i, t in enumerate(w_es):
    ES["w%d" % i] = t
ES["srcs"] = ("Oficina de Estadísticas Laborales (BLS), Datos de Precios Promedio del IPC, promedio de ciudades de EE. UU. Series: %s. "
              "Información general, no es asesoría de inversión ni financiera." % ", ".join(r["sid"] for r in rows))

main = "<main>" + CSS + """
<p class="wk-k">%s</p>
<h1>%s</h1>
<p class="lede">%s</p>
<div class="hero">%s%s%s</div>
<h2>%s</h2>
<table class="pt"><thead><tr><th>%s</th><th class="n">%s</th><th class="n">%s</th><th class="n">%s</th><th class="sx">%s</th></tr></thead><tbody>
%s
</tbody></table>
<p class="src">%s</p>
<h2 id="basket">%s</h2>
<div class="calc"><p class="src" style="margin-top:0">%s</p><div class="bks">%s</div>
<div class="bres" aria-live="polite"><div class="now"><span>%s</span><b id="bNow">–</b></div><div><span>%s</span><b id="bYa">–</b></div><div><span>%s</span><b id="b20">–</b></div></div>
<p class="bsum" id="bSum"></p></div>
<h2>%s</h2>
<ul>%s</ul>
<p class="src">%s</p>
<h2>%s</h2>
<p class="src">%s</p>
</main>
""" % (T("k", "Price Check", ES["k"]), T("h", "What Things Cost Now", ES["h"]), T("l", L_EN, ES["l"]),
       tile("t1", up, "1y", True), tile("t2", dn, "1y"), tile("t3", lng, "20"),
       T("h2a", "The Prices", ES["h2a"]),
       T("th0", "Item", ES["th0"]), T("th1", "Now", ES["th1"]), T("th2", "1 year", ES["th2"]), T("th3", "Since 2020", ES["th3"]), T("th4", "Since 2024", ES["th4"]),
       "\n".join(table), T("fbn", fbn_en, fbn_es) if FB else "",
       T("h2b", "Your Month's Basket", ES["h2b"]), T("bl", "Change the amounts to what you buy in a month.", ES["bl"]), "".join(basket),
       T("bk0", "Now", ES["bk0"]), T("bk1", "A year ago", ES["bk1"]), T("bk2", "January 2020", ES["bk2"]),
       T("h2c", "What It Means for Your Money", ES["h2c"]), "".join('<li>%s</li>' % T("w%d" % i, t, w_es[i]) for i, t in enumerate(w_en)),
       T("nx", "Next update: after the inflation report on %s." % D["next"][1], ES["nx"]),
       T("h2d", "Sources", ES["h2d"]),
       T("srcs", "Bureau of Labor Statistics (BLS), CPI Average Price Data, U.S. city average. Series: %s. General information, not investment or financial advice." % ", ".join(r["sid"] for r in rows), ES["srcs"]))

BASKET_JS = """<script>(function(){var P=%s;
function f(v){return '$'+Math.round(v).toLocaleString('en-US')}
function run(){var t=[0,0,0];for(var k in P){var e=document.getElementById('b_'+k),q=Math.max(0,+e.value||0);for(var i=0;i<3;i++)t[i]+=q*P[k][i]}
document.getElementById('bNow').textContent=f(t[0]);document.getElementById('bYa').textContent=f(t[1]);document.getElementById('b20').textContent=f(t[2]);
var es=document.documentElement.lang==='es',d=t[0]-t[1],d20=t[0]-t[2],s=document.getElementById('bSum');
if(!t[0]){s.textContent='';return}
s.textContent=es?('Su canasta cuesta '+f(Math.abs(d))+(d>=0?' más':' menos')+' al mes que hace un año, y '+f(Math.abs(d20))+(d20>=0?' más':' menos')+' que en enero de 2020. Son '+f(Math.abs(d20)*12)+(d20>=0?' más':' menos')+' al año.')
:('Your basket costs '+f(Math.abs(d))+(d>=0?' more':' less')+' a month than a year ago, and '+f(Math.abs(d20))+(d20>=0?' more':' less')+' than in January 2020. That is '+f(Math.abs(d20)*12)+(d20>=0?' more':' less')+' a year.')}
document.querySelectorAll('.bk input').forEach(function(e){e.addEventListener('input',run)});run();
new MutationObserver(run).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});})();</script>
""" % json.dumps(JS_DATA)

es_js = "<script>\nconst ES=%s;\n" % json.dumps(ES, ensure_ascii=False)
foot = re.sub(r"<script>\nconst ES=\{.*?\};\n", lambda m: es_js, foot, count=1, flags=re.S)
out = head + main + BASKET_JS + foot
if 'vids.js' not in out: out = out.replace('</body>', '<script src="/vids.js?v=1" defer></script>\n</body>', 1)
open(R + SLUG + ".html", "w", encoding="utf-8").write(out)

# homepage teaser line (between markers) and sitemap
idx = open(R + "index.html", encoding="utf-8").read()
line = ('<!--PRICES--><a class="lmk" href="/grocery-prices"><span class="en">%s: %s · Gas: %s · What things cost →</span>'
        '<span class="es">%s: %s · Gasolina: %s · Lo que cuestan las cosas →</span></a>'
        '<style>html[lang^="es"] .lmk .en,html:not([lang^="es"]) .lmk .es{display:none}</style><!--/PRICES-->') % (
    eggs["en"], money(eggs["now"], "dozen"), money(gas["now"], "gallon"), eggs["es"], money(eggs["now"], "dozen"), money(gas["now"], "gallon"))
if "<!--PRICES-->" in idx:
    idx = re.sub(r"<!--PRICES-->.*?<!--/PRICES-->", lambda m: line, idx, count=1, flags=re.S)
else:
    a = '<a class="lmk" href="/inflation-tracker"'
    i = idx.index(a); j = idx.index("</a>", i) + 4
    idx = idx[:j] + line + idx[j:]
open(R + "index.html", "w", encoding="utf-8").write(idx)
sm = open(R + "sitemap.xml", encoding="utf-8").read()
today = datetime.date.today().isoformat()
u = "https://cuccioandco.com/" + SLUG
if u + "<" in sm:
    sm = re.sub(r"(<loc>%s</loc><lastmod>)[^<]*" % re.escape(u), lambda m: m.group(1) + today, sm)
else:
    sm = sm.replace("</urlset>", "  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n</urlset>" % (u, today))
open(R + "sitemap.xml", "w", encoding="utf-8").write(sm)
subprocess.run([sys.executable, R + "scripts/build_spanish_pages.py", SLUG], check=True)
print("built", SLUG, NOW_EN)
