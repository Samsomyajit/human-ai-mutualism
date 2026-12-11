# Human–AI Mutualism Website — Design Specification

**Date:** 2026-12-11  
**Version:** 1.0  
**Status:** Approved for implementation by the project owner  
**Design direction:** C — Interactive Research Laboratory  
**Appearance:** Light and dark themes  
**Mathematical depth:** Deep; formal statements, assumptions, derivations and proofs

## 1. Intent

Human–AI Mutualism is a research platform, not a promotional portfolio. It should let academic and technically curious readers understand the research question, inspect the evidence, explore the existing computational models, and verify the mathematical arguments.

The central question is:

> Under what conditions can human capability, artificial intelligence, economic productivity and collective resilience develop together without creating unacceptable dependencies or systemic risks?

The visitor journey is **understand → investigate → verify**.

## 2. Existing project baseline

The repository is a static website and research-code repository. The public website currently consists primarily of:
- `index.html`: a single-page research site with hero, six research dimensions, evidence dashboard, interactive model-lab sections, methods/limitations and repository links.
- `styles.css`: the visual system and responsive styling.
- `app.js`: existing allocation, evidence-filter, lab-tab, network, outage, cooperation and reveal interactions.
- Research assets under `code/`, `results/`, `figures/`, `data/` and `provenance/`.
- `EMPIRICAL_VERIFICATION.md`: empirical findings, verification checks and explicit claim boundaries.

There is no existing JavaScript package manifest or automated frontend test suite. The first implementation should therefore keep the website dependency-light and add a Node built-in test harness rather than introducing a frontend framework.

## 3. Goals

### Phase 1 — Visual system and homepage
1. Preserve the existing research content, evidence dashboard and working model-lab interactions.
2. Apply Design Direction C: an academic editorial surface combined with a computational research laboratory.
3. Support complete light and dark themes, including charts, cards, controls, equations, navigation and footer.
4. Follow the operating-system theme on first visit and persist the user's manual choice.
5. Improve global navigation and mobile menu behaviour.
6. Add a clear route to the proof library.
7. Keep the site responsive, keyboard accessible and usable with reduced motion.

### Phase 2 — Mathematical proof library
1. Add a dedicated proof-library page with the same identity and theme controls.
2. Preserve original manuscript numbering, terminology, assumptions and result types.
3. Include the main results Theorem 4.1, Theorem 6.1 and Theorem A.1, plus Appendix C results C.1–C.17.
4. Present formal statements, assumptions, equations, complete proof arguments, interpretation and limitations where these are stated in the manuscript.
5. Add searchable/filterable theorem navigation and cross-links between dependent results.
6. Render mathematical notation with KaTeX.
7. Make the library readable on mobile and usable without pointer-only interaction.

## 4. Non-goals for this milestone

- Do not implement the remaining advanced model-lab modules in this milestone.
- Do not change scientific models, parameter values, numerical outputs, empirical estimates or manuscript conclusions.
- Do not infer missing assumptions or invent proof steps where the manuscript is silent.
- Do not claim causal effects from descriptive evidence or generalize synthetic simulations to observed economies.
- Do not migrate the site to React, Next.js or another framework.
- Do not replace the existing website with a blank redesign or remove the current research repository content.

## 5. Visual direction

### Palette
Light theme:
- Ink: `#172A31`
- Deep ink: `#243B42`
- Warm paper: `#F3F3EC`
- Secondary paper: `#E9EDE5`
- White: `#FFFEFA`
- Teal: `#3E9288`
- Sage: `#C8E69B`
- Blue: `#6287A3`
- Orange: `#DF9865`

Dark theme:
- Background: `#101B22`
- Raised surface: `#17262E`
- Secondary surface: `#1E3038`
- Primary text: `#EDF3EF`
- Secondary text: `#A9B9B3`
- Teal: `#78BDB3`
- Sage: `#C8E69B`
- Blue: `#83A9C8`
- Orange: `#E6A477`

### Typography
- Headings: DM Serif Display.
- Body: DM Sans.
- Equations and technical metadata: DM Mono where appropriate; mathematical glyphs rendered by KaTeX.
- Keep body copy comfortable to read; do not make theorem proofs or long mathematical paragraphs excessively small.

