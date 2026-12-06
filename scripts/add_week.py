"""Week in the Markets: one page per week (EN + ES) plus the /market-week archive.
Usage: python3 scripts/add_week.py week.json
week.json (HTML allowed inside strings, escape & as &amp;):
{"date":"2026-12-04",                       # last trading day of the week (usually Friday) -> /market-week-2026-12-04
 "range_en":"Nov. 30–Dec. 4, 2026","range_es":"30 de nov. al 4 de dic. de 2026",
 "headline_en":"...","headline_es":"...",     # Title Case, newsroom style, the week's story in one line
 "dek_en":"...","dek_es":"...",               # one-sentence lede; also the meta description (keep under ~160 chars)
 "card_en":"...","card_es":"...",             # short line for the blog card and the archive
 "table":[{"name":"S&P 500","close":"7,297.07","week_pts":-0.42,"ytd_pts":451.57}, ...],   # AP weekly numbers
 "table_note_en":"...","table_note_es":"...", # e.g. "Closing levels Friday, Dec. 4. Source: AP."
 "moved_en":["<b>Lead-in.</b> ...", ...],"moved_es":[...],        # What Moved: 4-5 bullets, numbers first
 "money_en":["<b>Borrowing:</b> ...", ...],"money_es":[...],      # What It Means for Your Money: 2-4 bullets
 "ahead":[{"when_en":"Wed., Dec. 9, 2 p.m. ET","when_es":"Miér. 9 de dic., 2 p.m. ET","en":"...","es":"..."}],
 "sources":[["The Associated Press (via KRMG)","https://..."], ...]}
Writes market-week-<date>.html (from the spec stored in scripts/market_weeks.json), rebuilds every week page and
market-week.html, and updates article.js, blog.html (card + Spanish C map), sitemap.xml and search-index.json.
Safe to re-run for the same date (replaces it)."""
import json, sys, re, os, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
DB = R + 'scripts/market_weeks.json'
MODEL = R + 'what-a-fed-rate-hike-means-for-you.html'   # site chrome (head, header, footer, scripts) is copied from here
BASE_KEYS = ['nav', 'nav2', 'nav3', 'cta1', 'cta2', 'cta3', 'cta4', 'disc']
CSS = ('<style>.wk-k{font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#c8102e;margin:0 0 8px}'
       '.wk-rule{border:0;border-top:3px double var(--rule);margin:22px 0 8px}'
       '.wk-t{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;margin:10px 0 4px;font-size:16px}'
       '.wk-t th{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--soft);text-align:right;font-weight:700;padding:6px 4px;border-bottom:2px solid var(--ink)}'
       '.wk-t th:first-child,.wk-t td:first-child{text-align:left}.wk-t td{text-align:right;padding:9px 4px;border-bottom:1px solid var(--rule)}'
       '.wk-t td:first-child{font-weight:700}.up{color:light-dark(#14623f,#5fc796)}.dn{color:light-dark(#c8102e,#ff8a9b)}'
       '.wk-n{font-size:13px;color:var(--soft);margin:0 0 6px}.wk-a{list-style:none;padding:0}.wk-a li{display:grid;grid-template-columns:170px 1fr;gap:4px 14px;padding:10px 0;border-bottom:1px solid var(--rule);margin:0}'
       '.wk-a b{color:var(--green)}@media(max-width:520px){.wk-a li{grid-template-columns:1fr}.wk-t{font-size:15px}.wk-t .hm{display:none}}'
       '.wk-src{font-size:15px}.wk-sig{font-style:italic;color:var(--soft)}.wk-all{margin-top:28px;font-weight:700}</style>')


def esc(s):
    return html.escape(s, quote=True)


def strip(s):
    return re.sub(r'<[^>]+>', '', s).replace('&amp;', '&')


def pct(pts, close):
    c = float(close.replace(',', ''))
    p = pts / (c - pts) * 100
    sign = '+' if p > 0 else ('−' if p < 0 else '')
    return sign + f'{abs(p):.2f}%', ('up' if p > 0 else 'dn' if p < 0 else '')


def pts_s(pts):
    return ('+' if pts > 0 else '−' if pts < 0 else '') + f'{abs(pts):,.2f}'


def chrome():
    s = open(MODEL, encoding='utf-8').read()
    head, rest = s.split('<main>', 1)
    _, foot = rest.split('</main>', 1)
    es_all = json.loads(re.search(r'const ES=(\{.*?\});\n', foot).group(1))
    base = {k: es_all[k] for k in BASE_KEYS}
    return head, foot, base


