import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const html = readFileSync(resolve(root, 'index.html'), 'utf8');
const css = readFileSync(resolve(root, 'styles.css'), 'utf8');

test('homepage loads the shared site-shell module and exposes accessible controls', () => {
  assert.match(html, /<script\s+type="module"\s+src="assets\/js\/site-shell\.mjs"/);
  assert.match(html, /id="theme-toggle"[^>]*aria-label=/);
  assert.match(html, /id="mobile-menu-toggle"[^>]*aria-controls="main-nav"[^>]*aria-expanded="false"/);
  assert.match(html, /id="main-nav"/);
  assert.match(html, /document\.documentElement\.dataset\.theme = theme/);
});

test('homepage links to proofs and preserves its research section anchors', () => {
  assert.match(html, /href="proofs\.html"/);
  for (const anchor of ['research', 'evidence', 'lab', 'boundaries']) {
    assert.match(html, new RegExp('id="' + anchor + '"'));
  }
});

test('styles provide both theme surfaces, visible focus and reduced-motion support', () => {
  assert.match(css, /html\[data-theme="dark"\]/);
  assert.match(css, /:focus-visible/);
  assert.match(css, /prefers-reduced-motion:\s*reduce/);
  assert.match(css, /\.main-nav\.is-open/);
});

test('proof page pins KaTeX, exposes search/filter controls and loads its module', () => {
  const proofHtml = readFileSync(resolve(root, 'proofs.html'), 'utf8');
  assert.match(proofHtml, /katex@0\.19\.1\/dist\/katex\.min\.css/);
  assert.match(proofHtml, /katex@0\.19\.1\/dist\/katex\.min\.js/);
  assert.match(proofHtml, /katex@0\.19\.1\/dist\/contrib\/auto-render\.min\.js/);
  assert.match(proofHtml, /id="proof-search"/);
  assert.match(proofHtml, /id="topic-filter"/);
  assert.match(proofHtml, /id="proof-index"/);
  assert.match(proofHtml, /id="proof-results"/);
  assert.match(proofHtml, /<noscript>/);
  assert.match(proofHtml, /src="proofs\.js"/);
  assert.doesNotMatch(proofHtml, /id="proof-results"[^>]*aria-live=/);
  assert.match(proofHtml, /src="assets\/js\/site-shell\.mjs"/);
});

test('proof renderer excludes code blocks from math parsing and avoids HTML injection', () => {
  const proofJs = readFileSync(resolve(root, 'proofs.js'), 'utf8');
  assert.match(proofJs, /ignoredTags/);
  assert.match(proofJs, /pre/);
  assert.match(proofJs, /code/);
  assert.doesNotMatch(proofJs, /\.innerHTML\s*=/);
  assert.match(proofJs, /proofs\.html#.*anchorId/);
  assert.match(proofJs, /window\.location\.hash/);
  assert.match(proofJs, /scrollIntoView/);
});
