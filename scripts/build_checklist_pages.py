"""Landing pages for the 2027 Money Checklist (the Weekly Money Brief sign-up bonus):
/2027-money-checklist (EN) and /es/lista-de-dinero-2027 (ES).
Re-run after editing: python3 scripts/build_checklist_pages.py
Shell (head, header, footer, scripts) is copied from the 2027 Money Reset pages; only meta, links and <main> change."""
import os, re, json, html

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
EN_URL, ES_URL = "https://cuccioandco.com/2027-money-checklist", "https://cuccioandco.com/es/lista-de-dinero-2027"
OLD_EN, OLD_ES = "https://cuccioandco.com/2027-money-reset", "https://cuccioandco.com/es/reinicio-de-dinero-2027"
PDF = "/files/Cuccio-2027-Money-Checklist.pdf"

T = {
 "en": dict(
  shell="2027-money-reset.html", out="2027-money-checklist.html", url=EN_URL,
  title="2027 Money Checklist: 12 Moves to Start the Year | Cuccio & Co.",
  desc="A printable 2027 money checklist: 12 moves for January, with the dates that matter (Jan. 15 estimate, April 15 Tax Day). English and Spanish, two pages.",
  kick="Comes with the Weekly Money Brief", h1="Your 2027 Money Checklist",
  lede="Twelve moves to start the year in control. Two printable pages, English and Spanish, with a tool for each move.",
  sheet="2027 Money Checklist", sheet2="12 moves · EN + ES",
  formh="Get it in your inbox", formp="Join the Weekly Money Brief: what moved your money this week, every Friday, in five minutes. The checklist comes right after you confirm.",
  btn="Send Me the Checklist", small="Once a week. Unsubscribe any time.", lab="Email address",
  inside="What's on it",
  moves=["Map the money: what comes in, what goes out", "List every debt, highest rate first", "Set an emergency fund goal", "Check your three credit reports", "Cut subscriptions you don't use", "Self-employed? Pay the Jan. 15 estimate", "Gather W-2s and 1099s (Tax Day is April 15)", "Keep receipts and business miles as you go", "Check your paycheck withholding", "Review your beneficiaries", "Mark the dates that move markets", "Read one money brief a week"],
  more="The PDF has the details and a link to the right calculator or template for each move.",
  take="<b>My take:</b> do the first three this weekend. Twenty minutes, and you'll know exactly where you stand going into January. – Nick",
  rel="Next for 2027", links=[("/2027-money-reset", "2027 Money Reset: the new numbers"), ("/2027-goal-planner", "2027 Goal Planner"), ("/tax-dates-2027", "2027 Tax Dates"), ("/2027-paycheck-calculator", "2027 Paycheck Calculator")],
  note="General information, not personal financial, tax or legal advice. Read our <a href=\"/privacy\">privacy policy</a>.",
  ok="Almost done: check your inbox and tap Confirm. Your 2027 Money Checklist comes right after."),
 "es": dict(
  shell="es/reinicio-de-dinero-2027.html", out="es/lista-de-dinero-2027.html", url=ES_URL,
  title="Lista de Dinero 2027: 12 Pasos para Empezar el Año | Cuccio & Co.",
  desc="Una lista de dinero 2027 para imprimir: 12 pasos para enero, con las fechas que importan (estimado del 15 de enero, impuestos el 15 de abril). En español e inglés.",
  kick="Viene con el Boletín Semanal de Dinero", h1="Tu Lista de Dinero 2027",
  lede="Doce pasos para empezar el año con control. Dos páginas para imprimir, en español e inglés, con una herramienta para cada paso.",
  sheet="Lista de Dinero 2027", sheet2="12 pasos · ES + EN",
  formh="Recíbela en tu correo", formp="Suscríbete al Boletín Semanal de Dinero: lo que movió tu dinero esta semana, cada viernes, en cinco minutos. La lista llega justo después de confirmar.",
  btn="Envíenme la Lista", small="Una vez por semana. Cancela cuando quieras.", lab="Correo electrónico",
  inside="Lo que trae",
  moves=["Ordena tu dinero: lo que entra y lo que sale", "Haz una lista de tus deudas, la tasa más alta primero", "Fija una meta de fondo de emergencia", "Revisa tus tres reportes de crédito", "Cancela suscripciones que no usas", "¿Trabajas por tu cuenta? Paga el estimado del 15 de enero", "Reúne tus W-2 y 1099 (la fecha límite es el 15 de abril)", "Guarda recibos y millas de negocio al momento", "Revisa la retención de tu cheque", "Revisa tus beneficiarios", "Marca las fechas que mueven los mercados", "Lee un resumen de dinero por semana"],
  more="El PDF trae los detalles y el enlace a la calculadora o plantilla para cada paso.",
  take="<b>Mi opinión:</b> haz los tres primeros este fin de semana. Veinte minutos y sabrás exactamente cómo estás para enero. – Nick",
  rel="Lo siguiente para 2027", links=[("/es/reinicio-de-dinero-2027", "Reinicio de Dinero 2027: las cifras nuevas"), ("/es/planificador-de-metas-2027", "Planificador de Metas 2027"), ("/es/calendario-economico-2027", "Calendario Económico 2027"), ("/es/calculadora-de-sueldo-neto-2027", "Calculadora de Sueldo Neto 2027")],
  note="Información general, no es asesoría financiera, fiscal ni legal personal. Lea nuestra <a href=\"/privacy?lang=es\">política de privacidad</a>.",
  ok="Casi listo: revisa tu correo y toca Confirmar. Tu Lista de Dinero 2027 llega justo después."),
}

