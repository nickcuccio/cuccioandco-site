"""Turn a Weekly Money Brief issue into a 60-second vertical video (YouTube Shorts + TikTok), EN + ES.

Each Friday, after the issue is sent from Kit, write video.json from the SAME facts as the email, then:
  python3 scripts/brief_video.py video.json OUT_DIR            # checks + script + specs
  python3 scripts/brief_video.py video.json OUT_DIR --render   # also renders en.mp4 and es.mp4 (make_short.js)

video.json = {
 "date": "2026-12-11", "issue": 1,
 "en": {
   "title": "Title Case, under 70 chars (the post title)",
   "hook":  {"say": "First 3 seconds, spoken. A number or a question.", "screen": "<= ~55 chars on screen"},
   "beats": [{"say": "One fact, spoken, 1-3 short sentences.", "screen": "<= ~70 chars, number first"}],   # 3-5 beats
   "cta":   {"say": "Ends with the sign-up line.", "screen": "cuccioandco.com/newsletter"},
   "caption": "1-2 plain sentences for the post text."
 },
 "es": {... same keys, natural Latin American Spanish, usted ...}
}

Rules it checks: about 60 seconds spoken (EN ~2.5 words/s, ES ~2.7), 3-5 beats, the CTA says and shows
cuccioandco.com/newsletter, no Ovel/Ovelani/Claude/Anthropic, no "free"/"gratis". Facts only from the sent issue.
Outputs in OUT_DIR: script.md (teleprompter for Nick + post text for YouTube and TikTok), spec-en.json, spec-es.json.
Nothing here posts anything. Posting needs Nick's yes.
"""
import json, os, re, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
BANNED = re.compile(r'\b(ovel\w*|claude|anthropic|free|gratis)\b', re.I)
NL = 'cuccioandco.com/newsletter'
WPS = {'en': 2.5, 'es': 2.7}
L = {
 'en': {'kicker': 'The Weekly Money Brief', 'cta_title': 'Get It Every Friday', 'cta_label': 'Sign up at',
        'note': 'General information, not investment advice.', 'line': 'Get the Weekly Money Brief every Friday:',
        'es_link': 'En español: https://cuccioandco.com/newsletter?lang=es', 'tags': '#money #stockmarket #personalfinance',
        'h': 'English'},
 'es': {'kicker': 'Resumen Semanal de Dinero', 'cta_title': 'Recíbalo Cada Viernes', 'cta_label': 'Suscríbase en',
        'note': 'Información general, no es asesoría de inversión.', 'line': 'Reciba el Resumen Semanal de Dinero cada viernes:',
        'es_link': 'In English: https://cuccioandco.com/newsletter', 'tags': '#dinero #finanzas #bolsadevalores',
        'h': 'Español'},
}
MONTHS_EN = 'Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split()
MONTHS_ES = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()


def words(t):
    return len(re.findall(r"[\w$%.,'’-]+", t))


def check(lang, v):
    errs = []
    beats = v.get('beats', [])
    if not 3 <= len(beats) <= 5:
        errs.append(f'{lang}: use 3-5 beats (has {len(beats)})')
    parts = [v['hook']] + beats + [v['cta']]
    secs = sum(words(p['say']) for p in parts) / WPS[lang]
    if not 45 <= secs <= 62:
        errs.append(f'{lang}: spoken length ~{secs:.0f}s, aim for 50-60s')
    if NL not in v['cta']['say'].lower().replace('punto com', '.com') and NL not in v['cta']['screen']:
        errs.append(f'{lang}: CTA must point to {NL}')
    if NL not in v['cta']['screen']:
        errs.append(f'{lang}: CTA screen must show {NL}')
    if len(v['hook']['screen']) > 60:
        errs.append(f'{lang}: hook screen text too long ({len(v["hook"]["screen"])} chars)')
    for b in beats:
        if len(b['screen']) > 80:
            errs.append(f'{lang}: beat screen text too long: {b["screen"]!r}')
    blob = json.dumps(v, ensure_ascii=False)
    m = BANNED.search(blob)
    if m:
        errs.append(f'{lang}: banned word {m.group(0)!r}')
    return errs, secs


def durs(lang, v, secs):
    parts = [v['hook']] + v['beats'] + [v['cta']]
    d = [max(3.5, words(p['say']) / WPS[lang]) for p in parts]
    d[-1] = max(d[-1], 6.0)   # keep the sign-up screen up long enough to read
    return [round(x, 2) for x in d]


def date_label(date, lang):
    y, m, d = map(int, date.split('-'))
    return f'{MONTHS_EN[m-1]} {d}, {y}' if lang == 'en' else f'{d} de {MONTHS_ES[m-1]} de {y}'


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 2:
        sys.exit(__doc__)
    src, out = args
    render = '--render' in sys.argv
    V = json.load(open(src, encoding='utf-8'))
    os.makedirs(out, exist_ok=True)
    errs, md = [], []
    md.append(f"# Money Brief video: No. {V.get('issue', '?')}, {date_label(V['date'], 'en')}\n")
    md.append('Not posted. Needs Nick\'s yes. Read it to camera (or as a voice-over on the video below). '
              'Same facts as the sent issue.\n')
    for lang in ('en', 'es'):
        v, t = V[lang], L[lang]
        e, secs = check(lang, v)
        errs += e
        spec = {'kicker': t['kicker'], 'date': date_label(V['date'], lang), 'hook': v['hook']['screen'],
                'points': [b['screen'] for b in v['beats']], 'cta_title': t['cta_title'], 'cta_label': t['cta_label'],
                'cta': NL, 'note': t['note'], 'durs': durs(lang, v, secs)}
        json.dump(spec, open(f'{out}/spec-{lang}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        md.append(f"\n## {t['h']} (~{secs:.0f} seconds spoken, video {sum(spec['durs']) - 0.5 * (len(spec['durs']) - 1):.0f}s)\n")
        md.append(f"**Title:** {v['title']}\n")
        rows = [('0', 'Hook', v['hook'])] + [(str(i + 1), f'Point {i + 1}', b) for i, b in enumerate(v['beats'])] + [('', 'Sign-up', v['cta'])]
        md.append('| Slide | Say | On screen |\n|---|---|---|')
        for _, name, p in rows:
            md.append(f"| {name} | {p['say']} | {p['screen']} |")
        link = 'https://' + NL + ('?lang=es' if lang == 'es' else '')
        md.append(f"\n**YouTube Shorts title:** {v['title']} #Shorts\n")
        md.append('**Post text (YouTube description and TikTok caption):**\n')
        md.append('```\n' + '\n'.join([v['caption'], '', f"{t['line']} {link}", t['es_link'], t['note'], t['tags']]) + '\n```\n')
    open(f'{out}/script.md', 'w', encoding='utf-8').write('\n'.join(md))
    if errs:
        print('FIX BEFORE USING:\n  ' + '\n  '.join(errs))
        sys.exit(1)
    print('wrote', f'{out}/script.md', f'{out}/spec-en.json', f'{out}/spec-es.json')
    if render:
        for lang in ('en', 'es'):
            subprocess.run(['node', R + 'scripts/make_short.js', f'{out}/spec-{lang}.json', f'{out}/{lang}.mp4'], check=True)


if __name__ == '__main__':
    main()
