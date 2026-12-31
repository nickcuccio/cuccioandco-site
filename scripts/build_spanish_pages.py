"""Static Spanish pages for the top Cuccio & Co. tools and templates at /es/<spanish-slug>, so Google can index Spanish.
# Re-run after editing any English page listed in PAGES: python3 scripts/build_spanish_pages.py [english-slug ...]
Each copy has the ES strings baked in, lang="es", a Spanish URL, title, description and canonical,
hreflang pairs with the English page, the Weekly Money Brief box, and opens in Spanish; its EN button goes to the English URL.
The old /es/<english-slug> addresses become noindex redirects to the Spanish URL."""
import json, re, os, html
from bs4 import BeautifulSoup

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
# English slug -> (Spanish URL slug picked from Spanish Google searches in the US, title, description)
PAGES = {
 "tax-calculator": ("calculadora-de-impuestos-trabajador-independiente",
   "Calculadora de Impuestos para Trabajador Independiente en Nueva Jersey | Cuccio & Co.",
   "¿Cuánto apartar para impuestos si trabaja por su cuenta? Escriba su ganancia y vea el impuesto de trabajo por cuenta propia, el federal y el de Nueva Jersey, por mes y por trimestre."),
 "pricing-calculator": ("calculadora-de-precios",
   "¿Cuánto Cobrar por Hora o por Trabajo? Calculadora de Precios | Cuccio & Co.",
   "Cómo saber cuánto cobrar por un trabajo: escriba sus materiales, horas, pago por hora, gastos fijos y ganancia, y vea el precio que lo cubre todo. En español."),
 "break-even-calculator": ("calculadora-punto-de-equilibrio",
   "Calculadora de Punto de Equilibrio para Negocios | Cuccio & Co.",
   "Calculadora de punto de equilibrio: sus gastos del mes, su precio y su costo por venta dan las ventas que necesita para cubrir todo y para ganar lo que quiere."),
 "mileage-calculator": ("calculadora-deduccion-de-millas",
   "Calculadora de Deducción de Millas 2027 y 2026 (IRS 76.5¢ por Milla) | Cuccio & Co.",
   "Deducción de millas de negocio con la tarifa del IRS: 76.5 centavos por milla en 2027. También hace 2026, con sus dos tarifas. Sus millas, su deducción, al instante."),
 "invoice-maker": ("hacer-factura",
   "Hacer Factura en Línea: Generador de Facturas en Español | Cuccio & Co.",
   "Haga una factura en un minuto, en español o inglés, e imprímala o guárdela como PDF. Para independientes y negocios."),
 "loan-calculator": ("calculadora-de-prestamos",
   "Calculadora de Préstamos: Pago Mensual e Intereses | Cuccio & Co.",
   "Calculadora de préstamos: monto, tasa y plazo dan su pago mensual, el total de intereses y lo que paga en total."),
 "margin-calculator": ("calculadora-de-margen-de-ganancia",
   "Calculadora de Margen de Ganancia y Recargo | Cuccio & Co.",
   "Calculadora de margen de ganancia: costo y precio dan su margen y su recargo, o el precio que necesita para el margen que quiere."),
 "mortgage-calculator": ("calculadora-de-hipoteca",
   "Calculadora de Hipoteca: Pago Mensual con Impuestos, Seguro y PMI | Cuccio & Co.",
   "Calculadora de hipoteca con impuesto a la propiedad, seguro, PMI y HOA. Vea su pago mensual completo, el interés total y 15 contra 30 años."),
 "debt-payoff-calculator": ("calculadora-para-pagar-deudas",
   "Calculadora para Pagar Deudas y Tarjetas de Crédito | Cuccio & Co.",
   "Calculadora para pagar deudas: su saldo, tasa y pago dan la fecha en que queda libre de deudas, el interés total y lo que ahorra pagando más."),
 "compound-interest-calculator": ("calculadora-de-interes-compuesto",
   "Calculadora de Interés Compuesto con Aportes Mensuales | Cuccio & Co.",
   "Calculadora de interés compuesto con depósitos mensuales: cantidad inicial, ahorro al mes, tasa y años dan el saldo final y cuánto es crecimiento."),
 "2026-year-in-money": ("2026-el-ano-en-dinero",
   "2026: El Año en Dinero | Tasas, Inflación, Gasolina, Hipotecas y Bolsa | Cuccio & Co.",
   "Una guerra llevó el petróleo a $126 y la inflación a 4.2%. La Fed subió las tasas, las hipotecas pasaron el 7% y la bolsa igual subió. Las cifras de 2026 y lo que significan para 2027."),
 "money-quiz": ("test-de-dinero",
   "Test de Dinero: ¿Cuál Es Su Estilo con el Dinero? | Cuccio & Co.",
   "Seis preguntas, cuatro estilos: El Malabarista, El Que Vive el Momento, El Guardián o El Constructor. Vea su estilo, una tarjeta para compartir y la calculadora que le toca."),
 "budget-calculator": ("calculadora-de-presupuesto",
   "Calculadora de Presupuesto 50/30/20 para su Sueldo | Cuccio & Co.",
   "Calculadora de presupuesto 50/30/20: su pago neto del mes dividido en necesidades, gustos y ahorro, junto a lo que gasta hoy."),
 "excel-income-expense-template": ("plantilla-excel-ingresos-y-gastos",
   "Plantilla de Excel de Ingresos y Gastos para Negocios | Cuccio & Co.",
   "Plantilla de Excel de ingresos y gastos mensuales, con facturas, precios, presupuesto, flujo de caja y apartado para impuestos. En español e inglés. $29."),
 "excel-business-templates-bundle": ("plantillas-de-excel-para-negocios",
   "Plantillas de Excel para Negocios: Paquete de 14 Plantillas | Cuccio & Co.",
   "Todas las plantillas de Excel de Cuccio & Co. en una descarga: ingresos y gastos, facturas, precios, presupuesto, flujo de caja, impuestos, costos por trabajo y más. $49."),
 "cash-sales-log-template": ("control-de-ventas-diarias-excel",
   "Control de Ventas Diarias en Excel: Efectivo, Tarjeta y Caja | Cuccio & Co.",
   "Plantilla de control de ventas diarias en Excel: efectivo, tarjeta y otras ventas, sobrante o faltante en la caja, depósitos pendientes y resumen mensual. $9."),
 "mileage-log-template": ("plantilla-registro-de-millas",
   "Plantilla de Registro de Millas para Impuestos (Excel) | Cuccio & Co.",
   "Registro de millas de negocio en Excel: fecha, viaje, motivo, odómetro o millas, ida y vuelta, deducción en cada fila y resumen mensual. $9."),
 "self-employed-tax-tracker-template": ("control-de-impuestos-trabajador-independiente",
   "Control de Impuestos para Trabajador Independiente (Excel, Nueva Jersey) | Cuccio & Co.",
   "Control en Excel de los impuestos de quien trabaja por su cuenta en Nueva Jersey: cuánto apartar cada mes, si va adelantado o atrasado y sus 4 pagos trimestrales. $7."),
 "trade-journal-template": ("diario-de-trading-excel",
   "Diario de Trading en Excel: Plantilla para Acciones y Opciones | Cuccio & Co.",
   "Diario de trading en Excel para acciones y opciones: 500 operaciones, porcentaje de aciertos, factor de ganancia, resultados por estrategia y gráfica mensual. $19."),
 "year-end-close-out-kit": ("plantilla-cierre-anual-negocio",
   "Plantilla de Excel para el Cierre Anual del Negocio + Lista de 1099 | Cuccio & Co.",
   "El cierre del año de su negocio en un archivo de Excel: lista de 14 pasos, resumen del año, lista de contratistas para el 1099, registro de millas y una página para su preparador. $19."),
 "templates": ("plantillas",
   "Plantillas de Excel para Negocios y Finanzas Personales | Cuccio & Co.",
   "Plantillas de Excel en español e inglés: ingresos y gastos, facturas, precios, presupuesto, flujo de caja, ventas diarias e impuestos."),
 "custom-spreadsheet": ("hoja-de-excel-a-la-medida",
   "Hoja de Excel a la Medida, Hecha para Ti: Desde $79 | Cuccio & Co.",
   "Dinos qué quieres controlar y hacemos tu hoja de Excel por un precio fijo: $79, $149 o $299. Ves el precio por escrito antes de pagar. En español o inglés."),
 "money-plan": ("plan-de-dinero-personal",
   "Esto Es Lo Que Debes Hacer: Plan para Cuentas, Deudas y Ahorro | Cuccio & Co.",
   "Todo va a estar bien. Primero las cuentas, luego las deudas y después el ahorro. Escribe tres números y mira tu próximo paso, o pide tu Plan de Dinero Personal por $79."),
 "how-we-check-our-numbers": ("como-revisamos-los-numeros",
   "Cómo Revisamos los Números: Impuestos y Sueldos 2027 con su Fuente | Cuccio & Co.",
   "Los números de impuestos y sueldos de 2027 que ya revisamos, con el enlace del IRS, el Seguro Social o Nueva Jersey, y lo que todavía no se ha anunciado."),
 "tools": ("herramientas",
   "Calculadoras y Herramientas de Dinero para Negocios | Cuccio & Co.",
   "Calculadoras de hipoteca, deudas, interés compuesto, presupuesto, impuestos, precios, margen de ganancia, préstamos y millas, más un generador de facturas. En español e inglés."),
 "the-math-behind-your-money": ("matematicas-del-dinero",
   "Las Matemáticas de su Dinero: Interés Compuesto, la Regla del 72 e Inflación | Cuccio & Co.",
   "Solo 29% de los adultos contesta bien la pregunta de interés compuesto. Hicimos las cuentas con datos de la Fed, la BLS y FINRA sobre tarjetas, ahorro e inflación."),
 # Dec 9, 2026: Spanish-first push (articles, trackers, newsletter, NJ guides)
 "newsletter": ("boletin-semanal-de-dinero",
   "El Resumen Semanal de Dinero: Mercados y Dinero Cada Viernes | Cuccio & Co.",
   "Un correo cada viernes con lo que movió los mercados, las tasas y los precios, y qué significa para su dinero. Edición en español."),
 "how-much-should-my-emergency-fund-be": ("cuanto-debe-tener-en-fondo-de-emergencia",
   "¿De Cuánto Debe Ser su Fondo de Emergencia? Saque su Número | Cuccio & Co.",
   "¿Cuánto dinero guardar para emergencias? Sume sus gastos básicos del mes y vea su meta de 3 a 6 meses de gastos y cuánto ahorrar por cheque para llegar."),
 "how-much-to-save-from-each-paycheck": ("cuanto-ahorrar-de-cada-cheque",
   "¿Cuánto Debo Ahorrar de Cada Cheque? Cuentas Simples para 2027 | Cuccio & Co.",
   "Cuánto ahorrar de cada cheque según lo que gana y cada cuánto le pagan, con la regla 50/30/20 y metas de ahorro para 2027."),
 "when-will-i-get-my-tax-refund-2027": ("cuando-llega-mi-reembolso-de-impuestos-2027",
   "¿Cuándo Llega Mi Reembolso de Impuestos en 2027? Fechas y Plazos | Cuccio & Co.",
   "Cuándo llega el reembolso de impuestos en 2027: fechas según cómo presenta y cómo cobra, el retraso por el crédito EITC y cómo ver dónde está su reembolso."),
 "new-year-money-reset-5-steps": ("reinicio-de-dinero-ano-nuevo-5-pasos",
   "Reinicio de Dinero de Año Nuevo: 5 Pasos para Empezar 2027 | Cuccio & Co.",
   "Cinco pasos para ordenar su dinero en enero de 2027: sus números, un presupuesto, el fondo de emergencia, las deudas y el ahorro automático."),
 "fed-tracker": ("tasas-de-interes-de-la-fed",
   "Tasas de Interés de la Fed Hoy: Dónde Están y Qué Sigue | Cuccio & Co.",
   "La tasa de la Reserva Federal hoy, cada decisión de 2026, las próximas reuniones y qué esperan los mercados, con lo que significa para su tarjeta, préstamo e hipoteca."),
 "ask-nick": ("preguntele-a-nick",
   "Pregúntele a Nick: Envíe Su Pregunta de Dinero | Cuccio & Co.",
   "Envíele a Nick su pregunta de dinero: presupuesto, deudas, ahorro, impuestos, precios, la Fed o la bolsa. Las respuestas salen en el Resumen Semanal de Dinero, en español e inglés."),
 "grocery-prices": ("precios-de-comida-y-gasolina",
   "Precios de Comida y Gasolina Hoy: Lo Que Cuestan las Cosas en EE. UU. | Cuccio & Co.",
   "Cuánto cuestan hoy los huevos, la leche, la carne, el café, la gasolina y la electricidad en Estados Unidos: precios promedio, el cambio en un año y desde 2020, y una calculadora de su canasta."),
 "rent-vs-buy-north-jersey": ("alquilar-o-comprar-en-el-norte-de-nueva-jersey",
   "¿Alquilar o Comprar en el Norte de Nueva Jersey? Calculadora para Bergen, Essex, Hudson y Passaic | Cuccio & Co.",
   "¿Le conviene alquilar o comprar en el norte de NJ? Calculadora con precios de casas, rentas e impuestos de Bergen, Essex, Hudson y Passaic y la tasa de hipoteca de hoy. Vea en qué año comprar le gana a alquilar."),
 "north-jersey-number": ("numero-del-norte-de-nueva-jersey",
   "El Número del Norte de NJ de la Semana | Cuccio & Co.",
   "Un número de dinero verificado cada semana para Bergen, Essex, Hudson y Passaic: casas, rentas, impuestos y sueldos, con su fuente. En español e inglés."),
 "north-jersey-money": ("dinero-en-el-norte-de-nueva-jersey",
   "Dinero en el Norte de Nueva Jersey: Bergen, Essex, Hudson y Passaic | Cuccio & Co.",
   "Dinero en el norte de NJ: precios de casas, rentas e impuestos de Bergen, Essex, Hudson y Passaic, más los cambios de 2027, la gasolina, el salario mínimo, impuestos y calculadoras. En español e inglés."),
 "nj-gas-prices": ("precios-de-gasolina-en-nueva-jersey",
   "Precios de la Gasolina en Nueva Jersey: Norte vs Sur vs EE. UU. | Cuccio & Co.",
   "Precio promedio de la gasolina en el norte (Newark) y el sur (Camden) de Nueva Jersey frente a EE. UU.: regular, intermedia y premium y el cambio en un año, con datos del gobierno."),
 "shutdown-watch": ("cierre-del-gobierno",
   "Cierre del Gobierno: ¿Cerrará el Viernes? Qué Significa para Su Dinero | Cuccio & Co.",
   "Los fondos federales se acaban el viernes 11 de diciembre a medianoche. Dónde va la ley temporal en el Congreso y qué significaría un cierre para sueldos, beneficios, viajes y mercados."),
 "inflation-tracker": ("inflacion-en-estados-unidos",
   "Inflación en Estados Unidos Hoy: Cuánto Suben los Precios | Cuccio & Co.",
   "La inflación de Estados Unidos mes a mes: el IPC, los precios de comida, gasolina y vivienda, y qué significa para su presupuesto."),
 "fed-decision-december-2026": ("decision-de-la-fed-diciembre-2026",
   "La Fed Sube las Tasas a 4%–4.25% (9 dic. 2026): Qué Significa para su Dinero | Cuccio & Co.",
   "La Fed subió las tasas un cuarto de punto el 9 de diciembre de 2026, a 4%–4.25%. Qué cambia en tarjetas, préstamos variables, ahorros, CD e hipotecas."),
 "how-to-track-business-expenses-for-taxes": ("como-llevar-el-control-de-gastos-de-un-negocio",
   "Cómo Llevar el Control de Gastos de un Negocio en Excel | Cuccio & Co.",
   "Anote 7 cosas por cada compra y ordénelas por línea del Anexo C. Pruebe el registro en vivo, cópielo a Excel y vea qué pide el IRS como prueba."),
 "how-to-calculate-food-cost-percentage": ("como-calcular-el-costo-de-un-plato-de-comida",
   "Cómo Calcular el Costo de un Plato de Comida | Cuccio & Co.",
   "Sume lo que cuesta cada ingrediente y divida entre el precio del menú. Calcule el costo de su plato, el porcentaje y el precio de venta."),
 "how-to-save-10000-in-6-months": ("como-ahorrar-10000-dolares-en-6-meses",
   "Cómo Ahorrar $10,000 en 6 Meses: Cuánto por Cheque | Cuccio & Co.",
   "Para ahorrar 10,000 dólares en 6 meses: $1,667 al mes, $769 cada dos semanas o $385 por semana. Vea su número por cheque y si es realista."),
 "52-week-money-challenge": ("reto-de-las-52-semanas-de-ahorro",
   "Reto de las 52 Semanas de Ahorro 2027 en Dólares | Cuccio & Co.",
   "Junte $1,378, $5,000 o $10,000 en 52 semanas. Escoja su meta e imprima la tabla 2027 con fechas, por semana o por cheque."),
 "how-to-make-a-budget-in-excel": ("como-hacer-un-presupuesto-en-excel",
   "Cómo Hacer un Presupuesto en Excel, Paso a Paso | Cuccio & Co.",
   "Arme su presupuesto mensual en Excel en 7 pasos: categorías, SUMA, lo que le queda, % del pago y presupuesto vs. real con SUMAR.SI. Hoja de ejemplo."),
 "how-to-lower-credit-card-interest-rate": ("como-bajar-la-tasa-de-interes-de-la-tarjeta",
   "Cómo Bajar la Tasa de Interés de su Tarjeta de Crédito | Cuccio & Co.",
   "Llamar y pedir, un programa de dificultad, una transferencia al 0% o un consejero de crédito. Cuánto ahorra cada uno, con calculadora y qué decir en la llamada."),
 "debt-snowball-vs-avalanche": ("metodo-bola-de-nieve-vs-avalancha",
   "Método Bola de Nieve vs. Avalancha: ¿Cuál Es Mejor? | Cuccio & Co.",
   "Bola de nieve paga primero la deuda más pequeña; avalancha, la de tasa más alta. Ejemplo con números, calculadora lado a lado y cuándo gana cada uno."),
 "how-much-does-a-quinceanera-cost": ("cuanto-cuesta-una-quinceanera",
   "¿Cuánto Cuesta una Quinceañera en EE. UU.? Unos $28,000 | Cuccio & Co.",
   "Una quinceañera en EE. UU. costaba en promedio $21,781 (encuesta de Mi Padrino), unos $28,000 en dólares de hoy. Calculadora: lo que cubren los padrinos y cuánto ahorrar al mes y por cheque."),
 "three-kings-day-2027": ("dia-de-reyes-2027",
   "Día de Reyes 2027: Fecha y Cuánto Gastar en Regalos | Cuccio & Co.",
   "El Día de Reyes 2027 es el miércoles 6 de enero. Cómo repartir un solo presupuesto entre Navidad y Reyes, con calculadora por niño. Las familias latinas piensan gastar $1,821 esta temporada (BMO)."),
 "how-much-to-spend-on-christmas-per-person": ("cuanto-gastar-en-navidad",
   "¿Cuánto Gastar en Navidad? Regalos por Persona en 2026 | Cuccio & Co.",
   "Cuánto gastar en regalos de Navidad por persona en 2026: el promedio de $1,011 (Gallup) da unos $180 para la pareja, $135 por hijo, $90 para los padres y $45 por amigo. Calculadora para su lista."),
 "how-much-does-christmas-dinner-cost-2026": ("cuanto-cuesta-la-cena-de-navidad-2026",
   "¿Cuánto Cuesta la Cena de Navidad en 2026? Unos $68 para 8 | Cuccio & Co.",
   "Una cena de Navidad con jamón para 8 cuesta unos $68 en comida con los precios promedio de EE. UU. de noviembre de 2026 (BLS), unos $8.45 por persona y 5% menos que el año pasado. Calculadora para sus invitados."),
 "inflation-report-november-2026": ("informe-de-inflacion-noviembre-2026",
   "Informe de Inflación Nov. 2026: Precios Suben 3.7%. Qué Significa para Usted | Cuccio & Co.",
   "El IPC de noviembre de 2026: precios 3.7% más altos que hace un año y 0.1% más bajos en el mes. La gasolina cayó 8.6% pero sube 22.2% en un año. Qué significa para la comida, la renta, el carro y la Fed."),
 "what-a-fed-rate-hike-means-for-you": ("que-pasa-cuando-la-fed-sube-las-tasas",
   "¿Qué Pasa Cuando la Fed Sube las Tasas de Interés? Tarjetas, Préstamos e Hipotecas | Cuccio & Co.",
   "Qué cambia para usted cuando la Reserva Federal sube las tasas: tarjetas de crédito, préstamos de auto, ahorros e hipotecas, con ejemplos en dólares."),
 "tax-dates-2027": ("fechas-de-impuestos-2027",
   "Fechas de Impuestos 2027: Calendario del IRS y de Nueva Jersey | Cuccio & Co.",
   "Todas las fechas límite de impuestos de 2027: W-2 y 1099, pagos trimestrales, la declaración de abril y las fechas de Nueva Jersey. Añádalas a su calendario."),
 "stock-market-tracker": ("bolsa-de-valores-hoy",
   "Bolsa de Valores Hoy en Vivo: S&P 500, Dow y Nasdaq | Cuccio & Co.",
   "Cómo va la bolsa hoy, en vivo: S&P 500, Dow Jones, Nasdaq y las acciones que más se mueven, más su propia watchlist."),
 "economic-calendar": ("calendario-economico-2027",
   "Calendario Económico 2027: Reuniones de la Fed, Empleo, IPC y Feriados | Cuccio & Co.",
   "Las fechas que mueven los mercados en 2027: reuniones de la Fed, el informe de empleo, la inflación (IPC) y los días que cierra la bolsa."),
 "1099-nec-guide-2026": ("formulario-1099-nec-2026",
   "Formulario 1099-NEC 2026: Quién lo Recibe, la Regla de $2,000 y la Fecha Límite | Cuccio & Co.",
   "Guía del 1099-NEC para 2026 en español: a quién se le envía, el nuevo mínimo de $2,000, la fecha límite del 1 de febrero de 2027 y cómo prepararlo."),
 "employee-or-contractor-new-jersey": ("empleado-o-contratista-nueva-jersey",
   "¿Empleado o Contratista Independiente en Nueva Jersey? La Prueba ABC | Cuccio & Co.",
   "Cómo saber si un trabajador es empleado o contratista independiente en Nueva Jersey: la prueba ABC explicada en palabras sencillas, con ejemplos."),
 "how-to-pay-yourself-single-member-llc": ("como-pagarse-a-si-mismo-en-una-llc",
   "¿Cómo Pagarse a Sí Mismo en una LLC de un Solo Dueño? | Cuccio & Co.",
   "Cómo pagarse desde una LLC de un solo dueño: retiros del dueño, cuánto apartar para impuestos y cuándo conviene una S corp, en palabras sencillas."),
 "what-is-a-profit-and-loss-statement": ("que-es-un-estado-de-ganancias-y-perdidas",
   "¿Qué Es un Estado de Ganancias y Pérdidas (P&L)? Con Ejemplo | Cuccio & Co.",
   "Qué es un estado de ganancias y pérdidas, cómo leerlo y un ejemplo mensual para un negocio pequeño, en palabras sencillas."),
 "nj-minimum-wage-calculator": ("salario-minimo-nueva-jersey-2027",
   "Salario Mínimo de Nueva Jersey 2027 ($16.48 por Hora): Calculadora | Cuccio & Co.",
   "El salario mínimo de Nueva Jersey en 2027 es $16.48 la hora. Vea el pago por semana, por mes y por año, y las tarifas para cada tipo de trabajo."),
 "nj-employee-cost-calculator": ("costo-de-un-empleado-nueva-jersey",
   "Costo Real de un Empleado en Nueva Jersey (Calculadora 2027) | Cuccio & Co.",
   "Cuánto cuesta de verdad un empleado en Nueva Jersey en 2027: sueldo, Seguro Social, Medicare, desempleo y otros costos del empleador, por hora y por año."),
 "new-jersey-sales-tax-basics": ("impuesto-de-ventas-nueva-jersey",
   "Impuesto de Ventas de Nueva Jersey (6.625%): Comida, Restaurantes y Servicios | Cuccio & Co.",
   "Lo básico del impuesto de ventas de Nueva Jersey: qué lleva 6.625%, qué comida no paga, restaurantes, servicios y cómo cobrarlo bien."),
 "tax-season": ("temporada-de-impuestos",
   "Temporada de Impuestos: Prepárese para el 31 de Enero (W-2 y 1099-NEC) | Cuccio & Co.",
   "Todo para la temporada de impuestos: W-2 y 1099-NEC antes del 31 de enero, fechas, listas y plantillas, en español e inglés."),
 "excel-for-beginners": ("excel-para-principiantes",
   "Excel para Principiantes: Cómo Usar una Plantilla de Excel | Cuccio & Co.",
   "¿Nunca ha usado Excel? Abra el archivo, escriba en las celdas amarillas y guarde. Practique aquí mismo, y vea cómo usar Google Sheets si no tiene Excel."),
 "new-jersey-money-changes-2027": ("cambios-de-dinero-en-nueva-jersey-2027",
   "Cambios de Dinero en Nueva Jersey en 2027: Salario Mínimo, Peajes, Impuestos | Cuccio & Co.",
   "Cada cambio de dinero de 2027 en Nueva Jersey con la fecha y los dólares: salario mínimo de $16.48, descuentos del cheque, gasolina, peajes, PATH, NJ Transit y crédito por hijos."),
 "stay-or-leave-new-jersey": ("quedarse-o-irse-de-nueva-jersey",
   "¿Quedarse en Nueva Jersey o Irse? Impuestos y Sueldo Comparados | Cuccio & Co.",
   "¿Quedarse en Nueva Jersey o irse? Los números reales: impuesto a la propiedad de $14,200 en Bergen contra $4,271 en EE. UU., impuesto sobre el ingreso contra Florida, Pensilvania y Carolina del Norte, y lo que se pierde en sueldo."),
 "big-money-debates": ("grandes-debates-de-dinero",
   "Grandes Debates de Dinero: Alquilar o Comprar, Universidad, NYC o Jersey | Cuccio & Co.",
   "Los videos de Nick donde escoge un lado: alquilar o comprar, deuda de universidad, tarjetas de crédito, trabajo extra o aumento, quedarse o irse de Nueva Jersey y más. Primero los números, después su opinión."),
 "watch": ("en-vivo",
   "En Vivo: Noticias de Dinero y Mercados | Cuccio & Co.",
   "Cuccio & Co. en vivo: las noticias de negocios, mercados y dinero de la semana, y respuestas a sus preguntas. En YouTube y Twitch."),
}


