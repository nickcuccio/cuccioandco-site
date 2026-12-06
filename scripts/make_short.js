// Make a Cuccio & Co. YouTube Short (1080x1920 mp4, ~22 s, silent) from a small spec.
// Usage: node scripts/make_short.js spec.json out.mp4
// spec.json = {"kicker":"The Morning Brief","hook":"Max ~60 chars","points":["3 short lines, ~70 chars each"],
//              "cta":"cuccioandco.com/morning-brief","date":"Week of Dec. 7, 2026"}
// Optional: "durs":[seconds per slide] (hook, each point, cta) for longer videos such as the 60 s Money Brief video
// (scripts/brief_video.py builds that spec). Any number of points works when durs is given.
// Needs Playwright (require('playwright')) and ffmpeg. Brand: greens #0d3f29/#14623f/#edf5ee, red #c8102e, warm white #fffaf3. Never orange.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const [specPath, out] = process.argv.slice(2);
const S = JSON.parse(fs.readFileSync(specPath, 'utf8'));
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '..', 'img', 'logo.png')).toString('base64');
const esc = t => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const css = `*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#fffaf3;color:#11181c;
font-family:"Public Sans","Liberation Sans","DejaVu Sans",Arial,sans-serif;display:flex;flex-direction:column;padding:120px 96px}
.top{display:flex;align-items:center;gap:22px;font-weight:800;font-size:44px;color:#0d3f29}.top img{width:72px;height:72px;border-radius:16px}
.k{margin-top:150px;font-weight:800;font-size:40px;letter-spacing:.08em;text-transform:uppercase;color:#c8102e}
.d{margin-top:14px;font-size:38px;color:#4a5a55}
h1{margin-top:40px;font-size:104px;line-height:1.08;font-weight:800;color:#0d3f29}
.n{margin-top:150px;font-size:200px;font-weight:800;color:#c8102e;line-height:1}
.p{margin-top:40px;font-size:82px;line-height:1.18;font-weight:700;color:#0d3f29}
.bar{margin-top:auto;height:14px;background:#14623f;border-radius:7px}
.cta{margin-top:auto;background:#14623f;color:#fff;border-radius:40px;padding:70px 60px}
.cta b{display:block;font-size:52px;opacity:.85;font-weight:600}.cta span{display:block;margin-top:18px;font-size:50px;font-weight:800;overflow-wrap:anywhere}
.foot{margin-top:40px;font-size:34px;color:#4a5a55}`;
const top = `<div class="top"><img src="${logo}">Cuccio &amp; Co.</div>`;
const slides = [
  `${top}<div class="k">${esc(S.kicker || 'The Morning Brief')}</div>${S.date ? `<div class="d">${esc(S.date)}</div>` : ''}<h1>${esc(S.hook)}</h1><div class="bar"></div>`,
  ...S.points.map((p, i) => `${top}<div class="n">${i + 1}</div><div class="p">${esc(p)}</div><div class="bar"></div>`),
  `${top}<h1 style="margin-top:220px">${esc(S.cta_title || 'The Full Brief')}</h1><div class="cta"><b>${esc(S.cta_label || 'On cuccioandco.com')}</b><span>${esc(S.cta)}</span></div><div class="foot">${esc(S.note || 'General information, not investment advice.')}</div>`
];
(async () => {
  const dir = fs.mkdtempSync('/tmp/short-');
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (let i = 0; i < slides.length; i++) {
    await pg.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${slides[i]}</body></html>`);
    await pg.screenshot({ path: `${dir}/s${i}.png` });
  }
  await b.close();
  const dur = S.durs || slides.map((_, i) => (i === 0 || i === slides.length - 1) ? 5 : 4.5), fade = 0.5;
  const args = ['-y'];
  slides.forEach((_, i) => args.push('-loop', '1', '-t', String(dur[i] || 4.5), '-i', `${dir}/s${i}.png`));
  let f = '', last = '[0:v]', off = 0;
  for (let i = 1; i < slides.length; i++) {
    off += (dur[i - 1] || 4.5) - fade;
    f += `${last}[${i}:v]xfade=transition=fade:duration=${fade}:offset=${off.toFixed(2)}[v${i}];`;
    last = `[v${i}]`;
  }
  f += `${last}format=yuv420p[out]`;
  args.push('-filter_complex', f, '-map', '[out]', '-r', '30', '-c:v', 'libx264', '-movflags', '+faststart', out);
  execFileSync('ffmpeg', args, { stdio: 'ignore' });
  console.log('wrote', out, 'frames in', dir);
})();
