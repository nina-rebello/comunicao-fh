import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require(path.join(execSync('npm root -g').toString().trim(), 'playwright')); }
const dir = path.dirname(fileURLToPath(import.meta.url));
const b = await pw.chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
await p.goto('file://' + path.join(dir, 'opcoes.html')); await p.evaluate(() => document.fonts.ready);
await p.addStyleTag({ content: '@page{size:1920px 1080px;margin:0}body{background:none}.s{margin:0!important}' });
await p.pdf({ path: path.join(dir, 'opcoes-de-fonte.pdf'), width: '1920px', height: '1080px', printBackground: true });
await p.locator('section.s').first().screenshot({ path: path.join(dir, 'previa.png') });
await b.close();
