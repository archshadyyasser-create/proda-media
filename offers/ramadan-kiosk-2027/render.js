// Render offer_{ar,en}.html to PDF and to PNG previews, and report overflow / overlapping text boxes.
const { chromium } = require('playwright');
const path = require('path');
const dir = __dirname;
(async () => {
  const b = await chromium.launch();
  for (const L of ['ar', 'en']) {
    const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
    await p.goto('file://' + path.join(dir, `offer_${L}.html`));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    const rep = await p.evaluate(() => {
      const out = { fonts: [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + f.weight), overflow: [], overlaps: [] };
      const pg = document.querySelector('.page');
      if (pg.scrollHeight > pg.clientHeight + 1) out.overflow.push('page ' + pg.scrollHeight + '>' + pg.clientHeight);
      // every text leaf element
      const els = [...document.querySelectorAll('h1,.sub,figcaption b,figcaption span,.note,.who b,.who p,h2,.steps b,.steps span,.ex b,.ex span,.cta p,.wa,.mail,.addr,.tag')];
      const boxes = els.map(e => { const r = e.getBoundingClientRect(); return { t: e.textContent.slice(0, 25), x0: r.left, y0: r.top, x1: r.right, y1: r.bottom, e }; });
      for (const a of boxes) for (const c of boxes) {
        if (a === c || a.e.contains(c.e) || c.e.contains(a.e)) continue;
        if (a.x0 < c.x1 - 0.5 && c.x0 < a.x1 - 0.5 && a.y0 < c.y1 - 0.5 && c.y0 < a.y1 - 0.5) out.overlaps.push(a.t + ' X ' + c.t);
        }
      for (const e of els) { if (e.scrollWidth > e.clientWidth + 1) out.overflow.push('hscroll ' + e.textContent.slice(0, 25)); }
      const r = pg.getBoundingClientRect();
      for (const bx of boxes) if (bx.x0 < r.left - 0.5 || bx.x1 > r.right + 0.5 || bx.y1 > r.bottom + 0.5) out.overflow.push('out ' + bx.t);
      out.footTop = document.querySelector('.foot').getBoundingClientRect().top;
      out.ctaBottom = document.querySelector('.cta').getBoundingClientRect().bottom;
      return out;
    });
    console.log(L, JSON.stringify(rep));
    await p.screenshot({ path: path.join(dir, `prev_${L}.png`), fullPage: false });
    await p.pdf({ path: path.join(dir, `raw_${L}.pdf`), width: '210mm', height: '297mm', printBackground: true, preferCSSPageSize: true });
    await p.close();
  }
  await b.close();
})();
