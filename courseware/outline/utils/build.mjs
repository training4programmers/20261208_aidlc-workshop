// build.mjs — runs INSIDE the container (see Dockerfile / entrypoint.sh).
//
// Converts one Markdown document (the outline or a pre-course handout) into a styled PDF:
//   Markdown --(marked)--> HTML --(headless Chrome via puppeteer-core)--> PDF
//
// The Markdown is the source of record; the PDF is the deliverable. We drive
// Chrome through the DevTools protocol (puppeteer-core) rather than the
// `--print-to-pdf` CLI flag, because the CLI path hangs in this headless image.
//
// Usage: node build.mjs <input.md> <output.pdf>

import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { marked } from 'marked';
import puppeteer from 'puppeteer-core';

const [, , inPath, outPath] = process.argv;
if (!inPath || !outPath) {
  console.error('Usage: node build.mjs <input.md> <output.pdf>');
  process.exit(1);
}

const here = dirname(fileURLToPath(import.meta.url));
const css = readFileSync(join(here, 'outline.css'), 'utf8');

let md = readFileSync(inPath, 'utf8');
// Use the front matter's title as the PDF title, then strip the front matter (not rendered).
const frontMatter = md.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
const fmTitle = frontMatter ? (frontMatter[1].match(/^title:\s*(.+)$/m) || [])[1] : undefined;
const docTitle = (fmTitle || 'AI-Driven Development Lifecycle (AIDLC)').trim();
md = md.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n/, '');

const body = marked.parse(md);

const html = `<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>${docTitle}</title>
  <style>${css}</style>
</head>
<body>
${body}
</body>
</html>`;

const browser = await puppeteer.launch({
  executablePath: process.env.CHROME_PATH || '/usr/local/bin/chrome',
  headless: true,
  args: ['--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage'],
});

try {
  const page = await browser.newPage();
  await page.setContent(html, { waitUntil: 'load', timeout: 30000 });
  await page.pdf({
    path: outPath,
    format: 'Letter',
    printBackground: true,
    margin: { top: '0.8in', bottom: '0.8in', left: '0.8in', right: '0.8in' },
  });
} finally {
  await browser.close();
}

console.log(`    wrote ${outPath}`);
