// Overlap check for key pages: no two visible links/buttons in the same area may overlap.
// Run: python3 -m http.server 8765 (repo root), then node scripts/check_overlap.js [baseURL]
// Exits 1 and prints the overlapping pairs if any. Used by the daily site check.
const {chromium} = require('playwright');
const base = process.argv[2] || 'http://localhost:8765';
const PAGES = ['/index.html', '/grocery-prices.html', '/nj-gas-prices.html', '/shutdown-watch.html', '/ask-nick.html', '/custom-spreadsheet.html', '/rent-vs-buy-north-jersey.html', '/north-jersey-money.html'];
(async () => {
  const b = await chromium.launch(); let bad = 0;
  for (const w of [1280, 390]) for (const p of PAGES) {
    const pg = await b.newPage({viewport: {width: w, height: 900}});
    await pg.route(/^https?:\/\/(?!localhost|127\.0\.0\.1|cuccioandco\.com)/, r => r.abort());
    await pg.addInitScript(() => { try { localStorage.setItem('cc-consent', 'denied'); } catch (e) {} });
    await pg.goto(base + p); await pg.waitForTimeout(800);
    const hits = await pg.evaluate(() => {
      const els = [...document.querySelectorAll('main a, main button, section a')].filter(e => {
        const r = e.getBoundingClientRect(), cs = getComputedStyle(e);
        return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.position !== 'fixed' && !e.closest('details:not([open]),[hidden]');
      });
      const R = els.map(e => [...e.getClientRects()]), out = [];  // per line box, so a link that wraps is not one big box
      for (let i = 0; i < els.length; i++) for (let j = i + 1; j < els.length; j++) {
        if (els[i].contains(els[j]) || els[j].contains(els[i])) continue;
        const hit = R[i].some(a => R[j].some(c => Math.min(a.right, c.right) - Math.max(a.left, c.left) > 4 && Math.min(a.bottom, c.bottom) - Math.max(a.top, c.top) > 4));
        if (hit) out.push((els[i].innerText || els[i].href || '').slice(0, 40) + '  <>  ' + (els[j].innerText || els[j].href || '').slice(0, 40));
      }
      return out;
    });
    if (hits.length) { bad += hits.length; console.log('OVERLAP', w, p); hits.slice(0, 8).forEach(h => console.log('   ', h.replace(/\n/g, ' '))); }
    await pg.close();
  }
  await b.close(); console.log(bad ? bad + ' overlaps' : 'no overlaps'); process.exit(bad ? 1 : 0);
})();
