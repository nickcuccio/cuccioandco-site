"""Builder for /money-plan (calm money page + Personal Money Plan). Live since Dec 27, 2026.
Requests post to the site feedback Worker (task feedback, message starts with [Money Plan]). The form never asks for dollar amounts:
that inbox keeps entries, so a buyer's numbers travel only on the worksheet we email after they say yes.
Edit the price or text here, then: python3 scripts/build_money_plan.py && python3 scripts/build_spanish_pages.py money-plan"""
import json, re, html, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
SLUG = "money-plan"
PRICE = 79

src = open(R + "ask-nick.html", encoding="utf-8").read()
head = src[:src.index("<main>")]
foot = src[src.index("<footer", src.index("</main>")):]
old_es = json.loads(re.search(r"const ES=(\{.*?\});\n", foot, re.S).group(1))
ES = {k: old_es[k] for k in ("nav", "nav2", "nav3")}
foot = foot[:foot.index("<script>(function(){var f=document.getElementById('askf')")]  # shared footer only, not Ask Nick's form code

title = "Here's What You Should Do: A Money Plan for Bills, Debt and Savings | Cuccio &amp; Co."
og = "Here's What You Should Do"
desc = "It's going to be okay. Bills first, then debt, then savings. Put in three numbers and see your next step, or get a Personal Money Plan for $%d." % PRICE
url = "https://cuccioandco.com/" + SLUG
head = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % title, head, count=1, flags=re.S)
for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*'):
    head = re.sub(pat, lambda m: m.group(1) + html.escape(desc), head)
for pat in (r'(<meta property="og:title" content=")[^"]*', r'(<meta name="twitter:title" content=")[^"]*'):
    head = re.sub(pat, lambda m: m.group(1) + og, head)
head = head.replace("https://cuccioandco.com/ask-nick", url)
head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)
head = re.sub(r'<script src="/mkbar\.js[^>]*></script>', "", head)  # no market ticker on the calm page
schema = {"@context": "https://schema.org", "@type": "Service", "name": "Personal Money Plan", "serviceType": "Budget and debt payoff plan", "description": desc, "url": url, "areaServed": "US",
          "provider": {"@type": "Organization", "name": "Cuccio & Co.", "url": "https://cuccioandco.com"},
          "offers": {"@type": "Offer", "price": str(PRICE), "priceCurrency": "USD", "url": url}}
head = head.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(schema), 1)


def T(k, en, es, tag="span", attrs=""):
    assert k not in ES, "text key used twice: " + k
    ES[k] = es
    return '<%s data-t="%s"%s>%s</%s>' % (tag, k, attrs, en, tag)


def usd(n):
    return "${:,.0f}".format(n)


# ---- Example plan: a made-up person paid $1,700 on the 1st and the 15th. Every figure shown on the page comes from here. ----
PAY = 1700
FIRST = [("Rent", "Renta", 1250), ("Groceries", "Comida", 240), ("Gas", "Gasolina", 80), ("Store card, minimum", "Tarjeta de tienda, mínimo", 35)]
SECOND = [("Car loan", "Préstamo del carro", 310), ("Groceries", "Comida", 240), ("Car insurance", "Seguro del carro", 165), ("Electric and gas", "Luz y gas", 140),
          ("Phone and internet", "Teléfono e internet", 130), ("Gas", "Gasolina", 80), ("Visa, minimum", "Visa, mínimo", 75)]
EXTRA, SAVE = 350, 105
SECOND_PLAN = SECOND + [("Extra to the store card", "Extra a la tarjeta de tienda", EXTRA), ("Savings", "Ahorro", SAVE)]
CARDS = [("store", 680.0, .2999, 35), ("visa", 2400.0, .2499, 75)]  # highest rate first


def months(extra):
    bal = {n: b for n, b, r, m in CARDS}; pool = sum(m for *_, m in CARDS) + extra; n = 0; first = None; interest = 0
    while sum(bal.values()) > .005 and n < 600:
        n += 1
        for c, b, r, m in CARDS:
            i = bal[c] * r / 12; interest += i; bal[c] += i
        left = pool
        if extra:  # minimums first, everything else to the highest rate
            for c, b, r, m in CARDS:
                p = min(m, bal[c]); bal[c] -= p; left -= p
            for c, *_ in CARDS:
                p = min(left, bal[c]); bal[c] -= p; left -= p
        else:
            for c, b, r, m in CARDS:
                bal[c] -= min(m, bal[c])
        if first is None and bal["store"] <= .005: first = n
    return n, first, interest