def page(head, foot, base, *, title, desc, url, main, es, og_type='article'):
    h = head
    h = re.sub(r'<title>.*?</title>', '<title>' + esc(title) + '</title>', h, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + esc(desc) + '">', h)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="' + url + '">', h)
    og = ('<!--og--><meta property="og:type" content="%s"><meta property="og:site_name" content="Cuccio &amp; Co.">'
          '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s">'
          '<meta property="og:image" content="https://cuccioandco.com/img/share/default.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
          '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s">'
          '<meta name="twitter:image" content="https://cuccioandco.com/img/share/default.jpg"><!--/og-->') % (og_type, esc(title), esc(desc), url, esc(title), esc(desc))
    h = re.sub(r'<!--og-->.*?<!--/og-->', lambda m: og, h, flags=re.S)
    d = dict(base); d.update(es)
    f = re.sub(r'const ES=\{.*?\};\n', lambda m: 'const ES=' + json.dumps(d, ensure_ascii=False) + ';\n', foot, count=1, flags=re.S)
    return h + '<main>' + main + '</main>' + f


def cta():
    # The newsletter box (nl.js) is the one big action on these pages, so no template box here.
    return '<p class="note" data-t="disc">General information, not investment, tax or legal advice.</p>'


def cta_box():
    return ('<div class="box"><p data-t="cta1"><b>Want every money tool in one place?</b></p>'
            '<p data-t="cta2">Get our Excel money templates in English and Spanish. Fill in the yellow cells and the math is done for you.</p>'
            '<a class="btn" href="/templates" data-t="cta3">See the Templates</a> <a href="#ask" data-t="cta4" style="margin-left:10px">or ask our assistant</a></div>'
            '<p class="note" data-t="disc">General information, not investment, tax or legal advice.</p>')


def week_page(w, chrome_parts):
    head, foot, base = chrome_parts
    slug = 'market-week-' + w['date']
    url = 'https://cuccioandco.com/' + slug
    es = {}
    def t(key, en, es_txt, tag='p', attrs=''):
        es[key] = es_txt
        return f'<{tag}{attrs} data-t="{key}">{en}</{tag}>'
    m = [CSS]
    m.append(t('k', 'Week in the Markets · ' + w['range_en'], 'La Semana en los Mercados · ' + w['range_es'], 'p', ' class="wk-k"'))
    m.append(t('h', w['headline_en'], w['headline_es'], 'h1'))
    m.append(t('l', w['dek_en'], w['dek_es'], 'p', ' class="lede"'))
    m.append('<hr class="wk-rule">')
    m.append(t('h2n', 'The Week in Numbers', 'La Semana en Números', 'h2'))
    rows = ''
    for i, r in enumerate(w['table']):
        wp, wc = pct(r['week_pts'], r['close'])
        yp, yc = pct(r['ytd_pts'], r['close'])
        rows += (f'<tr><td>{esc(r["name"])}</td><td>{r["close"]}</td><td class="hm {wc}">{pts_s(r["week_pts"])}</td>'
                 f'<td class="{wc}">{wp}</td><td class="{yc}">{yp}</td></tr>')
    m.append('<table class="wk-t"><thead><tr>' + t('th0', 'Index', 'Índice', 'th') + t('th1', 'Close', 'Cierre', 'th') +
             t('th2', 'Week (pts)', 'Semana (pts)', 'th', ' class="hm"') + t('th3', 'Week', 'Semana', 'th') + t('th4', '2026', '2026', 'th') +
             '</tr></thead><tbody>' + rows + '</tbody></table>')
    m.append(t('tn', w['table_note_en'], w['table_note_es'], 'p', ' class="wk-n"'))
    m.append(t('h2a', 'What Moved', 'Lo Que se Movió', 'h2'))
    m.append('<ul>' + ''.join(t(f'm{i}', a, b, 'li') for i, (a, b) in enumerate(zip(w['moved_en'], w['moved_es']))) + '</ul>')
    m.append(t('h2b', 'What It Means for Your Money', 'Lo Que Significa para su Dinero', 'h2'))
    m.append('<ul>' + ''.join(t(f'y{i}', a, b, 'li') for i, (a, b) in enumerate(zip(w['money_en'], w['money_es']))) + '</ul>')
    m.append('<p class="wk-sig">— Nick</p>')
    m.append(t('h2c', 'The Week Ahead', 'La Próxima Semana', 'h2'))
    m.append('<ul class="wk-a">' + ''.join(
        f'<li>{t("aw%d" % i, "<b>" + a["when_en"] + "</b>", "<b>" + a["when_es"] + "</b>", "span")}{t("ax%d" % i, a["en"], a["es"], "span")}</li>'
        for i, a in enumerate(w['ahead'])) + '</ul>')
    m.append(t('cal', 'Every Fed meeting, jobs report and inflation report through 2027 is on the <a href="/economic-calendar">economic calendar</a>.',
               'Cada reunión de la Fed, informe de empleo e informe de inflación hasta 2027 está en el <a href="/economic-calendar">calendario económico</a>.'))
    m.append(t('h2d', 'Sources', 'Fuentes', 'h2'))
    m.append('<ul class="wk-src">' + ''.join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(n)}</a></li>' for n, u in w['sources']) + '</ul>')
    m.append(t('all', '<a href="/market-week">Every Week in the Markets →</a>', '<a href="/market-week">Todas las semanas en los mercados →</a>', 'p', ' class="wk-all"'))
    m.append(cta())
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": strip(w['headline_en']),
          "alternativeHeadline": strip(w['headline_es']), "description": strip(w['dek_en']),
          "datePublished": w.get('published', w['date']), "dateModified": w.get('modified', w.get('published', w['date'])),
          "author": {"@type": "Person", "name": "Nick Cuccio"},
          "publisher": {"@type": "Organization", "name": "Cuccio & Co.", "logo": {"@type": "ImageObject", "url": "https://cuccioandco.com/img/logo.png"}},
          "mainEntityOfPage": url, "inLanguage": ["en", "es"], "isPartOf": {"@type": "CreativeWorkSeries", "name": "Week in the Markets", "url": "https://cuccioandco.com/market-week"}}
    m.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    title = strip(w['headline_en']) + ' | Week in the Markets, ' + w['range_en']
    return page(head, foot, base, title=title, desc=strip(w['dek_en']), url=url, main='\n'.join(m) + '\n', es=es)


