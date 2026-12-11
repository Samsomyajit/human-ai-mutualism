export const THEME_STORAGE_KEY = 'human-ai-mutualism-theme';

const THEMES = new Set(['light', 'dark']);
const THEME_COLORS = { light: '#F3F3EC', dark: '#101B22' };

export function resolveTheme(storedTheme, systemTheme) {
  if (THEMES.has(storedTheme)) return storedTheme;
  return THEMES.has(systemTheme) ? systemTheme : 'light';
}

export function nextTheme(currentTheme) {
  return currentTheme === 'dark' ? 'light' : 'dark';
}

export function applyTheme(root, theme, themeColorMeta) {
  const selected = THEMES.has(theme) ? theme : 'light';
  if (root?.dataset) root.dataset.theme = selected;
  if (themeColorMeta?.setAttribute) {
    themeColorMeta.setAttribute('content', THEME_COLORS[selected]);
  }
  return selected;
}

export function initTheme({ root, storage, mediaQuery, toggleButton, themeColorMeta } = {}) {
  let storedTheme = null;
  try {
    storedTheme = storage?.getItem?.(THEME_STORAGE_KEY) ?? null;
  } catch {
    storedTheme = null;
  }

  let manuallyPinned = THEMES.has(storedTheme);
  let currentTheme = resolveTheme(storedTheme, mediaQuery?.matches ? 'dark' : 'light');

  function updateButton() {
    if (!toggleButton?.setAttribute) return;
    toggleButton.setAttribute('aria-pressed', String(currentTheme === 'dark'));
    toggleButton.setAttribute('aria-label', `Switch to ${currentTheme === 'dark' ? 'light' : 'dark'} mode`);
    toggleButton.setAttribute('title', `Switch to ${currentTheme === 'dark' ? 'light' : 'dark'} mode`);
    const label = toggleButton.querySelector?.('[data-theme-label]');
    if (label) label.textContent = currentTheme === 'dark' ? 'Dark mode' : 'Light mode';
  }

  function apply(next) {
    currentTheme = applyTheme(root, next, themeColorMeta);
    updateButton();
  }

  function onToggle() {
    manuallyPinned = true;
    const next = nextTheme(currentTheme);
    apply(next);
    try {
      storage?.setItem?.(THEME_STORAGE_KEY, next);
    } catch {
      // Keep the choice for this page session even when storage is blocked.
    }
  }

  function onSystemChange(event) {
    if (!manuallyPinned) apply(event.matches ? 'dark' : 'light');
  }

  apply(currentTheme);
  toggleButton?.addEventListener?.('click', onToggle);
  if (mediaQuery?.addEventListener) mediaQuery.addEventListener('change', onSystemChange);
  else mediaQuery?.addListener?.(onSystemChange);

  return () => {
    toggleButton?.removeEventListener?.('click', onToggle);
    if (mediaQuery?.removeEventListener) mediaQuery.removeEventListener('change', onSystemChange);
    else mediaQuery?.removeListener?.(onSystemChange);
  };
}
