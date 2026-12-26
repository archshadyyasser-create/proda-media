"""Give every bare WhatsApp link on the home and malls pages a first line that names the page,
so each lead shows where it came from (The Touch does this on every page). The project
lightbox link (#la) is left alone: app.js already fills it with the project name.
Usage: python3 web/patch_wa_prefill.py <site_dir> <out_dir>"""
import sys, os, urllib.parse
SITE, OUT = sys.argv[1], sys.argv[2]
T = {
 'index.html': 'Hello PRODA, I found you on proda-sa.com and I need: ',
 'ar/index.html': 'السلام عليكم برودا، وصلتكم من موقع proda-sa.com وأحتاج: ',
 'malls/index.html': 'Hello PRODA, I saw your malls page (proda-sa.com/malls). Our mall and occasion: ',
 'ar/malls/index.html': 'السلام عليكم برودا، شفت صفحة المولات في موقعكم. المول والمناسبة: ',
}
BARE = 'href="https://wa.me/966594440909"'
for p, t in T.items():
    h = open(os.path.join(SITE, p), encoding='utf-8').read()
    new = f'href="https://wa.me/966594440909?text={urllib.parse.quote(t)}"'
    la = 'id="la" target="_blank" rel="noopener" ' + BARE
    h2 = h.replace(la, '\x00LA\x00')
    n = h2.count(BARE)
    h2 = h2.replace(BARE, new).replace('\x00LA\x00', la)
    os.makedirs(os.path.dirname(os.path.join(OUT, p)) or OUT, exist_ok=True)
    open(os.path.join(OUT, p), 'w', encoding='utf-8').write(h2)
    print(p, n, 'links prefilled')
