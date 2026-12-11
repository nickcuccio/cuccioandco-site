"""Answer pages: one page per money question people search ("how much house can I afford on $70k"), EN + ES.
Each page: the answer in the first lines (baked in, so Google can read it), a table of cases, a live calculator
(/answer-calc.js, same math as here), a short sourced explainer, links to the full calculator, the planner,
the templates and the Weekly Money Brief (nl.js puts the box under .calc).
Re-run after editing: python3 scripts/build_answer_pages.py  (also updates sitemap.xml and search-index.json)
Rates: update RATE / CARD_APR (and their dates) when Freddie Mac or the Fed publish new numbers."""
import html, json, os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
BASE = "https://cuccioandco.com/"
TODAY = "2026-12-08"
RATE, RATE_SRC = 7.21, ("Freddie Mac Primary Mortgage Market Survey, Dec. 3, 2026", "https://www.freddiemac.com/pmms")
RATE_SRC_ES = "Encuesta de tasas hipotecarias de Freddie Mac, 3 de diciembre de 2026"
CARD_APR, CARD_SRC = 22.36, ("Federal Reserve G.19, Q3 2026 (cards charged interest)", "https://www.federalreserve.gov/releases/g19/current/default.htm")
CARD_SRC_ES = "Reserva Federal G.19, 3er trimestre de 2026 (tarjetas que cobran interés)"
DTI_SRC = ("CFPB: What is a debt-to-income ratio?", "https://www.consumerfinance.gov/ask-cfpb/what-is-a-debt-to-income-ratio-en-1791/")
DTI_SRC_ES = "CFPB: ¿Qué es la relación deuda-ingresos? (en inglés)"
SEC_SRC = ("Investor.gov compound interest calculator (U.S. SEC)", "https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator")
SEC_SRC_ES = "Calculadora de interés compuesto de Investor.gov (SEC de EE. UU., en inglés)"


def u(v):
    return "$" + format(round(v), ",")


def ua(v):
    return "$" + format(round(v, -3), ",.0f")


def pf(rate, n):
    r = rate / 1200
    return 1 / n if r == 0 else r / (1 - (1 + r) ** -n)


def afford(inc, debt=300, down=10, rate=RATE, tax=1.0, ins=125):
    h = max(0, min(0.28 * inc / 12, 0.36 * inc / 12 - debt))
    d, t = down / 100, tax / 100
    pmi = 0.005 if d < 0.2 else 0
    P = max(0, (h - ins) / ((1 - d) * (pf(rate, 360) + pmi / 12) + t / 12))
    return P, h


def payoff(b, apr, p):
    r = apr / 1200
    if p <= b * r + 0.005:
        return None
    n = i = 0
    while b > 0.005 and n < 1200:
        x = b * r; i += x; b = b + x - p; n += 1
    return n, i


def span(n, es):
    y, m = divmod(n, 12)
    Y, M = (("año", "años"), ("mes", "meses")) if es else (("year", "years"), ("month", "months"))
    o = []
    if y: o.append("%d %s" % (y, Y[y > 1]))
    if m or not y: o.append("%d %s" % (m, M[m != 1]))
    return " ".join(o)


def fv(start, monthly, rate, years):
    r, n = rate / 1200, round(years * 12)
    if r == 0: return start + monthly * n
    g = (1 + r) ** n
    return start * g + monthly * (g - 1) / r


def need(goal, years, rate, start=0):
    n, r = round(years * 12), rate / 1200
    left = goal - start * (1 + r) ** n
    return left / n if r == 0 else left * r / ((1 + r) ** n - 1)


def inp(id_, label, val, step):
    return ('<label><span>%s</span><input id="%s" type="number" min="0" step="%s" value="%s" inputmode="decimal"></label>'
            % (label, id_, step, val))


def table(head, rows):
    h = "".join("<th>%s</th>" % x for x in head)
    b = "".join("<tr>" + "".join("<td>%s</td>" % x for x in r) + "</tr>" for r in rows)
    return '<table class="cases"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (h, b)


# ---------- pages ----------
P = []


def page(**kw):
    P.append(kw)


