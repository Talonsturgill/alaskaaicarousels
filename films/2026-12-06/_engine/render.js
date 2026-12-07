#!/usr/bin/env node
/* Render one film's frames. Loads film.html in Chromium, injects the timing and the end-card
   credit, then asks the page for every frame by time and saves a JPEG.

   node render.js <film.html> <timing.json> <outDir> [--from <sec>] [--credit "line|line"] [--stills]
   --from renders only the tail (the end card), for a copy whose music credit differs.
   --stills renders one frame per beat (and the end card) for a look before the full render. */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const [html, timingPath, outDir, ...rest] = process.argv.slice(2);
  const arg = n => { const i = rest.indexOf(n); return i >= 0 ? rest[i + 1] : null; };
  const timing = JSON.parse(fs.readFileSync(timingPath, 'utf8'));
  const credit = (arg('--credit') || '').split('|').filter(Boolean);
  const from = parseFloat(arg('--from') || '0');
  const fps = 30;
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ args: ['--font-render-hinting=none', '--disable-lcd-text'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.addInitScript(([t, c]) => { window.TIMING = t; window.CREDIT = c; }, [timing, credit]);
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => window.filmReady());
  if (errors.length) { console.error('page errors:\n' + errors.join('\n')); process.exit(2); }
  if (rest.includes('--stills')) {
    const at = [];
    timing.beats.forEach(b => { at.push(b.vs + 0.45 * (b.ve - b.vs)); at.push(b.end - 0.35); });
    at.push(timing.endStart + 1.6);
    for (let i = 0; i < at.length; i++) {
      await page.evaluate(t => window.renderAt(t), at[i]);
      await page.screenshot({ path: path.join(outDir, `still_${String(i).padStart(2, '0')}_${at[i].toFixed(2)}s.jpg`), type: 'jpeg', quality: 90 });
    }
  } else {
    const n = Math.round(timing.total * fps);
    for (let i = Math.floor(from * fps); i < n; i++) {
      await page.evaluate(t => window.renderAt(t), i / fps);
      await page.screenshot({ path: path.join(outDir, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 94 });
    }
    console.log(JSON.stringify({ frames: n, from: Math.floor(from * fps) }));
  }
  if (errors.length) { console.error('page errors:\n' + errors.join('\n')); process.exit(2); }
  await browser.close();
})();
