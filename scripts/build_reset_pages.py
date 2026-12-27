"""2027 Money Reset hub (EN + ES): hub, 401(k)/IRA limits, tax brackets + estimator, goal planner.
Numbers from IRS news releases IR-2026-133 (Rev. Proc. 2026-35) and IR-2026-136. Re-run: python3 scripts/build_reset_pages.py
Uses the page shell from build_answer_pages.py. Updates sitemap.xml and search-index.json."""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_answer_pages as A

R, BASE, TODAY = A.R, A.BASE, "2026-12-08"
IRS_TAX = ("IRS: tax inflation adjustments for tax year 2027 (IR-2026-133, Rev. Proc. 2026-35)", "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2027-taxpayers-continue-to-benefit-from-the-working-families-tax-cuts")
IRS_RET = ("IRS: 401(k) limit increases to $25,500 for 2027 (IR-2026-136)", "https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500")
IRS_TAX_ES = "IRS: ajustes por inflación para el año tributario 2027 (IR-2026-133, en inglés)"
IRS_RET_ES = "IRS: el límite del 401(k) sube a $25,500 en 2027 (IR-2026-136, en inglés)"

SINGLE = [(0, 10), (12800, 12), (52025, 22), (109125, 24), (208325, 32), (264550, 35), (661375, 37)]
MFJ = [(0, 10), (25600, 12), (104050, 22), (218250, 24), (416650, 32), (529100, 35), (793650, 37)]
STD = {"single": 16600, "mfj": 33200, "hoh": 24925}


def tax(ti, br):
    t = 0
    for i, (lo, r) in enumerate(br):
        hi = br[i + 1][0] if i + 1 < len(br) else float("inf")
        if ti > lo: t += (min(ti, hi) - lo) * r / 100
    return t


u = A.u
PAGES = []


def tbl(head, rows):
    return A.table(head, rows)


def bracket_rows(es):
    rows = []
    for i in range(7):
        r = SINGLE[i][1]
        def rng(br):
            lo, hi = br[i][0], (br[i + 1][0] if i < 6 else None)
            if hi is None: return ("más de " if es else "over ") + u(lo)
            return (u(lo) + " – " + u(hi)) if lo else (("hasta " if es else "up to ") + u(hi))
        rows.append(["%d%%" % r, rng(SINGLE), rng(MFJ)])
    return rows


ex = 75000 - STD["single"]
ex_tax = tax(ex, SINGLE)

TAX_CALC = {False: """<div class="calc" data-nl="tax">
<div class="two"><label><span>Filing status</span><select id="fs"><option value="single">Single</option><option value="mfj">Married filing jointly</option></select></label>
<label><span>Yearly income before tax ($)</span><input id="inc" type="number" min="0" step="1000" value="75000" inputmode="decimal"></label>
<label><span>Deductions ($)</span><input id="ded" type="number" min="0" step="100" value="16600" inputmode="decimal"></label></div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div></div>""",
            True: """<div class="calc" data-nl="tax">
<div class="two"><label><span>Estado civil para declarar</span><select id="fs"><option value="single">Soltero</option><option value="mfj">Casados, declaración conjunta</option></select></label>
<label><span>Ingreso anual antes de impuestos ($)</span><input id="inc" type="number" min="0" step="1000" value="75000" inputmode="decimal"></label>
<label><span>Deducciones ($)</span><input id="ded" type="number" min="0" step="100" value="16600" inputmode="decimal"></label></div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div></div>"""}

TAX_JS = """<script>(function(){const B={single:%s,mfj:%s},S={single:16600,mfj:33200},es=document.documentElement.lang==='es',$=i=>document.getElementById(i),n=i=>Math.max(0,+$(i).value||0),u=v=>'$'+Math.round(isFinite(v)?v:0).toLocaleString('en-US');
let auto=true;$('ded').addEventListener('input',()=>auto=false);$('fs').addEventListener('change',()=>{if(auto)$('ded').value=S[$('fs').value]});
function run(){const br=B[$('fs').value],inc=n('inc'),ti=Math.max(0,inc-n('ded'));let t=0,m=10;br.forEach((b,i)=>{const hi=i+1<br.length?br[i+1][0]:Infinity;if(ti>b[0]){t+=(Math.min(ti,hi)-b[0])*b[1]/100;m=b[1]}});
$('out').textContent=u(t);$('sub').textContent=es?('Impuesto federal sobre la renta. Ingreso gravable '+u(ti)+', tramo de '+m+'%%, tasa efectiva '+(inc?(t/inc*100).toFixed(1):'0.0')+'%% de su ingreso.'):('Federal income tax. Taxable income '+u(ti)+', '+m+'%% bracket, '+(inc?(t/inc*100).toFixed(1):'0.0')+'%% of your income overall.')}
document.querySelectorAll('.calc input,.calc select').forEach(e=>{e.addEventListener('input',run);e.addEventListener('change',run)});run()})();</script>""" % (json.dumps(SINGLE), json.dumps(MFJ))

GOAL_CALC = {False: """<div class="calc" data-nl="budget">
<p style="margin:0 0 6px;font-weight:600">Your 2027 goals</p>
<div id="goals"></div>
<label><span>Take-home pay a month ($)</span><input id="pay" type="number" min="0" step="100" value="4500" inputmode="decimal"></label>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div></div>""",
             True: """<div class="calc" data-nl="budget">
<p style="margin:0 0 6px;font-weight:600">Sus metas para 2027</p>
<div id="goals"></div>
<label><span>Pago neto al mes ($)</span><input id="pay" type="number" min="0" step="100" value="4500" inputmode="decimal"></label>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div></div>"""}

GOAL_JS = """<script>(function(){const es=document.documentElement.lang==='es',$=i=>document.getElementById(i),u=v=>'$'+Math.round(isFinite(v)?Math.max(0,v):0).toLocaleString('en-US');
const G=es?[['Fondo de emergencia',3000,12],['Pagar la tarjeta',5000,12],['Viaje',1500,8]]:[['Emergency fund',3000,12],['Pay off the card',5000,12],['Trip',1500,8]];
const L=es?['Meta','Monto ($)','Meses']:['Goal','Amount ($)','Months'];
$('goals').innerHTML=G.map((g,i)=>'<div class="three"><label><span>'+L[0]+' '+(i+1)+'</span><input class="gn" type="text" value="'+g[0]+'"></label><label><span>'+L[1]+'</span><input class="ga" type="number" min="0" step="100" value="'+g[1]+'" inputmode="decimal"></label><label><span>'+L[2]+'</span><input class="gm" type="number" min="1" max="120" step="1" value="'+g[2]+'" inputmode="numeric"></label></div>').join('');
function run(){const a=[...document.querySelectorAll('.ga')],m=[...document.querySelectorAll('.gm')];let t=0;a.forEach((x,i)=>{const v=Math.max(0,+x.value||0),mm=Math.max(1,+m[i].value||1);t+=v/mm});
const pay=Math.max(0,+$('pay').value||0),p=pay?t/pay*100:0;$('out').textContent=u(t)+(es?' al mes':' a month');
$('sub').textContent=pay?(es?('Es el '+p.toFixed(0)+'%% de su pago neto. '+(p>20?'Más del 20%%: alargue un plazo o baje un monto.':'Cabe dentro del 20%% para ahorro de la regla 50/30/20.')):('That is '+p.toFixed(0)+'%% of your take-home pay. '+(p>20?'Over 20%%: stretch a deadline or trim a goal.':'It fits inside the 20%% savings share of the 50/30/20 rule.'))):''}
document.querySelectorAll('.calc input').forEach(e=>e.addEventListener('input',run));run()})();</script>"""

GOAL_JS = GOAL_JS.replace("%%", "%")

LIMIT_ROWS_EN = [["401(k), 403(b), 457, TSP", "$25,500", "$24,500"], ["Catch-up, age 50+", "$8,500", "$8,000"], ["Catch-up, ages 60–63", "$11,750", "$11,250"],
                 ["IRA (traditional + Roth)", "$7,500", "$7,500"], ["IRA catch-up, age 50+", "$1,100", "$1,100"], ["SIMPLE IRA", "$17,500", "$17,000"]]
LIMIT_ROWS_ES = [["401(k), 403(b), 457, TSP", "$25,500", "$24,500"], ["Aporte adicional, 50 años o más", "$8,500", "$8,000"], ["Aporte adicional, 60 a 63 años", "$11,750", "$11,250"],
                 ["IRA (tradicional + Roth)", "$7,500", "$7,500"], ["Aporte adicional IRA, 50+", "$1,100", "$1,100"], ["SIMPLE IRA", "$17,500", "$17,000"]]

