import pandas as pd
import pytest

from src.analysis import pooled_vs_within_section


def test_confounded_link_vanishes_within_section():
    # y depends on section only (A high, B low); inside each section x and y
    # are uncorrelated, so a pooled link must disappear once section is removed.
    df = pd.DataFrame({
        "section": ["A"] * 4 + ["B"] * 4,
        "x": [1, 2, 3, 4, 1, 2, 3, 4],
        "y": [52, 54, 51, 53, 12, 14, 11, 13],
    })
    out = pooled_vs_within_section(df, ["x"], ["y"]).iloc[0]
    assert out["within_section"] == pytest.approx(0, abs=1e-9)


def test_real_link_survives_within_section(tiny):
    out = pooled_vs_within_section(tiny, ["x"], ["y"]).iloc[0]
    assert out["within_section"] > 0.9       # x and y rise together inside each section


def test_real_data_matches_quoted_headline_numbers():
    from src.clean import load_data
    df = load_data()
    out = pooled_vs_within_section(df, ["ai_verify_n"], ["grade"]).iloc[0]
    assert round(out["pooled"], 2) == 0.27   # quoted in the notebook and slides
    assert abs(out["within_section"]) < 0.05
