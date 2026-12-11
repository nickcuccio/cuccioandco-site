"""Build /fed-tracker (EN + ES) from scripts/fed.json.
After each Fed decision: edit scripts/fed.json (see its _doc), then run
    python3 scripts/fed_tracker.py
The countdown, "next meeting" line and calendar highlight pick the next meeting by date in the
browser, so the page stays right between updates. The shell (head, header, footer, scripts) is
copied from market-week-2026-12-04.html."""
import json, re, os, datetime, html
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = json.load(open(os.path.join(R, 'scripts', 'fed.json')))
SLUG = 'fed-tracker'
ES = {"nav": "Plantillas", "nav2": "Herramientas", "nav3": "Aprenda"}
def pct(v): return ('%.2f' % v).rstrip('0').rstrip('.') + '%'
lo, hi = D['range']
RANGE = f'{pct(lo)}–{pct(hi)}'
MON_EN = ['Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']
MON_ES = ['ene.', 'feb.', 'mar.', 'abr.', 'may.', 'jun.', 'jul.', 'ago.', 'sep.', 'oct.', 'nov.', 'dic.']
def dt(s): return datetime.date.fromisoformat(s)
def den(s): d = dt(s); return f'{MON_EN[d.month-1]} {d.day}, {d.year}'
def des(s): d = dt(s); return f'{d.day} de {MON_ES[d.month-1]} de {d.year}'
ch = D['changes']; last, prev = ch[-1], ch[-2]
mv = last[2] - prev[2]
LASTCH = f'Last change: {"raised" if mv > 0 else "cut"} {abs(mv):.2f} point on {den(last[0])}'
ES['lc'] = f'Último cambio: {"subió" if mv > 0 else "bajó"} {abs(mv):.2f} puntos el {des(last[0])}'
PRIME = pct(hi + 3)
TITLE = f'Fed Rate Tracker: The Fed’s Key Rate Is {RANGE} | Cuccio &amp; Co.'
DESC = f'Where the Fed’s key interest rate stands ({RANGE}), every 2026 decision, the next meeting with a countdown, the 2027 calendar and what it means for mortgages, cards and savings.'

