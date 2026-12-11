import test from 'node:test';
import assert from 'node:assert/strict';
import { theorems } from '../proofs/theorems.mjs';

const expectedIds = [
  '4.1', '6.1', 'A.1',
  ...Array.from({ length: 17 }, (_, index) => 'C.' + (index + 1))
];
const expectedKinds = {
  '4.1': 'Theorem', '6.1': 'Theorem', 'A.1': 'Theorem',
  'C.1': 'Theorem', 'C.2': 'Theorem', 'C.3': 'Proposition', 'C.4': 'Proposition',
  'C.5': 'Theorem', 'C.6': 'Theorem', 'C.7': 'Proposition', 'C.8': 'Proposition',
  'C.9': 'Proposition', 'C.10': 'Proposition', 'C.11': 'Proposition', 'C.12': 'Proposition',
  'C.13': 'Theorem', 'C.14': 'Theorem', 'C.15': 'Proposition', 'C.16': 'Corollary', 'C.17': 'Theorem'
};

test('the manuscript theorem registry contains all 20 original result identifiers exactly once', () => {
  assert.deepEqual(theorems.map((item) => item.id), expectedIds);
  assert.equal(new Set(theorems.map((item) => item.id)).size, expectedIds.length);
});

test('each result preserves its original kind and has source-grounded content fields', () => {
  for (const item of theorems) {
    assert.equal(item.kind, expectedKinds[item.id], item.id + ' kind');
    for (const field of ['title', 'source', 'topic', 'assumptions', 'statement', 'proof', 'interpretation', 'limitations']) {
      assert.ok(item[field], item.id + ' is missing ' + field);
    }
    assert.ok(Array.isArray(item.assumptions) && item.assumptions.length > 0, item.id + ' assumptions');
    assert.ok(item.proof.trim().length > 80, item.id + ' proof is too short');
    assert.ok(Array.isArray(item.related), item.id + ' related results');
    assert.doesNotMatch(item.proof, /TODO|proof to be added|placeholder/i, item.id + ' proof placeholder');
  }
});

test('every cross-reference resolves to a result in the same library', () => {
  const ids = new Set(theorems.map((item) => item.id));
  for (const item of theorems) {
    for (const relatedId of item.related) assert.ok(ids.has(relatedId), item.id + ' -> ' + relatedId);
  }
});

test('scientific caveats remain explicit for human capability, capital and network claims', () => {
  const byId = Object.fromEntries(theorems.map((item) => [item.id, item]));
  assert.match(byId['C.5'].limitations, /not a mathematical proof that humans universally become less intelligent/i);
  assert.match(byId['C.15'].limitations, /not a proof of an actual financial bubble/i);
  assert.match(byId['C.17'].limitations, /not uniform nonlinear basin guarantees/i);
  assert.match(byId['C.14'].proof, /√\\(r̄\\/r₀\\)/);
  assert.match(byId['C.17'].proof, /δ_t=UΔx_t/);
  assert.match(byId['6.1'].limitations, /unrestricted transfers/i);
});
