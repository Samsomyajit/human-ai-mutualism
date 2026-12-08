# Human–AI Mutualism: analysis and code

Analysis scripts and computed results accompanying Human–AI Mutualism: Capability, Network Architecture and Collective Resilience.

Install code/requirements.txt. Scripts resolve paths from this repository root and expect original source data in data/ and an existing figures/ directory. Raw third-party inputs are not redistributed here. Acquire the exact files identified in provenance/ manifests from their original publishers and preserve directory names. The complete offline archive is supplied with the manuscript. No universal specialist advantage or AI bubble is established.

See EMPIRICAL_VERIFICATION.md for findings, limitations and checks. Results are descriptive or simulation-based unless explicitly stated otherwise.

## Integrated worked case
Run `python code/worked_decision.py` for the hypothetical engineering-services example. It requires no external data. The script jointly optimizes budget composition, task shares and fallback capacity, computes a cooperative surplus allocation, and verifies the solution with an independent active-constraint solve and a linear-programming optimality check. The 31-point capability-floor sensitivity is illustrative and uncalibrated. See results/worked_decision/results.json and figures/worked_decision.pdf.
