// Render approval_file.html to PDF + per-page PNG previews; report pages whose content runs past the footer, and overlapping text.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'approval_file.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const rep = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => {
    const body = pg.querySelector('.body'), foot = pg.querySelector('.foot');
    const last = [...body.querySelectorAll('*')].reduce((m, e) => Math.max(m, e.getBoundingClientRect().bottom), 0);
    const els = [...pg.querySelectorAll('h1,h2,p,td,th,small,b,span,li')].filter(e => e.children.length === 0 && e.textContent.trim());
    const bx = els.map(e => ({ e, r: e.getBoundingClientRect() })); const ov = [];
    for (const a of bx) for (const c of bx) { if (a === c || a.e.contains(c.e) || c.e.contains(a.e)) continue;
      if (a.r.left < c.r.right - 1 && c.r.left < a.r.right - 1 && a.r.top < c.r.bottom - 1 && c.r.top < a.r.bottom - 1) ov.push(a.e.textContent.slice(0, 18) + ' X ' + c.e.textContent.slice(0, 18)); }
    const hs = els.filter(e => e.scrollWidth > e.clientWidth + 1).map(e => e.textContent.slice(0, 20));
    return { page: i + 1, gap: Math.round(foot.getBoundingClientRect().top - last), overlaps: ov.slice(0, 6), hscroll: hs };
  }));
  console.log(JSON.stringify(rep));
  await p.pdf({ path: path.join(__dirname, 'PRODA-Mall-Approval-File-Template.pdf'), width: '210mm', height: '297mm', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