CSS = """<style>
.ck .k{margin:0 0 8px;font-size:13px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#c8102e}
.ckhero{display:grid;grid-template-columns:150px 1fr;gap:22px;align-items:center;margin:22px 0 8px;padding:22px;border:2px solid #0d3f29;border-radius:18px;background:light-dark(#fffaf3,#14241c);box-shadow:5px 5px 0 #0d3f29}
.ckpg{width:150px;aspect-ratio:8.5/11;background:#fff;border:1px solid #cfdcd4;border-radius:6px;box-shadow:0 8px 22px rgba(13,63,41,.18);padding:12px 11px;transform:rotate(-3deg);color:#0d3f29;font-family:"Public Sans",sans-serif}
.ckpg b{display:block;font-size:11px;line-height:1.15;font-weight:800}.ckpg small{display:block;font-size:8px;color:#c8102e;font-weight:700;margin:3px 0 8px;letter-spacing:.04em}
.ckpg i{display:flex;gap:5px;align-items:center;margin:0 0 6px;font-style:normal}.ckpg i:before{content:"";flex:0 0 9px;height:9px;border:1.5px solid #14623f;border-radius:2px}.ckpg i.y:before{background:#14623f;box-shadow:inset 0 0 0 1.5px #fff}.ckpg i:after{content:"";flex:1;height:4px;border-radius:2px;background:#dfe9e3}
.ckhero h2{margin:0 0 6px;font-size:22px;color:light-dark(#0d3f29,#e8efeb)}.ckhero p{margin:0 0 12px;font-size:16px;line-height:1.5}
.ckhero form{display:flex;gap:10px;flex-wrap:wrap;margin:0}.ckhero input{flex:1 1 210px;min-height:48px;padding:12px 14px;border:1.5px solid #0d3f29;border-radius:10px;font:inherit;font-size:16px;background:#fff;color:#11181c}
.ckhero button{min-height:48px;padding:12px 20px;border:0;border-radius:10px;background:#c8102e;color:#fff;font:inherit;font-size:16px;font-weight:800;cursor:pointer}.ckhero button:hover{background:#a50d26}
.ckhero small.s{display:block;margin-top:8px;color:var(--soft);font-size:13px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
ol.moves{list-style:none;counter-reset:m;padding:0;margin:14px 0 6px;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:8px 18px}
ol.moves li{counter-increment:m;display:flex;gap:10px;align-items:baseline;padding:9px 0;border-bottom:1px solid var(--rule);font-size:17px;line-height:1.4}
ol.moves li:before{content:counter(m);flex:0 0 26px;height:26px;border-radius:50%;background:var(--green2);color:var(--green);font-weight:800;font-size:14px;display:inline-flex;align-items:center;justify-content:center}
.take{border-left:4px solid #c8102e;padding:6px 0 6px 16px;margin:26px 0;font-size:18px}
.rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;margin:12px 0}.rel a{border:1px solid var(--rule);border-radius:12px;padding:12px 14px;text-decoration:none;font-weight:600}
@media(max-width:560px){.ckhero{grid-template-columns:1fr;text-align:left}.ckpg{width:120px;margin:0 auto 4px}}
@media print{.ckhero form{display:none}}
</style>"""