def hub_page(weeks, chrome_parts):
    head, foot, base = chrome_parts
    es = {}
    def t(key, en, es_txt, tag='p', attrs=''):
        es[key] = es_txt
        return f'<{tag}{attrs} data-t="{key}">{en}</{tag}>'
    m = [CSS, '<style>.wk-c{display:block;border-top:1px solid var(--rule);padding:18px 0;text-decoration:none;color:var(--ink)}.wk-c b{display:block;font-size:21px;line-height:1.3;color:var(--ink);margin:2px 0 4px}.wk-c:hover b{color:var(--green)}.wk-c span{color:var(--soft)}</style>']
    m.append(t('k', 'Markets', 'Mercados', 'p', ' class="wk-k"'))
    m.append(t('h', 'Week in the Markets', 'La Semana en los Mercados', 'h1'))
    m.append('<hr class="wk-rule">')
    items = []
    for i, w in enumerate(weeks):
        sp = next((r for r in w['table'] if r['name'].startswith('S&P')), w['table'][0])
        wp, _ = pct(sp['week_pts'], sp['close'])
        k = t(f'c{i}k', w['range_en'] + ' · S&amp;P 500 ' + wp, w['range_es'] + ' · S&amp;P 500 ' + wp, 'span', ' class="wk-k" style="display:block;font-size:12px;margin:0"')
        items.append(f'<a class="wk-c" href="/market-week-{w["date"]}">{k}{t(f"c{i}h", w["headline_en"], w["headline_es"], "b")}{t(f"c{i}d", w["card_en"], w["card_es"], "span")}</a>')
        items.append({"@type": "ListItem", "position": i + 1, "url": f"https://cuccioandco.com/market-week-{w['date']}"})
    m.append('<div id="weeks">' + ''.join(x for x in items if isinstance(x, str)) + '</div>')
    m.append(t('more', 'Every weekday after the close: the <a href="/market-recap">Daily Market Recap</a>. Every weekday morning: <a href="/morning-brief">The Morning Brief</a>.',
               'Cada día hábil después del cierre: el <a href="/market-recap">Resumen Diario del Mercado</a>. Cada mañana de lunes a viernes: <a href="/morning-brief">El Informe de la Mañana</a>.'))
    m.append(cta())
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Week in the Markets", "url": "https://cuccioandco.com/market-week",
          "inLanguage": ["en", "es"], "publisher": {"@type": "Organization", "name": "Cuccio & Co."},
          "mainEntity": {"@type": "ItemList", "itemListElement": [x for x in items if isinstance(x, dict)]}}
    m.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    return page(head, foot, base, title='Week in the Markets: Weekly Stock Market Recap | Cuccio & Co.',
                desc='The stock market week in review, every weekend: S&P 500, Dow, Nasdaq and Russell 2000, rates, oil, jobs and the week ahead. In English and Spanish.',
                url='https://cuccioandco.com/market-week', main='\n'.join(m) + '\n', es=es, og_type='website')


