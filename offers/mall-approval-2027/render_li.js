// Render li/li_N.html to 1080x1350 JPEGs and report overflow / overlapping text.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (let i = 1; i <= 6; i++) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.join(__dirname, 'li', `li_${i}.html`));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const rep = await p.evaluate(() => {
      const o = { overflow: [], overlaps: [] }; const pg = document.querySelector('.p');
      if (pg.scrollHeight > pg.clientHeight + 1) o.overflow.push('page ' + pg.scrollHeight);
      const els = [...document.querySelectorAll('h1,.kick,.en,.body,.swipe,.steps b,.steps span:not(.k),.k,.grid6 b,.grid6 span,.tl b,.tl span,.tl .d,.s,.cta p,.own,.n')];
      const bx = els.map(e => { const r = e.getBoundingClientRect(); return { t: e.textContent.slice(0, 20), r, e }; });
      for (const a of bx) for (const c of bx) { if (a === c || a.e.contains(c.e) || c.e.contains(a.e)) continue;
        if (a.r.left < c.r.right - .5 && c.r.left < a.r.right - .5 && a.r.top < c.r.bottom - .5 && c.r.top < a.r.bottom - .5) o.overlaps.push(a.t + ' X ' + c.t); }
      for (const x of bx) if (x.r.bottom > 1350 - 40 || x.r.left < 40 || x.r.right > 1040) o.overflow.push('edge ' + x.t);
      const imgs = [...document.querySelectorAll('img')].map(im => { const r = im.getBoundingClientRect(); return [Math.round(r.top), Math.round(r.bottom)]; });
      o.imgs = imgs; return o; });
    console.log(i, JSON.stringify(rep));
    await p.screenshot({ path: path.join(__dirname, 'li', `PRODA_MallFile_${String(i).padStart(2,'0')}_LI.jpg`), type: 'jpeg', quality: 92 });
    await p.close();
  }
  await b.close();
})();