# House affordability
for inc in (70000, 100000, 50000, 120000):
    k = inc // 1000
    price, h = afford(inc)
    rows_en, rows_es = [], []
    for down in (5, 10, 20):
        pr, _ = afford(inc, down=down)
        rows_en.append(["%d%% down" % down, ua(pr), ua(pr * down / 100)])
        rows_es.append(["%d%% de enganche" % down, ua(pr), ua(pr * down / 100)])
    for r in (6.0, 8.0):
        pr, _ = afford(inc, rate=r)
        rows_en.append(["10%% down, %.0f%% rate" % r, ua(pr), ua(pr * .1)])
        rows_es.append(["10%% de enganche, tasa de %.0f%%" % r, ua(pr), ua(pr * .1)])
    inputs = lambda es: "".join([
        inp("inc", "Ingreso anual del hogar ($)" if es else "Yearly household income ($)", inc, 1000),
        inp("debt", "Otras deudas al mes ($)" if es else "Other debt payments a month ($)", 300, 25),
        inp("down", "Enganche (%)" if es else "Down payment (%)", 10, 1),
        inp("rate", "Tasa a 30 años (%)" if es else "30-year rate (%)", RATE, 0.05),
        inp("tax", "Impuesto a la propiedad (% al año)" if es else "Property tax (% a year)", 1, 0.1),
        inp("ins", "Seguro de casa al mes ($)" if es else "Home insurance a month ($)", 125, 5)])
    page(kind="afford", nl="mortgage", full=("mortgage-calculator", "es/calculadora-de-hipoteca"), embed="mortgage",
         en_slug="how-much-house-can-i-afford-on-%dk" % k, es_slug="cuanta-casa-puedo-comprar-ganando-%d-mil" % k,
         en=dict(
             title="How Much House Can I Afford on $%dK a Year? (2027) | Cuccio &amp; Co." % k,
             desc="On $%s a year, about %s at today's %.2f%% rate with 10%% down and $300 in other debts. See 5%%, 10%% and 20%% down, and run your own numbers." % (format(inc, ","), ua(price), RATE),
             h1="How Much House Can I Afford on $%dK?" % k,
             ans="About <b>%s</b>. That keeps the full house payment near <b>%s a month</b>, 28%% of $%s a year, with 10%% down, $300 a month in other debts and a %.2f%% 30-year rate." % (ua(price), u(h), format(inc, ","), RATE),
             th=["Case", "House price", "Down payment"], rows=rows_en, inputs=inputs(False),
             how=[("How we got this", "Lenders often check two numbers: the house payment (loan, property tax, insurance, mortgage insurance) at no more than about 28% of gross income, and all debt payments at no more than about 36%. We use whichever is lower, then work back to a price. Tax is 1% of the price a year, insurance $125 a month, and mortgage insurance 0.5% of the loan a year when you put less than 20% down."),
                  ("What moves the number most", "The rate and your other debts. Each point of rate changes the price by tens of thousands. Once car, card and student loan payments pass about 8% of your income, every extra $100 a month of them takes about $13,000 off the price. Lenders can approve more than this; this is the payment most budgets can carry.")],
             src=[("%s: %.2f%% average 30-year rate" % (RATE_SRC[0], RATE), RATE_SRC[1]), DTI_SRC]),
         es=dict(
             title="¿Cuánta Casa Puedo Comprar Ganando $%d Mil al Año? (2027) | Cuccio &amp; Co." % k,
             desc="Con $%s al año, unos %s a la tasa de hoy de %.2f%% con 10%% de enganche y $300 en otras deudas. Vea 5%%, 10%% y 20%% de enganche y haga sus propias cuentas." % (format(inc, ","), ua(price), RATE),
             h1="¿Cuánta Casa Puedo Comprar Ganando $%d Mil?" % k,
             ans="Unos <b>%s</b>. Así el pago completo de la casa queda cerca de <b>%s al mes</b>, el 28%% de $%s al año, con 10%% de enganche, $300 al mes en otras deudas y una tasa a 30 años de %.2f%%." % (ua(price), u(h), format(inc, ","), RATE),
             th=["Caso", "Precio de la casa", "Enganche"], rows=rows_es, inputs=inputs(True),
             how=[("Cómo lo calculamos", "Los prestamistas suelen revisar dos números: el pago de la casa (préstamo, impuesto a la propiedad, seguro y seguro hipotecario) en no más de un 28% del ingreso bruto, y todas las deudas en no más de un 36%. Usamos el menor y de ahí sacamos el precio. El impuesto es 1% del precio al año, el seguro $125 al mes y el seguro hipotecario 0.5% del préstamo al año si el enganche es menor al 20%."),
                  ("Lo que más cambia el número", "La tasa y sus otras deudas. Cada punto de tasa cambia el precio en decenas de miles. Cuando los pagos de auto, tarjetas y préstamos estudiantiles pasan de un 8% de su ingreso, cada $100 más al mes le quita unos $13,000 al precio. Un banco puede aprobar más; este es el pago que aguanta la mayoría de los presupuestos.")],
             src=[("%s: tasa promedio a 30 años de %.2f%%" % (RATE_SRC_ES, RATE), RATE_SRC[1]), (DTI_SRC_ES, DTI_SRC[1])]))