MN, STORE, INT = months(EXTRA)
MN0, _, INT0 = months(0)
left1 = PAY - sum(x[2] for x in FIRST)
left2 = PAY - sum(x[2] for x in SECOND_PLAN)
assert left1 > 0 and left2 > 0
EN_M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
ES_M = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
when = lambda n: ("%s %d" % (EN_M[(n - 1) % 12], 2027 + (n - 1) // 12), "%s de %d" % (ES_M[(n - 1) % 12], 2027 + (n - 1) // 12))  # first payment January 2027
print("example: cards paid in", MN, "months, store card in", STORE, "| minimums only", MN0, "months | interest", round(INT), "vs", round(INT0), "| left", left1, left2)

CSS = """<style>
main{max-width:720px}
main h1{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(42px,9vw,68px);line-height:1.04;letter-spacing:-.02em;margin:0 0 16px;text-wrap:balance}
main h2{font-family:"Source Serif 4",Georgia,serif;font-size:clamp(28px,5vw,36px);line-height:1.15;margin:88px 0 10px;text-wrap:balance}
main .lede{font-size:20px;line-height:1.6;max-width:34em;margin:0}
/* The worries: loose and tilted, then they settle into one list */
.pile{list-style:none;margin:40px 0 0;padding:0;border-top:1px solid var(--rule)}
.pile li{display:flex;justify-content:space-between;gap:16px;padding:12px 2px;border-bottom:1px solid var(--rule);font-size:18px;transition:transform 2.2s cubic-bezier(.22,.8,.24,1),opacity 1.8s ease,border-color 1.6s ease 1.2s}
.pile b{font-weight:600}.pile span:last-child{color:var(--soft)}
.pile.loose li{border-color:transparent;opacity:.55}
.pile.loose li:nth-child(1){transform:translate(9%,26px) rotate(-7deg)}
.pile.loose li:nth-child(2){transform:translate(-3%,-12px) rotate(5deg)}
.pile.loose li:nth-child(3){transform:translate(6%,22px) rotate(8deg)}
.pile.loose li:nth-child(4){transform:translate(-4%,-26px) rotate(-6deg)}
.pile.loose li:nth-child(5){transform:translate(3%,-34px) rotate(4deg)}
@media(prefers-reduced-motion:reduce){.pile li{transition:none}}
.hint{font-size:15px;color:var(--soft);margin:12px 0 0}
.calm{background:var(--green2);border-radius:20px;padding:28px;margin:22px 0 0}
.calm label{display:grid;grid-template-columns:1fr 150px;align-items:center;gap:16px;font-weight:600;padding:8px 0}
.calm label small{display:block;font-weight:400;font-size:15px;color:var(--soft);line-height:1.4}
.calm input,.askf input,.askf textarea,.askf select{font:18px/1.5 "Public Sans",sans-serif;width:100%;padding:12px 14px;border:1px solid light-dark(#b9cfc2,#3a5547);border-radius:10px;background:light-dark(#fff,#0e1512);color:var(--ink);min-height:50px}
.calm input{text-align:right;font-weight:600}
.out{border-top:1px solid light-dark(#c6d9cd,#2d4539);margin-top:18px;padding-top:20px;min-height:150px}
.out .big{font-family:"Source Serif 4",Georgia,serif;font-size:28px;line-height:1.2;font-weight:700;margin:0 0 8px}.out p{margin:0 0 10px}.out ol{margin:0;padding-left:22px}.out li{margin:0 0 8px}
.btn{background:#14623f}.askf button{background:#14623f}
.gets{padding:0;margin:24px 0 0;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:24px 36px}.gets b{display:block;font-size:19px}.gets li{color:var(--soft);line-height:1.5;font-size:17px}.gets b{color:var(--ink)}
.nick{display:flex;gap:22px;align-items:flex-start;margin:16px 0 0}.nick img{border-radius:50%;flex:none;object-fit:cover}
.price{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin:22px 0 0}.price strong{font:700 52px/1 "Source Serif 4",Georgia,serif;color:light-dark(#0d3f29,#8fd3ae)}
.sheet{background:#fff;color:#11181c;border:1px solid #d9e4dd;border-radius:6px;padding:clamp(22px,5vw,44px);margin:24px 0 0;box-shadow:0 30px 60px -40px rgba(15,81,53,.55);font-size:17px}
.do{padding-left:24px;margin:0}.do li{margin:0 0 10px}.sheet .q{font-family:"Source Serif 4",Georgia,serif;font-size:24px;line-height:1.35;font-weight:700;margin:0 0 14px}
.pays{display:grid;grid-template-columns:1fr 1fr;gap:12px 40px;margin:22px 0}.pays h3{font-size:17px;margin:0 0 4px;color:#0d3f29}
.pays table{width:100%;border-collapse:collapse;font-size:16px;font-variant-numeric:tabular-nums}.pays td{padding:6px 0;border-bottom:1px solid #e6eee9}.pays td:last-child{text-align:right}.pays .r td{font-weight:800;color:#0d3f29;border:0}
.askf{margin:22px 0 0}.askf label{display:block;font-weight:600;margin:18px 0 6px}.askf textarea{min-height:120px;resize:vertical}
.askf .two{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}
.askf button{display:block;width:100%;color:#fff;font:700 18px "Public Sans",sans-serif;border:0;border-radius:999px;padding:15px;margin-top:22px;cursor:pointer;min-height:54px}.askf button:disabled{opacity:.6}
.askf .hp{position:absolute;left:-9999px}.askf .err{color:light-dark(#a11226,#ff9aa6);font-weight:600;min-height:1.4em;margin:8px 0 0}
.done{background:var(--green2);border-radius:20px;padding:28px;margin:22px 0 0}.done h2{margin-top:0}
.fq details{border-top:1px solid var(--rule);padding:14px 0}.fq summary{font-weight:600;cursor:pointer;min-height:30px}.fq p{margin:8px 0 0;color:var(--soft)}
.help{margin:72px 0 0;border-top:1px solid var(--rule);padding-top:24px}.help p{margin:0 0 12px}
main p a:not(.btn){color:light-dark(#14623f,#8fd3ae)}
main :focus-visible{outline:3px solid light-dark(#14623f,#8fd3ae);outline-offset:3px}
/* Quiet page: no newsletter box, pop-up bar, side tab or floating contact button */
#nlxbar,#nltop,#newsletter,.fbw-btn,#cfab{display:none!important}
@media(max-width:600px){.nick{display:block}.nick img{width:88px;height:88px;margin-bottom:12px}.gets,.pays,.askf .two{grid-template-columns:1fr}.calm{padding:22px 18px}.calm label{grid-template-columns:1fr 124px;gap:12px}main h2{margin-top:68px}}
</style>"""

pile = [("Rent", "Renta", "$1,250", "the 1st", "el día 1"), ("The Visa", "La Visa", "$75", "the 17th", "el día 17"), ("Car insurance", "Seguro del carro", "$165", "the 20th", "el día 20"),
        ("Car loan", "Préstamo del carro", "$310", "the 22nd", "el día 22"), ("Electric and gas", "Luz y gas", "$140", "the 25th", "el día 25")]
pile_html = "".join("<li>%s<span>%s, %s</span></li>" % (T("w%d" % i, a, b, "b"), m, T("wd%d" % i, d, e)) for i, (a, b, m, d, e) in enumerate(pile))


def pay(rows, left, k, h, he):
    trs = "".join("<tr><td>%s</td><td>%s</td></tr>" % (T("%s%d" % (k, i), a, b), usd(n)) for i, (a, b, n) in enumerate(rows))
    return "<div>" + T(k + "h", h, he, "h3") + "<table>" + trs + '<tr class="r"><td>' + T(k + "l", "Yours to spend", "Para ti") + "</td><td>" + usd(left) + "</td></tr></table></div>"


s_en, s_es = when(STORE); a_en, a_es = when(MN)
yrs = round(MN0 / 12, 1); yrs = int(yrs) if yrs == int(yrs) else yrs

gets = [
    ("A one-page letter", "Una carta de una página", "What to do first, second and third. In plain words.", "Qué hacer primero, segundo y tercero. En palabras sencillas."),
    ("A plan for each payday", "Un plan para cada día de pago", "Every bill matched to the check that covers it, with what's left for you.", "Cada cuenta va con el cheque que la cubre, y ves lo que te queda."),
    ("An order for your debts", "Un orden para tus deudas", "Which one to pay first, how much, and the month each one ends if you stick to it.", "Cuál pagar primero, cuánto, y el mes en que termina cada una si sigues el plan."),
    ("Your own spreadsheet", "Tu propia hoja de cálculo", "Already filled in with your numbers, in Excel or Google Sheets. Change one and the plan updates.", "Ya viene con tus números, en Excel o Google Sheets. Cambias uno y el plan se actualiza."),
]
gets_html = "".join("<li>%s%s</li>" % (T("g%d" % i, a, b, "b"), T("gd%d" % i, c, d)) for i, (a, b, c, d) in enumerate(gets))

faq = [
    ("Who sees my numbers?", "Nick, and the tools he uses to build your plan, including an AI assistant. They're never sold and never used in our marketing. You send round numbers on a worksheet with nicknames like “card 1”. No account numbers, no Social Security number, no bank login. We delete your worksheet and our copy of your plan 30 days after your check-in, or sooner if you ask.",
     "¿Quién ve mis números?", "Nick y las herramientas con las que arma tu plan, incluido un asistente de IA. Nunca se venden ni se usan en nuestra publicidad. Mandas números redondos en una hoja, con apodos como “tarjeta 1”. Sin números de cuenta, sin Seguro Social y sin claves del banco. Borramos tu hoja y nuestra copia de tu plan 30 días después de tu seguimiento, o antes si lo pides."),
    ("What if I'm embarrassed about it?", "Send it anyway. No call, no camera, no lecture.",
     "¿Y si me da vergüenza?", "Mándalo de todos modos. Sin llamada, sin cámara y sin regaños."),
    ("What if $%d is too much right now?" % PRICE, "Then keep it. Use the three numbers at the top of this page and our <a href=\"/debt-payoff-calculator\">debt calculator</a>. They cost nothing.",
     "¿Y si $%d es mucho ahora mismo?" % PRICE, "Entonces guárdalos. Usa los tres números de arriba y nuestra <a href=\"/es/calculadora-para-pagar-deudas\">calculadora de deudas</a>. No cuestan nada."),
    ("Can you help with rent vs. buy, or a car lease?", "Yes. Tell me which one is on your mind and I'll run both sides with your numbers.",
     "¿Me ayudas con alquilar o comprar, o con el carro?", "Sí. Dime cuál tienes en mente y hago las cuentas de los dos lados con tus números."),
    ("What don't you do?", "Pick stocks or funds, file taxes, or call your lenders for you. If you need someone to work out new terms with a lender, a nonprofit credit counselor can do that.",
     "¿Qué no haces?", "Escoger acciones o fondos, preparar impuestos ni llamar a tus acreedores. Si necesitas que alguien negocie nuevos términos, un consejero de crédito sin fines de lucro puede hacerlo."),
    ("What if it isn't right?", "You get two rounds of changes in the first 14 days. If anything on the list above is still missing, you get your money back.",
     "¿Y si no queda bien?", "Tienes dos rondas de cambios en los primeros 14 días. Si todavía falta algo de la lista de arriba, te devolvemos tu dinero."),
]
faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (T("q%d" % i, q, qe), T("a%d" % i, a, ae)) for i, (q, a, qe, ae) in enumerate(faq))

topics = [("Everything at once", "Todo a la vez"), ("Bills", "Las cuentas"), ("Credit cards or loans", "Tarjetas o préstamos"), ("I can't seem to save", "No logro ahorrar"), ("Rent or buy a home", "Alquilar o comprar casa"), ("Lease or buy a car", "Leasing o comprar carro")]
opts = "".join('<option value="%s" data-t="o%d">%s</option>' % (a, i, a) for i, (a, b) in enumerate(topics))
for i, (a, b) in enumerate(topics): ES["o%d" % i] = b


def field(i, k, en, es, sen, ses):
    return '<label for="%s"><span>%s<small>%s</small></span><input id="%s" inputmode="decimal" maxlength="9" autocomplete="off" placeholder="$"></label>' % (i, T(k, en, es), T(k + "s", sen, ses), i)


main = "<main>" + CSS + T("h", "Here's What You Should Do.", "Esto Es Lo Que Debes Hacer.", "h1") + \
    T("l", "It's going to be okay. Pay the bills first, then the debt, then yourself.",
      "Todo va a estar bien. Primero paga las cuentas, luego las deudas y después ahorra para ti.", "p", ' class="lede"') + \
    '<ul class="pile" id="pile">' + pile_html + "</ul>" + \
    "<h2>" + T("th", "Start With Three Numbers", "Empieza con Tres Números") + "</h2>" + \
    T("tl", "Close is good enough. What you type stays on your device.", "Con un aproximado basta. Lo que escribes se queda en tu dispositivo.", "p", ' class="lede"') + \
    '<div class="calm">' + field("m1", "n1", "What comes in", "Lo que entra", "Take-home pay in a month", "Lo que recibes al mes, ya con descuentos") + \
    field("m2", "n2", "What life costs", "Lo que cuesta vivir", "Home, food, lights, getting to work", "Casa, comida, luz, transporte") + \
    field("m3", "n3", "What you owe each month", "Lo que debes pagar al mes", "Minimum payments on cards and loans", "Pagos mínimos de tarjetas y préstamos") + \
    '<div class="out" id="out" aria-live="polite"></div></div>' + \
    '<h2 id="plan">' + T("ph", "Get Your Personal Money Plan", "Pide Tu Plan de Dinero Personal") + '</h2><div class="nick"><img src="/img/nick-cuccio.jpg" alt="Nick Cuccio" width="104" height="104" loading="lazy">' + \
    T("pl", "I'm Nick. Send me your bills, debts and paydays. I'll tell you what to do first, second and third. All by email, in English or Spanish.",
      "Soy Nick. Mándame tus cuentas, tus deudas y tus días de pago. Te digo qué hacer primero, segundo y tercero. Todo por correo, en español o inglés.", "p", ' class="lede"') + "</div>" + \
    '<ul class="gets">' + gets_html + '</ul><p class="price"><strong>$%d</strong>' % PRICE + \
    T("pr", "One time. Ready in 5 business days, and I check in by email a month later.", "Un solo pago. Listo en 5 días hábiles, y te escribo un mes después para ver cómo vas.") + \
    '</p><p><a class="btn" href="#start">' + T("c", "Tell Nick What's on Your Mind", "Cuéntale a Nick Qué Te Preocupa") + "</a></p>" + \
    "<h2>" + T("eh", "What Lands in Your Inbox", "Lo Que Llega a Tu Correo") + "</h2>" + \
    T("ei", "An example, with a made-up person and made-up bills.", "Un ejemplo, con una persona y cuentas inventadas.", "p", ' class="hint" style="margin-top:0"') + \
    '<div class="sheet">' + T("e1", "Here's what you should do.", "Esto es lo que debes hacer.", "p", ' class="q"') + '<ol class="do">' + \
    T("e2", "<b>Send an extra %s to the store card on the 15th.</b> It charges the most, 29.99%%. It's gone in %s. Then send that same money to the Visa, and that's gone in %s." % (usd(EXTRA), s_en, a_en),
      "<b>Manda %s extra a la tarjeta de la tienda el día 15.</b> Es la que más cobra, 29.99%%. La terminas en %s. Después manda ese mismo dinero a la Visa y la terminas en %s." % (usd(EXTRA), s_es, a_es), "li") + \
    T("e3", "<b>Move %s to savings the same day.</b> Set it to happen on its own." % usd(SAVE), "<b>Pasa %s a tus ahorros ese mismo día.</b> Ponlo en automático." % usd(SAVE), "li") + \
    T("e4", "<b>Spend the rest.</b> %s from the first check and %s from the second. It's yours." % (usd(left1), usd(left2)), "<b>Gasta lo demás.</b> %s del primer cheque y %s del segundo. Es tuyo." % (usd(left1), usd(left2)), "li") + "</ol>" + \
    '<div class="pays">' + pay(FIRST, left1, "pa", "Check on the 1st: " + usd(PAY), "Cheque del día 1: " + usd(PAY)) + pay(SECOND_PLAN, left2, "pb", "Check on the 15th: " + usd(PAY), "Cheque del día 15: " + usd(PAY)) + "</div>" + \
    T("e5", "The dates hold if nothing new goes on the cards. Paying only today's minimums takes about %s years." % yrs, "Las fechas se cumplen si no cargas nada nuevo a las tarjetas. Pagando solo los mínimos de hoy tardas unos %s años." % yrs, "p", ' style="margin-bottom:0"') + "</div>" + \
    '<h2 id="start">' + T("fh", "What's on Your Mind?", "¿Qué Te Preocupa?") + "</h2>" + \
    T("fl", "No dollar amounts and no payment yet. I'll write back within 2 business days.",
      "Todavía no pongas cantidades ni pagues nada. Te contesto en 2 días hábiles.", "p", ' class="lede"') + \
    '<form class="askf" id="mpf" novalidate><label for="mt">' + T("ft", "What's weighing on you most?", "¿Qué es lo que más te pesa?") + '</label><select id="mt">' + opts + '</select><label for="mq">' + \
    T("fq", "Anything you want me to know (optional)", "Algo que quieras contarme (opcional)") + '</label><textarea id="mq" maxlength="1200"></textarea><div class="two"><div><label for="mn">' + \
    T("fn", "First name", "Nombre") + '</label><input type="text" id="mn" maxlength="40" autocomplete="given-name"></div><div><label for="me">' + T("fe", "Email", "Correo") + \
    '</label><input type="email" id="me" maxlength="120" autocomplete="email" required></div></div><input class="hp" type="text" id="mw" tabindex="-1" autocomplete="off" aria-hidden="true"><button type="submit" id="mgo">' + \
    T("go", "Send It to Nick", "Enviar a Nick") + '</button><p class="err" id="merr" role="alert"></p>' + \
    T("pv", 'Please leave out account numbers and passwords. We use your email only to answer you. <a href="/privacy">Privacy</a>', 'No pongas números de cuenta ni contraseñas. Usamos tu correo solo para contestarte. <a href="/privacy">Privacidad</a>', "p", ' class="hint" style="margin:0"') + \
    '</form><div class="done" id="mdone" role="status" tabindex="-1" hidden>' + T("dh", "Got It.", "Recibido.", "h2") + \
    T("dp", "I'll write to you within 2 business days. Nick", "Te escribo en 2 días hábiles. Nick", "p", ' style="margin:0"') + "</div>" + \
    '<section class="fq"><h2>' + T("qh", "Good Questions", "Buenas Preguntas") + "</h2>" + faq_html + "</section>" + \
    '<section class="help">' + \
    T("h1x", '<b>Need help with a bill today?</b> Call 211 or go to <a href="https://www.211.org/get-help/i-need-help-paying-my-bills">211.org</a> for help near you with rent, lights and food.',
      '<b>¿Necesitas ayuda con una cuenta hoy?</b> Llama al 211 o entra a <a href="https://www.211.org/get-help/i-need-help-paying-my-bills">211.org</a> para encontrar ayuda cerca de ti con la renta, la luz y la comida.', "p") + \
    T("h2x", '<b>If it feels like more than money,</b> call or text 988 any time, day or night. Someone will answer.', '<b>Si sientes que es más que el dinero,</b> llama al 988 a cualquier hora y oprime 2 para español.', "p") + "</section></main>\n"
ES.update(mail="Revisa tu correo electrónico para poder contestarte.", err="No se pudo enviar. Inténtalo de nuevo en un minuto o escribe a nick@cuccioandco.com.",
          lim="Ya recibimos varios mensajes tuyos hoy. Escribe a nick@cuccioandco.com.", sending="Enviando…")

JS = r"""<script>(function(){
var $=function(i){return document.getElementById(i)},es=function(){return document.documentElement.lang==='es'};
// Worries settle into a list once; people who ask for less motion just see the list
var p=$('pile');if(!matchMedia('(prefers-reduced-motion:reduce)').matches){p.classList.add('loose');setTimeout(function(){p.classList.remove('loose')},1300)}
// The numbers are only read here, on the page. They are never sent anywhere.
function num(s){s=String(s).replace(/[$\s,]/g,'');if(s==='')return null;return /^\d+(\.\d{0,2})?$/.test(s)?Number(s):NaN}
function money(n){return n.toLocaleString(es()?'es-US':'en-US',{style:'currency',currency:'USD',maximumFractionDigits:0})}
function show(){var a=num($('m1').value),b=num($('m2').value),c=num($('m3').value),E=es(),o='';
 if(c===null&&a!==null&&b!==null)c=0;
 if([a,b,c].some(function(x){return x!==null&&!Number.isFinite(x)}))o='<p>'+(E?'Usa solo números, como 3400.':'Just numbers, like 3400.')+'</p>';
 else if(a===null||b===null)o='<p>'+(E?'Tu próximo paso aparece aquí.':'Your next step shows up here.')+'</p>';
 else{var L=Math.round(a-b-c);
  if(L<0)o='<p class="big">'+(E?'Te faltan '+money(-L)+' al mes.':'You\'re short '+money(-L)+' a month.')+'</p><p>'+(E?'Haz esto, en este orden:':'Do this, in this order:')+'</p><ol><li>'+(E?'Paga primero la casa, la luz, la comida y el transporte al trabajo.':'Pay for home, lights, food and getting to work first.')+'</li>'+(c>0?'<li>'+(E?'Llama a la tarjeta o al banco antes de la fecha de pago y pregunta por un programa de dificultad económica.':'Call the card or loan company before the due date and ask about a hardship program.')+'</li>':'')+'<li>'+(E?'Llama al 211 para ayuda local con las cuentas':'Call 211 for local help with bills')+(c>0?(E?', y a un consejero de crédito sin fines de lucro en <a href="https://www.nfcc.org/financial-counseling/">nfcc.org</a>':', and a nonprofit credit counselor at <a href="https://www.nfcc.org/financial-counseling/">nfcc.org</a>'):'')+'.</li></ol><p>'+(E?'No nos compres nada este mes.':'Don\'t buy anything from us this month.')+'</p>';
  else if(L===0)o='<p class="big">'+(E?'Todo está cubierto, justo.':'Everything is covered, just barely.')+'</p><p>'+(E?'Escoge una cuenta y busca cómo bajarla esta semana.':'Pick one bill and get it lowered this week.')+'</p>';
  else{o='<p class="big">'+(E?'Te quedan '+money(L)+' al mes para trabajar.':'You have '+money(L)+' a month to work with.')+'</p><p>'+'';
   if(c>0)o+=(E?'Paga todos los mínimos a tiempo. Manda lo extra a la deuda con la tasa más alta hasta terminarla.':'Pay every minimum on time. Send the extra to the debt with the highest rate until it\'s gone.');
   else if(b>0){var m=Math.ceil(b/L);o+=(E?'Junta un mes de gastos, '+money(b)+'. Guardando todo lo que te queda, te toma '+(m===1?'1 mes':m+' meses')+'.':'Save up one month of costs, '+money(b)+'. If all of it goes to savings, that takes '+(m===1?'1 month':m+' months')+'.')}
   else o+=(E?'Aparta una parte cada día de pago.':'Set some aside every payday.');
   o+='</p>'}}
 $('out').innerHTML=o}
['m1','m2','m3'].forEach(function(i){$(i).addEventListener('input',show)});show();
var M={mail:'Check your email address so I can answer you.',err:"Couldn't send. Please try again in a minute, or email nick@cuccioandco.com.",lim:'We already got several notes from you today. Email nick@cuccioandco.com.',sending:'Sending…'};
function t(k){return es()?ES[k]:M[k]}
var f=$('mpf'),go=$('mgo'),er=$('merr');
new MutationObserver(function(){show();er.textContent=''}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
f.addEventListener('submit',function(ev){ev.preventDefault();var g=function(i){return $(i).value.trim()},m=g('me');
 if(!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(m)){er.textContent=t('mail');$('me').focus();return}
 er.textContent='';var lbl=go.innerHTML,lang=es()?'es':'en';go.disabled=true;go.textContent=t('sending');
 fetch('https://ovel.cuccio-nicholas.workers.dev/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({task:'feedback',rating:0,kind:'general',message:'[Money Plan] ['+g('mt')+'] '+g('mq'),page:location.pathname,lang:lang,name:g('mn'),email:m,website:g('mw'),contact_ok:true,quote_ok:false})})
 .then(function(r){if(r.status===429)throw 'limit';if(!r.ok)throw 'err';f.hidden=true;var d=$('mdone');d.hidden=false;d.focus({preventScroll:true});d.scrollIntoView({block:'center'});
  try{window.gtag&&gtag('event','money_plan_request',{lang:lang})}catch(x){}})
 .catch(function(k){go.disabled=false;go.innerHTML=lbl;er.textContent=k==='limit'?t('lim'):t('err')})});
})();</script>
</body>
</html>
"""

foot = re.sub(r"const ES=\{.*?\};\n", lambda m: "const ES=" + json.dumps(ES, ensure_ascii=False) + ";\n", foot, count=1, flags=re.S)
open(R + SLUG + ".html", "w", encoding="utf-8").write(head + main + foot + JS)
print("built", SLUG)