def main_html(t):
    e = html.escape
    pg = '<div class="ckpg" aria-hidden="true"><b>' + e(t["sheet"]) + '</b><small>' + e(t["sheet2"]) + '</small>' + '<i class="y"></i><i class="y"></i><i class="y"></i><i></i><i></i><i></i><i></i><i></i></div>'
    form = ('<form action="https://app.kit.com/forms/10289646/subscriptions" method="post" target="_blank">'
            '<label class="sr" for="ck-email">' + e(t["lab"]) + '</label>'
            '<input id="ck-email" type="email" name="email_address" required placeholder="you@email.com" autocomplete="email">'
            '<button type="submit">' + e(t["btn"]) + '</button></form>')
    return ('<main class="ck">' + CSS +
        '<p class="k">' + e(t["kick"]) + '</p><h1>' + e(t["h1"]) + '</h1><p class="lede">' + e(t["lede"]) + '</p>'
        '<section class="ckhero" id="newsletter" aria-label="' + e(t["formh"]) + '">' + pg + '<div><h2>' + e(t["formh"]) + '</h2><p>' + e(t["formp"]) + '</p>' + form +
        '<small class="s">' + e(t["small"]) + '</small></div></section>'
        '<h2>' + e(t["inside"]) + '</h2><ol class="moves">' + "".join('<li>' + e(m) + '</li>' for m in t["moves"]) + '</ol>'
        '<p style="color:var(--soft);font-size:16px">' + e(t["more"]) + '</p>'
        '<p class="take">' + t["take"] + '</p>'
        '<h2>' + e(t["rel"]) + '</h2><div class="rel">' + "".join('<a href="' + h + '">' + e(x) + '</a>' for h, x in t["links"]) + '</div>'
        '<p class="note">' + t["note"] + '</p>'
        '<script>document.addEventListener("submit",function(ev){var f=ev.target;if(f&&f.closest&&f.closest(".ckhero")&&window.gtag)gtag("event","sign_up",{method:"money_brief",box:"checklist_page",page_path:location.pathname,transport_type:"beacon"})},true)</script>'
        '</main>')

for lang, t in T.items():
    s = open(R + t["shell"], encoding="utf-8").read()
    old_title = re.search(r"<title>(.*?)</title>", s).group(1)
    old_desc = re.search(r'<meta name="description" content="(.*?)">', s).group(1)
    s = s.replace(old_title, html.escape(t["title"], quote=False)).replace(old_desc, html.escape(t["desc"]))
    s = s.replace(OLD_EN, EN_URL).replace(OLD_ES, ES_URL)
    s = s.replace('href="/2027-money-reset"', 'href="/2027-money-checklist"').replace('href="/es/reinicio-de-dinero-2027"', 'href="/es/lista-de-dinero-2027"')
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": t["h1"], "description": t["desc"], "inLanguage": lang,
           "datePublished": "2026-12-16", "dateModified": "2026-12-16", "url": t["url"], "image": "https://cuccioandco.com/img/share/default.jpg",
           "publisher": {"@type": "Organization", "name": "Cuccio & Co.", "url": "https://cuccioandco.com/", "logo": {"@type": "ImageObject", "url": "https://cuccioandco.com/img/logo.png"}},
           "author": {"@type": "Person", "name": "Nick Cuccio", "url": "https://cuccioandco.com/founder"}}]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    s = re.sub(r"<main>.*?</main>", lambda m: main_html(t), s, count=1, flags=re.S)
    assert "money-reset" not in s.split("<main")[0] and "reinicio-de-dinero" not in s.split("<main")[0], lang
    open(R + t["out"], "w", encoding="utf-8").write(s)
    print("wrote", t["out"])
