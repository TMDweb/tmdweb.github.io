// usage: node render.js <deckDir> <outDir> <pdfPath>
const { chromium } = require('playwright');
(async () => {
  const [,, dir, outDir, pdf] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1400, height: 900 } });
  await p.goto('file://' + dir + '/index.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  const els = await p.$$('.slide'); const issues = [];
  for (let i = 0; i < els.length; i++) {
    await els[i].screenshot({ path: `${outDir}/s${String(i + 1).padStart(2, '0')}.png` });
    const bad = await els[i].evaluate(s => { const r = s.getBoundingClientRect(); const o = [];
      s.querySelectorAll('.header, .body, .footnote, .mgrid, .upg, .quad, .opts, table, .mcard, .meal-ex, .caption').forEach(e => { const q = e.getBoundingClientRect();
        if (q.bottom > r.bottom + 1 || q.right > r.right + 1 || q.left < r.left - 1) o.push(e.className + ':' + Math.round(q.bottom - r.top)); });
      const h = s.querySelector('.header'), nx = s.querySelector('.body, .mgrid, .upg, .quad, .opts');
      if (h && nx && h.getBoundingClientRect().bottom > nx.getBoundingClientRect().top + 1) o.push('header-overlap');
      return o; });
    if (bad.length) issues.push((i + 1) + ' ' + bad.join(','));
  }
  console.log('slides', els.length, 'issues', issues);
  if (pdf) await p.pdf({ path: pdf, width: '1280px', height: '720px', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
