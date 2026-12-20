# -*- coding: utf-8 -*-
"""Make the pages for the texts in content_new.py and fit them into the site.

Run from the site root, after build_site.py and before build_festivals.py:
    python3 _build/build_new.py
It writes aarti/<slug>.html for each new text (using an existing page as the shell, so the
head, header and footer match), adds rows to the home page list and its ItemList, links the
new pages into the Previous/Next chain before the vrat katha, and adds them to sitemap.xml.
Running it again is safe: pages are rewritten and nothing is added twice."""
import html, json, re, sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_new import NEW, RELATED
from respect import respect, LABEL
from translit import translit

E = html.escape
DOMAIN = 'https://sacredaarti.com'
TODAY = datetime.date.today().isoformat()
KIND_LABEL = {'aarti': 'Aarti', 'chalisa': 'Chalisa', 'stuti': 'Stuti', 'mantra': 'Mantra', 'shloka': 'Shloka', 'katha': 'Vrat Katha'}
KIND_GROUP = {'aarti': 'aarti', 'chalisa': 'chalisa', 'stuti': 'aarti', 'mantra': 'mantra', 'shloka': 'mantra', 'katha': 'katha'}
NAV = [('aartis', 'Aartis', 'आरती', '/#collection'), ('chalisa', 'Chalisa', 'चालीसा', '/?k=chalisa#collection'),
       ('prayers', 'Mantras', 'मंत्र', '/?k=mantra#collection'), ('guide', 'Puja guide', 'विधि', '/guide'), ('book', 'The book', 'पुस्तक', '/book')]
BEFORE, AFTER = 'shantakaram-bhujagashayanam', 'karva-chauth-vrat-katha'   # the new pages go between these two
# small corrections to the automatic transliteration (bija syllables, names)
TR_FIX = {'bajrang-baan': [('hrīn', 'hrīm'), ('hun hun hun', 'hum hum hum'), ('lankinī', 'Lankinī'), ('Akshay kumār', 'Akshay Kumār'),
                           ('lank ko', 'Lank ko'), ('samān lank', 'samān Lank'), ('bīr hanumantā', 'bīr Hanumantā'), ('hanu hanumantā', 'hanu Hanumantā'),
                           ('Anjani kumār', 'Anjani Kumār')]}
BOOK_PB = 'https://www.amazon.com/dp/B0HSVK621V'
BOOK_KINDLE = 'https://www.amazon.com/dp/B0HQ29WYX9'
BOOK_KINDLE_IN = 'https://www.amazon.in/dp/B0HQ29WYX9'


def read(p):
    with open(p, encoding='utf-8') as fh:
        return fh.read()


def write(p, s):
    with open(p, 'w', encoding='utf-8') as fh:
        fh.write(s)


def say(text):
    """respect() for English prose, leaving anything in single quotes as written (chanted words, titles)."""
    keep = []
    def hold(m):
        keep.append(m.group(0)); return f'\x00{len(keep) - 1}\x00'
    t = re.sub(r"(?<![A-Za-z])'[^']+'(?![A-Za-z])", hold, text)
    t = respect(t)
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], t)


def tidy(hi):
    """One printed line per line, danda against the word, no verse numbers."""
    lines = []
    for ln in hi.strip().split('\n'):
        ln = re.sub(r'\s*॥\s*[०-९]+\s*॥', '॥', ln.strip())
        ln = re.sub(r'\s+([।॥])', r'\1', ln)
        lines.append(ln)
    return '\n'.join(lines)


def home_rows():
    s = read('index.html')
    rows = re.findall(r'<li class="row" data-kind="[^"]*" data-deity="([^"]*)" data-img="([^"]*)"[^>]*>\n<span class="num">\d+</span><a href="/aarti/([^"]+)"[^>]*>.*?<h3>([^<]*)</h3>', s, re.S)
    return {slug: dict(deity=d, img=img, title=html.unescape(t)) for d, img, slug, t in rows}