PAGES = [
 dict(en_slug="2027-401k-ira-limits", es_slug="limites-401k-ira-2027",
  en=dict(title="2027 401(k) and IRA Contribution Limits (Official IRS Numbers) | Cuccio &amp; Co.",
          desc="2027 limits: 401(k) $25,500, catch-up $8,500 (ages 60–63: $11,750), IRA $7,500. Plus Roth IRA income limits and what to max first.",
          h1="2027 401(k) and IRA Limits",
          ans="You can put <b>$25,500</b> into a 401(k) in 2027, up $1,000. Age 50 or older: <b>$34,000</b> with catch-up. The IRA limit stays at <b>$7,500</b>.",
          body=tbl(["Account", "2027", "2026"], LIMIT_ROWS_EN) +
               "<h2>Roth IRA income limits</h2>" + tbl(["Filing status", "Full Roth up to", "No Roth above"], [["Single, head of household", "$158,000", "$173,000"], ["Married filing jointly", "$250,000", "$260,000"]]) +
               "<h2>What a full 401(k) takes</h2><p>$25,500 a year is <b>$2,125 a month</b>, or <b>$981 a paycheck</b> if you are paid every two weeks. If your employer matches, put in at least enough to get the full match first: that is part of your pay.</p>"
               "<h2>A common order</h2><p>Many people go: 401(k) up to the match, then a Roth or traditional IRA, then back to the 401(k). Which is best for you depends on your taxes now and later, so check with your plan or a licensed professional.</p>",
          calc='<p><a href="/compound-interest-calculator">See what a full 401(k) grows to</a> · <a href="/how-much-to-save-a-month-to-reach-1-million">How much to save for $1 million</a></p>',
          src=[IRS_RET]),
  es=dict(title="Límites de Aportes al 401(k) y la IRA para 2027 (Cifras del IRS) | Cuccio &amp; Co.",
          desc="Límites 2027: 401(k) $25,500, aporte adicional $8,500 (60 a 63 años: $11,750), IRA $7,500. Más los límites de ingreso de la Roth IRA.",
          h1="Límites del 401(k) y la IRA para 2027",
          ans="En 2027 puede poner <b>$25,500</b> en un 401(k), $1,000 más que en 2026. Con 50 años o más: <b>$34,000</b> con el aporte adicional. El límite de la IRA sigue en <b>$7,500</b>.",
          body=tbl(["Cuenta", "2027", "2026"], LIMIT_ROWS_ES) +
               "<h2>Límites de ingreso de la Roth IRA</h2>" + tbl(["Estado civil", "Roth completa hasta", "Sin Roth desde"], [["Soltero, cabeza de familia", "$158,000", "$173,000"], ["Casados, declaración conjunta", "$250,000", "$260,000"]]) +
               "<h2>Lo que toma llenar el 401(k)</h2><p>$25,500 al año son <b>$2,125 al mes</b>, o <b>$981 por cheque</b> si le pagan cada dos semanas. Si su empleador iguala aportes, ponga al menos lo necesario para recibir todo el aporte del empleador: es parte de su pago.</p>"
               "<h2>Un orden común</h2><p>Mucha gente sigue este orden: 401(k) hasta el aporte del empleador, luego una IRA Roth o tradicional, y luego de vuelta al 401(k). Lo mejor para usted depende de sus impuestos hoy y después; consulte con su plan o un profesional con licencia.</p>",
          calc='<p><a href="/es/calculadora-de-interes-compuesto">Vea cuánto crece un 401(k) lleno</a> · <a href="/es/cuanto-ahorrar-al-mes-para-1-millon">Cuánto ahorrar para $1 millón</a></p>',
          src=[(IRS_RET_ES, IRS_RET[1])])),
 dict(en_slug="2027-tax-brackets", es_slug="tramos-de-impuestos-2027", js=TAX_JS,
  en=dict(title="2027 Tax Brackets and Standard Deduction (Official IRS Numbers) | Cuccio &amp; Co.",
          desc="2027 federal tax brackets from 10%% to 37%%, the $16,600 standard deduction ($33,200 married), and a quick estimator for your own income.",
          h1="2027 Tax Brackets and Standard Deduction",
          ans="The 2027 standard deduction is <b>$16,600</b> single, <b>$33,200</b> married filing jointly and <b>$24,925</b> head of household. A single filer earning $75,000 owes about <b>%s</b> in federal income tax." % u(ex_tax),
          body=tbl(["Rate", "Single", "Married filing jointly"], bracket_rows(False)) +
               "<p class=\"note\" style=\"margin-top:6px\">Ranges are taxable income, after deductions. These apply to income earned in 2027 (taxes filed in 2028).</p>"
               "<h2>Estimate your 2027 federal tax</h2>" + TAX_CALC[False] +
               "<h2>How brackets work</h2><p>Each rate only applies to the income inside its band. Moving into the 22% bracket doesn't raise the tax on the dollars below it, so a raise never lowers your take-home pay from federal income tax alone.</p>"
               "<p>Other 2027 numbers: child tax credit up to <b>$2,300</b> per child, and you can give up to <b>$20,000</b> to one person without filing a gift tax return. State tax, Social Security and Medicare come on top. Self-employed? See the <a href=\"/tax-calculator\">tax set-aside calculator</a>.</p>",
          calc="", src=[IRS_TAX]),
  es=dict(title="Tramos de Impuestos 2027 y Deducción Estándar (Cifras del IRS) | Cuccio &amp; Co.",
          desc="Los tramos federales de 2027, del 10%% al 37%%, la deducción estándar de $16,600 ($33,200 casados) y una calculadora rápida para su ingreso.",
          h1="Tramos de Impuestos 2027 y Deducción Estándar",
          ans="La deducción estándar de 2027 es <b>$16,600</b> para solteros, <b>$33,200</b> para casados que declaran juntos y <b>$24,925</b> para cabeza de familia. Una persona soltera que gana $75,000 paga unos <b>%s</b> de impuesto federal sobre la renta." % u(ex_tax),
          body=tbl(["Tasa", "Soltero", "Casados, declaración conjunta"], bracket_rows(True)) +
               "<p class=\"note\" style=\"margin-top:6px\">Los rangos son ingreso gravable, después de deducciones. Aplican al ingreso de 2027 (declaración en 2028).</p>"
               "<h2>Calcule su impuesto federal de 2027</h2>" + TAX_CALC[True] +
               "<h2>Cómo funcionan los tramos</h2><p>Cada tasa solo aplica al ingreso dentro de su tramo. Pasar al tramo del 22% no sube el impuesto de los dólares de abajo, así que un aumento de sueldo nunca le baja el pago neto solo por el impuesto federal.</p>"
               "<p>Otras cifras de 2027: crédito tributario por hijos de hasta <b>$2,300</b> por hijo, y puede regalar hasta <b>$20,000</b> a una persona sin declarar el regalo. Los impuestos estatales, el Seguro Social y Medicare van aparte. ¿Trabaja por su cuenta? Vea la <a href=\"/es/calculadora-de-impuestos-trabajador-independiente\">calculadora de impuestos</a>.</p>",
          calc="", src=[(IRS_TAX_ES, IRS_TAX[1])])),
 dict(en_slug="2027-goal-planner", es_slug="planificador-de-metas-2027", js=GOAL_JS,
  en=dict(title="2027 Money Goal Planner: What to Save Each Month | Cuccio &amp; Co.",
          desc="Put in up to three money goals for 2027 and a deadline for each. See what to set aside each month, and whether it fits your take-home pay.",
          h1="Plan Your 2027 Money Goals",
          ans="Pick up to three goals, a deadline for each, and see the <b>monthly amount</b> that gets you there, next to your take-home pay.",
          body=GOAL_CALC[False] +
               "<h2>Make it stick</h2><p>Set the monthly amount as an automatic transfer on payday, into a separate account for each goal. Put a high-rate credit card ahead of everything except a small emergency fund: no savings account pays 22%.</p>"
               "<p>Plan the whole year month by month in the <a href=\"/#planner\">cash-flow planner</a>, and check the <a href=\"/budget-calculator\">50/30/20 budget</a> to see where the money can come from.</p>",
          calc="", src=[]),
  es=dict(title="Planificador de Metas de Dinero 2027: Cuánto Ahorrar al Mes | Cuccio &amp; Co.",
          desc="Escriba hasta tres metas de dinero para 2027 y un plazo para cada una. Vea cuánto apartar cada mes y si le alcanza con su pago neto.",
          h1="Planee Sus Metas de Dinero para 2027",
          ans="Elija hasta tres metas, un plazo para cada una, y vea el <b>monto al mes</b> que lo lleva ahí, junto a su pago neto.",
          body=GOAL_CALC[True] +
               "<h2>Para que funcione</h2><p>Programe el monto mensual como transferencia automática el día de pago, a una cuenta aparte para cada meta. Ponga una tarjeta con interés alto antes que todo, menos un pequeño fondo de emergencia: ninguna cuenta de ahorro paga 22%.</p>"
               "<p>Planee el año completo mes por mes en el <a href=\"/?lang=es#planner\">planificador de flujo de caja</a>, y revise el <a href=\"/es/calculadora-de-presupuesto\">presupuesto 50/30/20</a> para ver de dónde sale el dinero.</p>",
          calc="", src=[])),
]

