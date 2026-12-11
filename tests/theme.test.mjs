import test from 'node:test';
import assert from 'node:assert/strict';
import { applyTheme, initTheme, nextTheme, resolveTheme, THEME_STORAGE_KEY } from '../assets/js/theme.mjs';

class FakeMediaQuery {
  constructor(matches) { this.matches = matches; this.listeners = new Set(); }
  addEventListener(type, listener) { if (type === 'change') this.listeners.add(listener); }
  removeEventListener(type, listener) { if (type === 'change') this.listeners.delete(listener); }
  change(matches) { this.matches = matches; for (const listener of this.listeners) listener({ matches }); }
}
class FakeButton {
  constructor() { this.attributes = {}; this.listeners = new Map(); }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  addEventListener(type, listener) { this.listeners.set(type, listener); }
  removeEventListener(type) { this.listeners.delete(type); }
  click() { this.listeners.get('click')?.({ currentTarget: this }); }
}
function storageWith(value = null) {
  const state = { value, writes: [] };
  return { state, getItem(key) { assert.equal(key, THEME_STORAGE_KEY); return state.value; }, setItem(key, next) { assert.equal(key, THEME_STORAGE_KEY); state.value = next; state.writes.push(next); } };
}

test('resolveTheme prefers a valid saved choice', () => {
  assert.equal(resolveTheme('dark', 'light'), 'dark');
  assert.equal(resolveTheme('light', 'dark'), 'light');
});

test('resolveTheme falls back to the system choice and then light', () => {
  assert.equal(resolveTheme(null, 'dark'), 'dark');
  assert.equal(resolveTheme('invalid', 'dark'), 'dark');
  assert.equal(resolveTheme(null, 'invalid'), 'light');
});

test('nextTheme switches between the two supported themes', () => {
  assert.equal(nextTheme('light'), 'dark');
  assert.equal(nextTheme('dark'), 'light');
  assert.equal(nextTheme('unknown'), 'dark');
});

test('applyTheme updates the root attribute and browser theme colour', () => {
  const root = { dataset: {} };
  const meta = { value: '', setAttribute(name, value) { assert.equal(name, 'content'); this.value = value; } };
  applyTheme(root, 'dark', meta);
  assert.equal(root.dataset.theme, 'dark');
  assert.equal(meta.value, '#101B22');
  applyTheme(root, 'light', meta);
  assert.equal(root.dataset.theme, 'light');
  assert.equal(meta.value, '#F3F3EC');
});

test('an unpinned theme follows system changes until the visitor chooses manually', () => {
  const root = { dataset: {} };
  const media = new FakeMediaQuery(false);
  const storage = storageWith();
  const button = new FakeButton();
  const cleanup = initTheme({ root, storage, mediaQuery: media, toggleButton: button });
  assert.equal(root.dataset.theme, 'light');
  media.change(true);
  assert.equal(root.dataset.theme, 'dark');
  button.click();
  assert.equal(root.dataset.theme, 'light');
  assert.equal(storage.state.value, 'light');
  media.change(true);
  assert.equal(root.dataset.theme, 'light');
  assert.equal(button.attributes['aria-pressed'], 'false');
  cleanup();
  assert.equal(media.listeners.size, 0);
});

test('a saved manual theme is not overridden by system changes', () => {
  const root = { dataset: {} };
  const media = new FakeMediaQuery(false);
  const storage = storageWith('dark');
  initTheme({ root, storage, mediaQuery: media });
  media.change(false);
  assert.equal(root.dataset.theme, 'dark');
});

test('a storage failure does not prevent an in-session theme change', () => {
  const root = { dataset: {} };
  const button = new FakeButton();
  const storage = { getItem() { throw new Error('blocked'); }, setItem() { throw new Error('blocked'); } };
  initTheme({ root, storage, mediaQuery: new FakeMediaQuery(false), toggleButton: button });
  button.click();
  assert.equal(root.dataset.theme, 'dark');
});