# Credit card payoff
for bal, pays, main_pay in ((10000, (250, 300, 400, 500), 300), (5000, (125, 150, 200, 300), 200), (20000, (450, 500, 600, 800), 500), (3000, (75, 100, 150, 200), 100)):
    k = bal // 1000

    n0, i0 = payoff(bal, CARD_APR, main_pay)
    rows_en, rows_es = [], []
    for p in pays:
        n, i = payoff(bal, CARD_APR, p)
        rows_en.append([u(p) + " a month", span(n, False), u(i)])
        rows_es.append([u(p) + " al mes", span(n, True), u(i)])
    interest_mo = bal * CARD_APR / 1200
    inputs = lambda es, bal=bal, p=main_pay: "".join([
        inp("bal", "Saldo ($)" if es else "Balance ($)", bal, 100),
        inp("apr", "Tasa (APR %)" if es else "Interest rate (APR %)", CARD_APR, 0.1),
        inp("pay", "Pago al mes ($)" if es else "Monthly payment ($)", p, 10)])
    page(kind="payoff", nl="debt", full=("debt-payoff-calculator", "es/calculadora-para-pagar-deudas"), embed="debt-payoff",
         en_slug="how-long-to-pay-off-%d-credit-card" % bal, es_slug="cuanto-tiempo-para-pagar-%d-de-tarjeta" % bal,
         en=dict(
             title="How Long to Pay Off $%s in Credit Card Debt? | Cuccio &amp; Co." % format(bal, ","),
             desc="At %.2f%% APR, paying %s a month clears $%s in %s with %s in interest. See $%d to $%d a month side by side." % (CARD_APR, u(main_pay), format(bal, ","), span(n0, False), u(i0), pays[0], pays[-1]),
             h1="How Long Does It Take to Pay Off $%s on a Credit Card?" % format(bal, ","),
             ans="At <b>%s a month</b>, about <b>%s</b>, and you pay <b>%s in interest</b>. That uses a %.2f%% rate, the average on cards that charge interest, and no new charges." % (u(main_pay), span(n0, False), u(i0), CARD_APR),
             th=["Payment", "Paid off in", "Total interest"], rows=rows_en, inputs=inputs(False),
             how=[("Why the payment matters so much", "At %.2f%%, $%s builds about %s of interest in the first month. Everything you pay above that cuts the balance, so a small raise in the payment shortens the payoff a lot. Paying only what the interest costs keeps the balance where it is." % (CARD_APR, format(bal, ","), u(interest_mo))),
                  ("Ways to get there faster", "Put any extra on the card with the highest rate first. A 0% balance transfer can help if the fee is lower than the interest you would pay and the balance is gone before the promo ends. Stop new charges on the card while you pay it down.")],
             src=[("%s: %.2f%%" % (CARD_SRC[0], CARD_APR), CARD_SRC[1])]),
         es=dict(
             title="¿Cuánto Tiempo para Pagar $%s de Tarjeta de Crédito? | Cuccio &amp; Co." % format(bal, ","),
             desc="Con %.2f%% de interés, pagando %s al mes termina $%s en %s con %s de interés. Vea de $%d a $%d al mes lado a lado." % (CARD_APR, u(main_pay), format(bal, ","), span(n0, True), u(i0), pays[0], pays[-1]),
             h1="¿Cuánto Tiempo Toma Pagar $%s de Tarjeta de Crédito?" % format(bal, ","),
             ans="Con <b>%s al mes</b>, unos <b>%s</b>, y paga <b>%s de interés</b>. Usamos una tasa de %.2f%%, el promedio en tarjetas que cobran interés, y nada de cargos nuevos." % (u(main_pay), span(n0, True), u(i0), CARD_APR),
             th=["Pago", "Pagada en", "Interés total"], rows=rows_es, inputs=inputs(True),
             how=[("Por qué el pago importa tanto", "Con %.2f%%, $%s genera unos %s de interés el primer mes. Todo lo que pague por encima de eso baja el saldo, así que subir un poco el pago acorta mucho el plazo. Si solo paga el interés, el saldo no baja." % (CARD_APR, format(bal, ","), u(interest_mo))),
                  ("Cómo terminar antes", "Ponga el dinero extra primero en la tarjeta con la tasa más alta. Una transferencia de saldo al 0% puede ayudar si la comisión es menor que el interés y termina de pagar antes de que acabe la promoción. No haga cargos nuevos mientras la paga.")],
             src=[("%s: %.2f%%" % (CARD_SRC_ES, CARD_APR), CARD_SRC[1])]))