SSA = ("SSA: 2027 Social Security wage base ($192,300)", "https://www.ssa.gov/oact/cola/cbb.html")
IRS_MED = ("IRS: Additional Medicare Tax (0.9% over $200,000)", "https://www.irs.gov/taxtopics/tc560")
SS_BASE = 192300


def paycheck(sal, fs="single", k=5, freq=26, st=0):
    c = min(sal * k / 100, 25500)
    fed = tax(max(0, sal - c - STD[fs]), SINGLE if fs == "single" else MFJ)
    fica = min(sal, SS_BASE) * 0.062 + sal * 0.0145 + max(0, sal - 200000) * 0.009
    stt = max(0, sal - c) * st / 100
    net = sal - c - fed - fica - stt
    return dict(c=c, fed=fed, fica=fica, st=stt, net=net, per=net / freq)


PX = paycheck(60000)

PAY_CALC = {False: """<div class="calc" data-nl="tax">
<div class="two"><label><span>Yearly pay before tax ($)</span><input id="sal" type="number" min="0" step="1000" value="60000" inputmode="decimal"></label>
<label><span>How often you're paid</span><select id="fq"><option value="52">Every week</option><option value="26" selected>Every two weeks</option><option value="24">Twice a month</option><option value="12">Once a month</option></select></label>
<label><span>Filing status</span><select id="fs"><option value="single">Single</option><option value="mfj">Married filing jointly</option></select></label>
<label><span>401(k) contribution (% of pay)</span><input id="k" type="number" min="0" max="100" step="1" value="5" inputmode="decimal"></label>
<label><span>State + local income tax (%), optional</span><input id="st" type="number" min="0" max="20" step="0.1" value="0" inputmode="decimal"></label></div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div><div id="brk" class="note"></div></div>""",
            True: """<div class="calc" data-nl="tax">
<div class="two"><label><span>Sueldo anual antes de impuestos ($)</span><input id="sal" type="number" min="0" step="1000" value="60000" inputmode="decimal"></label>
<label><span>Cada cuánto le pagan</span><select id="fq"><option value="52">Cada semana</option><option value="26" selected>Cada dos semanas</option><option value="24">Dos veces al mes</option><option value="12">Una vez al mes</option></select></label>
<label><span>Estado civil para declarar</span><select id="fs"><option value="single">Soltero</option><option value="mfj">Casados, declaración conjunta</option></select></label>
<label><span>Aporte al 401(k) (% del sueldo)</span><input id="k" type="number" min="0" max="100" step="1" value="5" inputmode="decimal"></label>
<label><span>Impuesto estatal + local (%), opcional</span><input id="st" type="number" min="0" max="20" step="0.1" value="0" inputmode="decimal"></label></div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div><div id="brk" class="note"></div></div>"""}

PAY_JS = """<script>(function(){const B={single:%s,mfj:%s},S={single:16600,mfj:33200},es=document.documentElement.lang==='es',$=i=>document.getElementById(i),n=i=>Math.max(0,+$(i).value||0),u=v=>'$'+Math.round(isFinite(v)?Math.max(0,v):0).toLocaleString('en-US');
function run(){const sal=n('sal'),fq=+$('fq').value||26,fs=$('fs').value,br=B[fs],c=Math.min(sal*Math.min(n('k'),100)/100,25500),ti=Math.max(0,sal-c-S[fs]);let f=0;br.forEach((b,i)=>{const hi=i+1<br.length?br[i+1][0]:Infinity;if(ti>b[0])f+=(Math.min(ti,hi)-b[0])*b[1]/100});
const fica=Math.min(sal,192300)*0.062+sal*0.0145+Math.max(0,sal-200000)*0.009,st=Math.max(0,sal-c)*Math.min(n('st'),20)/100,net=sal-c-f-fica-st,p=x=>u(x/fq);
$('out').textContent=p(net)+(es?' por cheque':' a paycheck');
$('sub').textContent=es?('Unos '+u(net)+' al año, o '+u(net/12)+' al mes.'):('About '+u(net)+' a year, or '+u(net/12)+' a month.');
$('brk').textContent=(es?'Por cheque: sueldo bruto ':'Per paycheck: gross ')+p(sal)+(es?' · 401(k) ':' · 401(k) ')+p(c)+(es?' · impuesto federal ':' · federal income tax ')+p(f)+(es?' · Seguro Social + Medicare ':' · Social Security + Medicare ')+p(fica)+(st?(es?' · estatal ':' · state ')+p(st):'')}
document.querySelectorAll('.calc input,.calc select').forEach(e=>{e.addEventListener('input',run);e.addEventListener('change',run)});run()})();</script>""" % (json.dumps(SINGLE), json.dumps(MFJ))

PAGES.append(dict(en_slug="2027-paycheck-calculator", es_slug="calculadora-de-sueldo-neto-2027", js=PAY_JS,
  en=dict(title="2027 Paycheck Calculator: Take-Home Pay After Taxes and 401(k) | Cuccio &amp; Co.",
          desc="See your 2027 take-home pay per paycheck after federal tax, Social Security, Medicare, your 401(k) and an optional state rate. Uses official 2027 IRS and SSA numbers.",
          h1="2027 Paycheck Calculator",
          ans="On a <b>$60,000</b> salary, single, paid every two weeks with 5%% going to a 401(k), you take home about <b>%s a paycheck</b> in 2027 before state tax, or %s a year." % (u(PX["per"]), u(PX["net"])),
          body=PAY_CALC[False] +
               "<h2>What comes out of each paycheck</h2>" + tbl(["Item", "2027 rule"], [["Federal income tax", "10%% to 37%% brackets after the $16,600 standard deduction ($33,200 married)"], ["Social Security", "6.2%% of pay up to $192,300"], ["Medicare", "1.45%% of all pay, plus 0.9%% above $200,000"], ["401(k)", "Lowers federal tax, not Social Security or Medicare. Limit $25,500"], ["State and local", "Depends on where you live and work. Nine states have no wage income tax"]]) +
               "<p>This is an estimate. Your real withholding depends on your W-4, other income, credits and pre-tax benefits like health insurance. For the full federal picture, see the <a href=\"/2027-tax-brackets\">2027 tax brackets</a>. Paid as a contractor? Use the <a href=\"/tax-calculator\">tax set-aside calculator</a> instead.</p>",
          calc='<p><a href="/budget-calculator">Split your take-home pay 50/30/20</a> · <a href="/2027-goal-planner">Plan your 2027 goals</a></p>',
          src=[IRS_TAX, SSA, IRS_MED, IRS_RET]),
  es=dict(title="Calculadora de Sueldo Neto 2027: Su Pago Después de Impuestos y 401(k) | Cuccio &amp; Co.",
          desc="Vea su pago neto de 2027 por cheque después del impuesto federal, Seguro Social, Medicare, su 401(k) y una tasa estatal opcional. Con las cifras oficiales 2027 del IRS y el Seguro Social.",
          h1="Calculadora de Sueldo Neto 2027",
          ans="Con un sueldo de <b>$60,000</b>, soltero, con pago cada dos semanas y 5%% al 401(k), recibe unos <b>%s por cheque</b> en 2027 antes del impuesto estatal, o %s al año." % (u(PX["per"]), u(PX["net"])),
          body=PAY_CALC[True] +
               "<h2>Lo que sale de cada cheque</h2>" + tbl(["Concepto", "Regla 2027"], [["Impuesto federal", "Tramos del 10%% al 37%% después de la deducción estándar de $16,600 ($33,200 casados)"], ["Seguro Social", "6.2%% del sueldo hasta $192,300"], ["Medicare", "1.45%% de todo el sueldo, más 0.9%% sobre $200,000"], ["401(k)", "Baja el impuesto federal, no el Seguro Social ni Medicare. Límite $25,500"], ["Estatal y local", "Depende de dónde vive y trabaja. Nueve estados no cobran impuesto sobre el sueldo"]]) +
               "<p>Es un cálculo aproximado. Su retención real depende de su W-4, otros ingresos, créditos y beneficios antes de impuestos como el seguro médico. Para el cuadro federal completo, vea los <a href=\"/es/tramos-de-impuestos-2027\">tramos de impuestos 2027</a>. ¿Trabaja por contrato? Use la <a href=\"/es/calculadora-de-impuestos-trabajador-independiente\">calculadora de impuestos</a>.</p>",
          calc='<p><a href="/es/calculadora-de-presupuesto">Reparta su pago neto 50/30/20</a> · <a href="/es/planificador-de-metas-2027">Planee sus metas 2027</a></p>',
          src=[(IRS_TAX_ES, IRS_TAX[1]), ("Seguro Social: base salarial 2027 de $192,300 (en inglés)", SSA[1]), ("IRS: impuesto adicional de Medicare (en inglés)", IRS_MED[1]), (IRS_RET_ES, IRS_RET[1])])))
