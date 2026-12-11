# Human–AI Mutualism: analysis and code

Analysis scripts and computed results accompanying Human–AI Mutualism: Capability, Network Architecture and Collective Resilience.

Install code/requirements.txt. Scripts resolve paths from this repository root and expect original source data in data/ and an existing figures/ directory. Raw third-party inputs are not redistributed here. Acquire the exact files identified in provenance/ manifests from their original publishers and preserve directory names. The complete offline archive is supplied with the manuscript. No universal specialist advantage or AI bubble is established.

See EMPIRICAL_VERIFICATION.md for findings, limitations and checks. Results are descriptive or simulation-based unless explicitly stated otherwise.

## Integrated worked case
Run `python code/worked_decision.py` for the hypothetical engineering-services example. It requires no external data. The script jointly optimizes budget composition, task shares and fallback capacity, computes a cooperative surplus allocation, and verifies the solution with an independent active-constraint solve and a linear-programming optimality check. The 31-point capability-floor sensitivity is illustrative and uncalibrated. See results/worked_decision/results.json and figures/worked_decision.pdf.

## Website preview

The repository also contains a static research website. Serve the repository root over HTTP (rather than opening the files with `file://`, because the site uses JavaScript modules):

```bash
python -m http.server 8000
```

Then open:

- `http://localhost:8000/` — research homepage, evidence dashboard and interactive model lab.
- `http://localhost:8000/proofs.html` — searchable mathematical proof library.

The theme follows the operating-system preference until a visitor selects light or dark mode. The choice is saved in the browser. Mathematical notation is typeset with the pinned KaTeX browser distribution; if the renderer cannot load, the original notation remains visible.

## Website tests

The website has no build-time framework or runtime package dependencies. With Node.js 22 or later, run:

```bash
npm test
```

The tests cover theme preference handling, responsive-navigation behaviour, theorem-registry completeness and cross-references, search/topic filtering, and the homepage/proof-page contracts. GitHub Actions is configured to run the suite on pushes to `main` and `feat/design-c-proof-library`, and on pull requests targeting `main`.

The proof library contains the three main results (Theorems 4.1, 6.1 and A.1) and all 17 Appendix C results (C.1–C.17). The formal result type, numbering, assumptions, statements, proof arguments and stated caveats are kept separate from plain-language interpretation.
