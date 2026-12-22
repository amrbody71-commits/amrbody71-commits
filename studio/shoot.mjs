// Render rig: serves this folder, opens a page in headless Chrome, and saves
// either one still or a numbered frame sequence.
//
//   node shoot.mjs still  <page> <out.png> [--w 1660] [--h 900] [--dpr 1] [--sel "#card"] [--full] [--dark]
//   node shoot.mjs frames <page> <outDir>  [--w 1660] [--h 700] [--n 96]
//
// A "frames" page must expose  window.ready (Promise)  and
// window.renderFrame(i, n) -> draws frame i of n onto <canvas id="c">.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import puppeteer from 'puppeteer-core';

const ROOT = process.env.SHOOT_ROOT ? path.resolve(process.env.SHOOT_ROOT) : path.dirname(fileURLToPath(import.meta.url));
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp',
  '.svg': 'image/svg+xml', '.ttf': 'font/ttf', '.woff2': 'font/woff2', '.glb': 'model/gltf-binary', '.gif': 'image/gif',
  '.md': 'text/plain', '.hdr': 'application/octet-stream' };

const [mode, page_, out, ...rest] = process.argv.slice(2);
const opt = {};
for (let i = 0; i < rest.length; i++) {
  if (rest[i].startsWith('--')) {
    const k = rest[i].slice(2);
    const v = rest[i + 1] && !rest[i + 1].startsWith('--') ? rest[++i] : true;
    opt[k] = v;
  }
}
const W = +(opt.w || 1660), H = +(opt.h || 900), DPR = +(opt.dpr || 1), N = +(opt.n || 96);

const server = http.createServer((req, res) => {
  const u = decodeURIComponent(req.url.split('?')[0]);
  let f = path.join(ROOT, u);
  if (!f.startsWith(ROOT)) { res.writeHead(403); return res.end(); }
  if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) { res.writeHead(404); return res.end('nf'); }
  res.writeHead(200, { 'content-type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream', 'cache-control': 'no-store' });
  fs.createReadStream(f).pipe(res);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}/`;

const browser = await puppeteer.launch({
  executablePath: CHROME, headless: 'new',
  args: ['--ignore-gpu-blocklist', '--enable-gpu', '--use-angle=d3d11', '--enable-webgl', '--hide-scrollbars',
    '--force-color-profile=srgb', '--disable-background-timer-throttling', '--autoplay-policy=no-user-gesture-required'],
});
try {
  const page = await browser.newPage();
  page.on('console', m => { const t = m.text(); if (!/Download the React|GPU stall/.test(t)) console.log('[page]', t); });
  page.on('pageerror', e => console.log('[pageerror]', e.message));
  await page.setViewport({ width: W, height: H, deviceScaleFactor: DPR });
  if (opt.dark) await page.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'dark' }]);
  if (opt.date) {                // pin "today" for pages that hide past entries
    await page.evaluateOnNewDocument(t => {
      const RealDate = Date; const fixed = new RealDate(t).getTime();
      class FakeDate extends RealDate { constructor(...a) { if (a.length) super(...a); else super(fixed); } static now() { return fixed; } }
      window.Date = FakeDate;
    }, opt.date);
  }
  if (mode === 'web') {         // screenshot a live site:  node shoot.mjs web <url> <out.png> [--wait ms] [--scroll px]
    await page.goto(page_, { waitUntil: 'networkidle2', timeout: 90000 }).catch(e => console.log('goto:', e.message));
    await new Promise(r => setTimeout(r, +(opt.wait || 2500)));
    if (opt.scroll) { await page.evaluate(y => window.scrollTo(0, y), +opt.scroll); await new Promise(r => setTimeout(r, 1200)); }
    await page.screenshot({ path: out, omitBackground: !!opt.alpha });
    console.log('saved', out, '|', await page.title());
    await browser.close(); server.close(); process.exit(0);
  }
  await page.goto(base + page_, { waitUntil: 'networkidle0', timeout: 120000 });
  await page.evaluate(() => document.fonts.ready);
  if (mode === 'still') {
    await page.evaluate(() => window.ready).catch(() => {});
    if (opt.wait) await new Promise(r => setTimeout(r, +opt.wait));
    if (opt.sel) { const el = await page.$(opt.sel); await el.screenshot({ path: out, omitBackground: !!opt.alpha }); }
    else await page.screenshot({ path: out, fullPage: !!opt.full, omitBackground: !!opt.alpha });
    console.log('saved', out);
  } else if (mode === 'frames') {
    fs.mkdirSync(out, { recursive: true });
    await page.evaluate(() => window.ready);
    for (let i = 0; i < N; i++) {
      const file = path.join(out, `f_${String(i).padStart(4, '0')}.png`);
      if (opt.canvas) {
        const data = await page.evaluate(async (i, n) => { await window.renderFrame(i, n); return document.getElementById('c').toDataURL('image/png'); }, i, N);
        fs.writeFileSync(file, Buffer.from(data.split(',')[1], 'base64'));
      } else {
        await page.evaluate(async (i, n) => { await window.renderFrame(i, n); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); }, i, N);
        await page.screenshot({ path: file });
      }
      if (i % 12 === 0) console.log('frame', i, '/', N);
    }
    console.log('saved', N, 'frames to', out);
  }
} finally {
  await browser.close();
  server.close();
}