for l in ("en", "es"):
    pg = PAGES[-1][l]
    pg["body"] = pg["body"].replace("%%", "%")

SSA_COLA = ("SSA: 2027 Social Security changes (COLA fact sheet)", "https://www.ssa.gov/news/en/cola/factsheets/2027.html")
SS_ROWS_EN = [["Cost-of-living raise (COLA)", "3.6%", "—"], ["Average retired worker benefit", "$2,170 a month", "$2,095"], ["Average couple, both getting benefits", "$3,355 a month", "$3,238"],
              ["Top benefit at full retirement age", "$4,188 a month", "$4,152"], ["Pay taxed for Social Security, up to", "$192,300", "$184,500"],
              ["Earnings limit before full retirement age", "$25,560 a year", "$24,480"], ["Earnings limit in the year you reach it", "$67,920 a year", "$65,160"],
              ["Pay for one work credit", "$1,970", "$1,890"], ["SSI, one person", "$1,029 a month", "$994"]]
SS_ROWS_ES = [["Aumento por costo de vida (COLA)", "3.6%", "—"], ["Beneficio promedio de un jubilado", "$2,170 al mes", "$2,095"], ["Pareja promedio, ambos con beneficios", "$3,355 al mes", "$3,238"],
              ["Beneficio máximo a la edad plena de jubilación", "$4,188 al mes", "$4,152"], ["Sueldo sujeto al Seguro Social, hasta", "$192,300", "$184,500"],
              ["Límite de ganancias antes de la edad plena", "$25,560 al año", "$24,480"], ["Límite de ganancias el año en que la cumple", "$67,920 al año", "$65,160"],
              ["Sueldo por un crédito de trabajo", "$1,970", "$1,890"], ["SSI, una persona", "$1,029 al mes", "$994"]]

PAGES.append(dict(en_slug="2027-social-security-changes", es_slug="cambios-seguro-social-2027",
  en=dict(title="2027 Social Security Changes: 3.6% COLA, New Limits (Official SSA Numbers) | Cuccio &amp; Co.",
          desc="Social Security in 2027: a 3.6% COLA, the average retirement check rises to $2,170, the taxable pay cap goes to $192,300 and the earnings limit to $25,560.",
          h1="2027 Social Security Changes",
          ans="Checks go up <b>3.6%</b> in January 2027. The average retired worker gets about <b>$2,170 a month</b>, up $75. If you work, Social Security tax now applies to pay up to <b>$192,300</b>.",
          body=tbl(["Item", "2027", "2026"], SS_ROWS_EN) +
               "<h2>If you're still working</h2><p>The 6.2% Social Security tax stops once your pay for the year passes $192,300, so very high earners see bigger paychecks late in the year. Medicare tax has no cap. See what comes out of each check with the <a href=\"/2027-paycheck-calculator\">2027 paycheck calculator</a>.</p>"
               "<h2>If you claim before full retirement age</h2><p>Earn more than $25,560 in 2027 and Social Security holds back $1 for every $2 above it. In the year you reach full retirement age, the limit is $67,920 and it's $1 for every $3. The money isn't lost: your check is raised later to make up for it.</p>",
          calc='<p><a href="/retirement-calculator">How much do I need to retire?</a> · <a href="/2027-401k-ira-limits">2027 401(k) and IRA limits</a></p>',
          src=[SSA_COLA, SSA]),
  es=dict(title="Cambios del Seguro Social en 2027: COLA de 3.6% y Nuevos Límites (Cifras del SSA) | Cuccio &amp; Co.",
          desc="Seguro Social en 2027: COLA de 3.6%, el cheque promedio de jubilación sube a $2,170, el tope de sueldo sujeto al impuesto pasa a $192,300 y el límite de ganancias a $25,560.",
          h1="Cambios del Seguro Social en 2027",
          ans="Los cheques suben <b>3.6%</b> en enero de 2027. El jubilado promedio recibe unos <b>$2,170 al mes</b>, $75 más. Si trabaja, el impuesto del Seguro Social ahora aplica al sueldo hasta <b>$192,300</b>.",
          body=tbl(["Concepto", "2027", "2026"], SS_ROWS_ES) +
               "<h2>Si todavía trabaja</h2><p>El impuesto del Seguro Social de 6.2% se detiene cuando su sueldo del año pasa de $192,300, así que quienes ganan mucho ven cheques más grandes al final del año. El impuesto de Medicare no tiene tope. Vea lo que sale de cada cheque con la <a href=\"/es/calculadora-de-sueldo-neto-2027\">calculadora de sueldo neto 2027</a>.</p>"
               "<h2>Si cobra antes de la edad plena de jubilación</h2><p>Si gana más de $25,560 en 2027, el Seguro Social retiene $1 por cada $2 por encima. El año en que cumple la edad plena, el límite es $67,920 y retiene $1 por cada $3. Ese dinero no se pierde: su cheque sube después para compensarlo.</p>",
          calc='<p><a href="/es/calculadora-de-jubilacion">¿Cuánto necesito para jubilarme?</a> · <a href="/es/limites-401k-ira-2027">Límites del 401(k) y la IRA 2027</a></p>',
          src=[("Seguro Social: cambios para 2027 (en inglés)", SSA_COLA[1]), ("Seguro Social: base salarial 2027 de $192,300 (en inglés)", SSA[1])])))


def retire(age=35, ret=67, spend=60000, ss=2170, have=50000, save=500, r=5):
    y = max(0, ret - age); g = (1 + r / 100) ** y
    ann = ((g - 1) / (r / 100)) if r else y
    fv = have * g + save * 12 * ann
    need = max(0, spend - ss * 12) * 25
    extra = max(0, need - fv) / ann / 12 if ann else max(0, need - fv)
    return dict(fv=fv, need=need, extra=extra, y=y)


RX = retire()

RET_CALC = {False: """<div class="calc" data-nl="grow">
<div class="two"><label><span>Your age now</span><input id="age" type="number" min="16" max="90" step="1" value="35" inputmode="numeric"></label>
<label><span>Age you want to retire</span><input id="ra" type="number" min="40" max="90" step="1" value="67" inputmode="numeric"></label>
<label><span>Yearly spending in retirement, in today's dollars ($)</span><input id="sp" type="number" min="0" step="1000" value="60000" inputmode="decimal"></label>
<label><span>Expected Social Security a month ($)</span><input id="ss" type="number" min="0" step="50" value="2170" inputmode="decimal"></label>
<label><span>Retirement savings now ($)</span><input id="hv" type="number" min="0" step="1000" value="50000" inputmode="decimal"></label>
<label><span>You save each month ($)</span><input id="sv" type="number" min="0" step="50" value="500" inputmode="decimal"></label>
<label><span>Yearly return after inflation (%)</span><input id="rr" type="number" min="0" max="15" step="0.5" value="5" inputmode="decimal"></label></div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div></div>""",
            True: """<div class="calc" data-nl="grow">
<div class="two"><label><span>Su edad hoy</span><input id="age" type="number" min="16" max="90" step="1" value="35" inputmode="numeric"></label>
<label><span>Edad a la que quiere jubilarse</span><input id="ra" type="number" min="40" max="90" step="1" value="67" inputmode="numeric"></label>
<label><span>Gasto anual en la jubilación, en dólares de hoy ($)</span><input id="sp" type="number" min="0" step="1000" value="60000" inputmode="decimal"></label>
<label><span>Seguro Social esperado al mes ($)</span><input id="ss" type="number" min="0" step="50" value="2170" inputmode="decimal"></label>
<label><span>Ahorro para la jubilación hoy ($)</span><input id="hv" type="number" min="0" step="1000" value="50000" inputmode="decimal"></label>
<label><span>Ahorra cada mes ($)</span><input id="sv" type="number" min="0" step="50" value="500" inputmode="decimal"></label>
<label><span>Rendimiento anual después de inflación (%)</span><input id="rr" type="number" min="0" max="15" step="0.5" value="5" inputmode="decimal"></label></div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div></div>"""}

RET_JS = """<script>(function(){const es=document.documentElement.lang==='es',$=i=>document.getElementById(i),n=i=>Math.max(0,+$(i).value||0),u=v=>'$'+Math.round(isFinite(v)?Math.max(0,v):0).toLocaleString('en-US');
function run(){const y=Math.max(0,Math.min(n('ra'),100)-n('age')),r=Math.min(n('rr'),15)/100,g=Math.pow(1+r,y),ann=r?(g-1)/r:y,fv=n('hv')*g+n('sv')*12*ann,need=Math.max(0,n('sp')-n('ss')*12)*25,gap=need-fv,ex=ann?Math.max(0,gap)/ann/12:Math.max(0,gap);
$('out').textContent=u(need);
$('sub').textContent=es?('Es lo que necesitaría ahorrado (25 veces el gasto que no cubre el Seguro Social). Al ritmo actual tendría unos '+u(fv)+' en '+y+' años. '+(gap>0?(y?'Para llegar, ahorre unos '+u(ex)+' más al mes.':'Le faltan '+u(gap)+'.'):'Va bien encaminado.')):('What you would need saved (25 times the spending Social Security does not cover). At your pace you would have about '+u(fv)+' in '+y+' years. '+(gap>0?(y?'To get there, save about '+u(ex)+' more a month.':'You are '+u(gap)+' short.'):'You are on track.'))}
document.querySelectorAll('.calc input').forEach(e=>e.addEventListener('input',run));run()})();</script>"""

