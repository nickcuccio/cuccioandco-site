"""Build /inflation-tracker (EN + ES) from scripts/cpi.json.
After each CPI release: edit scripts/cpi.json (see its _doc), then run
    python3 scripts/inflation_tracker.py
The countdown and release-calendar highlight pick the next release by date in the browser.
The shell (head, header, footer, scripts) is copied from market-week-2026-12-04.html."""
import json, re, os, datetime
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = json.load(open(os.path.join(R, 'scripts', 'cpi.json')))
SLUG = 'inflation-tracker'
ES = {"nav": "Plantillas", "nav2": "Herramientas", "nav3": "Aprenda"}
MON_EN = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']
MON_ES = ['ene.', 'feb.', 'mar.', 'abr.', 'may.', 'jun.', 'jul.', 'ago.', 'sep.', 'oct.', 'nov.', 'dic.']
FULL_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
FULL_ES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
def dt(s): return datetime.date.fromisoformat(s)
def den(s): d = dt(s); return f'{MON_EN[d.month-1]} {d.day}, {d.year}'
def des(s): d = dt(s); return f'{d.day} de {MON_ES[d.month-1]} de {d.year}'
h = D['hero']; YOY = f"{h['yoy']}%"
TITLE = f'Inflation Tracker: Prices Are Up {YOY} From a Year Ago | Cuccio &amp; Co.'
DESC = f"The latest inflation numbers (CPI): up {YOY} from a year earlier in {h['month_en']}, the 2026 trend, what costs rose most, the next release with a countdown and what it means for your money."

