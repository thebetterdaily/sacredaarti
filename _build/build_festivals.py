# -*- coding: utf-8 -*-
"""Build the festival pages (/festival/<slug>), the festivals index (/festivals) and the kids' corner (/kids),
and add them to sitemap.xml.

Run from the site root after build_site.py:  python3 _build/build_festivals.py
It borrows the header, footer and styles from the built guide.html, so the pages match the rest of the site.
"""
import os, re, json, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from festivals import FESTIVALS
import kids
import datetime
TODAY = datetime.date.today().isoformat()

DOMAIN = 'https://sacredaarti.com'
E = html.escape
BOOK_PB = 'https://www.amazon.com/dp/B0HSVK621V'
BOOK_KINDLE = 'https://www.amazon.com/dp/B0HQ29WYX9'
BOOK_KINDLE_IN = 'https://www.amazon.in/dp/B0HQ29WYX9'

with open('guide.html', encoding='utf-8') as _f:
    SHELL = _f.read()
HEAD_END = SHELL.index('<main>')
FOOT_START = SHELL.index('</main>')

def aarti_title(slug):
    with open(f'aarti/{slug}.html', encoding='utf-8') as fh:
        s = fh.read()
    return html.unescape(re.search(r'<h1>([^<]*)</h1>', s).group(1))

PIC = {'vasant-panchami': 'jai-saraswati-mata', 'maha-shivratri': 'om-jai-shiv-omkara', 'holi': 'aarti-kunj-bihari-ki',
       'navratri': 'jai-ambe-gauri', 'ram-navami-hanuman-jayanti': 'shri-ramchandra-kripalu', 'janmashtami': 'aarti-kunj-bihari-ki',
       'ganesh-chaturthi': 'jai-ganesh-deva', 'karva-chauth': 'karva-chauth-vrat-katha', 'diwali': 'om-jai-lakshmi-mata',
       'satyanarayan-puja': 'jai-lakshmi-ramana'}

def picture(f):
    """Reuse the deity artwork from the matching aarti page; fall back to the Om mark."""
    slug = PIC.get(f['slug'])
    if slug:
        with open(f'aarti/{slug}.html', encoding='utf-8') as fh:
            m = re.search(r'<div class="dimg[^"]*"><img src="([^"]+)"[^>]*></div>', fh.read())
        if m:
            return f'<div class="dimg"><img src="{m.group(1)}" alt="{E(f["deity"])}, devotional illustration for {E(f["name"])}" width="560" height="700"></div>'
    return '<div class="dimg om">ॐ</div>'

def book_card():
    return ('<aside class="bookcard" style="margin:34px 0 8px;padding:20px 22px;border:1px solid var(--rule);background:var(--card);border-radius:16px;display:flex;gap:18px;align-items:center;flex-wrap:wrap">'
            '<a href="/book" style="flex:0 0 auto"><img src="/img/book-cover.jpg" alt="Sacred Aarti Sangrah book cover" width="72" height="108" loading="lazy" style="width:72px;height:auto;border-radius:6px;box-shadow:0 6px 16px rgba(0,0,0,.18)"></a>'
            '<div style="flex:1 1 260px"><p style="font-family:var(--serif);font-size:20px;color:var(--ink);margin:0 0 4px">Keep the aartis on your puja shelf</p>'
            '<p style="color:var(--ink2);font-size:15px;margin:0 0 4px">Sacred Aarti Sangrah collects the core aartis, chalisas and daily prayers with the Hindi text, the words in English letters to sing along, and the English meaning, in large type made for the puja shelf.</p>'
            f'<a class="pill dark" style="margin:10px 8px 0 0" href="{BOOK_PB}" data-in="{BOOK_KINDLE_IN}" data-in-label="Kindle on Amazon.in \u2192" rel="noopener" target="_blank">Buy the paperback on Amazon \u2192</a>'
            f'<a class="pill line" style="margin:10px 0 0" href="{BOOK_KINDLE}" data-in-hide rel="noopener" target="_blank">Kindle edition \u2192</a></div></aside>')

def shell(title, desc, canon, body, ld):
    head = SHELL[:HEAD_END]
    head = re.sub(r'<title>[^<]*</title>', lambda m: f'<title>{E(title)}</title>', head, count=1)
    head = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{E(desc)}">', head, count=1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', lambda m: f'<link rel="canonical" href="{DOMAIN}{canon}">', head, count=1)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{E(title)}">', head, count=1)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{E(desc)}">', head, count=1)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', lambda m: f'<meta property="og:url" content="{DOMAIN}{canon}">', head, count=1)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    head = head.replace('</head>', lds + '</head>', 1)
    return head + '<main>' + body + SHELL[FOOT_START:]