PAGES.append(dict(en_slug="retirement-calculator", es_slug="calculadora-de-jubilacion", js=RET_JS,
  en=dict(title="Retirement Calculator: How Much Do I Need to Retire? | Cuccio &amp; Co.",
          desc="How much do you need to retire? Put in your age, spending, Social Security and savings to see your number, where you are headed and what to save each month.",
          h1="How Much Do I Need to Retire?",
          ans="A 35-year-old who wants to spend <b>$60,000 a year</b> and expects the average Social Security check needs about <b>%s</b> saved by 67. With $50,000 now and $500 a month at 5%% after inflation, that's about <b>%s more a month</b>." % (u(RX["need"]), u(RX["extra"])),
          body=RET_CALC[False] +
               "<h2>Where the number comes from</h2><p>The calculator uses the <b>4%% rule</b>: if you take out about 4%% of your savings in the first year and raise it with inflation, history says the money has a strong chance of lasting about 30 years. So you need about <b>25 times</b> the yearly spending your Social Security check doesn't cover. Everything is in today's dollars, which is why the return is the one after inflation.</p>"
               "<h2>Ways to close a gap</h2><p>Saving more early does the most, because it has longer to grow. Working a few more years helps twice: more years of saving and a bigger Social Security check. A 401(k) match is part of your pay, so take all of it. See the <a href=\"/2027-401k-ira-limits\">2027 401(k) and IRA limits</a> and the <a href=\"/2027-social-security-changes\">2027 Social Security changes</a>.</p>"
               "<p class=\"note\">Returns aren't guaranteed and markets go down as well as up. Your own Social Security estimate is at ssa.gov/myaccount. General information, not investment advice.</p>",
          calc='<p><a href="/compound-interest-calculator">See what steady saving grows to</a> · <a href="/how-much-to-save-a-month-to-reach-1-million">How much to save for $1 million</a></p>',
          src=[SSA_COLA, ("Bengen (1994), Determining Withdrawal Rates Using Historical Data, Journal of Financial Planning", "https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf")]),
  es=dict(title="Calculadora de Jubilación: ¿Cuánto Necesito para Jubilarme? | Cuccio &amp; Co.",
          desc="¿Cuánto necesita para jubilarse? Escriba su edad, gastos, Seguro Social y ahorros para ver su número, hacia dónde va y cuánto ahorrar al mes.",
          h1="¿Cuánto Necesito para Jubilarme?",
          ans="Una persona de 35 años que quiere gastar <b>$60,000 al año</b> y espera el cheque promedio del Seguro Social necesita unos <b>%s</b> ahorrados a los 67. Con $50,000 hoy y $500 al mes al 5%% después de inflación, son unos <b>%s más al mes</b>." % (u(RX["need"]), u(RX["extra"])),
          body=RET_CALC[True] +
               "<h2>De dónde sale el número</h2><p>La calculadora usa la <b>regla del 4%%</b>: si retira cerca del 4%% de sus ahorros el primer año y lo sube con la inflación, la historia dice que el dinero tiene buenas probabilidades de durar unos 30 años. Así que necesita unas <b>25 veces</b> el gasto anual que no cubre su cheque del Seguro Social. Todo está en dólares de hoy; por eso el rendimiento es el que queda después de la inflación.</p>"
               "<h2>Cómo cerrar la diferencia</h2><p>Ahorrar más temprano es lo que más ayuda, porque tiene más tiempo para crecer. Trabajar unos años más ayuda doble: más años de ahorro y un cheque del Seguro Social más grande. El aporte del empleador al 401(k) es parte de su pago: tómelo completo. Vea los <a href=\"/es/limites-401k-ira-2027\">límites del 401(k) y la IRA 2027</a> y los <a href=\"/es/cambios-seguro-social-2027\">cambios del Seguro Social 2027</a>.</p>"
               "<p class=\"note\">Los rendimientos no están garantizados y los mercados también bajan. Su estimado personal del Seguro Social está en ssa.gov/myaccount. Información general, no es asesoría de inversión.</p>",
          calc='<p><a href="/es/calculadora-de-interes-compuesto">Vea cuánto crece el ahorro constante</a> · <a href="/es/cuanto-ahorrar-al-mes-para-1-millon">Cuánto ahorrar para $1 millón</a></p>',
          src=[("Seguro Social: cambios para 2027 (en inglés)", SSA_COLA[1]), ("Bengen (1994), Determining Withdrawal Rates Using Historical Data (en inglés)", "https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf")])))
for _p in PAGES[-2:]:
    for l in ("en", "es"):
        _p[l]["body"] = _p[l]["body"].replace("%%", "%")

GIFT_CALC = {False: """<div class="calc" data-nl="budget">
<p style="margin:0 0 6px;font-weight:600">Who you're buying for</p>
<div id="ppl"></div>
<div class="two"><label><span>Wrapping, cards, shipping ($)</span><input id="wr" type="number" min="0" step="5" value="40" inputmode="decimal"></label>
<label><span>Hosting, food, travel ($)</span><input id="ho" type="number" min="0" step="10" value="150" inputmode="decimal"></label>
<label><span>Take-home pay a month ($), optional</span><input id="pay" type="number" min="0" step="100" value="" placeholder="4500" inputmode="decimal"></label>
<label><span>If it goes on a card: you pay a month ($)</span><input id="cp" type="number" min="0" step="10" value="100" inputmode="decimal"></label></div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div><div id="brk" class="note"></div></div>""",
             True: """<div class="calc" data-nl="budget">
<p style="margin:0 0 6px;font-weight:600">Para quién compra</p>
<div id="ppl"></div>
<div class="two"><label><span>Envoltura, tarjetas, envío ($)</span><input id="wr" type="number" min="0" step="5" value="40" inputmode="decimal"></label>
<label><span>Comida, reuniones, viajes ($)</span><input id="ho" type="number" min="0" step="10" value="150" inputmode="decimal"></label>
<label><span>Pago neto al mes ($), opcional</span><input id="pay" type="number" min="0" step="100" value="" placeholder="4500" inputmode="decimal"></label>
<label><span>Si va a la tarjeta: paga al mes ($)</span><input id="cp" type="number" min="0" step="10" value="100" inputmode="decimal"></label></div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div><div id="brk" class="note"></div></div>"""}

GIFT_JS = """<script>(function(){const es=document.documentElement.lang==='es',$=i=>document.getElementById(i),n=i=>Math.max(0,+$(i).value||0),u=v=>'$'+Math.round(isFinite(v)?Math.max(0,v):0).toLocaleString('en-US'),APR=__APR__;
const P=es?[['Mamá',75],['Papá',75],['Pareja',150],['Niños',200],['Amigos y compañeros',100]]:[['Mom',75],['Dad',75],['Partner',150],['Kids',200],['Friends and coworkers',100]],L=es?['Persona o grupo','Monto ($)']:['Person or group','Amount ($)'];
$('ppl').innerHTML=P.map(g=>'<div class="two"><label><span>'+L[0]+'</span><input class="pn" type="text" value="'+g[0]+'"></label><label><span>'+L[1]+'</span><input class="pa" type="number" min="0" step="5" value="'+g[1]+'" inputmode="decimal"></label></div>').join('');
function card(b,pay){if(!b)return[0,0];const r=APR/1200;if(pay<=b*r)return[-1,0];let m=0,i=0;while(b>0.005&&m<600){const x=b*r;i+=x;b=b+x-pay;m++}return[m,i]}
function run(){let g=0;document.querySelectorAll('.pa').forEach(x=>g+=Math.max(0,+x.value||0));const t=g+n('wr')+n('ho'),pay=n('pay'),c=card(t,n('cp'));
$('out').textContent=u(t)+(es?' en total':' in all');
$('sub').textContent=(pay?(es?'Es el '+(t/pay*100).toFixed(0)+'% de un mes de pago neto. ':'That is '+(t/pay*100).toFixed(0)+'% of a month of take-home pay. '):'')+(es?'Para pagarlo en efectivo el próximo diciembre, aparte '+u(t/12)+' al mes desde enero.':'To pay cash next December, set aside '+u(t/12)+' a month starting in January.');
$('brk').textContent=c[0]<0?(es?'En una tarjeta al '+APR+'%, ese pago no cubre ni el interés.':'On a card at '+APR+'%, that payment does not even cover the interest.'):(t?(es?'En una tarjeta al '+APR+'% pagando '+u(n('cp'))+' al mes: '+c[0]+(c[0]===1?' mes':' meses')+' y '+u(c[1])+' de interés.':'On a card at '+APR+'% paying '+u(n('cp'))+' a month: '+c[0]+(c[0]===1?' month':' months')+' and '+u(c[1])+' in interest.'):'')}
document.querySelectorAll('.calc input').forEach(e=>e.addEventListener('input',run));run()})();</script>""".replace("__APR__", str(A.CARD_APR))


