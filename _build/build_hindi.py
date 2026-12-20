"""Add the short Hindi introduction under the English intro on selected pages.

Run from the site root, last (after build_site.py, build_new.py and build_festivals.py).
Running it again replaces the paragraph rather than adding a second one.
"""
import html, os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
from hindi import HI

STYLE = 'font-family:var(--deva);font-size:18px;line-height:1.75;padding-top:2px'
OLD = re.compile(r'<p class="about hi-sum"[^>]*>.*?</p>\n?', re.S)
ABOUT = re.compile(r'((?:<p class="about"(?: style="[^"]*")?>.*?</p>)+\n?)', re.S)


def main():
    done = 0
    for slug, text in HI.items():
        path = f'aarti/{slug}.html'
        s = open(path, encoding='utf-8').read()
        s = OLD.sub('', s)
        para = f'<p class="about hi-sum" lang="hi" style="{STYLE}">{html.escape(text, quote=False)}</p>\n'
        s, n = ABOUT.subn(lambda m: m.group(1) + para, s, count=1)
        if n != 1:
            raise SystemExit(f'no intro paragraph in {path}')
        open(path, 'w', encoding='utf-8').write(s)
        done += 1
    print(f'Hindi intros on {done} pages')


if __name__ == '__main__':
    main()
