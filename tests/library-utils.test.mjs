import test from 'node:test';
import assert from 'node:assert/strict';
import { filterTheorems } from '../proofs/library-utils.mjs';

const sample = [
  { id: 'C.1', kind: 'Theorem', title: 'Conditional economic allocation', topic: 'allocation', assumptions: ['convex set'], statement: 'unique maximizer' },
  { id: 'C.5', kind: 'Theorem', title: 'Skill preservation under fixed shares', topic: 'capability', assumptions: ['human capability'], statement: 'viability threshold' },
  { id: 'C.8', kind: 'Proposition', title: 'Matched marginal failure', topic: 'risk', assumptions: ['provider outages'], statement: 'tail probability' }
];

test('search is case-insensitive and includes formal statement content', () => {
  assert.deepEqual(filterTheorems(sample, { query: 'VIABILITY' }).map((x) => x.id), ['C.5']);
  assert.deepEqual(filterTheorems(sample, { query: 'conditional' }).map((x) => x.id), ['C.1']);
});

test('topic filtering works without a search query', () => {
  assert.deepEqual(filterTheorems(sample, { topic: 'risk' }).map((x) => x.id), ['C.8']);
});

test('search and topic filters compose', () => {
  assert.deepEqual(filterTheorems(sample, { query: 'theorem', topic: 'capability' }).map((x) => x.id), ['C.5']);
  assert.deepEqual(filterTheorems(sample, { query: 'theorem', topic: 'risk' }).map((x) => x.id), []);
});

test('empty query returns every item and unmatched query returns none', () => {
  assert.deepEqual(filterTheorems(sample, { query: '  ' }), sample);
  assert.deepEqual(filterTheorems(sample, { query: 'not in this manuscript' }), []);
});