def gift_card(b, pay, apr):
    r = apr / 1200; m = 0; i = 0
    while b > 0.005 and m < 600:
        x = b * r; i += x; b = b + x - pay; m += 1
    return m, i


GX = 75 + 75 + 150 + 200 + 100 + 40 + 150
GM, GI = gift_card(GX, 100, A.CARD_APR)

PAGES.append(dict(en_slug="holiday-gift-budget-calculator", es_slug="calculadora-de-presupuesto-de-regalos", js=GIFT_JS, back=("/tools", "/es/herramientas", "← Tools", "← Herramientas"),
  en=dict(title="Holiday Gift Budget Calculator: Plan What You'll Spend | Cuccio &amp; Co.",
          desc="Add up gifts, wrapping, food and travel for the holidays. See the total, what it is as a share of your pay, and what it costs if it goes on a credit card.",
          h1="Holiday Gift Budget Calculator",
          ans="A list of <b>%s</b> in gifts, wrapping and hosting, put on a card at %s%% and paid off at $100 a month, takes <b>%d months</b> and adds about <b>%s</b> in interest." % (u(GX), A.CARD_APR, GM, u(GI)),
          body=GIFT_CALC[False] +
               "<h2>Set the number before you shop</h2><p>Write the total first and give each person an amount, then shop to the list. It is easier to say no in a store when the number is already written down. Count the extras too: wrapping, shipping, the dinner you host and the drive to see family add up fast.</p>"
               "<h2>If it goes on a card</h2><p>The average card that charges interest is at %s%% (Federal Reserve). Pay it off before the statement is due and there is no interest at all. If you can't, the calculator shows how long it takes and what it costs, so you can decide before you buy. Already carrying a balance? See the <a href=\"/debt-payoff-calculator\">debt payoff calculator</a>.</p>"
               "<p>Next year, start in January: divide this year's total by 12 and set it aside each month. Plan it with the <a href=\"/2027-goal-planner\">2027 goal planner</a>.</p>" % A.CARD_APR,
          calc='<p><a href="/budget-calculator">50/30/20 budget</a> · <a href="/2027-money-reset">Your 2027 Money Reset</a></p>',
          src=[A.CARD_SRC]),
  es=dict(title="Calculadora de Presupuesto de Regalos Navideños | Cuccio &amp; Co.",
          desc="Sume regalos, envoltura, comida y viajes de las fiestas. Vea el total, qué parte de su pago es y cuánto cuesta si va a la tarjeta de crédito.",
          h1="Calculadora de Presupuesto de Regalos",
          ans="Una lista de <b>%s</b> en regalos, envoltura y reuniones, puesta en una tarjeta al %s%% y pagada a $100 al mes, toma <b>%d meses</b> y suma unos <b>%s</b> de interés." % (u(GX), A.CARD_APR, GM, u(GI)),
          body=GIFT_CALC[True] +
               "<h2>Fije el número antes de comprar</h2><p>Escriba primero el total y dele un monto a cada persona; luego compre según la lista. Es más fácil decir que no en la tienda cuando el número ya está escrito. Cuente también lo extra: envoltura, envíos, la cena que organiza y el viaje para ver a la familia suman rápido.</p>"
               "<h2>Si va a la tarjeta</h2><p>La tarjeta promedio que cobra interés está al %s%% (Reserva Federal). Si la paga completa antes de la fecha de vencimiento, no paga interés. Si no puede, la calculadora muestra cuánto tarda y cuánto cuesta, para que decida antes de comprar. ¿Ya tiene saldo? Vea la <a href=\"/es/calculadora-para-pagar-deudas\">calculadora para pagar deudas</a>.</p>"
               "<p>El próximo año, empiece en enero: divida el total de este año entre 12 y apártelo cada mes. Planéelo con el <a href=\"/es/planificador-de-metas-2027\">planificador de metas 2027</a>.</p>" % A.CARD_APR,
          calc='<p><a href="/es/calculadora-de-presupuesto">Presupuesto 50/30/20</a> · <a href="/es/reinicio-de-dinero-2027">Su Reinicio de Dinero 2027</a></p>',
          src=[(A.CARD_SRC_ES, A.CARD_SRC[1])])))

NW_A = {False: [("cash", "Cash, checking and savings", 8000), ("ret", "401(k), IRA and pensions", 30000), ("inv", "Other investments", 5000), ("home", "Home value", 0), ("car", "Car value", 12000), ("oth", "Anything else you own", 0)],
        True: [("cash", "Efectivo, cuenta corriente y ahorros", 8000), ("ret", "401(k), IRA y pensiones", 30000), ("inv", "Otras inversiones", 5000), ("home", "Valor de la casa", 0), ("car", "Valor del auto", 12000), ("oth", "Otras cosas que tiene", 0)]}
NW_D = {False: [("mort", "Mortgage", 0), ("carl", "Car loan", 9000), ("stu", "Student loans", 20000), ("cc", "Credit cards", 3000), ("othd", "Other debts", 0)],
        True: [("mort", "Hipoteca", 0), ("carl", "Préstamo del auto", 9000), ("stu", "Préstamos estudiantiles", 20000), ("cc", "Tarjetas de crédito", 3000), ("othd", "Otras deudas", 0)]}


def nw_calc(es):
    a = "".join('<label><span>%s ($)</span><input id="%s" class="na" type="number" min="0" step="100" value="%d" inputmode="decimal"></label>' % (r[1], r[0], r[2]) for r in NW_A[es])
    d = "".join('<label><span>%s ($)</span><input id="%s" class="nd" type="number" min="0" step="100" value="%d" inputmode="decimal"></label>' % (r[1], r[0], r[2]) for r in NW_D[es])
    t = ("Lo que tiene", "Lo que debe", "Guardar este mes", "Borrar historial", "Se guarda solo en este dispositivo. No lo vemos.") if es else ("What you own", "What you owe", "Save this month", "Clear history", "Saved only on this device. We never see it.")
    return f"""<div class="calc" data-nl="grow">
<p style="margin:0 0 6px;font-weight:600">{t[0]}</p><div class="two">{a}</div>
<p style="margin:14px 0 6px;font-weight:600">{t[1]}</p><div class="two">{d}</div>
<div class="res" aria-live="polite"><b id="out">–</b><small id="sub"></small></div>
<p style="margin:12px 0 0;display:flex;gap:10px;flex-wrap:wrap;align-items:center"><button type="button" id="nws" class="btn" style="border:0;cursor:pointer">{t[2]}</button><button type="button" id="nwc" style="background:none;border:0;color:var(--soft);text-decoration:underline;cursor:pointer;font:inherit;font-size:14px">{t[3]}</button></p>
<div id="hist"></div><p class="note" style="margin-top:6px">{t[4]}</p></div>"""


