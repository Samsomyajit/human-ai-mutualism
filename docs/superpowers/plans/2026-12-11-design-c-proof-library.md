# Design C and Proof Library Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [x]`) syntax for tracking.

**Goal:** Upgrade the existing Human–AI Mutualism static website with a complete light/dark design system and a searchable, mathematically deep proof library while preserving current scientific content and interactions.

**Architecture:** Retain the existing static HTML/CSS/JavaScript site. Add a small tested theme ES module and a separate proof page backed by structured theorem data; use KaTeX for math rendering and Node's built-in test runner for verification.

**Tech Stack:** HTML5, CSS custom properties, vanilla JavaScript ES modules, KaTeX 0.19.1 (pinned CDN assets with SRI), Node.js built-in `node:test`.

**Spec:** `docs/superpowers/specs/2026-12-11-human-ai-mutualism-site-design.md`

## Global Constraints

- Preserve existing research, evidence, model-lab content and numerical outputs.
- Keep the static GitHub Pages-compatible architecture; do not add a frontend framework.
- Theme storage key is `human-ai-mutualism-theme`; document attribute is `data-theme="light|dark"`.
- Initial theme priority: valid saved preference, then system preference, then light.
- Preserve the original result IDs and result kinds: Theorem 4.1, Theorem 6.1, Theorem A.1, and Appendix C C.1–C.17.
- Proof statements, assumptions and proof text must be grounded in the manuscript; do not invent missing steps.
- Use KaTeX 0.19.1 with official SRI values and support `\\(...\\)` and `\\[...\\]`.
- Build theorem DOM using text nodes/textContent, not unsafe HTML injection.
- All controls must be keyboard accessible and responsive; respect reduced motion.
- No new third-party test dependency; run `node --test`.

## Review Focus

1. **Saved theme value is malformed or unavailable:** invalid storage must fall back to system preference, then light. Test valid/invalid/missing preference.
2. **System theme changes after page load:** an unpinned theme should respond to media-query changes; a manually saved theme should not be overridden. Test both cases.
3. **Narrow viewport and keyboard-only navigation:** menu state, focus and aria-expanded must remain correct. Test markup hooks and toggle logic.
4. **Proof source has incomplete or malformed TeX:** raw notation must remain visible if KaTeX fails; code blocks must not be parsed as math. Test render configuration, missing-KaTeX fallback and pre/code exclusion.
5. **Search/filter combinations and unknown related IDs:** empty search, no matches and combined filters must not crash or produce dead links. Test filter predicate and related-ID integrity.

---

## File map

- Modify `index.html`: add proof-library navigation, accessible theme control and mobile-nav state hooks; preserve current research sections.
- Modify `styles.css`: tokenise theme-sensitive surfaces and add complete dark-theme, theme-toggle and mobile-navigation styles.
- Create `assets/js/theme.mjs`: pure theme resolution plus browser theme initialization/persistence.
- Create `assets/js/navigation.mjs`: accessible mobile-navigation state and event handling.
- Create `assets/js/site-shell.mjs`: shared theme and navigation bootstrap used by both pages.
- Create `proofs.html`: standalone proof-library page sharing global identity, navigation and theme.
- Create `proofs.css`: theorem index, proof reading layout, responsive details and theme-aware mathematical surfaces.
- Create `proofs.js`: safe DOM rendering, search, topic filters, related links and KaTeX auto-render.
- Create `proofs/theorems.mjs`: structured source-grounded theorem records.
- Create `proofs/library-utils.mjs`: pure search/topic filtering helpers.
- Create `package.json`: `node --test` script, no runtime dependencies.
- Create `tests/theme.test.mjs`: pure theme behaviour tests.
- Create `tests/proofs.test.mjs`: theorem completeness, source IDs, related links and content checks.
- Create `tests/navigation.test.mjs`: keyboard and mobile-menu state tests.
- Create `tests/site-contract.test.mjs`: required navigation, theme hooks, KaTeX and page structure checks.

---

### Task 1: Establish a dependency-free test harness and theme contract

**Files:**
- Create: `package.json`
- Create: `tests/theme.test.mjs`
- Create: `assets/js/theme.mjs`

