"""Builds /north-jersey-number (EN, with ES strings) from scripts/nj_numbers.json, then its static
Spanish copy /es/numero-del-norte-de-nueva-jersey via build_spanish_pages.py.
Shell (head, nav, footer, scripts) is borrowed from north-jersey-money.html.
Run: python3 scripts/nj_number.py"""
import json, re, os, html, subprocess, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
D = json.load(open(R + "scripts/nj_numbers.json"))
W = D["weeks"]; cur = W[0]
shell = open(R + "north-jersey-money.html").read()
TITLE = "North Jersey Number of the Week | Cuccio & Co."
DESC = "One checked money number for Bergen, Essex, Hudson and Passaic every week: homes, rents, taxes and paychecks, with the source. English and Spanish."
URL = "https://cuccioandco.com/north-jersey-number"
ESURL = "https://cuccioandco.com/es/numero-del-norte-de-nueva-jersey"
e = html.escape
def fdate(d, lang):
    y, m, dd = map(int, d.split("-"))
    if lang == "es":
        M = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]
        return f"{dd} de {M[m-1]} de {y}"
    return datetime.date(y, m, dd).strftime("%B %-d, %Y")
ES = {}
def T(key, en, es):
    ES[key] = es
    return f'<span data-t="{key}">{en}</span>'
def blk(key, en, es):
    ES[key] = es
    return f'<div data-t="{key}">{en}</div>'
css = """<style>
.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}
.nn{border:2px solid #14623f;border-radius:18px;padding:22px 24px;margin:22px 0}
.nn .n{font-size:clamp(56px,14vw,96px);font-weight:800;line-height:1;color:#c8102e;font-variant-numeric:tabular-nums}
.nn .d{font-size:14px;color:var(--soft);margin-top:6px}
.nn h2{margin:10px 0 6px}
.src{font-size:14px;color:var(--soft)}
.past a{display:block;border:1px solid var(--rule);border-radius:14px;padding:12px 14px;margin:10px 0;text-decoration:none;color:inherit}.past b{color:#c8102e;margin-right:10px}
</style>"""
en, es = cur["en"], cur["es"]
m = [css,
 f'<p class="wk-k">{T("k","Bergen · Essex · Hudson · Passaic","Bergen · Essex · Hudson · Passaic")}</p>',
 f'<h1>{T("h","North Jersey Number of the Week","El Número del Norte de NJ de la Semana")}</h1>',
 f'<p class="lede">{T("l","One checked money number for the four counties closest to the city, every week, with the source.","Un número de dinero verificado para los cuatro condados más cerca de la ciudad, cada semana, con su fuente.")}</p>',
 f'<div class="nn"><p class="wk-k">{T("ck", e(en["k"]), e(es["k"]))}</p><div class="n">{e(cur["num"])}</div>'
 f'<h2>{T("ct", e(en["t"]), e(es["t"]))}</h2>{blk("cb", en["body"], es["body"])}'
 f'<p class="d">{T("cd", "Week of " + fdate(cur["date"],"en"), "Semana del " + fdate(cur["date"],"es"))}</p>'
 f'<p><a class="btn" href="{en["cta_href"]}" data-t="cta" >{e(en["cta"])}</a></p>'
 f'<p class="src">{T("cs", en["src"], es["src"])}</p></div>',
 '<div id="vidslot"></div>',
 f'<div class="box"><h2>{T("bh","One number is good. Five every Friday is better.","Un número está bien. Cinco cada viernes es mejor.")}</h2>'
 f'<p>{T("bp","The Weekly Money Brief: the week in money, with real numbers, every Friday.","El Resumen Semanal de Dinero: la semana en dinero, con números reales, cada viernes.")}</p>'
 f'<a class="btn" href="/newsletter" data-t="bb">Get the Weekly Money Brief</a></div>',
]
ES["cta"] = e(es["cta"]); ES["bb"] = "Reciba el Resumen Semanal de Dinero"
if len(W) > 1:
    rows_en = "".join(f'<a href="#w{w["date"]}" id="w{w["date"]}"><b>{e(w["num"])}</b>{e(w["en"]["t"])} · {fdate(w["date"],"en")}</a>' for w in W[1:])
    rows_es = "".join(f'<a href="#w{w["date"]}" id="w{w["date"]}"><b>{e(w["num"])}</b>{e(w["es"]["t"])} · {fdate(w["date"],"es")}</a>' for w in W[1:])
    m.append(f'<h2>{T("ph","Past Numbers","Números Anteriores")}</h2>{blk("pl", f"<div class=past>{rows_en}</div>", f"<div class=past>{rows_es}</div>")}')
m.append(f'<p class="note">{T("hub","More: <a href=\"/north-jersey-money\">North Jersey Money</a>, county by county.","Más: <a href=\"/es/dinero-en-el-norte-de-nueva-jersey\">Dinero en el Norte de NJ</a>, condado por condado.")}</p>')
m.append(f'<p class="src">{T("disc","General information, not financial, tax or legal advice.","Información general, no asesoría financiera, fiscal ni legal.")}</p>')
main = "<main>" + "\n".join(m) + "\n</main>"
p = re.sub(r"<main>.*?</main>", lambda _: main, shell, count=1, flags=re.S)
p = re.sub(r"<title>.*?</title>", f"<title>{e(TITLE)}</title>", p, count=1)
p = re.sub(r'(<meta name="description" content=")[^"]*', lambda x: x.group(1) + e(DESC), p, count=1)
p = p.replace("https://cuccioandco.com/es/dinero-en-el-norte-de-nueva-jersey", ESURL).replace("https://cuccioandco.com/north-jersey-money", URL)
p = re.sub(r"<!--og-->.*?<!--/og-->", lambda _: "<!--og-->" + "".join([
  '<meta property="og:type" content="website"><meta property="og:site_name" content="Cuccio &amp; Co.">',
  f'<meta property="og:title" content="North Jersey Number of the Week: {e(cur["num"])}"><meta property="og:description" content="{e(en["t"])}">',
  f'<meta property="og:url" content="{URL}"><meta property="og:image" content="https://cuccioandco.com/img/share/default.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
  f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="North Jersey Number of the Week: {e(cur["num"])}"><meta name="twitter:description" content="{e(en["t"])}"><meta name="twitter:image" content="https://cuccioandco.com/img/share/default.jpg">']) + "<!--/og-->", p, count=1, flags=re.S)
# ES dict: keep the shell's nav keys, replace the rest
old = json.loads(re.search(r"const ES=(\{.*?\});\n", p, re.S).group(1))
nav = {k: v for k, v in old.items() if k.startswith("nav")}
nav.update(ES)
p = re.sub(r"const ES=\{.*?\};\n", lambda _: "const ES=" + json.dumps(nav, ensure_ascii=False) + ";\n", p, count=1, flags=re.S)
open(R + "north-jersey-number.html", "w").write(p)
subprocess.run(["python3", R + "scripts/build_spanish_pages.py", "north-jersey-number"], check=True)
# sitemap lastmod
sm = open(R + "sitemap.xml").read()
for u in ["north-jersey-number", "es/numero-del-norte-de-nueva-jersey"]:
    loc = f"<loc>https://cuccioandco.com/{u}</loc>"
    if loc in sm:
        sm = re.sub(re.escape(loc) + r"<lastmod>[^<]*</lastmod>", f"{loc}<lastmod>{cur['date']}</lastmod>", sm)
    else:
        sm = sm.replace("</urlset>", f"  <url>{loc}<lastmod>{cur['date']}</lastmod></url>\n</urlset>")
open(R + "sitemap.xml", "w").write(sm)
print("built week", cur["date"], cur["num"])
