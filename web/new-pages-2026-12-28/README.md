# New pages 28 Dec 2026: /sculptures/ and /character/ (AR + EN)

Approved by Shady 28 Dec 2026 ("نفذ" on the daily ideas run, `ideas/LOG.md`). Built by `web/build_sculpture_character_pages.py` from the live /malls/ page (same head, CSS and header).
Not live yet: the ideas task has no access to the private repo `archshadyyasser-create/proda-site`. Publish per `web/PUBLISHING.md` (push to proda-site main, nothing else).

Copy into proda-site `public/` (new files only, nothing existing is replaced):
- `sculptures/index.html`, `ar/sculptures/index.html`
- `character/index.html`, `ar/character/index.html`
- `assets/s/*.webp` (frames from PRODA's own factory reels), `assets/c/*.webp` (Dal renders)
- `files/character/PRODA-Character-Offer-2027-AR.pdf`, `-EN.pdf` (same files as `email/att/`)
The pages also use `assets/m/b-*.webp`, `assets/style.css` and `assets/icon.svg`, already live.

Add to `public/sitemap.xml` (lastmod 2026-12-28): /sculptures/, /ar/sculptures/, /character/, /ar/character/.
Link from: the home page sculptures section (AR and EN), the 4 Jan Google Business post (Metricool 486688033, link now /ar/), and the 3 Jan character email (the PDFs stay attached).

Checked in Chromium at 1440 and 390 px: no horizontal scroll, no text overlap (script check + screenshots in `preview/`), Alexandria font, all images load. Snowman left out on purpose. No prices (sculptures are priced by design and size). Ownership line at the bottom of every page.
After the push: open the four URLs, confirm 200 and no 404 on images and PDFs.
