# GenAI use, learning confidence & academic performance

DS 208 project · survey of 305 students in 8 class sections (Nov 6–18, 2026) · self-reported, one-time data.

## Problem and objectives
Teachers worry that students either *lean on AI instead of learning* or *use it as a tutor*. This project asks whether **how** students use generative AI matters more than **how much** they use it, for their grade and for their confidence in solving problems without AI.

1. Is how **often** students use AI related to grade or confidence?
2. Are specific **habits** (asking AI to explain, verifying answers, trying alone first) related to either outcome?
3. Do those relationships survive after accounting for class **section**?

Primary outcome: `grade`. Secondary outcome: `conf_solve`. Section is the control.

## Main findings (associations, not causes)
- Frequency of AI use has almost no link to grade (ρ ≈ 0.11) or confidence.
- "Verify AI answers" looks helpful when pooled (ρ ≈ 0.27 with grade) but is ≈ 0 **within sections**: a section effect, not a habit effect.
- Attendance is the strongest link to grade (≈ +4 points per SD); "try alone first" is small (≈ +1) and not robust once sections G and H are removed.
- Students who mainly use AI to *summarize* score ≈ 3 points below those who use it to *understand* (exploratory).

## How to run
```bash
pip install -r requirements.txt
python -m pytest              # functions and tests first
jupyter notebook ds208_contreras_notebook.ipynb   # Kernel > Restart & Run All
```
The notebook reads `data/record_data.xlsx` (no download needed). If the file is missing, `load_data()` stops with `missing data/record_data.xlsx: see README`.

## Project structure
```
.
├── README.md                      problem, objectives, how to run
├── requirements.txt
├── ds208_contreras_notebook.ipynb 11-step analysis (calls src/ functions)
├── data/
│   ├── record_data.xlsx           survey data (305 rows, 19 columns)
│   └── README.txt                 column dictionary and data notes
├── src/
│   ├── clean.py                   load_data, merge_small_categories, flag_zero_exams, standardize
│   └── analysis.py                pooled_vs_within_section, effects_table
├── tests/                         pytest: small tables, one row per case; invariants, not implementation
└── docs/
    ├── presentation_script.md     15-minute script with demo cues
    └── qa_prep.md                 likely questions and answers
```

## Conventions
Fail early (missing file, changed schema) · functions copy their input and never modify the caller's frame · docstrings explain *why* · numbers quoted in the text are checked by the notebook's final assertion cell and by `tests/test_analysis.py`.

## Limitations
Cross-sectional and self-reported; section bundles teacher, schedule and cohort (only 8 sections); tiny categories (`no_use` n = 1, `complete_tasks` n = 3); several tests were run, so isolated results are exploratory.