# Mortgage payment
for loan in (300000, 400000, 200000, 500000):
    k = loan // 1000
    pi = loan * pf(RATE, 360)
    rows_en, rows_es = [], []
    for r in (6.0, 6.5, RATE, 7.5, 8.0):
        p30, p15 = loan * pf(r, 360), loan * pf(r, 180)
        lab = "%.2f%%" % r + (" (today)" if r == RATE else "")
        lab_es = "%.2f%%" % r + (" (hoy)" if r == RATE else "")
        rows_en.append([lab, u(p30), u(p15)])
        rows_es.append([lab_es, u(p30), u(p15)])
    tot = pi * 360 - loan
    inputs = lambda es, loan=loan: "".join([
        inp("loan", "Monto del préstamo ($)" if es else "Loan amount ($)", loan, 1000),
        inp("rate", "Tasa (%)" if es else "Interest rate (%)", RATE, 0.05),
        inp("yrs", "Plazo (años)" if es else "Term (years)", 30, 5),
        inp("tax", "Impuesto a la propiedad al año ($)" if es else "Property tax a year ($)", round(loan * 0.011, -2), 100),
        inp("ins", "Seguro de casa al mes ($)" if es else "Home insurance a month ($)", 125, 5)])
    page(kind="mpay", nl="mortgage", full=("mortgage-calculator", "es/calculadora-de-hipoteca"), embed="mortgage",
         en_slug="%dk-mortgage-payment" % k, es_slug="pago-mensual-hipoteca-de-%d-mil" % k,
         en=dict(
             title="$%dK Mortgage Payment: %s a Month at %.2f%% | Cuccio &amp; Co." % (k, u(pi), RATE),
             desc="A $%s, 30-year mortgage at %.2f%% is %s a month before tax and insurance. See 6%% to 8%%, and 15 vs. 30 years." % (format(loan, ","), RATE, u(pi)),
             h1="What Is the Monthly Payment on a $%dK Mortgage?" % k,
             ans="<b>%s a month</b> for principal and interest on a 30-year loan at %.2f%%, the latest weekly average. Over 30 years that is <b>%s in interest</b>. Property tax and insurance come on top." % (u(pi), RATE, u(tot)),
             th=["Rate", "30-year payment", "15-year payment"], rows=rows_en, inputs=inputs(False),
             how=[("What else goes in the payment", "Most lenders collect property tax and home insurance with the loan payment. Put less than 20% down and mortgage insurance is added too, usually until you reach 20% equity. HOA dues are paid on their own."),
                  ("15 or 30 years", "A 15-year loan costs more each month but usually comes with a lower rate and less than half the total interest. A 30-year loan keeps the payment low, and you can still pay extra when you want to.")],
             src=[("%s: %.2f%% average 30-year rate" % (RATE_SRC[0], RATE), RATE_SRC[1])]),
         es=dict(
             title="Pago Mensual de una Hipoteca de $%d Mil a la Tasa de Hoy | Cuccio &amp; Co." % k,
             desc="Una hipoteca de $%s a 30 años al %.2f%% es %s al mes antes de impuestos y seguro. Vea del 6%% al 8%% y 15 contra 30 años." % (format(loan, ","), RATE, u(pi)),
             h1="¿Cuál Es el Pago Mensual de una Hipoteca de $%d Mil?" % k,
             ans="<b>%s al mes</b> de capital e interés en un préstamo a 30 años al %.2f%%, el promedio semanal más reciente. En 30 años son <b>%s de interés</b>. El impuesto a la propiedad y el seguro van aparte." % (u(pi), RATE, u(tot)),
             th=["Tasa", "Pago a 30 años", "Pago a 15 años"], rows=rows_es, inputs=inputs(True),
             how=[("Qué más entra en el pago", "La mayoría de los prestamistas cobra el impuesto a la propiedad y el seguro de casa junto con el pago. Con menos de 20% de enganche se suma el seguro hipotecario, por lo general hasta llegar a 20% de capital. Las cuotas de HOA se pagan aparte."),
                  ("¿15 o 30 años?", "Un préstamo a 15 años cuesta más al mes, pero suele tener una tasa más baja y menos de la mitad del interés total. Uno a 30 años deja el pago más bajo, y aun así puede pagar de más cuando quiera.")],
             src=[("%s: tasa promedio a 30 años de %.2f%%" % (RATE_SRC_ES, RATE), RATE_SRC[1])]))

