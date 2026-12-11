import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const html = readFileSync(resolve(root, 'index.html'), 'utf8');

test('homepage loads the shared site-shell module and exposes accessible controls', () => {
  assert.match(html, /<script\\s+type="module"\\s+src="assets\\/js\\/site-shell\\.mjs"/);
  assert.match(html, /id="theme-toggle"[^>]*aria-label=/);
  assert.match(html, /id="mobile-menu-toggle"[^>]*aria-controls="main-nav"[^>]*aria-expanded="false"/);
  assert.match(html, /id="main-nav"/);
});

test('homepage links to proofs and preserves its research section anchors', () => {
  assert.match(html, /href="proofs\\.html"/);
  for (const anchor of ['research', 'evidence', 'lab', 'boundaries']) {
    assert.match(html, new RegExp(`id="${anchor}"`));
  }
});