def sub(path, fn):
    p = R + path; s = open(p, encoding='utf-8').read(); n = fn(s)
    if n != s: open(p, 'w', encoding='utf-8').write(n)


def main():
    w = json.load(open(sys.argv[1], encoding='utf-8')) if len(sys.argv) > 1 else None
    weeks = json.load(open(DB, encoding='utf-8')) if os.path.exists(DB) else []
    if w:
        weeks = [x for x in weeks if x['date'] != w['date']] + [w]
    weeks.sort(key=lambda x: x['date'], reverse=True)
    json.dump(weeks, open(DB, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ch = chrome()
    for x in weeks:
        open(R + 'market-week-' + x['date'] + '.html', 'w', encoding='utf-8').write(week_page(x, ch))
    open(R + 'market-week.html', 'w', encoding='utf-8').write(hub_page(weeks, ch))
    for x in reversed(weeks):
        slug = 'market-week-' + x['date']
        line = '    ' + json.dumps([slug, 'markets', strip(x['headline_en']), strip(x['headline_es'])], ensure_ascii=False).replace('","', '", "') + ','
        def art(s, slug=slug, line=line):
            s = re.sub(r'\n    \["%s",[^\n]*' % re.escape(slug), '', s)
            return s.replace('var A = [\n', 'var A = [\n' + line + '\n', 1)
        sub('article.js', art)
    newest = weeks[0]
    def blog(s):
        for x in reversed(weeks):
            href = '/market-week-' + x['date']
            s = re.sub(r'<!--post--><a class="card" href="%s">.*?</a>\n' % re.escape(href), '', s)
            s = re.sub(r'"%s":\[[^\n]*\n' % re.escape(href), '', s)
        x = newest; href = '/market-week-' + x['date']
        card = f'<!--post--><a class="card" href="{href}"><span class="tag">Market note</span><b>{x["headline_en"]}</b><span>{x["card_en"]}</span></a>\n'
        s = s.replace('<div id="posts">\n', '<div id="posts">\n' + card, 1)
        cm = json.dumps(href) + ':' + json.dumps([strip(x['headline_es']), strip(x['card_es'])], ensure_ascii=False) + ',\n'
        return s.replace('const C={', 'const C={' + cm, 1)
    sub('blog.html', blog)
    def sm(s):
        for u, lm in [('market-week', newest['date'])] + [('market-week-' + x['date'], x.get('modified', x['date'])) for x in weeks]:
            loc = 'https://cuccioandco.com/' + u
            entry = f'<url><loc>{loc}</loc><lastmod>{lm}</lastmod></url>'
            if f'<loc>{loc}</loc>' in s:
                s = re.sub(r'<url><loc>%s</loc>.*?</url>' % re.escape(loc), entry, s, count=1)
            else:
                s = s.replace('</urlset>', entry + '\n</urlset>', 1)
        return s
    sub('sitemap.xml', sm)
    idx = json.load(open(R + 'search-index.json', encoding='utf-8'))
    keep = [e for e in idx if not e['u'].startswith('/market-week')]
    new = [{"u": "/market-week", "t": "Week in the Markets: weekly stock market recap", "d": "The stock market week in review: S&P 500, Dow, Nasdaq, rates, oil, jobs and the week ahead.",
            "te": "La semana en los mercados", "de": "La semana de la bolsa: S&P 500, Dow, Nasdaq, tasas, petróleo, empleo y lo que viene.", "k": "weekly market recap stock market this week"}]
    for x in weeks:
        new.append({"u": '/market-week-' + x['date'], "t": strip(x['headline_en']) + ' (' + x['range_en'] + ')', "d": strip(x['dek_en']),
                    "te": strip(x['headline_es']) + ' (' + x['range_es'] + ')', "de": strip(x['dek_es']), "k": 'week in the markets ' + ' '.join(strip(y) for y in x['moved_en'])[:300]})
    json.dump(keep + new, open(R + 'search-index.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('built', len(weeks), 'week page(s); newest', newest['date'])


if __name__ == '__main__':
    main()
