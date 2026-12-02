"""Add a daily market recap to cuccioandco.com.
Usage: python3 scripts/add_recap.py recap.json
recap.json = {"date":"2026-12-02","label_en":"Wednesday, Dec 2","label_es":"Miércoles 2 de dic.",
 "title_en":"...","title_es":"...","bullets_en":[...],"bullets_es":[...],
 "biz_en":"...","biz_es":"...","teaser_en":"...","teaser_es":"...",
 "sources":[["AP via WTOP","https://..."]]}
Adds the recap to the top of market-recap.html and updates the homepage teaser. Safe to re-run for the same date (replaces it)."""
import json, sys, html, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
d = json.load(open(sys.argv[1], encoding='utf-8'))
e = lambda s: s  # content is trusted HTML-light text written by us
def block():
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    src = ' · '.join(f'<a href="{u}" rel="noopener" target="_blank">{html.escape(n)}</a>' for n, u in d['sources'])
    return (f'<article class="rc" id="r{d["date"]}"><p class="rcd"><span class="en">{d["label_en"]}</span><span class="es">{d["label_es"]}</span></p>'
            f'<h2><span class="en">{d["title_en"]}</span><span class="es">{d["title_es"]}</span></h2>'
            f'<ul class="en">{li(d["bullets_en"])}</ul><ul class="es">{li(d["bullets_es"])}</ul>'
            f'<p class="rcb"><b class="en">What it means for your business:</b><b class="es">Lo que significa para su negocio:</b> '
            f'<span class="en">{d["biz_en"]}</span><span class="es">{d["biz_es"]}</span></p>'
            f'<p class="rcs"><span class="en">Sources:</span><span class="es">Fuentes:</span> {src}</p></article>\n')
p = R + 'market-recap.html'; s = open(p, encoding='utf-8').read()
s = re.sub(r'<article class="rc" id="r%s">.*?</article>\n?' % re.escape(d['date']), '', s, flags=re.S)
s = s.replace('<!--RECAPS-->', '<!--RECAPS-->\n' + block(), 1)
open(p, 'w', encoding='utf-8').write(s)
h = R + 'index.html'; t = open(h, encoding='utf-8').read()
teaser = (f'<!--RECAP-TEASER--><a class="rct" href="/market-recap#r{d["date"]}"><b class="en">Today\'s Market Recap · {d["label_en"]}</b><b class="es">Resumen del Mercado · {d["label_es"]}</b>'
          f'<span class="en">{d["teaser_en"]}</span><span class="es">{d["teaser_es"]}</span><em class="en">Read the recap →</em><em class="es">Leer el resumen →</em></a><!--/RECAP-TEASER-->')
t = re.sub(r'<!--RECAP-TEASER-->.*?<!--/RECAP-TEASER-->', teaser, t, flags=re.S)
open(h, 'w', encoding='utf-8').write(t)
print('added', d['date'])