**Interfaces:**
- Produces `resolveTheme(storedTheme, systemTheme)` returning `"light" | "dark"`.
- Produces `nextTheme(currentTheme)` returning the opposite valid theme.
- Produces `applyTheme(root, theme, themeColorMeta)` which sets `root.dataset.theme` and the theme-color meta content.
- Produces `initTheme({ root, storage, mediaQuery, toggleButton, themeColorMeta })` which applies initial theme, persists manual toggles and returns a cleanup function.

- [x] **Step 1: Write failing tests** for:
  - `resolveTheme("dark", "light") === "dark"`.
  - `resolveTheme(null, "dark") === "dark"`.
  - `resolveTheme("invalid", "light") === "light"`.
  - `nextTheme("light") === "dark"` and inverse.
  - `applyTheme` writes the root attribute and browser theme-color value.
  - An unpinned theme follows a system preference change; a saved manual theme does not.
- [x] **Step 2: Run** `node --test tests/theme.test.mjs`; confirmed RED before implementing the theme module.
- [x] **Step 3: Implement** the pure functions and browser initializer in `assets/js/theme.mjs`; guard optional browser APIs and never persist the system-derived default as a manual preference.
- [x] **Step 4: Run** `node --test tests/theme.test.mjs`; passed: theme unit tests passed.
- [x] **Step 5: Commit** as `feat: add tested theme foundation`.

### Task 2: Apply Design C to the homepage and shared navigation

**Files:**
- Modify: `index.html`
- Modify: `styles.css`
- Create: `assets/js/navigation.mjs`
- Create: `assets/js/site-shell.mjs`
- Create: `tests/navigation.test.mjs`
- Create: `tests/site-contract.test.mjs`

**Interfaces:**
- Consumes: `initTheme` from Task 1.
- Produces: `initMobileNavigation({ button, nav })` and `setMobileMenuOpen(button, nav, open)`; accessible `#theme-toggle`, `#main-nav`, `#mobile-menu-toggle`, and a `proofs.html` navigation link.

- [x] **Step 1: Write failing tests** for `setMobileMenuOpen` and `initMobileNavigation`: open/close updates `aria-expanded`, the nav open state, Escape closes and returns focus, and selecting a nav link closes the menu. Extend site-contract checks for theme script, named theme button, `aria-controls`, `aria-expanded`, Proofs route and retained homepage anchors.
- [x] **Step 2: Run** `node --test tests/navigation.test.mjs tests/site-contract.test.mjs`; confirmed RED before implementing navigation and homepage hooks.
- [x] **Step 3: Update** the header markup and load the theme and navigation modules. Replace the mobile menu's current scroll-only behaviour with an accessible open/close menu. Keep existing hero, six research cards, evidence cards, lab panels, methods and repository links.
- [x] **Step 4: Add** dark-theme custom-property overrides for all existing page surfaces, cards, text, borders, evidence charts, controls, lab panels and footer. Add visible focus states and reduced-motion-safe transitions.
- [x] **Step 5: Run** `node --test tests/navigation.test.mjs tests/site-contract.test.mjs tests/theme.test.mjs`; passed: navigation, theme and homepage contract tests passed.
- [x] **Step 6: Commit** as `feat: add responsive dual-theme homepage`.

### Task 3: Create the source-grounded theorem registry

**Files:**
- Create: `proofs/theorems.mjs`
- Create: `tests/proofs.test.mjs`

**Interfaces:**
- Produces `theorems`, an array of records with `id`, `kind`, `title`, `source`, `topic`, `assumptions`, `statement`, `proof`, `interpretation`, `limitations` and `related`.
- Every `proof` contains the full argument from the manuscript, not a short summary.
- Source identifiers: `4.1`, `6.1`, `A.1`, and `C.1` through `C.17`.

