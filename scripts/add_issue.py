"""Publish a sent issue of the Weekly Money Brief to cuccioandco.com/money-brief/ (EN + ES).
Only run this AFTER the issue has actually been sent from Kit. Drafts never go on the site.

Usage:
  python3 scripts/add_issue.py issue.json     # add or replace one issue, then rebuild everything
  python3 scripts/add_issue.py --rebuild      # rebuild the archive, lists and links from the issue pages

issue.json = {
 "number": 1, "date": "2026-12-11",                       # the date it was sent (America/New_York)
 "label_en": "Friday, Dec. 11, 2026", "label_es": "Viernes 11 de diciembre de 2026",
 "title_en": "The Fed Decides, and What It Means for Your Money", "title_es": "...",   # the email's subject, cleaned up
 "dek_en": "One or two sentences: the week in a line.", "dek_es": "...",               # also the meta description
 "sections": [                                            # same order and words as the email
   {"h_en": "The Week in Markets", "h_es": "La Semana en los Mercados",
    "en": "<ul><li><b>Stocks:</b> ...</li></ul>", "es": "<ul><li><b>Acciones:</b> ...</li></ul>"},
   {"h_en": "What It Means for You", "h_es": "Qué Significa para Usted", "en": "<p>...</p>", "es": "<p>...</p>"},
   {"h_en": "One Tool", "h_es": "Una Herramienta", "en": "<p>... <a href=\"/loan-calculator\">...</a></p>", "es": "..."}
 ],
 "sources": [["AP", "https://apnews.com/..."]]
}
The last section of every issue is one move for the week (Nick, Dec 27, 2026):
   h_en "Here's What You Should Do This Week", h_es "Esto Es lo que Debe Hacer Esta Semana".
Section HTML may use p, ul/ol/li, b, i, a. Links to our own pages start with "/".
Leave out subscriber-only parts of the email (the 2027 Money Checklist download link, "hit reply" lines).

What it does: writes money-brief/<date>.html, then rebuilds money-brief/index.html (the archive),
the "Recent issues" list on newsletter.html, the "More issues" block on every issue page,
the article.js A list (share row + Read Next), sitemap.xml and search-index.json. Safe to re-run.
"""
import glob, html, json, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
D = R + 'money-brief/'
SITE = 'https://cuccioandco.com'
TPL = open(R + 'scripts/money_brief_template.tpl', encoding='utf-8').read()
NAV_ES = {"nav": "Plantillas", "nav2": "Herramientas", "nav3": "Aprenda"}
BANNED = re.compile(r'\b(ovel\w*|claude|anthropic|free|gratis)\b', re.I)

CSS = """<style>html[lang^="es"] .bl .en,html:not([lang^="es"]) .bl .es{display:none!important}
main{max-width:720px}
.bk{margin:0 0 10px;font-size:13px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#c8102e}
.bk a{color:inherit;text-decoration:none}
.bl h1{font-family:Georgia,"Times New Roman",serif;font-size:clamp(32px,5.6vw,48px);line-height:1.1;margin:0 0 12px}
.bl .dek{color:var(--soft);font-size:20px;line-height:1.5;margin:0 0 6px}
.bl .by{font-size:15px;color:var(--soft);margin:0 0 18px;padding-bottom:16px;border-bottom:3px double var(--rule)}
.bl .by a{font-weight:700}
.bl .by+h2{border-top:0;padding-top:0}
.bl h2{font-family:Georgia,"Times New Roman",serif;font-size:25px;margin:34px 0 8px;padding-top:14px;border-top:1px solid var(--rule)}
.bl ul,.bl ol{padding-left:22px}.bl li{margin:8px 0}
.bl .sig{font-weight:700;margin:28px 0 6px}
.bl .src{font-size:14px;color:var(--soft)}
.bl .more{margin:36px 0 0}.bl .more h2{font-size:20px;border-top:0;padding-top:0}
.il{list-style:none;padding:0!important;margin:10px 0 0}
.by+.il li:first-child{border-top:0}
.il li{margin:0!important;border-top:1px solid var(--rule)}
.il a{display:block;padding:16px 2px;text-decoration:none;color:var(--ink)}
.il small{display:block;font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#c8102e;margin-bottom:2px}
.il b{display:block;font-family:Georgia,"Times New Roman",serif;font-size:22px;line-height:1.25;color:var(--ink)}
.il .dk{display:block;color:var(--soft);font-size:16px;margin-top:4px}
.il a:hover b{color:var(--green)}
.empty{border:2px dashed var(--rule);border-radius:14px;padding:26px;text-align:center;color:var(--soft)}
</style>"""


