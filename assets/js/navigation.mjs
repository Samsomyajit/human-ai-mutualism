export function setMobileMenuOpen(button, nav, open) {
  const isOpen = Boolean(open);
  button?.setAttribute?.('aria-expanded', String(isOpen));
  button?.setAttribute?.('aria-label', isOpen ? 'Close navigation menu' : 'Open navigation menu');
  button?.setAttribute?.('title', isOpen ? 'Close navigation menu' : 'Open navigation menu');
  nav?.classList?.toggle?.('is-open', isOpen);
  return isOpen;
}

export function initMobileNavigation({ button, nav, documentRef = globalThis.document, desktopMediaQuery } = {}) {
  if (!button || !nav) return () => {};

  const close = () => setMobileMenuOpen(button, nav, false);

  function onButtonClick() {
    const isOpen = button.getAttribute?.('aria-expanded') === 'true';
    setMobileMenuOpen(button, nav, !isOpen);
  }

  function onNavigationClick(event) {
    if (event.target?.closest?.('a')) close();
  }

  function onDocumentKeydown(event) {
    if (event.key === 'Escape' && button.getAttribute?.('aria-expanded') === 'true') {
      close();
      button.focus?.();
    }
  }

  function onDesktopChange(event) {
    if (event.matches) close();
  }

  setMobileMenuOpen(button, nav, false);
  button.addEventListener('click', onButtonClick);
  nav.addEventListener('click', onNavigationClick);
  documentRef?.addEventListener?.('keydown', onDocumentKeydown);
  if (desktopMediaQuery?.addEventListener) desktopMediaQuery.addEventListener('change', onDesktopChange);
  else desktopMediaQuery?.addListener?.(onDesktopChange);

  return () => {
    button.removeEventListener?.('click', onButtonClick);
    nav.removeEventListener?.('click', onNavigationClick);
    documentRef?.removeEventListener?.('keydown', onDocumentKeydown);
    if (desktopMediaQuery?.removeEventListener) desktopMediaQuery.removeEventListener('change', onDesktopChange);
    else desktopMediaQuery?.removeListener?.(onDesktopChange);
  };
}