def grow_page(amt, yrs, add):
    A, ka = format(amt, ","), (format(amt // 1000) + "k")
    rows_en, rows_es = [], []
    for r in (2, 4, 7, 10):
        rows_en.append(["%d%% a year" % r, u(fv(amt, 0, r, yrs)), u(fv(amt, add, r, yrs))])
        rows_es.append(["%d%% al año" % r, u(fv(amt, 0, r, yrs)), u(fv(amt, add, r, yrs))])
    g7, g4, ga = fv(amt, 0, 7, yrs), fv(amt, 0, 4, yrs), fv(amt, add, 7, yrs)
    x = g7 / amt
    inputs = lambda es: "".join([
        inp("start", "Cantidad inicial ($)" if es else "Starting amount ($)", amt, 500),
        inp("monthly", "Aporte al mes ($)" if es else "Added each month ($)", 0, 25),
        inp("rate", "Crecimiento al año (%)" if es else "Yearly growth (%)", 7, 0.5),
        inp("yrs", "Años" if es else "Years", yrs, 1)])
    page(kind="grow", nl="grow", full=("compound-interest-calculator", "es/calculadora-de-interes-compuesto"), embed="compound-interest",
         en_slug="how-much-will-%d-grow-in-%d-years" % (amt, yrs), es_slug="cuanto-crecen-%d-en-%d-anos" % (amt, yrs),
         en=dict(
             title="How Much Will $%s Grow in %d Years? | Cuccio &amp; Co." % (A, yrs),
             desc="$%s left alone for %d years: %s at 4%%, %s at 7%%, %s at 10%% a year. Add $%d a month and see the difference." % (A, yrs, u(g4), u(g7), u(fv(amt, 0, 10, yrs)), add),
             h1="How Much Will $%s Grow in %d Years?" % (A, yrs),
             ans="At 7%% a year it becomes about <b>%s</b>, %.1f times what you started with. At 4%%, about <b>%s</b>. Add $%d a month at 7%% and it reaches <b>%s</b>." % (u(g7), x, u(g4), add, u(ga)),
             th=["Growth rate", "$%s alone" % A, "Plus $%d a month" % add], rows=rows_en, inputs=inputs(False),
             how=[("The math", "Growth is compounded monthly: each month earns on the month before it. A quick check is the Rule of 72: divide 72 by the rate to see about how many years it takes to double. At 7%, about 10 years."),
                  ("About the rates", "These rates are examples, not a promise. Savings accounts and CDs pay a set rate; stocks go up and down and can lose money in any year. Inflation also shrinks what the final amount buys.")],
             src=[SEC_SRC]),
         es=dict(
             title="¿Cuánto Crecen $%s en %d Años? | Cuccio &amp; Co." % (A, yrs),
             desc="$%s por %d años sin tocarlos: %s al 4%%, %s al 7%%, %s al 10%% al año. Sume $%d al mes y vea la diferencia." % (A, yrs, u(g4), u(g7), u(fv(amt, 0, 10, yrs)), add),
             h1="¿Cuánto Crecen $%s en %d Años?" % (A, yrs),
             ans="Al 7%% al año llegan a unos <b>%s</b>, %.1f veces lo que puso. Al 4%%, unos <b>%s</b>. Con $%d más al mes al 7%% llegan a <b>%s</b>." % (u(g7), x, u(g4), add, u(ga)),
             th=["Crecimiento", "Solo $%s" % A, "Más $%d al mes" % add], rows=rows_es, inputs=inputs(True),
             how=[("Las cuentas", "El crecimiento se compone cada mes: cada mes gana sobre el anterior. Una prueba rápida es la Regla del 72: divida 72 entre la tasa para ver en cuántos años se duplica. Al 7%, unos 10 años."),
                  ("Sobre las tasas", "Estas tasas son ejemplos, no una promesa. Las cuentas de ahorro y los CD pagan una tasa fija; las acciones suben y bajan y pueden perder dinero en cualquier año. La inflación también reduce lo que compra el monto final.")],
             src=[(SEC_SRC_ES, SEC_SRC[1])]))


def save_page(goal, en_slug, es_slug, en_name, es_name):
    rows_en, rows_es = [], []
    for y in (20, 30, 40):
        rows_en.append(["%d years" % y, u(need(goal, y, 4)), u(need(goal, y, 7)), u(need(goal, y, 10))])
        rows_es.append(["%d años" % y, u(need(goal, y, 4)), u(need(goal, y, 7)), u(need(goal, y, 10))])
    m30 = need(goal, 30, 7)
    inputs = lambda es: "".join([
        inp("goal", "Meta ($)" if es else "Goal ($)", goal, 10000),
        inp("yrs", "Años" if es else "Years", 30, 1),
        inp("rate", "Crecimiento al año (%)" if es else "Yearly growth (%)", 7, 0.5),
        inp("start", "Lo que ya tiene ($)" if es else "Saved already ($)", 0, 500)])
    page(kind="save", nl="grow", full=("compound-interest-calculator", "es/calculadora-de-interes-compuesto"), embed="compound-interest",
         en_slug=en_slug, es_slug=es_slug,
         en=dict(
             title="How Much to Save a Month to Reach %s | Cuccio &amp; Co." % en_name,
             desc="To reach %s in 30 years at 7%% a year, save about %s a month. See 20, 30 and 40 years at 4%%, 7%% and 10%%." % (en_name, u(m30)),
             h1="How Much Do You Need to Save a Month to Reach %s?" % en_name,
             ans="About <b>%s a month</b> for 30 years at 7%% a year. Start 10 years earlier and it drops to <b>%s</b>; wait 10 years and it rises to <b>%s</b>." % (u(m30), u(need(goal, 40, 7)), u(need(goal, 20, 7))),
             th=["Time", "At 4%", "At 7%", "At 10%"], rows=rows_en, inputs=inputs(False),
             how=[("Time does the heavy lifting", "At 7%% for 30 years you put in about %s and growth adds the rest. That is why the monthly amount almost triples when you give it 20 years instead of 30." % u(m30 * 360)),
                  ("About the rates", "These rates are examples, not a promise. Stocks go up and down; savings accounts pay less but don't drop. Money 30 years from now will also buy less than today because of inflation.")],
             src=[SEC_SRC]),
         es=dict(
             title="Cuánto Ahorrar al Mes para Llegar a %s | Cuccio &amp; Co." % es_name,
             desc="Para llegar a %s en 30 años al 7%% al año, ahorre unos %s al mes. Vea 20, 30 y 40 años al 4%%, 7%% y 10%%." % (es_name, u(m30)),
             h1="¿Cuánto Hay que Ahorrar al Mes para Llegar a %s?" % es_name,
             ans="Unos <b>%s al mes</b> por 30 años al 7%% al año. Si empieza 10 años antes baja a <b>%s</b>; si espera 10 años sube a <b>%s</b>." % (u(m30), u(need(goal, 40, 7)), u(need(goal, 20, 7))),
             th=["Tiempo", "Al 4%", "Al 7%", "Al 10%"], rows=rows_es, inputs=inputs(True),
             how=[("El tiempo hace el trabajo pesado", "Al 7%% por 30 años usted pone unos %s y el crecimiento pone el resto. Por eso el monto al mes casi se triplica si le da 20 años en vez de 30." % u(m30 * 360)),
                  ("Sobre las tasas", "Estas tasas son ejemplos, no una promesa. Las acciones suben y bajan; las cuentas de ahorro pagan menos pero no bajan. El dinero dentro de 30 años también comprará menos que hoy por la inflación.")],
             src=[(SEC_SRC_ES, SEC_SRC[1])]))


grow_page(10000, 10, 100)
save_page(1000000, "how-much-to-save-a-month-to-reach-1-million", "cuanto-ahorrar-al-mes-para-1-millon", "$1 Million", "$1 Millón")
grow_page(100000, 20, 500)
save_page(500000, "how-much-to-save-a-month-to-reach-500k", "cuanto-ahorrar-al-mes-para-500-mil", "$500,000", "$500,000")


# ---------- page shell ----------
SHELL = open(R + "debt-payoff-calculator.html", encoding="utf-8").read()
HEAD_CSS = re.search(r"<style>.*?</style>\n<style id=\"bankhdr\">.*?</style>", SHELL, re.S).group(0)
FOOT = re.search(r"<footer>.*?</footer>", SHELL, re.S).group(0)
CFAB = re.search(r'<div id="cfab">.*?</script>\n', SHELL[SHELL.find("</footer>"):], re.S).group(0)

CSS = """<style>
.calc{border:1px solid var(--rule);border-radius:16px;padding:20px 22px;margin:22px 0}
.calc label{display:block;margin:10px 0 2px;font-weight:600;font-size:16px}
.calc input{width:100%;font:inherit;padding:9px 12px;border:1.5px solid var(--rule);border-radius:10px;background:var(--bg);color:var(--ink)}
.calc .two{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}
.res{background:var(--green2);border-radius:14px;padding:18px 20px;margin-top:18px}
.res b{font-size:36px;color:var(--green);display:block;line-height:1.15}.res small{display:block;font-size:15px;color:var(--soft);font-weight:600;margin-top:4px}
.ans{font-size:20px;border-left:4px solid var(--green);padding:4px 0 4px 16px;margin:18px 0}
.cases{width:100%;border-collapse:collapse;font-size:16px;margin:10px 0}.cases th{text-align:left;font-size:13px;color:var(--soft);font-weight:700;padding:6px 8px 6px 0}.cases td{padding:8px 8px 8px 0;border-top:1px solid var(--rule)}.cases td+td,.cases th+th{text-align:right}
.src{font-size:14px;color:var(--soft);padding:0}.src li{list-style:none;margin:8px 0}
.rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;margin:12px 0}.rel a{border:1px solid var(--rule);border-radius:12px;padding:12px 14px;text-decoration:none;font-weight:600}
@media(max-width:520px){.calc .two{grid-template-columns:1fr}.cases{font-size:15px}}
</style>"""

L = {
    False: dict(nav=('<a href="/templates">Templates</a> &nbsp; <a href="/tools">Tools</a> &nbsp; <a href="/learn">Learn</a>'),
                lang="ES", util="Questions about a template? Ask our assistant, any time.",
                try_="Try your own numbers", src="Sources", rel="More money questions", full="Open the full %s",
                fulln={"mortgage-calculator": "mortgage calculator", "debt-payoff-calculator": "debt payoff calculator", "compound-interest-calculator": "compound interest calculator"},
                embed="Add this calculator to your site", note="Estimates for learning, not financial advice. Check your own numbers with your lender or a licensed professional before you decide.",
                cta1="<b>Plan 2027 month by month</b>", cta2="See which month your money runs short with our cash-flow planner, or get our Excel money templates in English and Spanish.",
                cta3='<a class="btn" href="/#planner">Open the Planner</a> <a href="/templates" style="margin-left:10px">See the templates</a>', updated="Updated", ask="Question"),
    True: dict(nav=('<a href="/es/plantillas">Plantillas</a> &nbsp; <a href="/es/herramientas">Herramientas</a> &nbsp; <a href="/learn?lang=es">Aprenda</a>'),
               lang="EN", util="¿Preguntas sobre una plantilla? Pregunte a nuestro asistente, a cualquier hora.",
               try_="Haga sus propias cuentas", src="Fuentes", rel="Más preguntas de dinero", full="Abra la %s completa",
               fulln={"mortgage-calculator": "calculadora de hipoteca", "debt-payoff-calculator": "calculadora para pagar deudas", "compound-interest-calculator": "calculadora de interés compuesto"},
               embed="Ponga esta calculadora en su sitio", note="Cálculos para aprender, no asesoría financiera. Revise sus números con su prestamista o un profesional con licencia antes de decidir.",
               cta1="<b>Planee 2027 mes por mes</b>", cta2="Vea en qué mes le falta dinero con nuestro planificador de flujo de caja, o consiga nuestras plantillas de Excel en español e inglés.",
               cta3='<a class="btn" href="/?lang=es#planner">Abrir el Planificador</a> <a href="/es/plantillas" style="margin-left:10px">Ver las plantillas</a>', updated="Actualizado", ask="Pregunta"),
}


def render(p, es):
    c, l = p["es" if es else "en"], L[es]
    url = BASE + ("es/" + p["es_slug"] if es else p["en_slug"])
    en_url, es_url = BASE + p["en_slug"], BASE + "es/" + p["es_slug"]
    other = "/" + p["en_slug"] if not es else "/es/" + p["es_slug"]
    swap = ("/" + p["en_slug"]) if es else ("/es/" + p["es_slug"])
    full_slug = p["full"][1 if es else 0]
    ans_txt = re.sub("<[^>]+>", "", c["ans"])
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "es" if es else "en",
           "mainEntity": [{"@type": "Question", "name": html.unescape(c["h1"]), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(ans_txt)}}]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Cuccio & Co.", "item": BASE},
              {"@type": "ListItem", "position": 2, "name": "Herramientas" if es else "Tools", "item": BASE + ("es/herramientas" if es else "tools")},
              {"@type": "ListItem", "position": 3, "name": html.unescape(c["h1"]), "item": url}]}]
    rel = ([q for q in P if q is not p and q['kind'] == p['kind']] + [q for q in P if q['kind'] != p['kind']])[:8]
    rel_html = "".join('<a href="%s">%s</a>' % (("/es/" + q["es_slug"]) if es else ("/" + q["en_slug"]), q["es" if es else "en"]["h1"]) for q in rel)
    t = c["title"]
    og = ('<meta property="og:type" content="article"><meta property="og:site_name" content="Cuccio &amp; Co."><meta property="og:title" content="%s">'
          '<meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="https://cuccioandco.com/img/share/default.jpg">'
          '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
          '<meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="https://cuccioandco.com/img/share/default.jpg">'
          % (t, html.escape(c["desc"]), url, t, html.escape(c["desc"])))
    if es: og += '<meta property="og:locale" content="es_US">'
    foot = FOOT
    if es:
        foot = foot.replace("doing business as Cuccio &amp; Co.", "que opera como Cuccio &amp; Co.").replace(
            '<a href="/accessibility">Accessibility</a>', '<a href="/accessibility?lang=es">Accesibilidad</a>').replace(
            "Support Cuccio &amp; Co. ♥", "Apoye a Cuccio &amp; Co. ♥")
    lang_js = ("<script>document.getElementById('lang').addEventListener('click',function(e){try{localStorage.setItem('lang','%s')}catch(x){}});</script>"
               % ("en" if es else "es"))
    how = "".join("<h2>%s</h2><p>%s</p>" % h for h in c["how"])
    src = "".join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (s[1], s[0]) for s in c["src"])
    return f"""<!DOCTYPE html>
<html lang="{'es' if es else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{html.escape(c['desc'])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="/img/favicon-192.png"><link rel="icon" type="image/png" sizes="96x96" href="/img/favicon-96.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;800&display=swap" rel="stylesheet">
{HEAD_CSS}
{og}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="es" href="{es_url}"><link rel="alternate" hreflang="x-default" href="{en_url}">
<script src="/consent.js?v=2" defer></script>
</head>
<body>
<div class="bankutil">{l['util']}</div><header><a href="/" style="display:inline-flex;align-items:center;gap:10px"><img src="/img/logo.png" alt="" width="30" height="30" style="border-radius:7px">Cuccio &amp; Co.</a><nav>{l['nav']}</nav><a id="lang" href="{swap}" hreflang="{'en' if es else 'es'}" style="margin-left:auto;border:1.5px solid #14623f;border-radius:999px;padding:2px 12px;font-size:14px;text-decoration:none">{l['lang']}</a></header>
<main>{CSS}
<h1>{c['h1']}</h1>
<p class="ans">{c['ans']}</p>
{table(c['th'], c['rows'])}
<p class="note" style="margin-top:6px">{l['updated']} {'8 de diciembre de 2026' if es else 'December 8, 2026'}.</p>
<h2>{l['try_']}</h2>
<div class="calc" data-k="{p['kind']}" data-nl="{p['nl']}">
<div class="two">{c['inputs']}</div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div>
</div>
<p><a href="/{full_slug}">{l['full'] % l['fulln'][p['full'][0]]}</a> · <a href="/embed#{p['embed']}">{l['embed']}</a></p>
{how}
<h2>{l['src']}</h2>
<ul class="src">{src}</ul>
<p class="note">{l['note']}</p>
<div class="box">
  <p>{l['cta1']}</p>
  <p>{l['cta2']}</p>
  {l['cta3']}
</div>
<h2>{l['rel']}</h2>
<div class="rel">{rel_html}</div>
</main>
{foot}
{CFAB}{lang_js}
<script src="/answer-calc.js?v=1" defer></script>
<script src="/a11y.js" defer></script><script src="/tap.js" defer></script><script src="/nl.js?v=2" defer></script>
<script src="/nav.js?v=20261207" defer></script>
</body>
</html>
"""


