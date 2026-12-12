import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@pytest.fixture
def tiny():
    """Small table where each row exists to exercise one case."""
    return pd.DataFrame({
        "id": [1, 2, 3, 4, 5, 6],
        "section": ["A", "A", "A", "B", "B", "B"],
        "ai_freq": ["Never", "Rarely", "Often", "Often", "Sometimes", "Often"],
        "ai_purpose": ["no_use", "complete_tasks", "understand", "summarize", "understand", "solve"],
        "prelim": [0, 80, 85, 70, 75, 90],      # row 1 = zero exam (possible absence)
        "midterm": [60, 0, 88, 72, 74, 91],     # row 2 = zero exam
        "x": [1, 2, 3, 1, 2, 3],
        "y": [10, 20, 30, 1, 2, 3],
    })
