"""Add an edition of The Morning Brief to cuccioandco.com/morning-brief.
Usage: python3 scripts/add_brief.py brief.json
brief.json = {"date":"2026-12-07","label_en":"Monday, Dec. 7, 2026","label_es":"Lunes 7 de diciembre de 2026",
 "title_en":"...","title_es":"...",
 "stand_en":["<b>S&amp;P 500:</b> ..."],"stand_es":[...],      # Where markets stand (last close, with numbers)
 "news_en":["<b>Headline.</b> One or two sentences."],"news_es":[...],  # What's News, 3-4 items
 "cal_en":["<b>8:30 a.m.</b> ..."],"cal_es":[...],             # On the Calendar today (ET)
 "angle_en":"...","angle_es":"...",                              # The Money Angle: one practical, general line
 "teaser_en":"one line for socials","teaser_es":"...",
 "sources":[["AP via WTOP","https://..."]]}
Also adds the Spanish edition to es/noticias.html (scripts/noticias.py).
Puts the edition at the top, replaces an edition with the same date, keeps the newest 30,
and updates the page's dateModified and the sitemap lastmod. Safe to re-run."""
import json, sys, html, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
d = json.load(open(sys.argv[1], encoding='utf-8'))

def li(xs): return ''.join(f'<li>{x}</li>' for x in xs)
def two(en, es, tag='span'): return f'<{tag} class="en">{en}</{tag}><{tag} class="es">{es}</{tag}>'
def sec(h_en, h_es, key):
    if not d.get(key + '_en'): return ''
    return (f'<h3>{two(h_en, h_es)}</h3><ul class="en">{li(d[key + "_en"])}</ul><ul class="es">{li(d[key + "_es"])}</ul>')

src = ' · '.join(f'<a href="{u}" rel="noopener" target="_blank">{html.escape(n)}</a>' for n, u in d['sources'])
block = (f'<article class="rc" id="b{d["date"]}"><p class="rcd">{two(d["label_en"], d["label_es"])}</p>'
         f'<h2>{two(d["title_en"], d["title_es"])}</h2>'
         + sec('Where Markets Stand', 'Cómo Está el Mercado', 'stand')
         + sec("What's News", 'Las Noticias', 'news')
         + sec('On the Calendar', 'En la Agenda', 'cal')
         + f'<p class="rcb"><b class="en">The Money Angle:</b><b class="es">Para su Dinero:</b> {two(d["angle_en"], d["angle_es"])}</p>'
         + f'<p class="sig">— Nick</p>'
         + f'<p class="rcs"><span class="en">Sources:</span><span class="es">Fuentes:</span> {src}</p></article>\n')

p = R + 'morning-brief.html'; s = open(p, encoding='utf-8').read()
s = re.sub(r'<article class="rc" id="b%s">.*?</article>\n?' % re.escape(d['date']), '', s, flags=re.S)
s = s.replace('<!--BRIEFS-->', '<!--BRIEFS-->\n' + block, 1)
head, sep, rest = s.partition('<!--BRIEFS-->\n')
arts = re.findall(r'<article class="rc" id="b[^"]+">.*?</article>\n?', rest, flags=re.S)
for old in arts[30:]: rest = rest.replace(old, '', 1)
s = head + sep + rest
s = re.sub(r'"dateModified": "[0-9-]+"', f'"dateModified": "{d["date"]}"', s)
open(p, 'w', encoding='utf-8').write(s)

sm = R + 'sitemap.xml'; t = open(sm, encoding='utf-8').read()
t = re.sub(r'(<loc>https://cuccioandco.com/morning-brief</loc>)(<lastmod>[0-9-]+</lastmod>)?', rf'\1<lastmod>{d["date"]}</lastmod>', t)
open(sm, 'w', encoding='utf-8').write(t)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noticias  # Spanish hub cuccioandco.com/es/noticias gets the same edition in Spanish
noticias.add_edition(d); noticias.refresh_guides()
print('added', d['date'])
