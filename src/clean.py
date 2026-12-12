"""Cleaning helpers for the GenAI-use survey.

Every function returns a NEW DataFrame (the caller's frame is never changed),
so the raw data stays reproducible. Docstrings explain *why*; code shows *what*.
"""
from pathlib import Path

import pandas as pd
from sklearn.preprocessing import StandardScaler

DATA_PATH = Path("data/record_data.xlsx")
SHEET = "data"
REQUIRED_COLUMNS = [
    "id", "section", "ai_freq", "ai_freq_n", "ai_purpose", "ai_explain_n",
    "ai_verify_n", "try_first_n", "conf_concepts", "conf_solve", "conf_assess",
    "attendance", "class_standing", "prelim", "midterm", "grade",
]
PREDICTORS = ["ai_freq_n", "ai_explain_n", "ai_verify_n", "try_first_n", "attendance"]


def load_data(path=DATA_PATH):
    """Load the survey sheet, failing early with a clear message.

    An early, readable failure is better than a wrong result later: a missing
    file points to the README, and a changed schema stops the pipeline here.
    """
    path = Path(path)
    if not path.exists():
        raise SystemExit(f"missing {path}: see README")
    df = pd.read_excel(path, sheet_name=SHEET)
    assert len(df) > 0, "loaded an empty file"
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    assert not missing, f"schema changed, missing columns: {missing}"
    return df


def merge_small_categories(df):
    """Merge categories too small to analyse alone (n = 1 to 3).

    Merging, not dropping, keeps every student in the population.
    """
    out = df.copy()
    out["freq_group"] = out["ai_freq"].replace({"Never": "Rarely/Never", "Rarely": "Rarely/Never"})
    out["purpose_group"] = out["ai_purpose"].replace({"no_use": "other_low", "complete_tasks": "other_low"})
    return out


def flag_zero_exams(df):
    """Mark exam scores of exactly 0 as missing in NEW columns.

    A true zero is unlikely (probably an absence), but the raw columns stay
    untouched so the robustness check can compare both versions.
    """
    out = df.copy()
    out["prelim_clean"] = out["prelim"].replace(0, float("nan"))
    out["midterm_clean"] = out["midterm"].replace(0, float("nan"))
    return out


def standardize(df, cols=PREDICTORS):
    """Add `_z` columns (mean 0, SD 1) so effects read 'per +1 standard deviation'.

    Re-run on a subset (e.g. sections A-F) so the SD is that group's own SD.
    """
    out = df.copy()
    scaled = StandardScaler().fit_transform(out[cols])
    for i, col in enumerate(cols):
        out[col.replace("_n", "") + "_z"] = scaled[:, i]
    return out