BASE = "https://cuccioandco.com/"
TODAY = "2026-12-09"

# Sample text inside a page's tool that the ES dictionary does not cover, per English slug
EXTRA = {
    "tools": [('href="/2027-money-reset"', 'href="/es/reinicio-de-dinero-2027"'), ('href="/rent-vs-buy-north-jersey"', 'href="/es/alquilar-o-comprar-en-el-norte-de-nueva-jersey"'), ('href="/2027-paycheck-calculator"', 'href="/es/calculadora-de-sueldo-neto-2027"'), ('href="/retirement-calculator"', 'href="/es/calculadora-de-jubilacion"'), ('href="/holiday-gift-budget-calculator"', 'href="/es/calculadora-de-presupuesto-de-regalos"'), ('href="/net-worth-calculator"', 'href="/es/calculadora-de-patrimonio-neto"'), ('href="/cost-of-doing-business-calculator"', 'href="/es/calculadora-costo-de-hacer-negocio"')],
    "templates": [('<img src="/img/start-2027.jpg"', '<img src="/img/start-2027-es.jpg"')],
    "newsletter": [('placeholder="you@email.com"', 'placeholder="su@correo.com"')],
    "invoice-maker": [
        ('value="Your Business LLC"', 'value="Su Negocio LLC"'),
        ("123 Main St, Hackensack, NJ\nyou@email.com", "123 Main St, Hackensack, NJ\nsu@correo.com"),
        ("Client name\nClient address or email", "Nombre del cliente\nDirección o correo del cliente"),
        ("Thank you for your business! Pay by Zelle, check or card.", "¡Gracias por su preferencia! Pague con Zelle, cheque o tarjeta."),
        ('<option value="es">Español</option>', '<option value="es" selected>Español</option>'),
        ('placeholder="Description" class="d" aria-label="Description"', 'placeholder="Descripción" class="d" aria-label="Descripción"'),
        ('aria-label="Quantity"', 'aria-label="Cantidad"'),
        ('class="p" aria-label="Price"', 'class="p" aria-label="Precio"'),
        ('aria-label="Remove"', 'aria-label="Quitar"'),
        ("addItem('Service or product',1,150);addItem('Materials',2,25);", "addItem('Servicio o producto',1,150);addItem('Materiales',2,25);"),
        ("Made with cuccioandco.com", "Hecha con cuccioandco.com"),
    ],
    "loan-calculator": [
        ('<option value="12" data-t="y12">1 year</option>', '<option value="12" data-t="y12">1 año</option>'),
        ('<option value="24" data-t="y24">2 years</option>', '<option value="24" data-t="y24">2 años</option>'),
        ('<option value="36" data-t="y36">3 years</option>', '<option value="36" data-t="y36">3 años</option>'),
        ('<option value="48" data-t="y48">4 years</option>', '<option value="48" data-t="y48">4 años</option>'),
        ('<option value="60" selected data-t="y60">5 years</option>', '<option value="60" selected data-t="y60">5 años</option>'),
        ('<option value="84" data-t="y84">7 years</option>', '<option value="84" data-t="y84">7 años</option>'),
        ('<option value="120" data-t="y120">10 years</option>', '<option value="120" data-t="y120">10 años</option>'),
        ('aria-label="Principal and interest paid each year"', 'aria-label="Capital e interés pagados cada año"'),
        ("title=\"Year '+(k+1)+'\"", "title=\"Año '+(k+1)+'\""),
    ],
    "mileage-calculator": [
        ('aria-label="Business miles"', 'aria-label="Millas de negocio"'),
        ('aria-label="Rate per mile"', 'aria-label="Tarifa por milla"'),
        ('aria-label="Business miles, January to June"', 'aria-label="Millas de negocio, enero a junio"'),
        ('aria-label="Business miles, July to December"', 'aria-label="Millas de negocio, julio a diciembre"'),
    ],
    "watch": [
        ('title="Cuccio &amp; Co. live on YouTube"', 'title="Cuccio &amp; Co. en vivo en YouTube"'),
        ('title="Latest Cuccio &amp; Co. videos"', 'title="Videos recientes de Cuccio &amp; Co."'),
        ('title="Cuccio &amp; Co. on Twitch"', 'title="Cuccio &amp; Co. en Twitch"'),
    ],
}