def h1(f):
    return f['name'] + (' at Home' if 'Puja' in f['name'] else ' Puja at Home')

def festival_page(f, others):
    facts = f'<div><b>{E(f["when"])}</b>When</div><div><b>{E(f["deity"])}</b>Worshipped</div><div><b>{E(f["colour"])}</b>Colour</div>'
    ready = ''.join(f'<li>{E(x)}</li>' for x in f['ready'])
    steps = ''.join(f'<li>{E(x)}</li>' for x in f['steps'])
    sing = ''.join(f'<li><a href="/aarti/{s}">{E(aarti_title(s))}</a>: {E(why)}</li>' for s, why in f['aartis'])
    faq = ''.join(f'<h3>{E(q)}</h3><p>{E(a)}</p>' for q, a in f['faq'])
    more = ''.join(f'<li><a href="/festival/{o["slug"]}">{E(o["name"])}</a></li>' for o in others)
    sec = 'style="max-width:720px;padding:22px 0 6px"'
    h2 = 'style="font-size:30px;letter-spacing:-.02em;margin-bottom:6px"'
    body = f'''<div class="wrap">
<p class="crumbs"><a href="/">Sacred Aarti</a> / <a href="/festivals">Festivals</a> / {E(f['name'])}</p>
<header class="dhead"><div><p class="no">FESTIVAL GUIDE</p><h1>{E(h1(f))}</h1><p class="hi">{f['hi']}</p>
<div class="facts">{facts}</div></div>{picture(f)}</header>
<p class="about">{E(f['lede'])}</p>
<section class="prose" {sec}><h2 {h2}>What it celebrates</h2><p>{E(f['about'])}</p></section>
<section class="prose" {sec}><h2 {h2}>What to keep ready</h2><ul>{ready}</ul></section>
<section class="prose" {sec}><h2 {h2}>Doing the puja at home</h2><ol>{steps}</ol><p>New to doing aarti at home? The <a href="/guide">puja guide</a> covers the basics: lighting the lamp, waving it and ending the puja.</p></section>
<section class="prose" {sec}><h2 {h2}>Aartis and prayers to sing, in order</h2><ol>{sing}</ol></section>
<section class="prose" {sec}><h2 {h2}>For the children</h2><p>{E(f['kids'])}</p></section>
<section class="prose" {sec}><h2 {h2}>Common questions</h2>{faq}</section>
{book_card()}
<section class="related"><h2>Other festivals</h2><ul>{more}</ul></section></div>'''
    title = f"{h1(f)}: Steps, Aartis & Meaning | Sacred Aarti"
    desc = f"How to celebrate {f['name']} ({f['hi']}) at home: what it celebrates, what to keep ready, simple puja steps, which aartis to sing in order, and a short story for children."
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1(f), "inLanguage": "en", "about": f['name'],
           "url": f"{DOMAIN}/festival/{f['slug']}", "description": f['lede'],
           "publisher": {"@type": "Organization", "name": "The Better Daily, LLC"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Sacred Aarti", "item": DOMAIN + "/"},
              {"@type": "ListItem", "position": 2, "name": "Festivals", "item": DOMAIN + "/festivals"},
              {"@type": "ListItem", "position": 3, "name": f['name'], "item": f"{DOMAIN}/festival/{f['slug']}"}]}]
    return shell(title, desc, f"/festival/{f['slug']}", body, ld)

def index_page():
    cards = ''.join(
        f'<li style="padding:16px 0;border-top:1px solid var(--rule)"><a href="/festival/{f["slug"]}" style="font-family:var(--serif);font-size:22px;color:var(--ink)">{E(f["name"])}</a>'
        f' <span class="deva" style="color:var(--muted)">{f["hi"]}</span><br><span style="color:var(--muted);font-size:14px">{E(f["when"])}</span>'
        f'<p style="margin:6px 0 0;color:var(--ink2)">{E(f["lede"])}</p></li>' for f in FESTIVALS)
    body = f'''<div class="wrap">
<p class="crumbs"><a href="/">Sacred Aarti</a> / Festivals</p>
<header class="dhead"><div><p class="no">FESTIVALS AT HOME</p><h1>Hindu Festivals at Home</h1><p class="hi">त्योहार</p></div><div class="dimg om">ॐ</div></header>
<p class="about">A simple guide to the main festivals of the year: what each one celebrates, what to keep ready, how to do the puja at home, and which aartis to sing, in order. Dates move each year with the lunar calendar, so each guide gives the lunar date and the months it usually falls in. For short prayers and stories for children, see the <a href="/kids" style="border-bottom:1.5px solid var(--accent)">kids' corner</a>.</p>
<ul style="list-style:none;max-width:760px;padding:10px 0 6px">{cards}</ul>
{book_card()}</div>'''
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Sacred Aarti", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Festivals", "item": DOMAIN + "/festivals"}]}]
    return shell('Hindu Festivals at Home: Puja Steps and Aartis for Each Festival | Sacred Aarti',
                 'How to celebrate Vasant Panchami, Maha Shivratri, Holi, Navratri, Ram Navami, Janmashtami, Ganesh Chaturthi, Karva Chauth, Diwali and Satyanarayan Puja at home, with simple steps and the aartis to sing.',
                 '/festivals', body, ld)

