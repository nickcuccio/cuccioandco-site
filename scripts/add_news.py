"""Add a weekly 'This Week for NJ Business Owners' edition to cuccioandco.com.
Usage: python3 scripts/add_news.py news.json
news.json = {"date":"2026-12-02","label_en":"Week of Dec 2, 2026","label_es":"Semana del 2 de diciembre de 2026",
 "items":[{"tag_en":"Deadline","tag_es":"Fecha límite","title_en":"...","title_es":"...","text_en":"...","text_es":"...","src":["Name","https://..."]}]}
Adds the edition to the top of nj-business-news.html (replaces same date)."""
import json, sys, html, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
d = json.load(open(sys.argv[1], encoding='utf-8'))
items = ''.join(
    f'<li><span class="nt"><span class="en">{i["tag_en"]}</span><span class="es">{i["tag_es"]}</span></span>'
    f'<b><span class="en">{i["title_en"]}</span><span class="es">{i["title_es"]}</span></b>'
    f'<p><span class="en">{i["text_en"]}</span><span class="es">{i["text_es"]}</span> '
    f'<a class="ns" href="{i["src"][1]}" rel="noopener" target="_blank">{html.escape(i["src"][0])}</a></p></li>'
    for i in d['items'])
blk = (f'<article class="nw" id="w{d["date"]}"><p class="rcd"><span class="en">{d["label_en"]}</span><span class="es">{d["label_es"]}</span></p>'
       f'<ul class="nl">{items}</ul></article>\n')
p = R + 'nj-business-news.html'; s = open(p, encoding='utf-8').read()
s = re.sub(r'<article class="nw" id="w%s">.*?</article>\n?' % re.escape(d['date']), '', s, flags=re.S)
s = s.replace('<!--NEWS-->', '<!--NEWS-->\n' + blk, 1)
open(p, 'w', encoding='utf-8').write(s)
print('added', d['date'])