NW_JS = """<script>(function(){const es=document.documentElement.lang==='es',$=i=>document.getElementById(i),u=v=>(v<0?'−':'')+'$'+Math.round(isFinite(v)?Math.abs(v):0).toLocaleString('en-US'),K='cc-networth',sum=c=>[...document.querySelectorAll(c)].reduce((t,x)=>t+Math.max(0,+x.value||0),0);
const M=es?['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic']:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
let H={};try{H=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){H={}}
const ks=Object.keys(H).filter(k=>/^\\d{4}-\\d{2}$/.test(k)).sort();
if(ks.length){const last=H[ks[ks.length-1]];if(last&&last.v)Object.keys(last.v).forEach(id=>{if($(id))$(id).value=last.v[id]})}
const mo=()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')},lab=k=>M[+k.slice(5)-1]+' '+k.slice(0,4);
function draw(){const ks=Object.keys(H).filter(k=>/^\\d{4}-\\d{2}$/.test(k)).sort().slice(-12);if(!ks.length){$('hist').innerHTML='';$('nwc').style.display='none';return}
$('nwc').style.display='';const v=ks.map(k=>H[k].n),mx=Math.max(...v.map(Math.abs),1);
$('hist').innerHTML='<p style="margin:14px 0 6px;font-weight:600">'+(es?'Su historial':'Your history')+'</p>'+ks.map((k,i)=>{const w=Math.abs(v[i])/mx*100,ch=i?v[i]-v[i-1]:null;return '<div style="display:flex;align-items:center;gap:8px;margin:4px 0;font-size:14px"><span style="width:70px;flex:none;color:var(--soft)">'+lab(k)+'</span><span style="flex:1;background:var(--rule);border-radius:5px;height:12px;overflow:hidden"><i style="display:block;height:100%;width:'+w+'%;background:'+(v[i]<0?'#c8102e':'#14623f')+'"></i></span><b style="width:96px;text-align:right">'+u(v[i])+'</b>'+(ch===null?'<span style="width:70px"></span>':'<span style="width:70px;text-align:right;color:'+(ch<0?'#c8102e':'#14623f')+'">'+(ch>=0?'+':'')+u(ch)+'</span>')+'</div>'}).join('')}
function run(){const a=sum('.na'),d=sum('.nd'),n=a-d;$('out').textContent=u(n);
const ks=Object.keys(H).filter(k=>/^\\d{4}-\\d{2}$/.test(k)&&k<mo()).sort(),prev=ks.length?H[ks[ks.length-1]]:null;
$('sub').textContent=(es?'Tiene ':'You own ')+u(a)+(es?' y debe ':' and owe ')+u(d)+'.'+(prev?(es?' Desde '+lab(ks[ks.length-1])+': ':' Since '+lab(ks[ks.length-1])+': ')+(n-prev.n>=0?'+':'')+u(n-prev.n)+'.':'')}
$('nws').onclick=()=>{const v={};document.querySelectorAll('.na,.nd').forEach(x=>v[x.id]=Math.max(0,+x.value||0));H[mo()]={n:sum('.na')-sum('.nd'),v:v};try{localStorage.setItem(K,JSON.stringify(H))}catch(e){}
$('nws').textContent=es?'¡Guardado! Vuelva el próximo mes':'Saved! Come back next month';draw();run();if(window.gtag)gtag('event','networth_save',{months:Object.keys(H).length})};
$('nwc').onclick=()=>{H={};try{localStorage.removeItem(K)}catch(e){}draw();run()};
document.querySelectorAll('.calc input').forEach(e=>e.addEventListener('input',run));draw();run()})();</script>"""

PAGES.append(dict(en_slug="net-worth-calculator", es_slug="calculadora-de-patrimonio-neto", js=NW_JS, back=("/tools", "/es/herramientas", "← Tools", "← Herramientas"),
  en=dict(title="Net Worth Calculator and Monthly Tracker | Cuccio &amp; Co.",
          desc="Add up what you own and what you owe to get your net worth. Save it each month on your device and watch the trend. English and Spanish.",
          h1="Net Worth Calculator",
          ans="Net worth is <b>what you own minus what you owe</b>. Save it once a month and you see the one number that sums up your money, going up or down.",
          body=nw_calc(False) +
               "<h2>Why track it every month</h2><p>Paying down a card, adding to a 401(k) or a market drop all show up in one number. A single month can swing; the line over a year is what tells you where you're headed. Same day each month works best, like the first.</p>"
               "<h2>What to count</h2><p>Use what things would sell for today, not what you paid. Retirement accounts count at their balance, even though taxes come out later. Leave out everyday stuff like furniture and clothes. A negative number is common early on, especially with student loans: the trend matters more than the start.</p>"
               "<p>To speed up the trend, see the <a href=\"/debt-payoff-calculator\">debt payoff calculator</a> and the <a href=\"/retirement-calculator\">retirement calculator</a>.</p>",
          calc="", src=[]),
  es=dict(title="Calculadora de Patrimonio Neto y Registro Mensual | Cuccio &amp; Co.",
          desc="Sume lo que tiene y lo que debe para ver su patrimonio neto. Guárdelo cada mes en su dispositivo y vea la tendencia. En español e inglés.",
          h1="Calculadora de Patrimonio Neto",
          ans="El patrimonio neto es <b>lo que tiene menos lo que debe</b>. Guárdelo una vez al mes y verá el número que resume su dinero, subiendo o bajando.",
          body=nw_calc(True) +
               "<h2>Por qué registrarlo cada mes</h2><p>Pagar una tarjeta, aportar al 401(k) o una caída del mercado aparecen en un solo número. Un mes puede variar; la línea de un año es la que le dice hacia dónde va. Funciona mejor el mismo día cada mes, por ejemplo el primero.</p>"
               "<h2>Qué contar</h2><p>Use lo que las cosas valdrían si las vendiera hoy, no lo que pagó. Las cuentas de retiro cuentan por su saldo, aunque los impuestos salen después. Deje fuera cosas del día a día como muebles y ropa. Un número negativo es común al principio, sobre todo con préstamos estudiantiles: importa más la tendencia que el punto de partida.</p>"
               "<p>Para acelerar la tendencia, vea la <a href=\"/es/calculadora-para-pagar-deudas\">calculadora para pagar deudas</a> y la <a href=\"/es/calculadora-de-jubilacion\">calculadora de jubilación</a>.</p>",
          calc="", src=[])))
# fix %% in tax desc (not %-formatted)
for p in PAGES:
    for l in ("en", "es"):
        p[l]["desc"] = p[l]["desc"].replace("%%", "%")

HUB = dict(en_slug="2027-money-reset", es_slug="reinicio-de-dinero-2027",
  en=dict(title="2027 Money Reset: New Limits, Tax Brackets and a Goal Plan | Cuccio &amp; Co.",
          desc="Everything that changes with your money on Jan. 1, 2027: new 401(k) and IRA limits, tax brackets, and a planner for your 2027 goals.",
          h1="Your 2027 Money Reset",
          ans="The new numbers for 2027, and a plan for what you'll do with them.",
          cards=[("2027-401k-ira-limits", "401(k) and IRA Limits", "$25,500 for a 401(k), $7,500 for an IRA."),
                 ("2027-tax-brackets", "Tax Brackets", "10% to 37%, a $16,600 standard deduction and a quick estimate."),
                 ("2027-goal-planner", "Goal Planner", "Up to three goals and what each costs per month."),
                 ("2027-paycheck-calculator", "Paycheck Calculator", "Your 2027 take-home pay, per paycheck."),
                 ("2027-social-security-changes", "Social Security Changes", "A 3.6% raise and a $2,170 average check."),
                 ("retirement-calculator", "Retirement Calculator", "How much you need, and what to save each month."),
                 ("2026-year-in-money", "2026: The Year in Money", "Oil, inflation, rates and stocks: the year behind us."),
                 ("budget-calculator", "50/30/20 Budget", "Split your take-home pay for the year ahead."),
                 ("debt-payoff-calculator", "Debt Payoff", "Pick a date to be done with the card."),
                 ("compound-interest-calculator", "Compound Interest", "What a year of saving turns into.")],
          check="<b>Get the 2027 Money Checklist.</b> It comes with the Weekly Money Brief: markets and money in five minutes, every Friday.", checkbtn="See the Checklist", checkurl="/2027-money-checklist"),
  es=dict(title="Reinicio de Dinero 2027: Nuevos Límites, Tramos de Impuestos y un Plan de Metas | Cuccio &amp; Co.",
          desc="Todo lo que cambia con su dinero el 1 de enero de 2027: nuevos límites del 401(k) y la IRA, tramos de impuestos y un planificador para sus metas.",
          h1="Su Reinicio de Dinero 2027",
          ans="Las cifras nuevas para 2027, y un plan para lo que hará con ellas.",
          cards=[("es/limites-401k-ira-2027", "Límites del 401(k) y la IRA", "$25,500 para el 401(k), $7,500 para la IRA."),
                 ("es/tramos-de-impuestos-2027", "Tramos de Impuestos", "Del 10% al 37%, deducción estándar de $16,600 y un cálculo rápido."),
                 ("es/planificador-de-metas-2027", "Planificador de Metas", "Hasta tres metas y cuánto cuesta cada una al mes."),
                 ("es/calculadora-de-sueldo-neto-2027", "Calculadora de Sueldo Neto", "Su pago neto de 2027, por cheque."),
                 ("es/cambios-seguro-social-2027", "Cambios del Seguro Social", "Un aumento de 3.6% y un cheque promedio de $2,170."),
                 ("es/calculadora-de-jubilacion", "Calculadora de Jubilación", "Cuánto necesita y cuánto ahorrar al mes."),
                 ("es/2026-el-ano-en-dinero", "2026: El Año en Dinero", "Petróleo, inflación, tasas y bolsa: el año que pasó."),
                 ("es/calculadora-de-presupuesto", "Presupuesto 50/30/20", "Reparta su pago neto para el año que viene."),
                 ("es/calculadora-para-pagar-deudas", "Pagar Deudas", "Elija una fecha para terminar con la tarjeta."),
                 ("es/calculadora-de-interes-compuesto", "Interés Compuesto", "En qué se convierte un año de ahorro.")],
          check="<b>Reciba la Lista de Dinero 2027.</b> Llega con el Resumen Semanal de Dinero: mercados y dinero en cinco minutos, cada viernes.", checkbtn="Ver la Lista", checkurl="/es/lista-de-dinero-2027"))


