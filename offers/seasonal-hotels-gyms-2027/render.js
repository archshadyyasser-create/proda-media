// Render every <doc>_<lang>.html here to PDF + PNG preview, and report overflow / overlapping text.
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const NAMES = { gyms: 'PRODA-Fitness-Wall-Art-2027', hotels: 'PRODA-Hotels-Seasonal-Decor-2027', hotels_haram: 'PRODA-Hotels-Ramadan-Eid-2027' };
(async () => {
  const b = await chromium.launch();
  for (const f of fs.readdirSync(__dirname).filter(x => /_(ar|en)\.html$/.test(x))) {
    const [, key, L] = f.match(/^(.*)_(ar|en)\.html$/);
    const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
    await p.goto('file://' + path.join(__dirname, f));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const rep = await p.evaluate(() => {
      const o = { overflow: [], overlaps: [] }; const pg = document.querySelector('.page');
      if (pg.scrollHeight > pg.clientHeight + 1) o.overflow.push('page');
      const els = [...document.querySelectorAll('h1,.sub,figcaption,.note,h2,.items b,.items span,.box,.cta p,.wa,.mail,.addr,.tag')];
      const bx = els.map(e => ({ t: e.textContent.slice(0, 20), r: e.getBoundingClientRect(), e }));
      for (const a of bx) for (const c of bx) { if (a === c || a.e.contains(c.e) || c.e.contains(a.e)) continue;
        if (a.r.left < c.r.right - .5 && c.r.left < a.r.right - .5 && a.r.top < c.r.bottom - .5 && c.r.top < a.r.bottom - .5) o.overlaps.push(a.t + ' X ' + c.t); }
      o.gap = Math.round(document.querySelector('.foot').getBoundingClientRect().top - document.querySelector('.cta').getBoundingClientRect().bottom);
      return o; });
    console.log(f, JSON.stringify(rep));
    await p.screenshot({ path: path.join(__dirname, `prev_${key}_${L}.png`) });
    await p.pdf({ path: path.join(__dirname, `${NAMES[key]}-${L.toUpperCase()}.pdf`), width: '210mm', height: '297mm', printBackground: true, preferCSSPageSize: true });
    await p.close();
  }
  await b.close();
})();