- [x] **Step 1: Write failing registry tests** requiring exactly the 20 source IDs, valid original kinds, non-empty title/source/assumptions/statement/proof, unique IDs, and every related ID to resolve.
- [x] **Step 2: Run** `node --test tests/proofs.test.mjs`; confirmed RED before adding the registry.
- [x] **Step 3: Transcribe** the formal statements, assumptions and complete proofs from the uploaded manuscript. Preserve equation numbers, notation, result kinds and caveats. Add a source locator for each record. Where the source does not supply an interpretation or limitation, state that explicitly rather than inventing one.
- [x] **Step 4: Run** `node --test tests/proofs.test.mjs`; GitHub Actions run #6 passed the actual repository registry checks for all 20 results and their cross-references.
- [x] **Step 5: Commit** as `feat: add manuscript theorem registry`.

### Task 4: Build the searchable proof-library page

**Files:**
- Create: `proofs.html`
- Create: `proofs.css`
- Create: `proofs.js` (ES module)
- Create: `proofs/library-utils.mjs`
- Modify: `tests/site-contract.test.mjs`
- Modify: `tests/proofs.test.mjs`

**Interfaces:**
- Consumes: `theorems` from Task 3 and shared theme module from Task 1.
- Produces: `filterTheorems(theorems, { query, topic })` plus searchable theorem list, topic filters, theorem detail sections, proof expand/collapse, source labels, related-result links and accessible result count.

- [x] **Step 1: Write failing tests** for `filterTheorems` covering case-insensitive search, topic-only filtering, combined search/topic filters, empty query and zero matches. Extend page-contract tests for KaTeX CSS/JS, delimiters, labelled search, topic controls, theorem-list mount point, noscript message, theme toggle, guarded KaTeX availability and `pre`/`code` exclusion.
- [x] **Step 2: Run** `node --test tests/proofs.test.mjs tests/site-contract.test.mjs`; confirmed RED before creating the page and filter helper.
- [x] **Step 3: Create** the proof page shell with shared navigation, theme control, semantic main/aside landmarks and a responsive two-column index/detail layout.
- [x] **Step 4: Create** safe DOM rendering from structured records using text nodes/textContent. Use native `details/summary` for proof expansion; never place raw proof strings in `innerHTML`.
- [x] **Step 5: Implement** `filterTheorems(theorems, { query = "", topic = "all" })` in `proofs/library-utils.mjs`; add search and topic filtering that compose, handle empty/no-match input, preserve stable theorem anchors and update an `aria-live` result count.
- [x] **Step 6: Add** related-result navigation and a graceful math-render fallback. Use KaTeX 0.19.1 pinned CDN assets with the official SRI values; render `\\(...\\)` and `\\[...\\]`, while excluding `pre` and `code`.
- [x] **Step 7: Add** proof-page styles for both themes, readable equation overflow, long-proof line length, mobile stacking, focus visibility and reduced motion.
- [x] **Step 8: Run** `node --test`; GitHub Actions run #6 passed all 25 tests against the committed repository source.
- [x] **Step 9: Commit** as `feat: add searchable mathematical proof library` (proof page and source registry committed on the feature branch).

### Task 5: Cross-page validation and documentation

**Files:**
- Modify: `README.md`
- Modify: `tests/site-contract.test.mjs`
- Test: all files under `tests/`

- [x] **Step 1: Extend tests** to assert the homepage and proof page both expose the same theme key/controls, every theorem anchor is unique, all related links resolve, and existing homepage research anchors are retained.
- [x] **Step 2: Run** `node --test`; GitHub Actions run #6 completed successfully with 25 passed and 0 failed.
- [x] **Step 3: Update README** with local preview instructions (`python -m http.server`), test command (`npm test`) and proof-library route.
- [x] **Step 4: Review** theorem statements and proofs against the supplied manuscript; preserve the manuscript's result types, numbering and caveats. The empirical homepage content and model-lab code remain unchanged.
- [x] **Step 5: Commit** as `docs: document theme and proof library`.

---

## Final verification

Run `npm test` from the repository root. GitHub Actions run #6 passed 25/25 tests on Node.js 24. The remote diff audit confirms the original homepage content is preserved outside the theme/navigation edits, `app.js` is unchanged, and no research data files were changed. A headless browser preview was attempted in the local container but timed out; manual visual review at desktop/mobile widths in both themes remains for the project owner.
