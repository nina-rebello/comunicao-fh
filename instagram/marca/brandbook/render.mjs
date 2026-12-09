// Gera o PDF (1920x1080, uma página por slide) e os PNG de prévia do brand book.
// Uso: node instagram/marca/brandbook/render.mjs
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import path from 'node:path';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';
const require = createRequire(import.meta.url);
let pw;
try { pw = require('playwright'); }
catch { pw = require(path.join(execSync('npm root -g').toString().trim(), 'playwright')); }
const dir = path.dirname(fileURLToPath(import.meta.url));
const browser = await pw.chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
await page.goto('file://' + path.join(dir, 'brandbook.html'));
await page.evaluate(() => document.fonts.ready);
await page.addStyleTag({ content: '@page{size:1920px 1080px;margin:0}body{background:none}.s{margin:0!important}' });
await page.pdf({ path: path.join(dir, 'fairhealth-brandbook.pdf'), width: '1920px', height: '1080px', printBackground: true });
fs.mkdirSync(path.join(dir, 'png'), { recursive: true });
const n = await page.locator('section.s').count();
for (let i = 0; i < n; i++) {
  await page.locator('section.s').nth(i).screenshot({ path: path.join(dir, 'png', `bb-${String(i + 1).padStart(2, '0')}.png`) });
}
await browser.close();
console.log('ok', n, 'slides');