def esc(x): return html.escape(x, quote=True)
def two(en, es, tag='span'): return f'<{tag} class="en">{en}</{tag}><{tag} class="es">{es}</{tag}>'


def og(title, desc, url, kind):
    t, d = esc(title), esc(desc)
    return (f'<!--og--><meta property="og:type" content="{kind}"><meta property="og:site_name" content="Cuccio &amp; Co.">'
            f'<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{SITE}/img/share/default.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}">'
            f'<meta name="twitter:image" content="{SITE}/img/share/default.jpg"><!--/og-->')


def page(title, desc, url, kind, main, extra_head='', tail=''):
    return (TPL.replace('{{TITLE}}', esc(title)).replace('{{DESC}}', esc(desc)).replace('{{URL}}', url)
            .replace('{{OG}}', og(title, desc, url, kind)).replace('{{HEAD}}', CSS + extra_head)
            .replace('{{MAIN}}', main).replace('{{ES}}', json.dumps(NAV_ES, ensure_ascii=False)).replace('{{TAIL}}', tail))


def strip(x): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(x))).strip()


def check(d):
    for k in ('number', 'date', 'label_en', 'label_es', 'title_en', 'title_es', 'dek_en', 'dek_es', 'sections', 'sources'):
        if not d.get(k): sys.exit(f'missing "{k}"')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', d['date']): sys.exit('date must be YYYY-MM-DD')
    for s in d['sections']:
        for k in ('h_en', 'h_es', 'en', 'es'):
            if not s.get(k): sys.exit(f'section missing "{k}"')
    m = BANNED.search(json.dumps(d, ensure_ascii=False))
    if m: sys.exit(f'word not allowed on Cuccio & Co. pages: "{m.group(0)}"')


def write_issue(d):
    check(d)
    n, date = int(d['number']), d['date']
    url = f'{SITE}/money-brief/{date}'
    meta = {k: d[k] for k in ('number', 'date', 'label_en', 'label_es', 'title_en', 'title_es', 'dek_en', 'dek_es')}
    body = ''.join(f'<h2>{two(esc(s["h_en"]), esc(s["h_es"]))}</h2><div class="en">{s["en"]}</div><div class="es">{s["es"]}</div>\n'
                   for s in d['sections'])
    src = ' · '.join(f'<a href="{esc(u)}" rel="noopener" target="_blank">{esc(nm)}</a>' for nm, u in d['sources'])
    main = (f'<main class="bl">\n<!--issue {json.dumps(meta, ensure_ascii=False).replace("--", "- -")}-->\n'
            f'<p class="bk"><a href="/money-brief/">{two("Weekly Money Brief", "Resumen Semanal de Dinero")}</a> · {two("No.", "N.º")} {n}</p>\n'
            f'<h1>{two(esc(d["title_en"]), esc(d["title_es"]))}</h1>\n'
            f'<p class="dek">{two(esc(d["dek_en"]), esc(d["dek_es"]))}</p>\n'
            f'<p class="by">{two("By Nick Cuccio · " + esc(d["label_en"]), "Por Nick Cuccio · " + esc(d["label_es"]))} · '
            f'<a href="#newsletter">{two("Get it every Friday", "Recíbalo cada viernes")}</a></p>\n'
            f'{body}<p class="sig">— Nick</p>\n'
            f'<p class="src">{two("Sources:", "Fuentes:")} {src}</p>\n'
            f'<p class="note">{two("General information, not investment, tax or legal advice.", "Información general, no es asesoría de inversión, impuestos ni legal.")}</p>\n'
            f'<div data-nl></div>\n<!--MORE--><!--/MORE-->\n</main>')
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": d['title_en'], "description": strip(d['dek_en']),
          "datePublished": date, "dateModified": date, "inLanguage": ["en", "es"], "url": url,
          "isPartOf": {"@type": "Periodical", "name": "Weekly Money Brief", "url": f'{SITE}/money-brief/'},
          "author": {"@type": "Person", "name": "Nick Cuccio"},
          "publisher": {"@type": "Organization", "name": "Cuccio & Co.", "logo": {"@type": "ImageObject", "url": f'{SITE}/img/logo.png'}},
          "image": f'{SITE}/img/share/default.jpg', "mainEntityOfPage": url}
    head = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    tail = '<script src="/nl.js" defer></script><script src="/article.js" defer></script>'
    title = f'{d["title_en"]} | Weekly Money Brief No. {n}'
    out = page(title, strip(d['dek_en'])[:160], url, 'article', main, head, tail)
    open(D + f'{date}.html', 'w', encoding='utf-8').write(out)
    print('wrote money-brief/%s.html' % date)