def qa_lists(ps):
    en = '<ul class="qa">' + "".join('<li><a href="/%s">%s</a></li>' % (q["en_slug"], q["en"]["h1"]) for q in ps) + "</ul>"
    es = '<ul class="qa">' + "".join('<li><a href="/es/%s">%s</a></li>' % (q["es_slug"], q["es"]["h1"]) for q in ps) + "</ul>"
    return en, es


def link_pages():
    """Quick Answers on /tools (keys qa0/qa1) and Common Questions on each full calculator (aq0/aq1). Re-run build_spanish_pages.py after."""
    targets = {"tools": P}
    for q in P:
        targets.setdefault(q["full"][0], []).append(q) if q["full"][0] != "tools" else None
    for slug, ps in targets.items():
        f = R + slug + ".html"
        s = open(f, encoding="utf-8").read()
        k0, k1 = ("qa0", "qa1") if slug == "tools" else ("aq0", "aq1")
        en, es = qa_lists(ps)
        if 'data-t="%s"' % k1 not in s:  # first time: add before the templates box
            i = s.index('<div class="box">')
            s = s[:i] + '<h2 data-t="%s">Common Questions</h2>\n<div data-t="%s"></div>\n<style>.qa{padding-left:20px}.qa li{margin:6px 0}</style>\n' % (k0, k1) + s[i:]
            s = s.replace("const ES={", 'const ES={"%s": "Preguntas Frecuentes", "%s": "", ' % (k0, k1), 1)
        s = re.sub(r'(<div data-t="%s">).*?(</div>)' % k1, lambda m: m.group(1) + en + m.group(2), s, count=1, flags=re.S)
        s = re.sub(r'"%s": "(?:[^"\\]|\\.)*"' % k1, lambda m: '"%s": %s' % (k1, json.dumps(es, ensure_ascii=False)), s, count=1)
        open(f, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    link_pages()
    for p in P:
        open(R + p["en_slug"] + ".html", "w", encoding="utf-8").write(render(p, False))
        open(R + "es/" + p["es_slug"] + ".html", "w", encoding="utf-8").write(render(p, True))
    # sitemap
    sm = open(R + "sitemap.xml", encoding="utf-8").read()
    add = ""
    for p in P:
        for loc in (BASE + p["en_slug"], BASE + "es/" + p["es_slug"]):
            if loc + "<" not in sm:
                add += "  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (loc, TODAY)
    open(R + "sitemap.xml", "w", encoding="utf-8").write(sm.replace("</urlset>", add + "</urlset>"))
    # site search
    si = json.load(open(R + "search-index.json", encoding="utf-8"))
    have = {e["u"] for e in si}
    for p in P:
        if "/" + p["en_slug"] in have: continue
        si.append({"u": "/" + p["en_slug"], "t": html.unescape(p["en"]["h1"]), "d": html.unescape(p["en"]["desc"]),
                   "te": html.unescape(p["es"]["h1"]), "de": html.unescape(p["es"]["desc"])})
    open(R + "search-index.json", "w", encoding="utf-8").write(json.dumps(si, ensure_ascii=False, separators=(",", ":")))
    print(len(P) * 2, "pages")
