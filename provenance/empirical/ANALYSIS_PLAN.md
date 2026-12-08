# Empirical verification plan

Set before inspecting task-level results in this session. This is an exploratory secondary analysis, not preregistered research.

Primary data: official Anthropic EconomicIndex releases 2025-02-10 and 2025-03-27. Pin repository revision and preserve input hashes. The unit is an aggregated O*NET task/classification cell, not a random individual worker or firm. Inspect the repository documentation and notebook to establish denominators before computation.

Primary checks:
1. Reproduce published aggregate automation/augmentation totals from archived tables and report unclassified mass.
2. Measure task-use concentration (top-10 and top-100 shares, effective task count) and sensitivity to common versus all task support across the two releases.
3. Compare task-use ranks and total variation across releases; this is stability across samples/model releases, not a causal time trend.
4. Assess occupation-level automation heterogeneity from task classifications; state the mapping and denominator, report category sizes, and avoid unsupported sampling confidence intervals from percentages without microdata.
5. Compare provider-use occupational composition to a separately supplied BLS employment benchmark as a descriptive representation ratio, not job displacement or workforce adoption.

Main text: directly observed aggregate patterns relevant to heterogeneous task allocation. Appendix: full classifications, concentration/rank sensitivity, exact provenance, coverage, failed access routes, and limitations. Do not calibrate the welfare, skill-retention, or network-feedback parameters from these data because they do not identify those quantities.