def issues():
    out = []
    for p in glob.glob(D + '[0-9]*.html'):
        m = re.search(r'<!--issue (\{.*?\})-->', open(p, encoding='utf-8').read())
        if m: out.append(json.loads(m.group(1)))
    return sorted(out, key=lambda x: x['date'], reverse=True)


def item(x, dek=True):
    href = f'/money-brief/{x["date"]}'
    return (f'<li><a href="{href}"><small>{two("No. %d · " % x["number"] + esc(x["label_en"]), "N.º %d · " % x["number"] + esc(x["label_es"]))}</small>'
            f'<b>{two(esc(x["title_en"]), esc(x["title_es"]))}</b>'
            + (f'<span class="dk">{two(esc(x["dek_en"]), esc(x["dek_es"]))}</span>' if dek else '') + '</a></li>')


def rebuild():
    xs = issues()
    # 1. archive page
    url = f'{SITE}/money-brief/'
    lst = (f'<ul class="il">{"".join(item(x) for x in xs)}</ul>' if xs else
           f'<p class="empty">{two("The first issue goes out on a Friday. Subscribe and it reaches you first.", "El primer número sale un viernes. Suscríbase y le llega primero.")}</p>')
    main = (f'<main class="bl">\n<p class="bk">{two("Every Friday · English and Spanish", "Cada viernes · En español e inglés")}</p>\n'
            f'<h1>{two("The Weekly Money Brief", "El Resumen Semanal de Dinero")}</h1>\n'
            f'<p class="dek">{two("Every issue: what moved the markets, what it means for your money, and one tool to use before Monday.", "Todos los números: qué movió los mercados, qué significa para su dinero y una herramienta para usar antes del lunes.")}</p>\n'
            f'<p class="by"><a href="#newsletter">{two("Get the next one in your inbox", "Reciba el próximo en su correo")}</a></p>\n'
            f'{lst}\n<div data-nl></div>\n</main>')
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Weekly Money Brief", "url": url, "inLanguage": ["en", "es"],
          "publisher": {"@type": "Organization", "name": "Cuccio & Co.", "logo": {"@type": "ImageObject", "url": f'{SITE}/img/logo.png'}}}
    if xs: ld["dateModified"] = xs[0]['date']
    head = ('' if xs else '<meta name="robots" content="noindex">\n') + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    desc = 'Every issue of the Weekly Money Brief: the week in markets, what it means for your money, and one tool to use. English and Spanish.'
    open(D + 'index.html', 'w', encoding='utf-8').write(
        page('The Weekly Money Brief: Every Issue | Cuccio & Co.', desc, url, 'website', main, head, '<script src="/nl.js" defer></script>'))

    # 2. "More issues" on each issue page
    for x in xs:
        p = D + f'{x["date"]}.html'
        s = open(p, encoding='utf-8').read()
        others = [y for y in xs if y['date'] != x['date']][:3]
        blk = (f'<section class="more"><h2>{two("More Issues", "Más Números")}</h2><ul class="il">{"".join(item(y, False) for y in others)}</ul>'
               f'<p><a href="/money-brief/">{two("Every issue →", "Todos los números →")}</a></p></section>') if others else \
              f'<p class="more"><a href="/money-brief/">{two("Every issue →", "Todos los números →")}</a></p>'
        s = re.sub(r'<!--MORE-->.*?<!--/MORE-->', lambda m: f'<!--MORE-->{blk}<!--/MORE-->', s, flags=re.S)
        open(p, 'w', encoding='utf-8').write(s)

    # 3. "Recent issues" on /newsletter (hidden until the first issue)
    p = R + 'newsletter.html'
    s = open(p, encoding='utf-8').read()
    blk = (f'<section class="bl" style="margin-top:36px"><h2 style="font-size:22px;margin:0 0 4px">{two("Recent Issues", "Números Recientes")}</h2>'
           f'<ul class="il">{"".join(item(y, False) for y in xs[:3])}</ul><p style="margin:12px 0 0"><a href="/money-brief/">{two("Every issue →", "Todos los números →")}</a></p></section>'
           '<style>html[lang^="es"] .bl .en,html:not([lang^="es"]) .bl .es{display:none!important}.il{list-style:none;padding:0;margin:10px 0 0}.il li{border-top:1px solid var(--rule)}.il a{display:block;padding:14px 2px;text-decoration:none;color:var(--ink)}.il small{display:block;font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#c8102e}.il b{display:block;font-family:Georgia,"Times New Roman",serif;font-size:20px;line-height:1.25}.il a:hover b{color:var(--green)}</style>') if xs else ''
    if '<!--ISSUES-->' not in s: sys.exit('newsletter.html is missing the <!--ISSUES--><!--/ISSUES--> marker')
    s = re.sub(r'<!--ISSUES-->.*?<!--/ISSUES-->', lambda m: f'<!--ISSUES-->{blk}<!--/ISSUES-->', s, flags=re.S)
    open(p, 'w', encoding='utf-8').write(s)

    # 4. article.js A list (share row + Read Next), newest issue first after the marker
    p = R + 'article.js'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'\n    \["money-brief/[^\n]*', '', s)
    lines = ''.join('\n    ' + json.dumps([f'money-brief/{x["date"]}', 'markets', x['title_en'], x['title_es']], ensure_ascii=False).replace('","', '", "') + ','
                    for x in xs)
    s = s.replace('  var A = [', '  var A = [' + lines, 1)
    open(p, 'w', encoding='utf-8').write(s)

    # 5. sitemap: archive + issues (archive only once it has an issue)
    p = R + 'sitemap.xml'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<url><loc>https://cuccioandco.com/money-brief/[^<]*</loc>.*?</url>\n?', '', s)
    if xs:
        add = f'<url><loc>{SITE}/money-brief/</loc><lastmod>{xs[0]["date"]}</lastmod><changefreq>weekly</changefreq></url>\n' + \
              ''.join(f'<url><loc>{SITE}/money-brief/{x["date"]}</loc><lastmod>{x["date"]}</lastmod></url>\n' for x in xs)
        s = s.replace('</urlset>', add + '</urlset>', 1)
    open(p, 'w', encoding='utf-8').write(s)

    # 6. site search
    p = R + 'search-index.json'
    idx = [e for e in json.load(open(p, encoding='utf-8')) if not e['u'].startswith('/money-brief')]
    if xs:
        idx.insert(1, {"u": "/money-brief/", "t": "Weekly Money Brief: every issue", "d": desc,
                       "te": "Resumen Semanal de Dinero: todos los números", "de": "Todos los números del Resumen Semanal de Dinero, en español e inglés."})
        for x in reversed(xs):
            idx.insert(2, {"u": f'/money-brief/{x["date"]}', "t": f'Weekly Money Brief No. {x["number"]}: {x["title_en"]}', "d": strip(x['dek_en']),
                           "te": f'Resumen Semanal N.º {x["number"]}: {x["title_es"]}', "de": strip(x['dek_es'])})
    json.dump(idx, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('rebuilt archive with', len(xs), 'issue(s)')


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    if sys.argv[1] != '--rebuild':
        write_issue(json.load(open(sys.argv[1], encoding='utf-8')))
    rebuild()
    # /newsletter's Recent Issues changed: rebuild its Spanish copy (/es/boletin-semanal-de-dinero)
    import subprocess
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_spanish_pages.py'), 'newsletter'], check=True)