def shell(p, es, main_html, js="", schema=None):
    c, l = p["es" if es else "en"], A.L[es]
    url = BASE + ("es/" + p["es_slug"] if es else p["en_slug"])
    en_url, es_url = BASE + p["en_slug"], BASE + "es/" + p["es_slug"]
    swap = ("/" + p["en_slug"]) if es else ("/es/" + p["es_slug"])
    t = c["title"]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": html.unescape(c["h1"]), "description": html.unescape(c["desc"]), "inLanguage": "es" if es else "en",
           "datePublished": TODAY, "dateModified": TODAY, "url": url, "image": "https://cuccioandco.com/img/share/default.jpg",
           "publisher": {"@type": "Organization", "name": "Cuccio & Co.", "url": BASE, "logo": {"@type": "ImageObject", "url": "https://cuccioandco.com/img/logo.png"}},
           "author": {"@type": "Organization", "name": "Cuccio & Co.", "url": BASE}}]
    og = ('<meta property="og:type" content="article"><meta property="og:site_name" content="Cuccio &amp; Co."><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
          '<meta property="og:url" content="%s"><meta property="og:image" content="https://cuccioandco.com/img/share/default.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
          '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="https://cuccioandco.com/img/share/default.jpg">'
          % (t, html.escape(c["desc"]), url, t, html.escape(c["desc"]))) + ('<meta property="og:locale" content="es_US">' if es else "")
    foot = A.FOOT
    if es:
        foot = foot.replace("doing business as Cuccio &amp; Co.", "que opera como Cuccio &amp; Co.").replace('<a href="/accessibility">Accessibility</a>', '<a href="/accessibility?lang=es">Accesibilidad</a>').replace("Support Cuccio &amp; Co. ♥", "Apoye a Cuccio &amp; Co. ♥")
    lang_js = "<script>document.getElementById('lang').addEventListener('click',function(){try{localStorage.setItem('lang','%s')}catch(x){}});</script>" % ("en" if es else "es")
    css = A.CSS.replace("</style>", ".calc select{width:100%;font:inherit;padding:9px 12px;border:1.5px solid var(--rule);border-radius:10px;background:var(--bg);color:var(--ink)}.three{display:grid;grid-template-columns:2fr 1fr 1fr;gap:0 10px}.hub{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}.hub .card{margin:0}@media(max-width:520px){.three{grid-template-columns:1fr 1fr}.three label:first-child{grid-column:1/-1}}</style>")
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
{A.HEAD_CSS}
{og}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="es" href="{es_url}"><link rel="alternate" hreflang="x-default" href="{en_url}">
<script src="/consent.js?v=2" defer></script>
</head>
<body>
<div class="bankutil">{l['util']}</div><header><a href="/" style="display:inline-flex;align-items:center;gap:10px"><img src="/img/logo.png" alt="" width="30" height="30" style="border-radius:7px">Cuccio &amp; Co.</a><nav>{l['nav']}</nav><a id="lang" href="{swap}" hreflang="{'en' if es else 'es'}" style="margin-left:auto;border:1.5px solid #14623f;border-radius:999px;padding:2px 12px;font-size:14px;text-decoration:none">{l['lang']}</a></header>
<main>{css}
{main_html}
</main>
{foot}
{A.CFAB}{lang_js}
{js}
<script src="/a11y.js" defer></script><script src="/tap.js" defer></script><script src="/nl.js?v=4" defer></script>
<script src="/nav.js?v=20261207" defer></script>{"<script src=\"/embed-box.js?v=5\" defer></script>" if p.get("en_slug") in ("2027-paycheck-calculator", "retirement-calculator", "holiday-gift-budget-calculator", "net-worth-calculator") else ""}{"<script src=\"/checked.js\" defer></script>" if p.get("en_slug") in ("2027-paycheck-calculator", "2027-tax-brackets", "2027-401k-ira-limits") else ""}
</body>
</html>
"""


def topic_page(p, es):
    c = p["es" if es else "en"]
    hub = ("/es/" + HUB["es_slug"]) if es else ("/" + HUB["en_slug"])
    back = '<p class="note" style="margin-top:0"><a href="%s">%s</a></p>' % (hub, "← Reinicio de Dinero 2027" if es else "← 2027 Money Reset")
    if p.get("back"):
        b = p["back"]
        back = '<p class="note" style="margin-top:0"><a href="%s">%s</a></p>' % (b[1] if es else b[0], b[3] if es else b[2])
    src = ""
    if c["src"]:
        src = "<h2>%s</h2><ul class=\"src\">%s</ul>" % (A.L[es]["src"], "".join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (s[1], s[0]) for s in c["src"]))
    upd = "Actualizado el 8 de diciembre de 2026." if es else "Updated December 8, 2026."
    main = f"""{back}<h1>{c['h1']}</h1>
<p class="ans">{c['ans']}</p>
{c['body']}
{c['calc']}
{src}
<p class="note">{upd} {A.L[es]['note']}</p>
<div class="box"><p>{A.L[es]['cta1']}</p><p>{A.L[es]['cta2']}</p>{A.L[es]['cta3']}</div>"""
    return shell(p, es, main, p.get("js", ""))


def hub_page(es):
    c = HUB["es" if es else "en"]
    cards = "".join('<a class="card" href="/%s"><b>%s</b><span>%s</span></a>' % x for x in c["cards"])
    nl = "/es/boletin-semanal-de-dinero" if es else "/newsletter"
    more = ("<h2>Preguntas de dinero para 2027</h2>" if es else "<h2>Money questions for 2027</h2>") + '<div class="rel">' + "".join(
        '<a href="%s">%s</a>' % (("/es/" + q["es_slug"]) if es else ("/" + q["en_slug"]), q["es" if es else "en"]["h1"]) for q in A.P[:8]) + "</div>"
    G = [["401(k) limit", "Límite del 401(k)", "$25,500", "$24,500"], ["IRA limit", "Límite de la IRA", "$7,500", "$7,500"],
         ["Standard deduction, single", "Deducción estándar, soltero", "$16,600", "$16,100"], ["Standard deduction, married jointly", "Deducción estándar, casados en conjunto", "$33,200", "$32,200"],
         ["Top of the 12% bracket, single", "Fin del tramo de 12%, soltero", "$52,025", "$50,400"], ["Social Security raise (COLA)", "Aumento del Seguro Social (COLA)", "3.6%", "2.8%"],
         ["Average retirement check", "Cheque promedio de jubilación", "$2,170", "$2,095"], ["Pay taxed for Social Security, up to", "Sueldo sujeto al Seguro Social, hasta", "$192,300", "$184,500"]]
    glance = ("<h2>Las cifras de 2027 de un vistazo</h2>" if es else "<h2>2027 money numbers at a glance</h2>") + A.table(["", "2027", "2026"], [[r[1] if es else r[0], r[2], r[3]] for r in G]) + (
        '<p class="note" style="margin-top:6px">Fuentes: IRS (IR-2026-133, IR-2026-136) y Seguro Social. Detalles y enlaces en cada página.</p>' if es else
        '<p class="note" style="margin-top:6px">Sources: IRS (IR-2026-133, IR-2026-136) and the Social Security Administration. Details and links on each page.</p>')
    main = f"""<h1>{c['h1']}</h1>
<p class="lede">{c['ans']}</p>
{glance}
<div class="hub">{cards}</div>
<div class="box"><p>{c['check']}</p><a class="btn" href="{c.get('checkurl', nl)}">{c['checkbtn']}</a></div>
{more}"""
    return shell(HUB, es, main)


if __name__ == "__main__":
    for p in PAGES:
        open(R + p["en_slug"] + ".html", "w", encoding="utf-8").write(topic_page(p, False))
        open(R + "es/" + p["es_slug"] + ".html", "w", encoding="utf-8").write(topic_page(p, True))
    open(R + HUB["en_slug"] + ".html", "w", encoding="utf-8").write(hub_page(False))
    open(R + "es/" + HUB["es_slug"] + ".html", "w", encoding="utf-8").write(hub_page(True))
    allp = [HUB] + PAGES
    sm = open(R + "sitemap.xml", encoding="utf-8").read()
    add = "".join("  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (loc, TODAY) for p in allp for loc in (BASE + p["en_slug"], BASE + "es/" + p["es_slug"]) if loc + "<" not in sm)
    open(R + "sitemap.xml", "w", encoding="utf-8").write(sm.replace("</urlset>", add + "</urlset>"))
    si = json.load(open(R + "search-index.json", encoding="utf-8"))
    have = {e["u"] for e in si}
    for p in allp:
        if "/" + p["en_slug"] not in have:
            si.append({"u": "/" + p["en_slug"], "t": html.unescape(p["en"]["h1"]), "d": html.unescape(p["en"]["desc"]), "te": html.unescape(p["es"]["h1"]), "de": html.unescape(p["es"]["desc"])})
    open(R + "search-index.json", "w", encoding="utf-8").write(json.dumps(si, ensure_ascii=False, separators=(",", ":")))
    print(len(allp) * 2, "pages")
