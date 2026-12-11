import test from 'node:test';
import assert from 'node:assert/strict';
import { initMobileNavigation, setMobileMenuOpen } from '../assets/js/navigation.mjs';

class FakeClassList {
  constructor() { this.values = new Set(); }
  toggle(name, force) {
    const next = force === undefined ? !this.values.has(name) : Boolean(force);
    if (next) this.values.add(name); else this.values.delete(name);
    return next;
  }
  contains(name) { return this.values.has(name); }
}
class FakeElement {
  constructor() { this.attributes = {}; this.listeners = new Map(); this.classList = new FakeClassList(); this.focusCount = 0; }
  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return this.attributes[name] ?? null; }
  addEventListener(type, listener) { if (!this.listeners.has(type)) this.listeners.set(type, new Set()); this.listeners.get(type).add(listener); }
  removeEventListener(type, listener) { this.listeners.get(type)?.delete(listener); }
  dispatch(type, event = {}) { for (const listener of this.listeners.get(type) ?? []) listener({ target: this, ...event }); }
  focus() { this.focusCount += 1; }
}
class FakeMediaQuery {
  constructor() { this.listeners = new Set(); }
  addEventListener(type, listener) { if (type === 'change') this.listeners.add(listener); }
  removeEventListener(type, listener) { if (type === 'change') this.listeners.delete(listener); }
  change(matches) { for (const listener of this.listeners) listener({ matches }); }
}

function setup() {
  const button = new FakeElement();
  const nav = new FakeElement();
  const documentRef = new FakeElement();
  const desktopMediaQuery = new FakeMediaQuery();
  button.setAttribute('aria-expanded', 'false');
  const cleanup = initMobileNavigation({ button, nav, documentRef, desktopMediaQuery });
  return { button, nav, documentRef, desktopMediaQuery, cleanup };
}

test('setMobileMenuOpen synchronizes expanded state and the navigation class', () => {
  const button = new FakeElement();
  const nav = new FakeElement();
  setMobileMenuOpen(button, nav, true);
  assert.equal(button.getAttribute('aria-expanded'), 'true');
  assert.equal(button.getAttribute('aria-label'), 'Close navigation menu');
  assert.equal(nav.classList.contains('is-open'), true);
  setMobileMenuOpen(button, nav, false);
  assert.equal(button.getAttribute('aria-expanded'), 'false');
  assert.equal(button.getAttribute('aria-label'), 'Open navigation menu');
  assert.equal(nav.classList.contains('is-open'), false);
});

test('the menu button toggles navigation visibility', () => {
  const { button, nav, cleanup } = setup();
  button.dispatch('click');
  assert.equal(nav.classList.contains('is-open'), true);
  button.dispatch('click');
  assert.equal(nav.classList.contains('is-open'), false);
  cleanup();
});

test('Escape closes an open menu and returns focus to the toggle', () => {
  const { button, nav, documentRef, cleanup } = setup();
  button.dispatch('click');
  documentRef.dispatch('keydown', { key: 'Escape' });
  assert.equal(nav.classList.contains('is-open'), false);
  assert.equal(button.getAttribute('aria-expanded'), 'false');
  assert.equal(button.focusCount, 1);
  cleanup();
});

test('choosing a navigation link closes the mobile menu', () => {
  const { button, nav, cleanup } = setup();
  button.dispatch('click');
  const link = { closest: (selector) => selector === 'a' ? link : null };
  nav.dispatch('click', { target: link });
  assert.equal(nav.classList.contains('is-open'), false);
  assert.equal(button.getAttribute('aria-expanded'), 'false');
  cleanup();
});

test('switching to desktop layout closes the mobile menu', () => {
  const { button, nav, desktopMediaQuery, cleanup } = setup();
  button.dispatch('click');
  desktopMediaQuery.change(true);
  assert.equal(nav.classList.contains('is-open'), false);
  assert.equal(button.getAttribute('aria-expanded'), 'false');
  cleanup();
});
