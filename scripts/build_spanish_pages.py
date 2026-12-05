"""Static Spanish copies of key Cuccio & Co. pages at /es/<slug> so Google can index Spanish.
# Re-run after editing any English page listed in PAGES: python3 scripts/build_spanish_pages.py
Each copy has the ES strings baked in, lang="es", its own title/description/canonical,
hreflang pairs with the English page, opens in Spanish, and its EN button goes to the English URL."""
import json, re, os, html
from bs4 import BeautifulSoup

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
PAGES = {
 "watch": ("En Vivo: Noticias de Dinero, Así de Fácil | Cuccio & Co.",
   "Vea a Cuccio & Co. en vivo: las noticias de negocios y dinero de la semana en palabras sencillas, y respuestas a sus preguntas de dinero. En vivo en YouTube y Twitch."),
 "templates": ("Plantillas de Excel para el Dinero de su Negocio (Español + Inglés) | Cuccio & Co.",
   "Plantillas de Excel para cualquier negocio: ingresos y gastos, facturas, precios, presupuesto, flujo de caja e impuestos. Llene las celdas amarillas y la cuenta se hace sola."),
 "tools": ("Herramientas y Calculadoras para Negocios | Cuccio & Co.",
   "Calculadoras para negocios e independientes: precios, margen y recargo, facturas, impuestos, préstamos y flujo de caja. En español e inglés."),
 "tax-calculator": ("¿Cuánto Debo Apartar para Impuestos? Calculadora para Trabajadores por Cuenta Propia en NJ | Cuccio & Co.",
   "Calculadora para personas que trabajan por cuenta propia y dueños de negocio en Nueva Jersey: vea cuánto de su ganancia apartar para impuestos cada mes."),
 "pricing-calculator": ("¿Cuánto Debo Cobrar? Calculadora de Precios para Negocios | Cuccio & Co.",
   "Calculadora de precios para negocios e independientes: anote sus costos, horas, gastos fijos y margen deseado para encontrar el precio que debe cobrar."),
 "break-even-calculator": ("Calculadora de Punto de Equilibrio para Pequeños Negocios | Cuccio & Co.",
   "Calculadora de punto de equilibrio: anote sus gastos del mes, su precio y su costo por venta. Vea cuántas ventas necesita para cubrir todo y para ganar lo que quiere."),
 "mileage-calculator": ("Calculadora de Deducción por Millas 2026 (IRS 72.5¢ por Milla) | Cuccio & Co.",
   "Anote sus millas de negocio y vea su deducción por millas de 2026 con la tarifa del IRS de 72.5 centavos por milla. En español e inglés."),
 "invoice-maker": ("Crear Facturas para su Negocio (Español e Inglés) | Cuccio & Co.",
   "Haga una factura en un minuto e imprímala o guárdela como PDF. Facturas para independientes y negocios, en español e inglés."),
 "excel-income-expense-template": ("Plantilla de Excel de Ingresos y Gastos para Pequeños Negocios | Kit de Dinero | Cuccio & Co.",
   "Control de ingresos y gastos, facturas, calculadora de precios, presupuesto, flujo de caja y apartado para impuestos en un kit de Excel. En español e inglés. $29."),
 "excel-business-templates-bundle": ("Paquete de Plantillas de Excel para Negocios: 14 Plantillas | Cuccio & Co.",
   "Todas las plantillas de Excel de Cuccio & Co. en una descarga: ingresos y gastos, facturas, precios, presupuesto, flujo de caja, impuestos, costos por trabajo, reservas y más. $49."),
 "year-end-close-out-kit": ("Plantilla de Excel para Cerrar el Año + Lista de 1099 y Registro de Millas | Cuccio & Co.",
   "Cierre el año de su negocio en un archivo de Excel: lista de 14 pasos, resumen del año, lista de contratistas para el 1099, registro de millas y una página para su preparador. $19."),
 "mileage-log-template": ("Plantilla de Registro de Millas para Negocios (Excel) | Cuccio & Co.",
   "Registro de millas en Excel: fecha, viaje, motivo, odómetro o millas, botón de ida y vuelta, deducción en cada fila y resumen mensual. En español e inglés. $9."),
 "cash-sales-log-template": ("Plantilla de Registro Diario de Efectivo y Ventas (Excel) | Cuccio & Co.",
   "Registro diario en Excel: ventas en efectivo, con tarjeta y otras, sobrante o faltante en la caja, depósitos pendientes y resumen mensual. En español e inglés. $9."),
 "trade-journal-template": ("Plantilla de Excel: Diario de Operaciones (Trading) | Cuccio & Co.",
   "Diario de operaciones en Excel para acciones y opciones: registro de 500 operaciones, porcentaje de aciertos, factor de ganancia, resultados por estrategia y gráfica mensual. En español e inglés. $19."),
 "self-employed-tax-tracker-template": ("Control de Apartado para Impuestos por Cuenta Propia (Excel, Nueva Jersey) | Cuccio & Co.",
   "Control en Excel para los impuestos de quien trabaja por cuenta propia en Nueva Jersey: cuánto apartar cada mes, si va adelantado o atrasado y sus 4 pagos trimestrales. $7."),
}


def alt_links(slug):
    en = "https://cuccioandco.com/" + slug
    es = "https://cuccioandco.com/es/" + slug
    return ('<link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="es" href="%s">'
            '<link rel="alternate" hreflang="x-default" href="%s">') % (en, es, en)


def build(slug):
    title, desc = PAGES[slug]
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
    s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://cuccioandco.com/es/%s">' % slug, s, count=1)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + "https://cuccioandco.com/es/" + slug, s)
    s = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", s)
    s = s.replace("</head>", alt_links(slug) + '<meta property="og:locale" content="es_US">\n</head>', 1)
    # open in Spanish; EN button goes to the English URL (the in-page EN dict would hold Spanish here)
    s, n1 = re.subn(r"let l='en';try\{.*?\}catch\(e\)\{\}", "let l='es';", s, count=1, flags=re.S)
    s, n2 = re.subn(r"document\.getElementById\('lang'\)\.onclick=\(\)=>set\([^;]*\);",
                    "document.getElementById('lang').onclick=()=>{try{localStorage.setItem('lang','en')}catch(e){}location.href='/%s'};" % slug, s, count=1)
    assert n1 == 1 and n2 == 1, (slug, n1, n2)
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
        h = a["href"]
        m = re.match(r"^/([a-z0-9-]+)(\.html)?([?#].*)?$", h)
        if m and m.group(1) in PAGES:
            a["href"] = "/es/" + m.group(1) + (m.group(3) or "")
    out = str(soup)
    os.makedirs(R + "es", exist_ok=True)
    open(R + "es/" + slug + ".html", "w", encoding="utf-8").write(out)
    # English page: add hreflang pair
    if 'hreflang="es"' not in src:
        src = src.replace("</head>", alt_links(slug) + "\n</head>", 1)
        open(R + slug + ".html", "w", encoding="utf-8").write(src)
    return slug


if __name__ == "__main__":
    done = [build(k) for k in PAGES]
    sm = open(R + "sitemap.xml", encoding="utf-8").read()
    add = "".join("  <url><loc>https://cuccioandco.com/es/%s</loc><lastmod>2026-12-04</lastmod></url>\n" % k for k in done if "/es/%s<" % k not in sm)
    sm = sm.replace("</urlset>", add + "</urlset>")
    open(R + "sitemap.xml", "w", encoding="utf-8").write(sm)
    print(len(done), "pages")
