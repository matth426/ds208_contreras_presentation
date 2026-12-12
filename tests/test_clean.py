import pandas as pd
import pytest

from src.clean import load_data, merge_small_categories, flag_zero_exams, standardize


def test_load_data_fails_early_with_readme_pointer(tmp_path):
    with pytest.raises(SystemExit) as e:
        load_data(tmp_path / "nope.xlsx")
    assert "see README" in str(e.value)


def test_load_data_real_file_has_expected_shape():
    df = load_data()
    assert df.shape == (305, 19)
    assert df["id"].is_unique


def test_merge_small_categories_keeps_every_student(tiny):
    out = merge_small_categories(tiny)
    assert len(out) == len(tiny)                         # merged, never dropped
    assert (out["purpose_group"] == "other_low").sum() == 2
    assert (out["freq_group"] == "Rarely/Never").sum() == 2


def test_flag_zero_exams_leaves_raw_columns_untouched(tiny):
    before = tiny.copy()
    out = flag_zero_exams(tiny)
    pd.testing.assert_frame_equal(tiny, before)          # caller's frame not modified
    assert out["prelim_clean"].isna().sum() == 1
    assert out["midterm_clean"].isna().sum() == 1
    assert (out["prelim"] == 0).sum() == 1               # raw zero still there


def test_standardize_gives_mean_zero_sd_one(tiny):
    out = standardize(tiny, cols=["x", "y"])
    for col in ("x_z", "y_z"):
        assert out[col].mean() == pytest.approx(0, abs=1e-9)
        assert out[col].std(ddof=0) == pytest.approx(1, abs=1e-9)
    assert "x_z" not in tiny.columns                     # input copy, not modified