### Behaviour
- Theme toggle is visible in the global navigation.
- Initial theme is saved preference if valid; otherwise system preference; otherwise light.
- Store manual preference under `human-ai-mutualism-theme`.
- Set `data-theme="light|dark"` on the document root.
- Update the browser theme-color metadata.
- Theme changes must not alter scientific data or model outputs.
- Mobile navigation must expose its state using `aria-expanded` and remain keyboard operable.
- Respect `prefers-reduced-motion`.

## 6. Proof-library content model

Each result record must contain:
- `id`: original identifier, e.g. `C.5` or `4.1`.
- `kind`: Theorem, Proposition or Corollary exactly as named in the manuscript.
- `title`: original result title.
- `source`: main text, Appendix A or Appendix C, with manuscript page/section reference.
- `topic`: capability, allocation, incentives, network stability, outage risk, cooperation, investment or nonlinear dynamics.
- `assumptions`: explicit assumptions and parameter domains.
- `statement`: formal result in the manuscript's notation.
- `proof`: complete proof argument transcribed faithfully, retaining steps and equations.
- `interpretation`: plain-language explanation that does not strengthen the result.
- `limitations`: boundary conditions and caveats stated by the manuscript.
- `related`: identifiers of results that are explicitly used or closely connected.

The proof page should display a theorem index, topic filters, search, source references, expandable proof sections and related-result links. It must not silently paraphrase a proof as if it were the full proof.

## 7. Mathematical rendering

Use KaTeX with pinned version and Subresource Integrity from the official KaTeX browser/auto-render documentation. Support `\\(...\\)` inline math and `\\[...\\]` display math. Keep raw TeX visible as a fallback when rendering fails. Code/preformatted blocks must be excluded from automatic math parsing.

KaTeX is chosen because the existing site is static, it has no runtime framework dependency, and the official documentation supports deferred browser loading and automatic rendering.

## 8. Technical architecture

- Keep the current static HTML/CSS/JavaScript stack.
- Add a small ES module for theme resolution and persistence.
- Add a dedicated `proofs.html` page, proof-library stylesheet and proof-library script.
- Keep theorem content in a structured data module separate from presentation.
- Build DOM nodes using safe text insertion; do not inject manuscript text as untrusted HTML.
- Use native HTML controls such as `details`, `button`, `input type="search"` and semantic landmarks.
- Add a Node.js built-in test suite (`node --test`) without third-party test dependencies.

## 9. Acceptance criteria

- Existing research, evidence and model-lab sections remain available.
- Light and dark themes work on the home and proof pages.
- System theme is respected on first visit; a manual choice persists.
- Theme toggle has an accessible name and updates its state.
- Mobile navigation opens/closes accessibly.
- Proof library includes 20 named results: 4.1, 6.1, A.1 and C.1–C.17.
- Every listed result has a non-empty statement, assumptions and proof text grounded in the manuscript.
- Original result kind, numbering and terminology are preserved.
- KaTeX renders inline and display math; malformed TeX remains inspectable.
- Search and topic filters work together and report the result count accessibly.
- Related-result links resolve to existing theorem identifiers.
- Automated tests pass with `node --test`.
- No unsupported scientific claim is introduced.
- Responsive and reduced-motion styles remain usable.

## 10. Approaches considered

1. **Framework migration:** rebuild in a frontend framework. Rejected for this milestone because the existing site is static, working and dependency-light; migration adds cost without improving the scientific content.
2. **Keep one giant page:** add all proofs and theme behaviour directly to the existing homepage. Rejected because long proofs would overwhelm the landing page and make navigation difficult.
3. **Incremental static-site extension (selected):** preserve the current homepage and model lab, add a shared theme module and a dedicated proof page with structured theorem data. This best protects existing work, supports GitHub Pages and keeps the proof library independently maintainable.

## 11. Implementation boundary

This approved specification covers Phase 1 and Phase 2 only. Later work on advanced simulations, downloadable computational notebooks, publication metadata and additional evidence dashboards should be planned separately.