def page_for(a, num, prev, nxt, known, shell):
    sk = a['sanskrit']
    stz = []
    lyr = []
    for lab, hi, en in a['stanzas']:
        hi = tidy(hi)
        lyr.append(hi)
        tr = translit(hi, sanskrit=sk)
        for x, y in TR_FIX.get(a['slug'], []):
            tr = tr.replace(x, y)
        stz.append(f'<div class="st"><p class="lab">{E(lab)}</p><p class="h">{E(hi).replace(chr(10), "<br>")}</p>'
                   f'<p class="t">{E(tr).replace(chr(10), "<br>")}</p><p class="m">{E(say(en))}</p></div>')
    deity = LABEL[a['deity']]
    kind = KIND_LABEL[a['kind']]
    about = say(a['about'])
    im = f'/img/{a["img"]}.webp'
    facts = f'<div><b>{deity}</b>Deity</div><div><b>{kind}</b>Form</div>'
    if a['days']: facts += f'<div><b>{", ".join(a["days"][:2])}</b>Day</div>'
    if a['fest']: facts += f'<div><b>{E(", ".join(a["fest"][:2]))}</b>Occasion</div>'
    rel = ''.join(f'<li><a href="/aarti/{s}">' + (f'<img src="/img/t/{os.path.basename(known[s]["img"])}" alt="" width="28" height="28" loading="lazy">' if known[s]['img'] else '')
                  + f'{E(known[s]["title"])}</a></li>' for s in RELATED[a['slug']])
    style = re.search(r'<style>\.printfoot.*?</style>', shell).group(0)
    ctrl = re.search(r'<div class="ctrl">.*?</div>', shell).group(0)
    lyrnote = re.search(r'<p class="lyrnote".*?</p>', shell).group(0)
    card = ('<aside class="bookcard" style="margin:34px 0 8px;padding:20px 22px;border:1px solid var(--rule);background:var(--card);border-radius:16px;display:flex;gap:18px;align-items:center;flex-wrap:wrap">'
            '<a href="/book" style="flex:0 0 auto"><img src="/img/book-cover.jpg" alt="Sacred Aarti Sangrah book cover" width="72" height="108" loading="lazy" style="width:72px;height:auto;border-radius:6px;box-shadow:0 6px 16px rgba(0,0,0,.18)"></a>'
            '<div style="flex:1 1 260px"><p style="font-family:var(--serif);font-size:20px;color:var(--ink);margin:0 0 4px">Keep the aartis on your puja shelf</p>'
            '<p style="color:var(--ink2);font-size:15px;margin:0 0 4px">Sacred Aarti Sangrah collects the core aartis, chalisas and daily prayers with the Hindi text, the words in English letters to sing along, and the English meaning, in large type made for the puja shelf.</p>'
            f'<a class="pill dark" style="margin:10px 8px 0 0" href="{BOOK_PB}" data-in="{BOOK_KINDLE_IN}" data-in-label="Kindle on Amazon.in →" rel="noopener" target="_blank">Buy the paperback on Amazon →</a>'
            f'<a class="pill line" style="margin:10px 0 0" href="{BOOK_KINDLE}" data-in-hide rel="noopener" target="_blank">Kindle edition →</a></div></aside>')
    pn = (f'<nav class="pn"><a href="/aarti/{prev[0]}">← Previous<b>{E(prev[1])}</b></a>'
          f'<a href="/aarti/{nxt[0]}">Next →<b>{E(nxt[1])}</b></a></nav>')
    body = (f'<div class="wrap ">\n{style}<p class="crumbs"><a href="/">Sacred Aarti</a> / <a href="/#collection">{deity}</a> / {kind}</p>\n'
            f'<header class="dhead"><div><p class="no">{num:02d} · {kind.upper()}</p><h1>{E(a["title"])}</h1><p class="hi">{a["hi"]}</p>\n'
            f'<div class="facts">{facts}</div></div><div class="dimg"><img src="{im}" alt="{E(deity)}, devotional illustration for {E(a["title"])}" width="560" height="700"></div></header>\n'
            f'<p class="about">{E(about)}</p>\n{ctrl}\n{lyrnote}\n'
            f'<article class="verses">{chr(10).join(stz)}</article><p class="printfoot">Printed from sacredaarti.com</p>'
            f'{card}<section class="related"><h2>Also sung with this</h2><ul>{rel}</ul></section>{pn}</div>')
    title = f'{a["title"]} Lyrics in Hindi & English with Meaning | {a["hi"]}'
    desc = f'{a["title"]} lyrics ({a["hi"]}) in Hindi with English transliteration and meaning of every stanza. {about}'[:290]
    ld = [{"@context": "https://schema.org", "@type": "MusicComposition", "name": a['title'], "alternateName": a['hi'], "inLanguage": "hi",
           "url": f"{DOMAIN}/aarti/{a['slug']}", "about": deity, "genre": "Hindu devotional", "description": about,
           "lyrics": {"@type": "CreativeWork", "text": '\n\n'.join(lyr)[:4800], "inLanguage": "hi"},
           "image": DOMAIN + im, "publisher": {"@type": "Organization", "name": "The Better Daily, LLC"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Sacred Aarti", "item": DOMAIN + "/"},
              {"@type": "ListItem", "position": 2, "name": a['title'], "item": f"{DOMAIN}/aarti/{a['slug']}"}]}]
    ldh = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    act = 'prayers' if KIND_GROUP[a['kind']] == 'mantra' else 'aartis'
    nav = ''.join(f'<a{" class=on aria-current=page" if act == k else ""} href="{u}">{en}<span class="deva">{h}</span></a>' for k, en, h, u in NAV)
    s = shell
    s = re.sub(r'<title>[^<]*</title><meta name="description" content="[^"]*">', lambda m: f'<title>{E(title)}</title><meta name="description" content="{E(desc)}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{DOMAIN}/aarti/{a["slug"]}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{E(title)}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{E(desc)}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{DOMAIN}/aarti/{a["slug"]}">', s, count=1)
    s = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{DOMAIN}{im}">', s, count=1)
    s = re.sub(r'(<script type="application/ld\+json">.*?</script>)+', lambda m: ldh, s, count=1, flags=re.S)
    s = re.sub(r'<nav class="nav" aria-label="Sections">.*?</nav>', lambda m: f'<nav class="nav" aria-label="Sections">{nav}</nav>', s, count=1)
    s = re.sub(r'<main>.*</main>', lambda m: f'<main>{body}</main>', s, count=1, flags=re.S)
    return s


