"""Spanish money news hub: cuccioandco.com/es/noticias.
add_edition(d): puts the Spanish version of a Morning Brief edition (same JSON as add_brief.py) at the top, keeps 30.
refresh_guides(): rebuilds the "Guías" list from the A list in article.js (entries with a Spanish title).
Run alone to refresh the guide list: python3 scripts/noticias.py"""
import json, html, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
P = R + 'es/noticias.html'
TOPIC = {'markets': 'Mercados', 'tax': 'Impuestos', 'money': 'Finanzas', 'people': 'Contratar'}

# English slug -> Spanish URL slug, read from build_spanish_pages.py (pages with their own Spanish address)
ES_SLUG = dict(re.findall(r'^ "([a-z0-9-]+)": \("([a-z0-9-]+)"', open(R + 'scripts/build_spanish_pages.py', encoding='utf-8').read(), re.M))
def _es_url(path):  # /fed-tracker -> /es/tasas-de-interes-de-la-fed, else /page?lang=es
    s = path.strip('/').removesuffix('.html')
    return f'/es/{ES_SLUG[s]}' if s in ES_SLUG else f'{path}?lang=es'

def _li(xs): return ''.join(f'<li>{x}</li>' for x in xs)
def _es_links(t):  # keep readers in Spanish on bilingual pages
    return re.sub(r'href="(/[^"#?]*)(#[^"]*)?"', lambda m: f'href="{_es_url(m.group(1))}{m.group(2) or ""}"' if not m.group(1).startswith('/es/') else m.group(0), t)

def block(d):
    src = ' · '.join(f'<a href="{u}" rel="noopener" target="_blank">{html.escape(n)}</a>' for n, u in d['sources'])
    sec = lambda h, k: f'<h3>{h}</h3><ul>{_li(d[k + "_es"])}</ul>' if d.get(k + '_es') else ''
    return (f'<article class="rc" id="b{d["date"]}"><p class="rcd">{d["label_es"]}</p><h2>{d["title_es"]}</h2>'
            + sec('Cómo Está el Mercado', 'stand') + sec('Las Noticias', 'news') + sec('En la Agenda', 'cal')
            + f'<p class="rcb"><b>Para su Dinero:</b> {_es_links(d["angle_es"])}</p><p class="sig">— Nick</p>'
            + f'<p class="rcs">Fuentes: {src}</p></article>\n')

def add_edition(d):
    s = open(P, encoding='utf-8').read()
    s = re.sub(r'<article class="rc" id="b%s">.*?</article>\n?' % re.escape(d['date']), '', s, flags=re.S)
    s = s.replace('<!--NOTICIAS-->', '<!--NOTICIAS-->\n' + block(d), 1)
    head, sep, rest = s.partition('<!--NOTICIAS-->\n')
    for old in re.findall(r'<article class="rc" id="b[^"]+">.*?</article>\n?', rest, flags=re.S)[30:]:
        rest = rest.replace(old, '', 1)
    s = re.sub(r'"dateModified": "[0-9-]+"', f'"dateModified": "{d["date"]}"', head + sep + rest)
    open(P, 'w', encoding='utf-8').write(s)
    sm = R + 'sitemap.xml'; t = open(sm, encoding='utf-8').read()
    t = re.sub(r'(<loc>https://cuccioandco.com/es/noticias</loc>)(<lastmod>[0-9-]+</lastmod>)?', rf'\1<lastmod>{d["date"]}</lastmod>', t)
    open(sm, 'w', encoding='utf-8').write(t)

def refresh_guides():
    a = open(R + 'article.js', encoding='utf-8').read()
    rows = re.findall(r'\["([^"]+)", "(\w+)", "[^"]*", "([^"]+)"\]', a)
    items = ''.join(f'<li><a href="{_es_url("/" + slug)}"><small>{TOPIC.get(tp, "Guía")}</small>{html.escape(es)}</a></li>'
                    for slug, tp, es in rows[:12])
    s = open(P, encoding='utf-8').read()
    s = re.sub(r'<!--GUIAS-->.*?<!--/GUIAS-->', f'<!--GUIAS--><ul class="gl">{items}</ul><!--/GUIAS-->', s, flags=re.S)
    open(P, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    refresh_guides(); print('guides refreshed')