src = open(os.path.join(R, 'market-week-2026-12-04.html')).read()
lines = src.split('\n')
head = '\n'.join(lines[:47])
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head)
head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{DESC}">', head)
head = head.replace('https://cuccioandco.com/market-week-2026-12-04', f'https://cuccioandco.com/{SLUG}')
img = 'https://cuccioandco.com/img/share/fed-tracker.jpg'
og = (f'<!--og--><meta property="og:type" content="website"><meta property="og:site_name" content="Cuccio &amp; Co."><meta property="og:title" content="Fed Rate Tracker: {RANGE}">'
      f'<meta property="og:description" content="{DESC}"><meta property="og:url" content="https://cuccioandco.com/{SLUG}"><meta property="og:image" content="{img}">'
      f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="Fed Rate Tracker: {RANGE}"><meta name="twitter:description" content="{DESC}"><meta name="twitter:image" content="{img}"><!--/og-->')
head = re.sub(r'<!--og-->.*?<!--/og-->', og, head, flags=re.S)
assert 'consent.js' in head
i_body = [i for i, l in enumerate(lines) if l.startswith('<div class="bankutil">')][0]
i_main_end = [i for i, l in enumerate(lines) if l.startswith('</main>')][0]
tail = '\n'.join(lines[i_main_end+1:])
tail = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', tail)

# ---- step chart: target range since the first row of "changes"
start = dt(ch[0][0]); end = max(dt(D['checked']), dt(ch[-1][0]))
W, H, L, T, B, RR = 640, 240, 48, 26, 30, 14
span = (end - start).days or 1
def X(d):
    d = dt(d) if isinstance(d, str) else d
    return L + (d - start).days / span * (W - L - RR)
ymin, ymax = 3.0, 5.0
def Y(v): return T + (ymax - v) / (ymax - ymin) * (H - T - B)
svg = [f'<svg class="ch" viewBox="0 0 {W} {H}" role="img" aria-labelledby="fct"><title id="fct">Fed target range since {den(ch[0][0])}</title>']
v = ymin
while v <= ymax + 1e-9:
    svg.append(f'<line x1="{L}" x2="{W-RR}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="gl"/><text x="{L-8}" y="{Y(v)+4:.1f}" class="ax" text-anchor="end">{pct(v)}</text>')
    v += 0.5
for yr in range(start.year, end.year + 2):
    for m in (1, 7):
        d = datetime.date(yr, m, 1)
        if start <= d <= end:
            k = f'cx{yr}{m}'
            svg.append(f'<text x="{X(d):.1f}" y="{H-8}" class="ax" text-anchor="middle" data-t="{k}">{MON_EN[m-1].rstrip(".")[:4]} {yr}</text>')
            ES[k] = f'{MON_ES[m-1].rstrip(".")} {yr}'
top, bot = [], []
for k, (d, a, b) in enumerate(ch):
    x0 = X(d); x1 = X(ch[k+1][0]) if k + 1 < len(ch) else X(end)
    top += [(x0, Y(b)), (x1, Y(b))]; bot += [(x0, Y(a)), (x1, Y(a))]
P = lambda ps: ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
svg.append(f'<polygon points="{P(top + bot[::-1])}" class="band"/>')
svg.append(f'<polyline points="{P(top)}" class="ln"/><polyline points="{P(bot)}" class="ln2"/>')
for d, a, b in ch[1:]:
    svg.append(f'<circle cx="{X(d):.1f}" cy="{Y(b):.1f}" r="4.5" class="dt"/>')
    svg.append(f'<rect x="{X(d)-16:.1f}" y="{T}" width="32" height="{H-T-B}" class="hit" data-en="{den(d)}: {pct(a)}–{pct(b)}" data-es="{des(d)}: {pct(a)}–{pct(b)}"/>')
svg.append(f'<text x="{X(end):.1f}" y="{Y(hi)-10:.1f}" class="lb" text-anchor="end">{RANGE}</text>')
svg.append('</svg>')
chart = '\n'.join(svg)

# ---- 2026 decisions table + upcoming calendar
rows, cal, meet_js = [], [], []
for k, m in enumerate(D['meetings']):
    ES[f'md{k}'] = m['es']
    meet_js.append([m['d'], f"{MON_EN[dt(m['d']).month-1]} {dt(m['d']).day}", f"{dt(m['d']).day} de {MON_ES[dt(m['d']).month-1]}", bool(m.get('strategy'))])
    if m['d'] < '2027':
        if m.get('decision'):
            en = {'hold': 'Held', 'up': 'Raised 0.25 pt', 'down': 'Cut 0.25 pt'}[m['decision']]
            ES[f'mx{k}'] = {'hold': 'Sin cambio', 'up': 'Subió 0.25 pts', 'down': 'Bajó 0.25 pts'}[m['decision']]
            cls = {'hold': '', 'up': 'up', 'down': 'dn'}[m['decision']]
            r = m['range']
            rows.append(f'<tr><td data-t="md{k}">{m["en"]}</td><td class="{cls}" data-t="mx{k}">{en}</td><td>{pct(r[0])}–{pct(r[1])}</td><td class="hm">{m.get("vote", "—")}</td></tr>')
        else:
            rows.append(f'<tr class="pend"><td data-t="md{k}">{m["en"]}</td><td data-t="mx{k}">Decision {MON_EN[dt(m["d"]).month-1]} {dt(m["d"]).day}, 2 p.m. ET</td><td>—</td><td class="hm">—</td></tr>')
            ES[f'mx{k}'] = f'Decisión el {dt(m["d"]).day} de {MON_ES[dt(m["d"]).month-1]}, 2 p.m. ET'
    else:
        en = 'Strategy meeting, no rate decision' if m.get('strategy') else 'Rate decision, 2 p.m. ET'
        ES[f'mc{k}'] = 'Reunión de estrategia, sin decisión de tasas' if m.get('strategy') else 'Decisión de tasas, 2 p.m. ET'
        cal.append(f'<li data-d="{m["d"]}"><b data-t="md{k}">{m["en"]}, {dt(m["d"]).year}</b><span data-t="mc{k}">{en}</span></li>')
        ES[f'md{k}'] = f'{m["es"]} {dt(m["d"]).year}'

lt = D['latest']
ES.update({
 "k": "Rastreador de la Fed", "h": "¿Dónde Están las Tasas de la Fed?",
 "l": "La tasa principal de la Reserva Federal, cada decisión de 2026 y la próxima reunión. Actualizado después de cada decisión.",
 "rk": "Tasa de fondos federales", "nk": "Próxima decisión", "pk": "Tasa preferencial (prime)", "ps": "Base de la mayoría de las tarjetas",
 "h2a": "La Última Decisión", "la": lt['es'], "lad": des(lt['date']),
 "h2b": "El Rango Objetivo Desde 2025", "cc": "Rango objetivo de la tasa de fondos federales. La Fed bajó tres veces a fines de 2025 y subió una vez en 2026. Fuente: Reserva Federal.",
 "h2c": "Cada Decisión de 2026", "th0": "Reunión", "th1": "Decisión", "th2": "Rango", "th3": "Votos",
 "h2d": "Lo Que Significa para su Dinero",
 "y0": f"<b>Tarjetas de crédito:</b> La mayoría de las tasas de tarjetas siguen la tasa preferencial, que los bancos fijan 3 puntos por encima del tope de la Fed: hoy {PRIME}. Cuando la Fed sube, su tasa suele subir en uno o dos ciclos de facturación. La <a href=\"/es/calculadora-para-pagar-deudas\">calculadora para pagar deudas</a> le muestra lo que cuesta un saldo.",
 "y1": "<b>Hipotecas:</b> Las tasas fijas siguen más al bono del Tesoro a 10 años que a la Fed, pero ambos se mueven con la inflación. La hipoteca a 30 años promedia 7.21% (Freddie Mac, 3 de dic.). Pruebe la <a href=\"/es/calculadora-de-hipoteca\">calculadora de hipoteca</a>.",
 "y2": "<b>Préstamos de tasa variable:</b> Líneas de crédito y préstamos de negocio con tasa variable cambian con la Fed. Vea el pago con la <a href=\"/loan-calculator\">calculadora de préstamos</a>.",
 "y3": "<b>Ahorros:</b> Cuentas de ahorro de alto rendimiento y certificados de depósito pagan más cuando la Fed sube. Vea cuánto crece un depósito mensual con la <a href=\"/es/calculadora-de-interes-compuesto\">calculadora de interés compuesto</a>.",
 "h2e": "Las Reuniones de 2027", "cn": "La Fed hará menos reuniones de tasas a partir de 2027. Cada fecha también está en el <a href=\"/economic-calendar\">calendario económico</a>.",
 "h2f": "Fuentes", "disc": f"Información general, no es asesoría de inversión, impuestos ni legal. Revisado el {D['checked_es']}.",
 "rel": "Vea también: <a href=\"/inflation-tracker\">Rastreador de Inflación</a>, <a href=\"/2026-year-in-money\">2026: El Año en Dinero</a> y <a href=\"/what-a-fed-rate-hike-means-for-you\">¿Qué Pasa Cuando la Fed Sube las Tasas?</a>",
 "chair": f"Presidente de la Fed: {D['chair']}",
})
SRC = [
 ('https://www.federalreserve.gov/monetarypolicy/openmarket.htm', 'Federal Reserve: Policy rate changes'),
 ('https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm', 'Federal Reserve: Meeting calendars and statements'),
 (lt['src'], f'Federal Reserve: FOMC statement, {den(lt["date"])}'),
 ('https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm', 'Federal Reserve: FOMC statement, Sept. 16, 2026'),
 ('https://www.freddiemac.com/pmms', 'Freddie Mac: Primary Mortgage Market Survey'),
 ('https://www.pbs.org/newshour/economy/watch-live-fed-chair-warsh-holds-briefing-after-latest-interest-rate-decision', 'PBS NewsHour: Fed Chair Warsh holds briefing after latest rate decision'),
 ('https://katu.com/news/nation-world/fed-to-cut-back-on-rate-setting-meetings-fed-chair-warsh-says-fomc-2027-2028-mandate', 'KATU: Fed to cut back on rate-setting meetings, Warsh says'),
]
src_html = '<ul class="wk-src">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t in SRC) + '</ul>'

CSS = """.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}.wk-src{font-size:15px}
.hero{display:grid;grid-template-columns:1.3fr 1fr;gap:12px;margin:20px 0 8px}.tile{border:1px solid var(--rule);border-radius:14px;padding:16px 18px}.tile .k{font-size:13px;font-weight:700;color:var(--soft);text-transform:uppercase;letter-spacing:.05em}.tile .v{font-size:40px;font-weight:800;line-height:1.1;font-variant-numeric:tabular-nums}.tile .s{font-size:14px;color:var(--soft)}.tile.big{grid-row:span 2;background:var(--green2);border-color:transparent}.tile.big .v{font-size:clamp(40px,6vw,52px);white-space:nowrap;color:var(--green)}.cd{font-size:28px;font-weight:800;font-variant-numeric:tabular-nums}@media(max-width:560px){.hero{grid-template-columns:1fr}.tile.big{grid-row:auto}}
.fig{margin:12px 0 4px;position:relative}.fig figcaption{font-size:14px;color:var(--soft);margin-top:4px}.ch{width:100%;height:auto;display:block;overflow:visible}.ch .gl{stroke:var(--rule);stroke-width:1}.ch .ax{fill:var(--soft);font-size:13px}.ch .lb{fill:var(--ink);font-size:15px;font-weight:800}.ch .band{fill:color-mix(in srgb,var(--green) 16%,transparent)}.ch .ln{fill:none;stroke:var(--green);stroke-width:2.5}.ch .ln2{fill:none;stroke:var(--green);stroke-width:1.2;stroke-dasharray:3 3}.ch .dt{fill:var(--green);stroke:var(--bg);stroke-width:2}.ch .hit{fill:transparent;cursor:crosshair}.ch .hit:hover{fill:color-mix(in srgb,var(--green) 8%,transparent)}@media(max-width:520px){.ch .ax{font-size:20px}.ch .lb{font-size:22px}}
.tip{position:absolute;pointer-events:none;background:var(--ink);color:var(--bg);font-size:14px;font-weight:600;padding:5px 9px;border-radius:8px;white-space:nowrap;transform:translate(-50%,-120%)}
.wk-t{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;margin:10px 0 4px;font-size:16px}.wk-t th{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--soft);text-align:right;font-weight:700;padding:6px 4px;border-bottom:2px solid var(--ink)}.wk-t th:first-child,.wk-t td:first-child{text-align:left}.wk-t td{text-align:right;padding:9px 4px;border-bottom:1px solid var(--rule)}.wk-t td:first-child{font-weight:700}.wk-t .up{color:light-dark(#14623f,#5fc796);font-weight:700}.wk-t .dn{color:light-dark(#c8102e,#ff8a9b);font-weight:700}.wk-t tr.pend td{color:var(--soft);font-style:italic}@media(max-width:520px){.wk-t .hm{display:none}}
.tl{list-style:none;padding:0;margin:10px 0}.tl li{display:grid;grid-template-columns:170px 1fr;gap:12px;padding:9px 0;border-bottom:1px solid var(--rule);margin:0}.tl b{color:var(--green)}.tl li.nx{background:var(--green2);border-radius:8px;padding-left:8px}.tl li.past{opacity:.55}@media(max-width:520px){.tl li{grid-template-columns:1fr;gap:2px}}
.lad{font-size:14px;color:var(--soft);margin:0 0 4px}"""

main = f'''<main><style>
{CSS}
</style>
<p class="wk-k" data-t="k">Fed Tracker</p>
<h1 data-t="h">Where Fed Interest Rates Stand</h1>
<p class="lede" data-t="l">The Federal Reserve’s key rate, every 2026 decision and the next meeting. Updated after each decision.</p>
<div class="hero">
<div class="tile big"><div class="k" data-t="rk">Federal funds rate</div><div class="v">{RANGE}</div><div class="s" data-t="lc">{LASTCH}</div><div class="s" data-t="chair">Fed Chair: {D['chair']}</div></div>
<div class="tile"><div class="k" data-t="nk">Next decision</div><div class="s" id="nxd">—</div><div class="cd" id="cd">—</div></div>
<div class="tile"><div class="k" data-t="pk">Prime rate</div><div class="v" style="font-size:32px">{PRIME}</div><div class="s" data-t="ps">What most card rates are built on</div></div>
</div>

<h2 data-t="h2a">The Latest Decision</h2>
<p class="lad" data-t="lad">{den(lt['date'])}</p>
<p data-t="la">{lt['en']}</p>

<h2 data-t="h2b">The Target Range Since 2025</h2>
<figure class="fig" id="f1">
{chart}
<figcaption data-t="cc">The federal funds target range. The Fed cut three times in late 2025 and raised once in 2026. Source: Federal Reserve.</figcaption>
</figure>

<h2 data-t="h2c">Every 2026 Decision</h2>
<table class="wk-t"><thead><tr><th data-t="th0">Meeting</th><th data-t="th1">Decision</th><th data-t="th2">Range</th><th class="hm" data-t="th3">Vote</th></tr></thead><tbody>
{chr(10).join(rows)}
</tbody></table>

<h2 data-t="h2d">What It Means for Your Money</h2>
<ul>
<li data-t="y0"><b>Credit cards:</b> Most card rates follow the prime rate, which banks set 3 points above the top of the Fed’s range: {PRIME} today. When the Fed moves, your card rate usually follows within a billing cycle or two. The <a href="/debt-payoff-calculator">debt payoff calculator</a> shows what a balance costs.</li>
<li data-t="y1"><b>Mortgages:</b> Fixed rates track the 10-year Treasury more than the Fed, but both move with inflation. The 30-year rate averages 7.21% (Freddie Mac, Dec. 3). Try the <a href="/mortgage-calculator">mortgage calculator</a>.</li>
<li data-t="y2"><b>Variable-rate loans:</b> Lines of credit and variable business loans reset with the Fed. See the payment in the <a href="/loan-calculator">loan calculator</a>.</li>
<li data-t="y3"><b>Savings:</b> High-yield savings accounts and CDs pay more when the Fed raises rates. See what a monthly deposit grows to in the <a href="/compound-interest-calculator">compound interest calculator</a>.</li>
</ul>

<h2 data-t="h2e">The 2027 Meetings</h2>
<ul class="tl" id="cal">
{chr(10).join(cal)}
</ul>
<p data-t="cn">The Fed is holding fewer rate meetings starting in 2027. Every date is also on the <a href="/economic-calendar">economic calendar</a>.</p>
<p data-t="rel">See also: <a href="/inflation-tracker">Inflation Tracker</a>, <a href="/2026-year-in-money">2026: The Year in Money</a> and <a href="/what-a-fed-rate-hike-means-for-you">What a Fed Rate Hike Means for You</a></p>

<h2 data-t="h2f">Sources</h2>
{src_html}
<p class="note" data-t="disc">General information, not investment, tax or legal advice. Checked {den(D['checked'])}.</p>
</main>'''

JS = '''<script>(function(){var M=%s;
function lang(){return document.documentElement.lang==='es'?'es':'en'}
function at(d){var mo=+d.slice(5,7),dy=+d.slice(8,10),dst=(mo>3&&mo<11)||(mo==3&&dy>=14)||(mo==11&&dy<7);return new Date(d+'T14:00:00'+(dst?'-04:00':'-05:00'))}
function nxt(){var n=Date.now();for(var i=0;i<M.length;i++){if(!M[i][3]&&at(M[i][0]).getTime()>n-3600e3)return M[i]}return null}
function paint(){var m=nxt(),es=lang()==='es',e=document.getElementById('nxd'),c=document.getElementById('cd');
document.querySelectorAll('#cal li').forEach(function(li){li.classList.toggle('nx',!!m&&li.dataset.d===m[0]);li.classList.toggle('past',at(li.dataset.d).getTime()<Date.now()-864e5)});
if(!m){e.textContent='';c.textContent='';return}
var d=at(m[0]),ms=d-Date.now();e.textContent=(es?m[2]:m[1])+', 2 p.m. ET';
if(ms<=0){c.textContent=es?'Hoy, en curso':'Today, under way';return}
var dd=Math.floor(ms/864e5),hh=Math.floor(ms%%864e5/36e5),mm=Math.floor(ms%%36e5/6e4);
c.textContent=dd>0?(dd+(es?' d ':' d ')+hh+' h'):(hh+' h '+mm+' min')}
paint();setInterval(paint,6e4);new MutationObserver(paint).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
var f=document.getElementById('f1'),t=document.createElement('div');t.className='tip';t.hidden=true;f.appendChild(t);
f.querySelectorAll('.hit').forEach(function(r){function show(){var b=f.getBoundingClientRect(),c=r.getBoundingClientRect();t.textContent=r.dataset[lang()];t.style.left=Math.max(70,Math.min(b.width-70,c.left+c.width/2-b.left))+'px';t.style.top=(c.top-b.top+8)+'px';t.hidden=false}
r.addEventListener('mouseenter',show);r.addEventListener('click',show);r.addEventListener('mouseleave',function(){t.hidden=true})})})();</script>''' % json.dumps(meet_js, ensure_ascii=False)

LD = {"@context": "https://schema.org", "@type": "WebPage", "name": "Fed Rate Tracker", "alternateName": "Rastreador de la Fed", "description": DESC.replace('’', "'"),
      "dateModified": D['checked'], "url": f"https://cuccioandco.com/{SLUG}", "inLanguage": ["en", "es"],
      "publisher": {"@type": "Organization", "name": "Cuccio & Co.", "logo": {"@type": "ImageObject", "url": "https://cuccioandco.com/img/logo.png"}}}
tail = re.sub(r'const ES=\{.*?\};', lambda _: 'const ES=' + json.dumps(ES, ensure_ascii=False) + ';', tail, count=1, flags=re.S)
out = head + '\n</head>\n<body>\n' + lines[i_body] + '\n' + main + '\n' + JS + '\n<script type="application/ld+json">' + json.dumps(LD, ensure_ascii=False) + '</script>\n' + tail
if 'data-odds=' not in out: out = out.replace('<h2 data-t="h2a">', '<div data-odds="fed,recession"></div>\n<h2 data-t="h2a">', 1)
if 'odds.js' not in out: out = out.replace('<script src="/article.js', '<script src="/odds.js?v=1" defer></script>\n<script src="/article.js', 1)
if 'vids.js' not in out: out = out.replace('</body>', '<script src="/vids.js?v=1" defer></script>\n</body>', 1)
open(os.path.join(R, SLUG + '.html'), 'w').write(out)
print('built', SLUG + '.html', RANGE, len(out))

# Keep the Spanish copy (/es/...) in step with this page
import subprocess, sys as _sys
subprocess.run([_sys.executable, os.path.join(R, 'scripts', 'build_spanish_pages.py'), SLUG], check=True)