# Shared chrome that is not in the page's ES dictionary
CHROME = [
    ("Questions about a template? Ask our assistant, any time.", "¿Preguntas sobre una plantilla? Pregunte a nuestro asistente, a cualquier hora."),
    ("doing business as Cuccio &amp; Co.", "que opera como Cuccio &amp; Co."),
    ('<a href="/accessibility">Accessibility</a>', '<a href="/accessibility?lang=es">Accesibilidad</a>'),
    ("Support Cuccio &amp; Co. ♥", "Apoye a Cuccio &amp; Co. ♥"),
]


def es_url(slug):
    return BASE + "es/" + PAGES[slug][0]


def alt_links(slug):
    en = BASE + slug
    return ('<link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="es" href="%s">'
            '<link rel="alternate" hreflang="x-default" href="%s">') % (en, es_url(slug), en)


def build(slug):
    es_slug, title, desc = PAGES[slug]
    src = open(R + slug + ".html", encoding="utf-8").read()
    ES = json.loads(re.search(r"const ES=(\{.*?\});\n", src, re.S).group(1))
    s = src
    # head
    s = re.sub(r'<html lang="[^"]*"', '<html lang="es"', s, count=1)
    s = re.sub(r"<title>.*?</title>", "<title>" + html.escape(title, quote=False) + "</title>", s, count=1, flags=re.S)
    for pat in [r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*']:
        s = re.sub(pat, lambda m: m.group(1) + html.escape(desc), s)
    for pat in [r'(<meta property="og:title" content=")[^"]*', r'(<meta name="twitter:title" content=")[^"]*']:
        s = re.sub(pat, lambda m: m.group(1) + html.escape(title), s)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % es_url(slug), s, count=1)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + es_url(slug), s)
    s = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", s)
    s = s.replace("</head>", alt_links(slug) + '<meta property="og:locale" content="es_US">\n</head>', 1)
    # open in Spanish; EN button goes to the English URL (the in-page EN dict would hold Spanish here)
    s, n1 = re.subn(r"let l='en';try\{.*?\}catch\(e\)\{\}", "let l='es';", s, count=1, flags=re.S)
    s, n2 = re.subn(r"document\.getElementById\('lang'\)\.onclick=\(\)=>set\([^;]*\);",
                    "document.getElementById('lang').onclick=()=>{try{localStorage.setItem('lang','en')}catch(e){}location.href='/%s'};" % slug, s, count=1)
    assert n1 == 1 and n2 == 1, (slug, n1, n2)
    for en_txt, es_txt in CHROME:
        s = s.replace(en_txt, es_txt)
    for en_txt, es_txt in EXTRA.get(slug, []):
        assert en_txt in s, (slug, en_txt)
        s = s.replace(en_txt, es_txt)
    # Weekly Money Brief sign-up box on every Spanish page
    if "/nl.js" not in s and 'id="newsletter"' not in s:
        s = s.replace("</body>", '<script src="/nl.js" defer></script>\n</body>', 1)
    # bake the Spanish text in
    soup = BeautifulSoup(s, "html.parser")
    for el in soup.find_all(attrs={"data-t": True}):
        k = el["data-t"]
        if k in ES:
            el.clear()
            for c in list(BeautifulSoup(ES[k], "html.parser").contents):
                el.append(c)
    b = soup.find(id="lang")
    if b is not None and b.name == "button":
        b.string = "EN"
    for a in soup.find_all("a", href=True):
        m = re.match(r"^(?:https://cuccioandco\.com)?/(?:es/)?([a-z0-9-]+)(\.html)?([?#].*)?$", a["href"])
        if m and m.group(1) in PAGES:
            a["href"] = "/es/" + PAGES[m.group(1)][0] + (m.group(3) or "")
    out = str(soup)
    os.makedirs(R + "es", exist_ok=True)
    open(R + "es/" + es_slug + ".html", "w", encoding="utf-8").write(out)
    # old /es/<english slug> address: point it at the new Spanish URL
    if es_slug != slug and os.path.exists(R + "es/" + slug + ".html"):
        open(R + "es/" + slug + ".html", "w", encoding="utf-8").write(redirect_stub(es_url(slug)))
    # English page: hreflang pair pointing at the Spanish URL
    src2 = re.sub(r'(?:<link rel="alternate" hreflang="[^"]*" href="[^"]*">)+\n?', "", src)
    src2 = src2.replace("</head>", alt_links(slug) + "\n</head>", 1)
    if src2 != src:
        open(R + slug + ".html", "w", encoding="utf-8").write(src2)
    return slug


