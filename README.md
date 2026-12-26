SUPERSEDED on 26 Dec 2026 by branch deploy-tmp-20261226. Do not deploy this package: its z/final.json predates the live home pages and would roll them back.

Deploy package for proda-sa.com, 23 Dec 2026 (booth cost page).
- d23/: the changed files: Ramadan kiosk PDFs (AR/EN) under /files/ , the Ramadan kiosk page (/ramadan-kiosk/ and /ar/ramadan-kiosk/, assets in /assets/kiosk/) with short links /kiosk (AR page) and /kiosk-en (EN page) in _redirects, plus (new /exhibition-stand-cost/ EN + /ar/exhibition-stand-cost/ AR, link block on the 2 exhibitions index pages and 16 show pages, sitemap.xml, llms.txt). d23/new.json = their SHA1.
- z/final.json: full file-digest manifest = live manifest of 22 Dec (checked equal to the live files on 23 Dec) + the new hashes. Netlify asks only for files it does not have, i.e. those in d23/.
- Built by web/build_cost_page.py on main from the live files.