def row(a, num):
    deity = LABEL[a['deity']]
    search = ' '.join([a['title'], a['hi'], deity, a['deity'], a['kind'], ' '.join(a['fest']), a['slug'].replace('-', ' ')]).lower()
    im = f'/img/{a["img"]}.webp'
    return (f'<li class="row" data-kind="{KIND_GROUP[a["kind"]]}" data-deity="{a["deity"]}" data-img="{im}" data-search="{E(search)}">\n'
            f'<span class="num">{num:02d}</span><a href="/aarti/{a["slug"]}" style="display:contents"><img class="tn" src="/img/t/{a["img"]}.webp" alt="" width="58" height="58" loading="lazy"><div><h3>{E(a["title"])}</h3><div class="hi">{a["hi"]}</div></div>\n'
            f'<div class="meta"><b>{deity}</b>{KIND_LABEL[a["kind"]]} · {E(a["fest"][0])}</div><span class="go">→</span></a></li>')


def main():
    known = home_rows()
    new_slugs = [a['slug'] for a in NEW]
    for a in NEW:
        known[a['slug']] = dict(deity=a['deity'], img=f'/img/{a["img"]}.webp', title=a['title'])
    idx = read('index.html')
    order = [sl for sl in re.findall(r'<span class="num">\d+</span><a href="/aarti/([^"]+)"', idx) if sl not in new_slugs]
    base = order.index(BEFORE) + 1
    order = order[:base] + new_slugs + order[base:]
    num = {sl: i + 1 for i, sl in enumerate(order)}
    shell = read(f'aarti/{RELATED[new_slugs[0]][0]}.html')
    for i, a in enumerate(NEW):
        prev = order[num[a['slug']] - 2]; nxt = order[num[a['slug']] % len(order)]
        write(f'aarti/{a["slug"]}.html', page_for(a, num[a['slug']], (prev, known[prev]['title']), (nxt, known[nxt]['title']), known, shell))
    # neighbours: Previous/Next and the page number of everything after the insert
    first, last = new_slugs[0], new_slugs[-1]
    p = read(f'aarti/{BEFORE}.html')
    p = re.sub(r'(<nav class="pn">.*?)<a href="/aarti/[^"]+">Next →<b>[^<]*</b></a>', lambda m: m.group(1) + f'<a href="/aarti/{first}">Next →<b>{E(known[first]["title"])}</b></a>', p, count=1)
    write(f'aarti/{BEFORE}.html', p)
    for sl in order[base + len(new_slugs):]:
        p = read(f'aarti/{sl}.html')
        p = re.sub(r'<p class="no">\d+ · ', f'<p class="no">{num[sl]:02d} · ', p, count=1)
        if sl == AFTER:
            p = re.sub(r'<nav class="pn"><a href="/aarti/[^"]+">← Previous<b>[^<]*</b></a>', f'<nav class="pn"><a href="/aarti/{last}">← Previous<b>{E(known[last]["title"])}</b></a>', p, count=1)
        write(f'aarti/{sl}.html', p)
    # home page list and ItemList
    for sl in new_slugs:
        idx = re.sub(r'<li class="row"[^>]*>\n<span class="num">\d+</span><a href="/aarti/' + sl + r'".*?</li>\n?', '', idx, flags=re.S)
    anchor = re.search(r'<li class="row"[^>]*>\n<span class="num">\d+</span><a href="/aarti/' + re.escape(order[base + len(new_slugs)]) + '"', idx).start()
    idx = idx[:anchor] + '\n'.join(row(a, num[a['slug']]) for a in NEW) + '\n' + idx[anchor:]
    idx = re.sub(r'<span class="num">\d+</span><a href="/aarti/([^"]+)"', lambda m: f'<span class="num">{num[m.group(1)]:02d}</span><a href="/aarti/{m.group(1)}"', idx)
    m = re.search(r'\{"@context": "https://schema.org", "@type": "ItemList".*?\]\}', idx)
    il = json.loads(m.group(0))
    il['itemListElement'] = [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/aarti/{sl}", "name": known[sl]['title']} for i, sl in enumerate(order)]
    idx = idx[:m.start()] + json.dumps(il, ensure_ascii=False) + idx[m.end():]
    write('index.html', idx)
    # sitemap
    sm = read('sitemap.xml')
    for sl in new_slugs:
        loc = f'<loc>{DOMAIN}/aarti/{sl}</loc>'
        if loc in sm:
            sm = re.sub(re.escape(loc) + r'<lastmod>[^<]*</lastmod>', loc + f'<lastmod>{TODAY}</lastmod>', sm)
        else:
            sm = sm.replace('</urlset>', f'<url>{loc}<lastmod>{TODAY}</lastmod></url></urlset>')
    write('sitemap.xml', sm)
    print('pages:', ', '.join(f'{num[s]:02d} {s}' for s in new_slugs), '| total', len(order))


if __name__ == '__main__':
    main()