def redirect_stub(url):
    return ('<!DOCTYPE html>\n<html lang="es"><head><meta charset="utf-8"><title>Cuccio &amp; Co.</title>'
            '<meta name="robots" content="noindex"><link rel="canonical" href="%s">'
            '<meta http-equiv="refresh" content="0; url=%s">'
            '<script>location.replace(%s+location.search+location.hash)</script></head>'
            '<body><a href="%s">%s</a></body></html>\n') % (url, url, json.dumps(url), url, url)


if __name__ == "__main__":
    # Optional English slugs: rebuild only those (scripts that rewrite an English page call this with their slug)
    import sys
    done = [build(k) for k in (sys.argv[1:] or PAGES) if k in PAGES]
    sm = open(R + "sitemap.xml", encoding="utf-8").read()
    for k in done:  # drop the old English-slug Spanish URLs
        if PAGES[k][0] != k:
            sm = re.sub(r"[ \t]*<url><loc>%ses/%s</loc>.*?</url>\n" % (re.escape(BASE), re.escape(k)), "", sm)
    add = "".join("  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (es_url(k), TODAY) for k in done if es_url(k) + "<" not in sm)
    sm = sm.replace("</urlset>", add + "</urlset>")
    open(R + "sitemap.xml", "w", encoding="utf-8").write(sm)
    print(len(done), "pages")
