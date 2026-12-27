/* Cuccio & Co. short videos on the site.
   Add a new video: put one line at the TOP of V. Fields:
     en / es  = YouTube IDs (either can be empty), t = [English title, Spanish title],
     at = publish time in UTC (ISO) of the English one (or the only one); ae = the Spanish one's, if later.
          A video stays hidden on the site until it is public,
     p  = page paths that show it (no .html). Every video also shows on /videos.
     w  = 1 for a wide 16:9 (long) video: full-width player, shown first.
     nl = 1 to put a Weekly Money Brief sign-up box right under the videos on its pages.
   Players are click-to-load: only a thumbnail loads until someone taps play
   (then youtube-nocookie.com), so pages stay light and no YouTube cookies are set before a tap. */
(function () {
  var V = [
    {nl:1, en:'k1oW0PDkWik', es:'', t:['North Jersey Number of the Week: rent tripled since 1995','Número del norte de NJ: la renta se triplicó desde 1995'], at:'2027-02-28T00:00:00Z', p:['/north-jersey-number','/rent-vs-buy-north-jersey']},
    {nl:1, en:'yTxWEmA5B6k', es:'', t:['North Jersey Number of the Week: Hudson home prices +107%','Número del norte de NJ: casas en Hudson +107%'], at:'2027-02-26T00:00:00Z', p:['/north-jersey-number','/rent-vs-buy-north-jersey','/north-jersey-money']},
    {nl:1, en:'', es:'XWf2oBcUxKg', t:['North Jersey property tax: up to $12,910 a year','Impuesto a la propiedad en el norte de NJ: hasta $12,910 al año'], at:'2027-02-03T00:00:00Z', p:['/es/dinero-en-el-norte-de-nueva-jersey']},
    {nl:1, en:'', es:'Pa4nbgiKF6k', t:['Renting 3 bedrooms in North Jersey: $2,584 a month','¿Cuánto cuesta rentar en el norte de NJ? $2,584 al mes'], at:'2027-02-02T00:00:00Z', p:['/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey','/es/dinero-en-el-norte-de-nueva-jersey']},
    {nl:1, en:'IV66UlC5cPA', es:'', t:['Coffee does nothing for you?','¿El café no hace nada por ti?'], at:'2026-12-13T15:10:00Z', p:[]},
    {nl:1, en:'i_hlnj9B0cs', es:'', t:['North Jersey doesn\'t have enough homes. Here\'s why.','El norte de NJ no tiene suficientes casas. Por qué.'], at:'2026-12-13T15:05:00Z', p:['/new-jersey-money-changes-2027','/es/cambios-de-dinero-en-nueva-jersey-2027','/north-jersey-money','/es/dinero-en-el-norte-de-nueva-jersey']},
    {nl:1, en:'', es:'YycX-GtSVrU', t:['Inflation: 3.7% in a year. Why?','Inflación: 3.7% en un año. ¿Por qué?'], at:'2026-12-13T15:05:00Z', p:['/inflation-tracker','/es/inflacion-en-estados-unidos']},
    {nl:1, en:'LIMtqJKBauE', es:'', t:['Couples will fight about money','Las parejas van a pelear por dinero'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto']},
    {nl:1, en:'-YQWFlPEfXw', es:'', t:['Buy a house before marriage?','¿Comprar casa antes de casarse?'], at:'2026-12-13T09:45:00Z', p:['/mortgage-calculator','/es/calculadora-de-hipoteca','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'Z4Gvhhp6a48', es:'', t:['Pay off your partner\'s debt?','¿Pagar la deuda de tu pareja?'], at:'2026-12-13T09:45:00Z', p:['/debt-payoff-calculator','/es/calculadora-para-pagar-deudas','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'AbrexdMAmeg', es:'', t:['Talk money on the first date?','¿Hablar de dinero en la primera cita?'], at:'2026-12-13T09:45:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'Em10bI3WWXU', es:'', t:['Biggest money red flag on a date','La mayor señal de alerta de dinero en una cita'], at:'2026-12-13T09:45:00Z', p:['/ask-nick','/es/preguntele-a-nick']},
    {nl:1, en:'UNo8SqLzEAI', es:'', t:['Secret money stash: yes or no?','Dinero escondido de tu pareja: ¿sí o no?'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'JeuAENzGcN8', es:'', t:['Move in together to save money?','¿Mudarse juntos para ahorrar?'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'bh0LcIgCme8', es:'', t:['How much should a ring cost?','¿Cuánto debe costar un anillo?'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'qZHrGZGngWM', es:'', t:['Is a prenup unromantic?','¿Un acuerdo prenupcial es poco romántico?'], at:'2026-12-13T09:45:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'bhSI0VA3yn0', es:'', t:['Never cheap out on this','Nunca ahorres en esto'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto']},
    {nl:1, en:'WJBqT_y2p-Y', es:'', t:['Do I play the lottery?','¿Juego a la lotería?'], at:'2026-12-13T09:45:00Z', p:['/compound-interest-calculator','/es/calculadora-de-interes-compuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'B1VXNMUzy8U', es:'', t:['Store credit cards: ever smart?','Tarjetas de tienda: ¿alguna vez convienen?'], at:'2026-12-13T09:45:00Z', p:['/debt-payoff-calculator','/es/calculadora-para-pagar-deudas','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'4qYjZxNPLik', es:'', t:['Student loans: pay fast or slow?','Préstamos estudiantiles: ¿pagar rápido o lento?'], at:'2026-12-13T09:45:00Z', p:['/loan-calculator','/es/calculadora-de-prestamos','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'N7zA4z2CSjo', es:'', t:['Roommates or live alone?','¿Compañeros de cuarto o vivir solo?'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'PatbWVdNmEo', es:'', t:['Quit with no backup plan?','¿Renunciar sin plan B?'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'cjrkshXgb8o', es:'', t:['Negotiate your first paycheck','Negocia tu primer sueldo'], at:'2026-12-13T09:45:00Z', p:['/2027-paycheck-calculator','/es/calculadora-de-sueldo-neto-2027']},
    {nl:1, en:'2ycGuj7Br3I', es:'', t:['How big should your emergency fund be?','¿De qué tamaño debe ser tu fondo de emergencia?'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto']},
    {nl:1, en:'bJS6pTxn-q4', es:'', t:['Is a millionaire still rich?','¿Un millonario sigue siendo rico?'], at:'2026-12-13T09:45:00Z', p:['/compound-interest-calculator','/es/calculadora-de-interes-compuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'4hfKJRfNjnQ', es:'', t:['Are kids too expensive now?','¿Tener hijos sale demasiado caro?'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'NdmAb3gnUgc', es:'', t:['Is quiet quitting fair?','¿Es justo el "quiet quitting"?'], at:'2026-12-13T09:45:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'z7E_sXbw51A', es:'', t:['$1,000 phone: worth it?','Teléfono de $1,000: ¿vale la pena?'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'y8Axh11b_Pc', es:'', t:['Tell friends your salary?','¿Decirles tu sueldo a tus amigos?'], at:'2026-12-13T09:45:00Z', p:['/2027-paycheck-calculator','/es/calculadora-de-sueldo-neto-2027','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'Epn8O2AC4Kw', es:'', t:['Is New Jersey worth the taxes?','¿Vale la pena Nueva Jersey con estos impuestos?'], at:'2026-12-13T09:45:00Z', p:['/stay-or-leave-new-jersey','/es/quedarse-o-irse-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'BtFzNrFSmlk', es:'', t:['Are sports bets ever smart?','¿Las apuestas deportivas alguna vez son inteligentes?'], at:'2026-12-13T09:45:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'ytuMoUq39aY', es:'', t:['$20 minimum wage: too high?','Salario mínimo de $20: ¿demasiado alto?'], at:'2026-12-13T09:45:00Z', p:['/nj-minimum-wage-calculator','/north-jersey-money','/es/dinero-en-el-norte-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'yTScZ79BU5E', es:'', t:['Is owning a home still the dream?','¿Tener casa sigue siendo el sueño?'], at:'2026-12-13T09:45:00Z', p:['/rent-vs-buy-north-jersey','/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'jYr-N9K5u2Y', es:'', t:['Is influencer a real job?','¿Ser influencer es un trabajo de verdad?'], at:'2026-12-13T09:45:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'OoOm7Qpt3xA', es:'', t:['Is the 9-to-5 dead?','¿Se acabó el trabajo de 9 a 5?'], at:'2026-12-13T09:45:00Z', p:['/2027-paycheck-calculator','/es/calculadora-de-sueldo-neto-2027','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'bs5DeiPqhmM', es:'', t:['Tipping is out of control','Las propinas se salieron de control'], at:'2026-12-13T09:45:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'0GEphCrnkKM', es:'', w:1, t:['21 money questions: college, taxes, tipping, NJ + more','21 preguntas de dinero: universidad, impuestos, propinas, NJ y más'], at:'2026-12-13T09:45:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'wNEtuMeiNEw', es:'', w:1, t:['Couples and money: 15 questions, my honest answers','Parejas y dinero: 15 preguntas, mis respuestas'], at:'2026-12-13T09:45:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'AJIpHQ-zkas', es:'', w:1, t:['15 money questions in 10 minutes: emergency fund, 401(k), student loans + more','15 preguntas de dinero en 10 minutos: fondo de emergencia, 401(k), préstamos y más'], at:'2026-12-13T09:45:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'Qz2RCXriHCM', es:'Ry76nOf4wf8', t:['Rent or buy? My NEW answer','¿Alquilar o comprar? Mi NUEVA respuesta'], at:'2026-12-13T06:00:00Z', p:['/rent-vs-buy-north-jersey','/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'rMMZE4yJCFc', es:'0SFszVxuLS0', t:['Is a $7 coffee worth it?','¿Vale la pena un café de $7?'], at:'2026-12-13T06:00:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'tyC82kfLJng', es:'', t:['$1M now or $10K a month for life?','¿$1 millón ahora o $10 mil al mes de por vida?'], at:'2026-12-13T06:00:00Z', p:['/compound-interest-calculator','/es/calculadora-de-interes-compuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'67wcigW5ius', es:'', t:['Should kids get paid for chores?','¿Hay que pagarles a los niños por los quehaceres?'], at:'2026-12-13T06:00:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'om1U_yZsruo', es:'', t:['What I wish I knew about money at 18','Lo que me hubiera gustado saber de dinero a los 18'], at:'2026-12-13T06:00:00Z', p:['/ask-nick','/es/preguntele-a-nick']},
    {nl:1, en:'QiDiqJ1bx-8', es:'', t:['More money or a job you like?','¿Más dinero o un trabajo que te guste?'], at:'2026-12-13T06:00:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'Jvkj-ia5hR4', es:'', t:['Stop living paycheck to paycheck','Deja de vivir de cheque en cheque'], at:'2026-12-13T06:00:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto']},
    {nl:1, en:'TWqApPj2dWg', es:'', t:['Your first credit card: do this','Tu primera tarjeta de crédito: haz esto'], at:'2026-12-13T06:00:00Z', p:['/debt-payoff-calculator','/es/calculadora-para-pagar-deudas']},
    {nl:1, en:'zcZGpzktBA4', es:'', t:['Is crypto just gambling?','¿Las criptomonedas son solo apuestas?'], at:'2026-12-13T06:00:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'D_MNq2s3of4', es:'', t:['Paying cash for a car is a flex','Pagar el carro en efectivo'], at:'2026-12-13T06:00:00Z', p:['/loan-calculator','/es/calculadora-de-prestamos','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'eZqwDUJZS_s', es:'', t:['Got a bonus? Do this first','¿Te dieron un bono? Haz esto primero'], at:'2026-12-13T06:00:00Z', p:['/2027-paycheck-calculator','/es/calculadora-de-sueldo-neto-2027']},
    {nl:1, en:'YOCnuVbA9Os', es:'', t:['Tell your boss about your side hustle?','¿Contarle a tu jefe de tu trabajo extra?'], at:'2026-12-13T06:00:00Z', p:['/2027-paycheck-calculator','/es/calculadora-de-sueldo-neto-2027','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'1ld15PZ-Gko', es:'', t:['You don\'t need an 800 credit score','No necesitas un puntaje de crédito de 800'], at:'2026-12-13T06:00:00Z', p:['/debt-payoff-calculator','/es/calculadora-para-pagar-deudas']},
    {nl:1, en:'mnJABpBAmME', es:'', t:['Is renting forever dumb?','¿Alquilar para siempre es mala idea?'], at:'2026-12-13T06:00:00Z', p:['/rent-vs-buy-north-jersey','/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'tbf_IbWDzWM', es:'', t:['$100K saved by 25?','¿$100 mil ahorrados a los 25?'], at:'2026-12-13T06:00:00Z', p:['/compound-interest-calculator','/es/calculadora-de-interes-compuesto']},
    {nl:1, en:'jTdwK-RgbSU', es:'', w:1, t:['Rapid Fire: 22 money questions, my honest answers','Preguntas rápidas: 22 preguntas de dinero, mis respuestas'], at:'2026-12-13T06:00:00Z', p:['/ask-nick','/es/preguntele-a-nick','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'coxX1tV62eU', es:'kkmH9V5gZPw', t:['Eat out or cook at home? My take','¿Comer fuera o cocinar en casa? Mi opinión'], at:'2026-12-12T22:10:00Z', ae:'2026-12-13T03:30:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'4TTkwi7AHEs', es:'7uZETr-XQH0', t:['College or go straight to work? My take','¿Universidad o ponerte a trabajar? Mi opinión'], at:'2026-12-12T22:10:00Z', ae:'2026-12-13T03:30:00Z', p:['/loan-calculator','/es/calculadora-de-prestamos','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'YT_VoJ6CbTw', es:'uSqwebxx4tk', t:['Gym membership or work out at home? My take','¿Gimnasio o hacer ejercicio en casa? Mi opinión'], at:'2026-12-12T22:10:00Z', ae:'2026-12-13T03:30:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'aKPdqFdvu4c', es:'OVEQsA5PytQ', t:['Big wedding or save for a home? My take','¿Boda grande o ahorrar para una casa? Mi opinión'], at:'2026-12-12T21:53:54Z', ae:'2026-12-13T03:30:00Z', p:['/mortgage-calculator','/es/calculadora-de-hipoteca','/rent-vs-buy-north-jersey','/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'R2kqesY-UsY', es:'110dqMO_ZNU', t:['Is a new iPhone every year worth it? My take','¿Vale la pena un iPhone nuevo cada año? Mi opinión'], at:'2026-12-12T21:53:01Z', ae:'2026-12-13T03:30:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'8lZw2zA7pz4', es:'U9jv1p_OtvQ', t:['Tip or don\'t tip? My take','¿Dejar propina o no? Mi opinión'], at:'2026-12-12T21:52:26Z', ae:'2026-12-13T03:30:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'7eRhfeZHkgg', es:'yXI8pA1VZ6I', t:['Travel young or save for a house? My take','¿Viajar de joven o ahorrar para una casa? Mi opinión'], at:'2026-12-12T21:51:34Z', ae:'2026-12-13T03:30:00Z', p:['/compound-interest-calculator','/es/calculadora-de-interes-compuesto','/rent-vs-buy-north-jersey','/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'zI0jQyDtdRo', es:'MhM-FCs3678', t:['Work in NYC or stay in Jersey? My take','¿Trabajar en NYC o quedarse en Jersey? Mi opinión'], at:'2026-12-12T21:50:34Z', ae:'2026-12-13T03:30:00Z', p:['/stay-or-leave-new-jersey','/es/quedarse-o-irse-de-nueva-jersey','/north-jersey-money','/es/dinero-en-el-norte-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'gTEdEtr3Zmc', es:'', t:['Index funds or pick your own stocks? My take','¿Fondos indexados o elegir tus propias acciones?'], at:'2026-12-12T18:30:00Z', p:['/compound-interest-calculator','/es/calculadora-de-interes-compuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'xD4SHMeHeIA', es:'', w:1, t:['Credit cards: use them or cut them up? Real numbers + my take','Tarjetas de crédito: ¿usarlas o cortarlas?'], at:'2026-12-12T18:30:00Z', p:['/loan-calculator','/es/calculadora-de-prestamos','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'8yAnKuuFouA', es:'', w:1, t:['Side hustle or ask for a raise in 2027? Real numbers + my hot take','¿Trabajo extra o pedir un aumento en 2027? Números reales'], at:'2026-12-12T17:40:00Z', p:['/2027-paycheck-calculator','/es/calculadora-de-sueldo-neto-2027','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'gWVrbc4VXg4', es:'', w:1, t:['Live at home or move out? North Jersey rent numbers','¿Vivir con tus padres o mudarte? Alquiler en el norte de Nueva Jersey'], at:'2026-12-12T17:35:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'uHeguFQpxoE', es:'', w:1, t:['Stay or leave New Jersey in 2027? North Jersey numbers','¿Quedarse o irse de Nueva Jersey en 2027? Números del norte de NJ'], at:'2026-12-12T17:30:00Z', p:['/stay-or-leave-new-jersey','/es/quedarse-o-irse-de-nueva-jersey','/north-jersey-money','/es/dinero-en-el-norte-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {en:'_l5tTd404Yo', es:'xgqtd_9G2Y0', t:['"Just one drink" = $87','"Solo un trago" = $87'], at:'2026-12-12T15:30:00Z', p:['/budget-calculator','/es/calculadora-de-presupuesto']},
    {en:'JuqzwchU9NM', es:'BCnseRsDfZ8', t:['Our homepage is a spreadsheet now','Nuestra página ahora es una hoja de cálculo'], at:'2026-12-12T15:30:00Z', p:['/excel-for-beginners','/es/excel-para-principiantes']},
    {en:'eE2EHbpwc00', es:'', t:['The 401(k) limit goes to $25,500 in 2027','El límite del 401(k) sube a $25,500 en 2027'], at:'2026-12-13T20:00:00Z', p:['/2027-401k-ira-limits','/es/limites-401k-ira-2027']},
    {en:'XA8nFAkyfjI', es:'', t:['2026 in money in 30 seconds','2026 en dinero en 30 segundos'], at:'2026-12-14T20:00:00Z', p:['/2026-year-in-money','/es/2026-el-ano-en-dinero']},
    {en:'iqwLGKTLVSE', es:'', t:['3 New Jersey money changes on January 1, 2027','3 cambios de dinero en Nueva Jersey el 1 de enero de 2027'], at:'2026-12-12T20:00:00Z', p:['/new-jersey-money-changes-2027','/es/cambios-de-dinero-en-nueva-jersey-2027']},
    {en:'uKFlHtUwrYw', es:'', t:['College: if you can afford it, go. If not, don\'t.','Universidad: si puede pagarla, vaya. Si no, no.'], at:'2026-12-12T14:50:00Z', p:['/loan-calculator','/es/calculadora-de-prestamos','/big-money-debates','/es/grandes-debates-de-dinero']},
    {en:'Mzaucl9xqLI', es:'', t:['Skip the bacon egg and cheese. Keep the coffee.','Sáltese el desayuno. Quédese con el café.'], at:'2026-12-12T14:48:00Z', p:['/ask-nick','/es/preguntele-a-nick']},
    {nl:1, en:'gwXf2JwPg-M', es:'', t:['Buy your car, don\'t lease it','Compre su carro, no lo arriende'], at:'2026-12-12T14:46:00Z', p:['/loan-calculator','/es/calculadora-de-prestamos','/big-money-debates','/es/grandes-debates-de-dinero']},
    {en:'Aw-jrNaq3JA', es:'2yZLPQMtD9M', t:['North Jersey Number of the Week: 44% fewer homes for sale','¿Por qué no hay casas en el norte de NJ? -44%'], at:'2026-12-12T14:20:00Z', p:['/north-jersey-number','/es/numero-del-norte-de-nueva-jersey','/rent-vs-buy-north-jersey','/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey']},
    {en:'mbPkJs1EouI', es:'xfq9WsAPdgM', t:['How much to spend on Christmas per person','¿Cuánto gastar en Navidad por persona?'], at:'2026-12-12T10:45:00Z', p:['/how-much-to-spend-on-christmas-per-person','/es/cuanto-gastar-en-navidad']},
    {nl:1, en:'SR56KVxX-z4', es:'', w:1, t:['Is college worth the debt in 2027? A new grad\'s honest take','¿Vale la pena endeudarse por la universidad en 2027?'], at:'2026-12-11T21:40:00Z', p:['/loan-calculator','/es/calculadora-de-prestamos','/big-money-debates','/es/grandes-debates-de-dinero']},
    {nl:1, en:'Rns11ShKdiA', es:'', w:1, t:['Rent or buy in New Jersey in 2027? Real numbers','¿Alquilar o comprar en Nueva Jersey en 2027? Números reales'], at:'2026-12-11T21:35:00Z', p:['/rent-vs-buy-north-jersey','/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey','/mortgage-calculator','/es/calculadora-de-hipoteca','/north-jersey-money','/es/dinero-en-el-norte-de-nueva-jersey','/big-money-debates','/es/grandes-debates-de-dinero']},
    {en:'BFQMpaWVPnw', es:'', w:1, t:['How to build your 2027 money plan in one weekend','Cómo armar su plan de dinero 2027 en un fin de semana'], at:'2026-12-11T15:20:00Z', p:['/2027-money-reset','/es/reinicio-de-dinero-2027']},
    {en:'bypgWesvCcc', es:'', w:1, t:['Every money change hitting New Jersey in 2027','Cada cambio de dinero en Nueva Jersey en 2027'], at:'2026-12-11T15:08:00Z', p:['/new-jersey-money-changes-2027','/es/cambios-de-dinero-en-nueva-jersey-2027']},
    {en:'hPBBQ-A2yYA', es:'', t:['My $1,500 a year money habit','Mi hábito de dinero de $1,500 al año'], at:'2026-12-13T17:30:00Z', p:['/ask-nick','/es/preguntele-a-nick']},
    {en:'TewzwL_hxnc', es:'', t:['Gas $3.95, eggs $2.30: what things cost now','Gasolina $3.95, huevos $2.30: lo que cuestan las cosas'], at:'2026-12-12T17:30:00Z', p:['/grocery-prices','/es/precios-de-comida-y-gasolina']},
    {en:'ObQAK0fHL-Y', es:'', t:['Inflation is 3.7%: November in 30 seconds','La inflación es 3.7%: noviembre en 30 segundos'], at:'2026-12-10T14:12:00Z', p:['/inflation-tracker','/es/inflacion-en-estados-unidos']},
    {en:'hQaFs4AC5MQ', es:'NA-xxzYTWzs', t:['2027 standard deduction: $16,600 single, $33,200 married','Deducción estándar 2027: $16,600 solteros, $33,200 casados'], at:'2026-12-22T00:00:00Z', ae:'2026-12-23T00:00:00Z', p:['/2027-tax-brackets','/es/tramos-de-impuestos-2027']},
    {en:'3D0JTnR8lHI', es:'Syuwqv57DQw', t:['2027 401(k) limit: $25,500','Límite del 401(k) en 2027: $25,500'], at:'2026-12-20T00:00:00Z', ae:'2026-12-21T00:00:00Z', p:['/2027-401k-ira-limits','/es/limites-401k-ira-2027']},
    {en:'oX7PMdUS1p4', es:'MIdgMFry2Zk', t:['Never used Excel? Learn it in 30 seconds','¿Nunca ha usado Excel? Apréndalo en 30 segundos'], at:'2026-12-11T17:00:00Z', ae:'2026-12-12T17:00:00Z', p:['/excel-for-beginners','/es/excel-para-principiantes','/templates']},
    {en:'', es:'6LUAnPAn6bg', t:['NJ Numbers, Ep. 1: NJ sales tax is 6.625%','Números de Nueva Jersey, Ep. 1: el impuesto de ventas es 6.625%'], at:'2026-12-11T10:40:00Z', p:['/es/impuesto-de-ventas-nueva-jersey','/new-jersey-sales-tax-basics','/north-jersey-money','/es/dinero-en-el-norte-de-nueva-jersey']},
    {en:'0E173Yg5CBE', es:'VO3vwT8P7w4', t:['Buy the Dip, Ep. 2: the S&P 500 fell 2.9%. Now what?','Compre en la Caída, Ep. 2: el S&P 500 bajó 2.9%. ¿Y ahora?'], at:'2026-12-10T21:50:00Z', ae:'2026-12-10T22:00:00Z', p:['/buy-the-dip','/stock-market-tracker']},
    {en:'tAYi-BRPd3w', es:'U2NKwXt02IM', t:['Ask Nick #1: my favorite money habit','Pregúntele a Nick #1: mi hábito de dinero favorito'], at:'2026-12-10T13:10:00Z', p:['/ask-nick','/es/preguntele-a-nick']},
    {en:'6R4eb_FQo_w', es:'h5mTVSNHH8A', t:['The Fed raised rates to 4%–4.25%: what it means for your money','La Fed subió las tasas a 4%–4.25%: qué significa para su dinero'], at:'2026-12-09T19:15:00Z', p:['/fed-decision-december-2026','/es/decision-de-la-fed-diciembre-2026','/fed-tracker']},
    {en:'F3R67_Er3zg', es:'', t:['Washy Wednesday: 3-step midweek money reset','Washy Wednesday: reinicio de dinero a mitad de semana'], at:'2026-12-09T22:00:00Z', p:['/budget-calculator']},
    {en:'YUMWLDISpn0', es:'LFulFDhbnfk', t:['Stocks closed higher today (Dec. 8)','La bolsa cerró al alza hoy (8 dic.)'], at:'2026-12-09T01:00:00Z', p:['/stock-market-tracker','/market-recap','/morning-brief']},
    {en:'', es:'HzCfwwRyNhs', t:['When will your 2027 tax refund arrive?','¿Cuándo llega su reembolso de impuestos en 2027?'], at:'2026-12-10T15:00:00Z', p:['/when-will-i-get-my-tax-refund-2027']},
    {en:'', es:'p5bmIZE0cp4', t:['Reset your money for 2027: 5 steps','Reinicie su dinero en 2027: 5 pasos'], at:'2026-12-11T15:00:00Z', p:['/new-year-money-reset-5-steps']},
    {en:'', es:'0MXccuwStNY', t:['How much to save from each paycheck','¿Cuánto ahorrar de cada cheque?'], at:'2026-12-12T15:00:00Z', p:['/how-much-to-save-from-each-paycheck']},
    {en:'hLMTHsSIdF8', es:'p-KMttFXuXk', t:['$5,000 credit card: $200 vs $300 a month','Tarjeta de $5,000: ¿$200 o $300 al mes?'], at:'2026-12-17T00:00:00Z', ae:'2026-12-19T00:00:00Z', p:['/how-long-to-pay-off-5000-credit-card','/es/cuanto-tiempo-para-pagar-5000-de-tarjeta','/debt-payoff-calculator']},
    {en:'RbmTMoZ-CdQ', es:'', t:['Self-employed in NJ: $4,000 profit, set aside about $922 a month',''], at:'2026-12-18T00:00:00Z', p:['/tax-calculator']},
    {en:'MeJDjjgwi6E', es:'', t:['Why I started Cuccio & Co.',''], at:'2026-12-16T00:00:00Z', p:['/founder']},
    {en:'Cm2YTuYJ4UY', es:'', t:['Compound interest in one sentence',''], at:'2026-12-15T00:00:00Z', p:['/compound-interest-calculator']},
    {en:'K9n_OxbBFZg', es:'', t:['Look at the total loan cost',''], at:'2026-12-14T00:00:00Z', p:['/loan-calculator']},
    {en:'n-KlULnKJYE', es:'', t:['Sunday Funday: $1 million or a doubling penny?',''], at:'2026-12-13T22:00:00Z', p:[]},
    {en:'MzI12q-n1hw', es:'', t:['A 5-minute subscription check',''], at:'2026-12-13T00:00:00Z', p:['/budget-calculator']},
    {en:'Wi9Xz_RP1qc', es:'', t:['Know your real mortgage payment',''], at:'2026-12-12T00:00:00Z', p:['/mortgage-calculator']},
    {en:'LNljujHvU6M', es:'', t:['Why paying the minimum costs you',''], at:'2026-12-11T00:00:00Z', p:['/debt-payoff-calculator']},
    {en:'UAvrgH6oU38', es:'', t:['Pay yourself first, explained',''], at:'2026-12-10T00:00:00Z', p:['/how-much-to-save-from-each-paycheck','/budget-calculator']},
    {en:'SwoSCEatir0', es:'bamvGdlf3DQ', t:['What does an employee really cost in NJ? (2027)','¿Cuánto cuesta de verdad un empleado en NJ? (2027)'], at:'2026-12-11T05:00:00Z', ae:'2026-12-15T05:00:00Z', p:['/nj-employee-cost-calculator','/north-jersey-money','/es/dinero-en-el-norte-de-nueva-jersey']},
    {en:'FWrFEPrNSEM', es:'X0BfrA2W8GI', t:['Close out 2026: year-end checklist','Lista de fin de año 2026 para negocios'], at:'2026-12-07T00:00:00Z', ae:'2026-12-12T05:00:00Z', p:['/year-end-checklist']},
    {en:'JJgHzk8oSAI', es:'', t:['$2 a day = $730 a year','' ], at:'2026-12-08T22:00:00Z', p:['/how-much-to-save-from-each-paycheck']},
    {en:'9VMW7A7p9Tk', es:'rlyWHbkUkNA', t:['Buy the Dip, Ep. 1: the S&P 500 fell 1%. Now what?','Compre en la Caída, Ep. 1: el S&P 500 bajó 1%. ¿Y ahora?'], at:'2026-12-08T01:00:00Z', p:['/buy-the-dip']},
    {en:'LhiNBk-K0zE', es:'', t:['Money Monday: your week ahead (Fed week)',''], at:'2026-12-07T22:00:00Z', p:[]},
    {en:'qcnUW_2NNoY', es:'', t:['The week ahead: a Fed decision, then November inflation',''], at:'2026-12-07T12:00:00Z', p:['/fed-tracker']},
    {en:'3z1ByGgzNbs', es:'36hRYnKmocY', t:['What will this loan cost each month?','¿Cuánto le costará este préstamo al mes?'], at:'2026-12-07T00:00:00Z', ae:'2026-12-08T00:00:00Z', p:['/loan-calculator','/es/calculadora-de-prestamos']},
    {en:'Ujvu1w7z4DM', es:'BxaLeGKAhrM', t:['How much can saving every month grow?','¿Cuánto puede crecer ahorrar cada mes?'], at:'2026-12-07T00:00:00Z', ae:'2026-12-09T00:00:00Z', p:['/compound-interest-calculator','/es/calculadora-de-interes-compuesto']},
    {en:'6c18TrXpJjc', es:'wQm4DVf6Hi4', t:['NJ minimum wage 2027: what the raise costs you','Salario mínimo de NJ 2027: $16.48'], at:'2026-12-08T12:00:00Z', p:['/nj-minimum-wage-calculator','/north-jersey-money','/es/dinero-en-el-norte-de-nueva-jersey']},
    {en:'_ux-re2-0pE', es:'Lp3opn35bSk', t:['2027 tax dates for NJ business owners','Fechas de impuestos 2027 para su negocio'], at:'2026-12-05T12:00:00Z', p:['/tax-dates-2027']},
    {en:'Pl5ZXF1PEC8', es:'', t:['4 Excel templates for business math',''], at:'2026-12-02T12:00:00Z', p:['/templates']}
  ];
  var now = Date.now();
  V.forEach(function (v) {
    var esAt = v.ae || v.at;
    if (v.en && Date.parse(v.at) > now) v.en = '';
    if (v.es && Date.parse(esAt) > now) v.es = '';
  });
  var live = V.filter(function (v) { return v.en || v.es; });
  var path = location.pathname.replace(/\.html$/, '').replace(/\/$/, '') || '/';
  var forceEs = path.indexOf('/es/') === 0;
  function lang() { return forceEs || (document.documentElement.lang || 'en').slice(0, 2) === 'es' ? 'es' : 'en'; }
  function pick(v) {
    var es = lang() === 'es';
    if (es && v.es) return {id: v.es, t: v.t[1] || v.t[0]};
    if (!es && v.en) return {id: v.en, t: v.t[0]};
    var id = v.en || v.es; return {id: id, t: id === v.es ? (v.t[1] || v.t[0]) : v.t[0]};
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'); }
  var css = '.ccv{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,220px));gap:16px;margin:12px 0 6px}' +
    '.ccv figure{margin:0}.ccv .pl{position:relative;display:block;width:100%;aspect-ratio:9/16;border:0;padding:0;border-radius:14px;overflow:hidden;background:#0d3f29;cursor:pointer}' +
    '.ccv .pl img{width:100%;height:100%;object-fit:cover;display:block}.ccv .pl span{position:absolute;left:50%;top:50%;width:62px;height:62px;margin:-31px 0 0 -31px;border-radius:50%;background:#c8102e;box-shadow:0 4px 14px rgba(0,0,0,.35)}' +
    '.ccv .pl span:after{content:"";position:absolute;left:25px;top:19px;border-left:18px solid #fff;border-top:12px solid transparent;border-bottom:12px solid transparent}' +
    '.ccv iframe{width:100%;aspect-ratio:9/16;border:0;border-radius:14px;display:block}.ccv figcaption{font-size:15px;line-height:1.35;margin-top:8px}' +
    '.ccv figure.wd{grid-column:1/-1;max-width:760px}.ccv figure.wd .pl,.ccv figure.wd iframe{aspect-ratio:16/9}' +
    '.ccvask{margin:12px 0 0;max-width:760px;font-weight:600}.ccvask a{color:var(--green,#14623f)}'+
    '.ccvnl{margin:14px 0 0;max-width:760px;padding:18px 20px;border-radius:16px;background:#0d3f29;color:#fff}.ccvnl b{display:block;font-size:20px;line-height:1.25}.ccvnl p{margin:4px 0 12px;color:#d6e7dd;font-size:15px;line-height:1.45}.ccvnl form{display:flex;gap:8px;flex-wrap:wrap;margin:0}.ccvnl input{flex:1 1 220px;min-width:0;max-width:100%;box-sizing:border-box;min-height:46px;padding:10px 12px;border:0;border-radius:10px;font:inherit;font-size:16px;color:#11181c}.ccvnl button{min-height:46px;padding:10px 18px;border:0;border-radius:10px;background:#c8102e;color:#fff;font:inherit;font-weight:800;cursor:pointer}.ccvnl .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}html[lang^="es"] .ccvnl .en,html:not([lang^="es"]) .ccvnl .es,html[lang^="es"] .ccvask .en,html:not([lang^="es"]) .ccvask .es{display:none!important}' +
    '.ccvsec{margin:28px 0}.ccvsec h2{margin-bottom:4px}.ccvsec .ccvn{font-size:14px;opacity:.75}';
  function card(v) {
    var c = pick(v), f = document.createElement('figure'); if (v.w) f.className = 'wd';
    f.innerHTML = '<button type="button" class="pl" aria-label="' + esc((lang() === 'es' ? 'Ver: ' : 'Play: ') + c.t) + '"><img loading="lazy" alt="" onerror="this.remove()" src="https://i.ytimg.com/vi/' + c.id + '/hqdefault.jpg"><span></span></button><figcaption>' + esc(c.t) + '</figcaption>';
    f.querySelector('button').onclick = function () {
      var i = document.createElement('iframe');
      i.src = 'https://www.youtube-nocookie.com/embed/' + c.id + '?autoplay=1&rel=0&playsinline=1';
      i.title = c.t; i.allow = 'autoplay; encrypted-media; picture-in-picture'; i.allowFullscreen = true;
      this.replaceWith(i);
      try { if (window.gtag) gtag('event', 'video_play', {video_id: c.id, page_path: path}); } catch (e) {}
    };
    return f;
  }
  function render(box, list) { list = list.filter(function (v) { return v.w; }).concat(list.filter(function (v) { return !v.w; })); box.innerHTML = ''; list.forEach(function (v) { box.appendChild(card(v)); }); }
  function setup() {
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    var hub = document.getElementById('vidhub'), box, list, sec;
    if (hub) {
      list = live; box = hub; box.className = 'ccv';
      var empty = document.getElementById('empty'); if (empty && list.length) empty.style.display = 'none';
    } else {
      list = live.filter(function (v) { return v.p.indexOf(path) > -1; });
      if (!list.length) return;
      sec = document.createElement('section'); sec.className = 'ccvsec';
      sec.innerHTML = '<h2></h2><p class="ccvn"></p><div class="ccv"></div>';
      box = sec.querySelector('.ccv');
      var slot = document.getElementById('vidslot'), main = document.querySelector('main');
      if (slot) slot.appendChild(sec); else if (main) main.appendChild(sec); else return;
      if (list.some(function (v) { return v.nl; })) {
        var done = false; try { done = !!localStorage.getItem('nlxDone'); } catch (e) {}
        if (!done) {
          var nb = document.createElement('div'); nb.className = 'ccvnl';
          nb.innerHTML = '<b><span class="en">Liked the numbers? Get them every Friday.</span><span class="es">¿Te sirvieron los números? Recíbelos cada viernes.</span></b>' +
            '<p><span class="en">The Weekly Money Brief: what moved your money this week, in 2 minutes. From me, Nick.</span><span class="es">El Boletín Semanal de Dinero: lo que movió tu dinero esta semana, en 2 minutos. De mi parte, Nick.</span></p>' +
            '<form action="https://app.kit.com/forms/10289646/subscriptions" method="post" target="_blank"><label class="sr" for="ccvnl-email">Email</label><input id="ccvnl-email" type="email" name="email_address" required placeholder="you@email.com" autocomplete="email"><button type="submit"><span class="en">Sign Me Up</span><span class="es">Suscribirme</span></button></form>';
          sec.appendChild(nb);
          nb.querySelector('form').addEventListener('submit', function () { try { if (window.gtag) gtag('event', 'sign_up', {method: 'money_brief', box: 'video', page_path: path, transport_type: 'beacon'}); } catch (e) {} });
          if (window.CCNLHook) window.CCNLHook();
        }
        if (!/preguntele-a-nick|ask-nick/.test(path)) {
          var ak = document.createElement('p'); ak.className = 'ccvask';
          ak.innerHTML = '<a href="/ask-nick" class="en">Got a money question? Ask me anything. I answer the good ones in the Brief.</a><a href="/es/preguntele-a-nick" class="es">¿Tienes una pregunta de dinero? Pregúntame lo que quieras. Contesto las buenas en el Boletín.</a>';
          ak.addEventListener('click', function () { try { if (window.gtag) gtag('event', 'ask_nick_click', {box: 'video', page_path: path, transport_type: 'beacon'}); } catch (e) {} });
          sec.appendChild(ak);
        }
      }
    }
    function paint() {
      if (sec) {
        var es = lang() === 'es';
        var wide = list.some(function (v) { return v.w; });
        sec.querySelector('h2').textContent = wide ? (es ? (list.length > 1 ? 'Videos' : 'Vea el video') : (list.length > 1 ? 'Watch the videos' : 'Watch the video')) : es ? (list.length > 1 ? 'Videos de 1 minuto' : 'Video de 1 minuto') : (list.length > 1 ? 'Watch: 1-minute videos' : 'Watch the 1-minute video');
        sec.querySelector('.ccvn').innerHTML = es ? 'Más en <a href="/videos">Videos</a>. Información general, no es asesoría.' : 'More on our <a href="/videos">Videos</a> page. General information, not advice.';
      }
      render(box, list);
    }
    paint();
    new MutationObserver(function () { if (!box.querySelector('iframe')) paint(); }).observe(document.documentElement, {attributes: true, attributeFilter: ['lang']});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', setup); else setup();
})();
