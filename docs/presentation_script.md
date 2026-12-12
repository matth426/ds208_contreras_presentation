# 15-minute presentation script

About 1,500 spoken words (≈ 12 min) + 3 min Q&A. Bracketed text = demo or stage cue.
Before starting: `python -m pytest` (all pass), then Kernel > Restart & Run All so outputs are saved.

| Time | Segment | Rubric |
|---|---|---|
| 0:00–2:00 | Problem and objectives | Clarity |
| 2:00–4:00 | Data, structure, preparation | Technical |
| 4:00–7:00 | EDA and the section discovery (demo 1) | Technical + Demo |
| 7:00–9:30 | Modeling and validation (demo 2) | Technical + Demo |
| 9:30–12:00 | Sensitivity, findings, limits | Clarity + Language |
| 12:00–15:00 | Q&A (see `qa_prep.md`) | Q&A |

## 1. Problem and objectives (0:00–2:00)
Good day. Generative AI is now part of how students study. Teachers worry about two opposite risks: students lean on AI instead of learning, or use it like a tutor. My question: does *how* students use AI matter more than *how much*, for their grade and their confidence in solving problems on their own?

I used a survey of 305 students in 8 class sections, linked to class records. Three research questions: (1) is frequency of use related to grade or confidence; (2) are habits (asking AI to explain, verifying, trying alone first) related; (3) do those relationships survive once we account for section? Primary outcome is grade; secondary is confidence to solve without AI. Prelim, midterm and class standing are parts of the grade, so I excluded them as predictors.

## 2. Data and preparation (2:00–4:00)
[Show the repo tree in the README, then Steps 3–5.]
The project is organised so it runs from a fresh clone: data in `data/`, reusable functions in `src/`, tests in `tests/`. `load_data()` fails early with a pointer to the README if the file or columns are missing.

305 rows, 19 columns, no missing values or duplicates. Decisions: merge tiny categories (n = 1 to 3) instead of dropping students; keep outliers, since they are real students at risk; flag three zero exam scores in new columns and test their removal later; standardize predictors so effects read "per +1 standard deviation".

## 3. Exploration and the key discovery (4:00–7:00)
[DEMO 1: Step 6.2 grade-by-section boxplot, then Step 6.3 pooled vs within-section chart.]
53% use AI often or very often; only 5% rarely or never, so non-users are scarce. Section means run from about 59 (G) to 89 (A, E, F); section alone explains about 65% of grade variation (Kruskal-Wallis, p < 0.001).

Pooled across everyone, verifying AI answers correlates 0.27 with grade. Within the same section it falls to about 0.01. High-scoring sections simply verify more: classic confounding. Stopping at the first correlation table would have produced a false finding.

## 4. Modeling and validation (7:00–9:30)
[DEMO 2: Step 7 regression table, Step 9 effect plot.]
Techniques matched to the problem: Spearman for ordinal 1–5 scales, Kruskal-Wallis for sections, multiple regression with section dummies and HC3 robust errors for adjusted effects with confidence intervals.

Attendance: about +4.2 points per SD. Try alone first: about +1 (CI 0.1 to 1.8). Frequency, explaining and verifying: indistinguishable from zero. Summarizing as main purpose: about 3 points below understanding.

Validation: R² = 0.73, typical error 6.8 points; confidence model R² = 0.21. Five-fold cross-validation: AI habits alone ≈ 8%, section alone ≈ 62%, everything ≈ 70%. Shapiro-Wilk and Breusch-Pagan are borderline, hence robust errors; VIF ≤ 1.8. Dropping zero-exam students or the attendance control barely moves the estimates.

## 5. Sensitivity (9:30–10:45)
Sections G and H are very different, so I repeated everything on A–F only (n = 238). The main message holds. Attendance shrinks to about +2.8 but stays clear. "Try alone first" drops to about +0.55 with an interval that includes zero, so I call it fragile.

## 6. Findings, recommendations, limits (10:45–12:00)
Frequency of use: no meaningful link. Habits: only try-alone-first keeps a small, non-robust link. Section adjustment removes most apparent effects; verification is the clearest case.

Recommendations (suggestions, not proven cures): do not frame AI policy as simply more or less AI; encourage attempt-first habits with modest expectations; support attendance; investigate sections G and H before blaming AI; steer purposes toward understanding and practice.

Limits: one-time self-reported survey, so associations only; section bundles teacher, schedule and cohort; several tests, so isolated results are exploratory. Next steps: track students over a term and model sections with multilevel models.

[Close] The numbers I quoted are checked by the notebook's final assertion cell and by the test suite. [Optionally run `python -m pytest` live.] Thank you; I'm happy to take questions.
