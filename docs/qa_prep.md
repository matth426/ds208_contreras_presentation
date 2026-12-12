# Q&A preparation

- **Why not a random forest?** The goal is explanation with effect sizes and intervals, not prediction. Cross-validation only checks the story holds on unseen students.
- **Why Spearman, not Pearson?** The habit scales are ordinal (1–5).
- **Is section a fair control?** It bundles teacher, schedule, cohort and grading, so I cannot say which part matters; hence the recommendation to investigate sections and model them directly.
- **Could adjusting for attendance bias results?** Possibly, if grade includes attendance. Removing that control left AI estimates almost unchanged.
- **Why keep outliers and zeros?** They are plausible real students. Zeros are flagged and their removal tested: no meaningful change.
- **Multiple testing?** About 8 tests; p ≈ 0.02 would not survive Bonferroni (≈ 0.006), so "try alone first" and "summarizing" are leads, not conclusions.
- **Does this prove AI does not affect learning?** No. It shows frequency and these self-reported habits are not linked to outcomes here. Causation needs before/after or experimental data.
- **Why standardize?** So effects are comparable, in grade points per SD.
- **Why only 305 students / 8 sections?** It limits power (especially the interaction test) and section-level conclusions; both are listed as limitations.
- **How do I know your numbers are right?** `python -m pytest` and the notebook's final assertion cell check the quoted values (e.g. pooled 0.27 vs within-section ≈ 0).