src = open(os.path.join(R, 'market-week-2026-12-04.html')).read()
lines = src.split('\n')
head = '\n'.join(lines[:47])
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head)
head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{DESC}">', head)
head = head.replace('https://cuccioandco.com/market-week-2026-12-04', f'https://cuccioandco.com/{SLUG}')
img = 'https://cuccioandco.com/img/share/inflation-tracker.jpg'
og = (f'<!--og--><meta property="og:type" content="website"><meta property="og:site_name" content="Cuccio &amp; Co."><meta property="og:title" content="Inflation Tracker: {YOY}">'
      f'<meta property="og:description" content="{DESC}"><meta property="og:url" content="https://cuccioandco.com/{SLUG}"><meta property="og:image" content="{img}">'
      f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="Inflation Tracker: {YOY}"><meta name="twitter:description" content="{DESC}"><meta name="twitter:image" content="{img}"><!--/og-->')
head = re.sub(r'<!--og-->.*?<!--/og-->', og, head, flags=re.S)
assert 'consent.js' in head
i_body = [i for i, l in enumerate(lines) if l.startswith('<div class="bankutil">')][0]
i_main_end = [i for i, l in enumerate(lines) if l.startswith('</main>')][0]
tail = '\n'.join(lines[i_main_end+1:])
tail = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', tail)

# ---- line chart of the 12-month rate (gaps where BLS published none)
M = D['months'][-24:]
W, H, L, T, B, RR = 640, 260, 40, 20, 34, 16
n = len(M)
def X(i): return L + i * (W - L - RR) / max(n - 1, 1)
vals = [v for _, v in M if v is not None] + [D['goal']]
ymax = max(5, int(max(vals)) + 1); ymin = 0
def Y(v): return T + (ymax - v) / (ymax - ymin) * (H - T - B)
svg = [f'<svg class="ch" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ict"><title id="ict">Inflation, 12-month change by month</title>']
for g in range(ymin, ymax + 1):
    svg.append(f'<line x1="{L}" x2="{W-RR}" y1="{Y(g):.1f}" y2="{Y(g):.1f}" class="gl"/><text x="{L-8}" y="{Y(g)+4:.1f}" class="ax" text-anchor="end">{g}%</text>')
svg.append(f'<line x1="{L}" x2="{W-RR}" y1="{Y(D["goal"]):.1f}" y2="{Y(D["goal"]):.1f}" class="tg"/><text x="{W-RR}" y="{Y(D["goal"])-6:.1f}" text-anchor="end" class="ax" data-t="goal">Fed goal: 2%</text>')
seg = []; segs = []
for i, (m, v) in enumerate(M):
    if v is None:
        if seg: segs.append(seg); seg = []
    else:
        seg.append((X(i), Y(v)))
if seg: segs.append(seg)
for s in segs:
    svg.append('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in s) + '" class="ln"/>')
mx = max(v for _, v in M if v is not None)
lastv = [i for i, (_, v) in enumerate(M) if v is not None][-1]
step = 1 if n <= 12 else 2
for i, (m, v) in enumerate(M):
    yr, mo = int(m[:4]), int(m[5:])
    if i % step == 0 or i == n - 1:
        k = f'mo{i}'
        svg.append(f'<text x="{X(i):.1f}" y="{H-12}" class="ax" text-anchor="middle" data-t="{k}">{MON_EN[mo-1].rstrip(".")[:3]}</text>')
        ES[k] = MON_ES[mo-1].rstrip('.')
    if v is None:
        svg.append(f'<text x="{X(i):.1f}" y="{Y(ymin)-22:.1f}" class="ax" text-anchor="middle">n/a</text>')
        continue
    svg.append(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4.5" class="dt"/>')
    if i in (0, lastv) or v == mx:
        anc = 'start' if i == 0 else 'middle'
        svg.append(f'<text x="{X(i)+(10 if i == 0 else 0):.1f}" y="{Y(v)-12:.1f}" class="lb" text-anchor="{anc}">{v}%</text>')
    svg.append(f'<rect x="{X(i)-22:.1f}" y="{T}" width="44" height="{H-T-B}" class="hit" data-en="{FULL_EN[mo-1]} {yr}: {v}%" data-es="{FULL_ES[mo-1]} de {yr}: {v}%"/>')
svg.append('</svg>')
chart = '\n'.join(svg)

# ---- category bars
cats = D['cats']; top = max(abs(c[2]) for c in cats)
bars = ['<div class="bars">']
for k, (en, es, v) in enumerate(cats):
    ES[f'b{k}'] = es
    bars.append(f'<div class="br"><span data-t="b{k}">{en}</span><span class="bt"><i style="width:{max(abs(v)/top*100,1):.1f}%" class="{"neg" if v < 0 else ""}"></i></span><b>{"+" if v > 0 else "−"}{abs(v)}%</b></div>')
bars.append('</div>')

# ---- release calendar
rel_js, rel_li = [], []
for k, (d, en, es) in enumerate(D['releases']):
    rel_js.append([d, f'{MON_EN[dt(d).month-1]} {dt(d).day}', f'{dt(d).day} de {MON_ES[dt(d).month-1]}', en, es])
    rel_li.append(f'<li data-d="{d}"><b data-t="rd{k}">{den(d)}</b><span data-t="rx{k}">{en} prices</span></li>')
    ES[f'rd{k}'] = des(d); ES[f'rx{k}'] = f'Precios de {es}'

lt = D['latest']; p = D['pay']
gap = round(p['yoy'] - h['yoy'], 1)
ES.update({
 "k": "Rastreador de Inflación", "h": "¿Cuánto Están Subiendo los Precios?",
 "l": "La inflación de EE. UU. (Índice de Precios al Consumidor), lo que más subió y la próxima cifra. Actualizado después de cada informe.",
 "hk": "Inflación anual", "hs": f"{h['month_es']}, frente a un año antes", "hc": f"Sin alimentos ni energía: {h['core']}%",
 "mk": "En un mes", "ms": f"{h['mom_month_es']} · sin alimentos ni energía: +{h['mom_core']}%",
 "nk": "Próximo informe",
 "h2a": "El Último Informe", "lad": des(lt['date']), "la": lt['es'],
 "h2b": "La Inflación Mes a Mes", "goal": "Meta de la Fed: 2%",
 "cc": "Precios comparados con un año antes. \"n/a\": la Oficina de Estadísticas Laborales no publicó cifra anual. Fuente: Oficina de Estadísticas Laborales.",
 "h2c": "Lo Que Más Subió", "cl": f"Cambio frente a un año antes, {D['cats_month_es']}.",
 "h2d": "Lo Que Significa para su Dinero",
 "y0": f"<b>Sueldos:</b> El pago por hora subió {p['yoy']}% en un año ({p['month_es']}). Con precios {h['yoy']}% más altos, eso es {abs(gap)} puntos {'menos' if gap < 0 else 'más'} de poder de compra. Un aumento por debajo de la inflación es un recorte real.",
 "y1": f"<b>Ahorros:</b> Una cuenta que paga menos de {h['yoy']}% al año pierde poder de compra. Vea cuánto crece un depósito mensual con la <a href=\"/es/calculadora-de-interes-compuesto\">calculadora de interés compuesto</a>.",
 "y2": "<b>Presupuesto:</b> La gasolina y los pasajes de avión subieron más rápido que todo lo demás. Un <a href=\"/es/calculadora-de-presupuesto\">presupuesto 50/30/20</a> le muestra cuánto espacio le queda.",
 "y3": "<b>Tasas:</b> La inflación alta es la razón por la que la Fed subió las tasas en 2026. Vea dónde están en el <a href=\"/fed-tracker\">rastreador de la Fed</a>.",
 "h2e": "Próximas Fechas", "cn": "Cada informe sale a las 8:30 a.m. ET. Todas las fechas también están en el <a href=\"/economic-calendar\">calendario económico</a>.",
 "rel": "Vea también: <a href=\"/fed-tracker\">Rastreador de la Fed</a> y <a href=\"/2026-year-in-money\">2026: El Año en Dinero</a>",
 "h2f": "Fuentes", "disc": f"Información general, no es asesoría de inversión, impuestos ni legal. Revisado el {D['checked_es']}.",
})
SRC = [
 (lt['src'], 'Bureau of Labor Statistics: Consumer Price Index, latest release'),
 ('https://www.bls.gov/news.release/charts/cpi-cpi%5Frc%5F1cpibycat.stm', 'Bureau of Labor Statistics: 12-month change by category'),
 ('https://cpichart.com/historical-cpi/2026/', 'CPI Chart: 2026 inflation rate by month (from BLS data)'),
 ('https://www.bls.gov/schedule/news_release/cpi.htm', 'Bureau of Labor Statistics: CPI release schedule'),
 (p['src'], 'Bureau of Labor Statistics: The Employment Situation (hourly pay)'),
]
src_html = '<ul class="wk-src">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t in SRC) + '</ul>'

CSS = """.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}.wk-src{font-size:15px}
.hero{display:grid;grid-template-columns:1.3fr 1fr;gap:12px;margin:20px 0 8px}.tile{border:1px solid var(--rule);border-radius:14px;padding:16px 18px}.tile .k{font-size:13px;font-weight:700;color:var(--soft);text-transform:uppercase;letter-spacing:.05em}.tile .v{font-size:32px;font-weight:800;line-height:1.1;font-variant-numeric:tabular-nums}.tile .s{font-size:14px;color:var(--soft)}.tile.big{grid-row:span 2;background:var(--green2);border-color:transparent}.tile.big .v{font-size:clamp(48px,8vw,68px);white-space:nowrap;color:var(--green)}.cd{font-size:28px;font-weight:800;font-variant-numeric:tabular-nums}@media(max-width:560px){.hero{grid-template-columns:1fr}.tile.big{grid-row:auto}}
.fig{margin:12px 0 4px;position:relative}.fig figcaption{font-size:14px;color:var(--soft);margin-top:4px}.ch{width:100%;height:auto;display:block;overflow:visible}.ch .gl{stroke:var(--rule);stroke-width:1}.ch .tg{stroke:var(--soft);stroke-dasharray:4 4;stroke-width:1}.ch .ax{fill:var(--soft);font-size:13px}.ch .lb{fill:var(--ink);font-size:14px;font-weight:700}.ch .ln{fill:none;stroke:var(--green);stroke-width:2.5;stroke-linejoin:round}.ch .dt{fill:var(--green);stroke:var(--bg);stroke-width:2}.ch .hit{fill:transparent;cursor:crosshair}.ch .hit:hover{fill:color-mix(in srgb,var(--green) 8%,transparent)}@media(max-width:520px){.ch .ax{font-size:20px}.ch .lb{font-size:22px}}
.tip{position:absolute;pointer-events:none;background:var(--ink);color:var(--bg);font-size:14px;font-weight:600;padding:5px 9px;border-radius:8px;white-space:nowrap;transform:translate(-50%,-120%)}
.bars{margin:12px 0 4px}.br{display:grid;grid-template-columns:140px 1fr 64px;align-items:center;gap:10px;padding:5px 0;font-size:16px}.bt{background:var(--green2);border-radius:4px;height:14px;overflow:hidden}.bt i{display:block;height:100%;background:var(--green);border-radius:0 4px 4px 0}.bt i.neg{background:var(--soft)}.br b{text-align:right;font-variant-numeric:tabular-nums}@media(max-width:420px){.br{grid-template-columns:110px 1fr 58px;font-size:15px}}
.tl{list-style:none;padding:0;margin:10px 0}.tl li{display:grid;grid-template-columns:170px 1fr;gap:12px;padding:9px 0;border-bottom:1px solid var(--rule);margin:0}.tl b{color:var(--green)}.tl li.nx{background:var(--green2);border-radius:8px;padding-left:8px}.tl li.past{display:none}@media(max-width:520px){.tl li{grid-template-columns:1fr;gap:2px}}
.lad{font-size:14px;color:var(--soft);margin:0 0 4px}"""

main = f'''<main><style>
{CSS}
</style>
<p class="wk-k" data-t="k">Inflation Tracker</p>
<h1 data-t="h">How Fast Prices Are Rising</h1>
<p class="lede" data-t="l">U.S. inflation (the Consumer Price Index), what rose most and when the next number comes out. Updated after each report.</p>
<div class="hero">
<div class="tile big"><div class="k" data-t="hk">Yearly inflation</div><div class="v">{YOY}</div><div class="s" data-t="hs">{h['month_en']}, vs. a year earlier</div><div class="s" data-t="hc">Without food and energy: {h['core']}%</div></div>
<div class="tile"><div class="k" data-t="mk">In one month</div><div class="v">+{h['mom']}%</div><div class="s" data-t="ms">{h['mom_month_en']} · without food and energy: +{h['mom_core']}%</div></div>
<div class="tile"><div class="k" data-t="nk">Next report</div><div class="s" id="nxd">—</div><div class="cd" id="cd">—</div></div>
</div>

<h2 data-t="h2a">The Latest Report</h2>
<p class="lad" data-t="lad">{den(lt['date'])}</p>
<p data-t="la">{lt['en']}</p>

<h2 data-t="h2b">Inflation Month by Month</h2>
<figure class="fig" id="f1">
{chart}
<figcaption data-t="cc">Prices compared with a year earlier. "n/a": the Bureau of Labor Statistics published no yearly figure. Source: Bureau of Labor Statistics.</figcaption>
</figure>

<h2 data-t="h2c">What Rose Most</h2>
<p data-t="cl">Change from a year earlier, {D['cats_month_en']}.</p>
{chr(10).join(bars)}

<h2 data-t="h2d">What It Means for Your Money</h2>
<ul>
<li data-t="y0"><b>Pay:</b> Hourly pay is up {p['yoy']}% from a year ago ({p['month_en']}). With prices up {h['yoy']}%, that is {abs(gap)} points {'less' if gap < 0 else 'more'} buying power. A raise below inflation is a pay cut in real terms.</li>
<li data-t="y1"><b>Savings:</b> An account paying less than {h['yoy']}% a year loses buying power. See what a monthly deposit grows to in the <a href="/compound-interest-calculator">compound interest calculator</a>.</li>
<li data-t="y2"><b>Budget:</b> Gas and airfare rose much faster than everything else. A <a href="/budget-calculator">50/30/20 budget</a> shows how much room you have left.</li>
<li data-t="y3"><b>Rates:</b> High inflation is why the Fed raised rates in 2026. See where they stand on the <a href="/fed-tracker">Fed tracker</a>.</li>
</ul>

<h2 data-t="h2e">Upcoming Reports</h2>
<ul class="tl" id="cal">
{chr(10).join(rel_li)}
</ul>
<p data-t="cn">Each report comes out at 8:30 a.m. ET. Every date is also on the <a href="/economic-calendar">economic calendar</a>.</p>
<p data-t="rel">See also: <a href="/fed-tracker">Fed Tracker</a> and <a href="/2026-year-in-money">2026: The Year in Money</a></p>

<h2 data-t="h2f">Sources</h2>
{src_html}
<p class="note" data-t="disc">General information, not investment, tax or legal advice. Checked {den(D['checked'])}.</p>
</main>'''

JS = '''<script>(function(){var M=%s;
function lang(){return document.documentElement.lang==='es'?'es':'en'}
function at(d){var mo=+d.slice(5,7),dy=+d.slice(8,10),dst=(mo>3&&mo<11)||(mo==3&&dy>=14)||(mo==11&&dy<7);return new Date(d+'T08:30:00'+(dst?'-04:00':'-05:00'))}
function nxt(){var n=Date.now();for(var i=0;i<M.length;i++){if(at(M[i][0]).getTime()>n-3600e3)return M[i]}return null}
function paint(){var m=nxt(),es=lang()==='es',e=document.getElementById('nxd'),c=document.getElementById('cd');
document.querySelectorAll('#cal li').forEach(function(li){li.classList.toggle('nx',!!m&&li.dataset.d===m[0]);li.classList.toggle('past',at(li.dataset.d).getTime()<Date.now()-864e5)});
if(!m){e.textContent='';c.textContent='';return}
var ms=at(m[0])-Date.now();e.textContent=es?(m[2]+', 8:30 a.m. ET · precios de '+m[4]):(m[1]+', 8:30 a.m. ET · '+m[3]+' prices');
if(ms<=0){c.textContent=es?'Hoy':'Today';return}
var dd=Math.floor(ms/864e5),hh=Math.floor(ms%%864e5/36e5),mm=Math.floor(ms%%36e5/6e4);
c.textContent=dd>0?(dd+' d '+hh+' h'):(hh+' h '+mm+' min')}
paint();setInterval(paint,6e4);new MutationObserver(paint).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
var f=document.getElementById('f1'),t=document.createElement('div');t.className='tip';t.hidden=true;f.appendChild(t);
f.querySelectorAll('.hit').forEach(function(r){function show(){var b=f.getBoundingClientRect(),c=r.getBoundingClientRect();t.textContent=r.dataset[lang()];t.style.left=Math.max(70,Math.min(b.width-70,c.left+c.width/2-b.left))+'px';t.style.top=(c.top-b.top+8)+'px';t.hidden=false}
r.addEventListener('mouseenter',show);r.addEventListener('click',show);r.addEventListener('mouseleave',function(){t.hidden=true})})})();</script>''' % json.dumps(rel_js, ensure_ascii=False)

LD = {"@context": "https://schema.org", "@type": "WebPage", "name": "Inflation Tracker", "alternateName": "Rastreador de Inflación", "description": DESC,
      "dateModified": D['checked'], "url": f"https://cuccioandco.com/{SLUG}", "inLanguage": ["en", "es"],
      "publisher": {"@type": "Organization", "name": "Cuccio & Co.", "logo": {"@type": "ImageObject", "url": "https://cuccioandco.com/img/logo.png"}}}
tail = re.sub(r'const ES=\{.*?\};', lambda _: 'const ES=' + json.dumps(ES, ensure_ascii=False) + ';', tail, count=1, flags=re.S)
out = head + '\n</head>\n<body>\n' + lines[i_body] + '\n' + main + '\n' + JS + '\n<script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + '</script>\n' + tail
if 'data-odds=' not in out: out = out.replace('<h2 data-t="h2a">', '<div data-odds="cpi,fed"></div>\n<h2 data-t="h2a">', 1)
if 'odds.js' not in out: out = out.replace('<script src="/article.js', '<script src="/odds.js?v=1" defer></script>\n<script src="/article.js', 1)
if 'vids.js' not in out: out = out.replace('</body>', '<script src="/vids.js?v=1" defer></script>\n</body>', 1)
open(os.path.join(R, SLUG + '.html'), 'w').write(out)
print('built', SLUG + '.html', YOY, len(out))

# Keep the Spanish copy (/es/...) in step with this page
import subprocess, sys as _sys
subprocess.run([_sys.executable, os.path.join(R, 'scripts', 'build_spanish_pages.py'), SLUG], check=True)
