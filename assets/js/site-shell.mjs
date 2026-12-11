import { initTheme } from './theme.mjs';
import { initMobileNavigation } from './navigation.mjs';

let storage = null;
try {
  storage = window.localStorage;
} catch {
  storage = null;
}

const themeMedia = window.matchMedia?.('(prefers-color-scheme: dark)') ?? null;
const desktopMedia = window.matchMedia?.('(min-width: 761px)') ?? null;

initTheme({
  root: document.documentElement,
  storage,
  mediaQuery: themeMedia,
  toggleButton: document.getElementById('theme-toggle'),
  themeColorMeta: document.querySelector('meta[name="theme-color"]')
});

initMobileNavigation({
  button: document.getElementById('mobile-menu-toggle'),
  nav: document.getElementById('main-nav'),
  documentRef: document,
  desktopMediaQuery: desktopMedia
});