def kids_page():
    sec = 'style="max-width:760px;padding:22px 0 6px"'
    h2 = 'style="font-size:30px;letter-spacing:-.02em;margin-bottom:6px"'
    day = ''.join(f'<tr><td>{E(w)}</td><td><a href="/aarti/{s}">{E(aarti_title(s))}</a><br><span style="color:var(--muted);font-size:14px">{E(why)}</span></td></tr>' for w, s, why in kids.DAY)
    ages = ''.join(f'<h3>{E(a)}</h3><p>{E(t)}</p><p>' + ' · '.join(f'<a href="/aarti/{s}">{E(aarti_title(s))}</a>' for s in sl) + '</p>' for a, t, sl in kids.AGES)
    who = ''.join(f'<tr><td>{E(n)}</td><td>{E(t)} <a href="/aarti/{s}">Their aarti</a></td></tr>' for n, t, s in kids.WHO)
    stories = ''.join(f'<li><a href="/festival/{f["slug"]}">{E(f["name"])}</a>: {E(f["kids"].split(". ")[0])}.</li>' for f in FESTIVALS)
    tips = ''.join(f'<li>{E(t)}</li>' for t in kids.TIPS)
    body = f"""<div class="wrap">
<p class="crumbs"><a href="/">Sacred Aarti</a> / For children</p>
<header class="dhead"><div><p class="no">KIDS' CORNER</p><h1>Prayers and Stories for Children</h1><p class="hi">बच्चों के लिए</p></div><div class="dimg om">ॐ</div></header>
<p class="about">Short prayers for each part of the day, what to learn at each age, what each deity stands for, and the stories behind the festivals. Everything has the English lyrics and the meaning, so children who read English more easily can still sing along.</p>
<section {sec}><h2 {h2}>A prayer for each part of the day</h2><table class="tbl">{day}</table></section>
<section class="prose" {sec}><h2 {h2}>What to learn at each age</h2>{ages}</section>
<section {sec}><h2 {h2}>Who's who, in one line</h2><table class="tbl">{who}</table></section>
<section class="prose" {sec}><h2 {h2}>Festival stories</h2><p>Each festival guide ends with a short story to tell the children.</p><ul>{stories}</ul></section>
<section class="prose" {sec}><h2 {h2}>For parents: making it a habit</h2><ul>{tips}</ul></section>
{book_card()}</div>"""
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Sacred Aarti", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "For children", "item": DOMAIN + "/kids"}]}]
    return shell('Hindu Prayers for Kids: Daily Shlokas by Age, Stories and Meanings | Sacred Aarti',
                 'Simple Hindu prayers for children: a shloka for waking, meals, study and bedtime, what to learn at each age, what each deity stands for, and festival stories, with English lyrics and meaning.',
                 '/kids', body, ld)

def update_sitemap(paths):
    with open('sitemap.xml', encoding='utf-8') as fh:
        sm = fh.read()
    add = ''
    for path in paths:
        loc = f'<loc>{DOMAIN}{path}</loc>'
        if loc in sm:
            sm = re.sub(re.escape(loc) + r'<lastmod>[^<]*</lastmod>', loc + f'<lastmod>{TODAY}</lastmod>', sm)
        else:
            add += f'<url>{loc}<lastmod>{TODAY}</lastmod></url>'
    sm = sm.replace('</urlset>', add + '</urlset>')
    with open('sitemap.xml', 'w', encoding='utf-8') as fh:
        fh.write(sm)

def main():
    os.makedirs('festival', exist_ok=True)
    out = []
    for f in FESTIVALS:
        others = [o for o in FESTIVALS if o is not f]
        p = f'festival/{f["slug"]}.html'
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(festival_page(f, others))
        out.append(p)
    with open('festivals.html', 'w', encoding='utf-8') as fh:
        fh.write(index_page())
    out.append('festivals.html')
    with open('kids.html', 'w', encoding='utf-8') as fh:
        fh.write(kids_page())
    out.append('kids.html')
    update_sitemap(['/festivals', '/kids'] + [f'/festival/{f["slug"]}' for f in FESTIVALS])
    return out

if __name__ == '__main__':
    print('\n'.join(main()))
