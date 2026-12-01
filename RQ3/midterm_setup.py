
"""Shared midterm features and data loader for RQ3."""

from pathlib import Path
import sys

import pandas as pd

# Reuse the original RQ2 feature definitions
RQ2_DIR = Path(__file__).resolve().parent.parent / "RQ2"
sys.path.insert(0, str(RQ2_DIR))

from experiment_setup import FEATURE_SETS

DATA_DIR = Path(__file__).resolve().parent / "data"

MIDTERM_FEATURES = [
    "midterm_score",
    "took_midterm",
]

MIDTERM_FEATURE_SETS = {
    "midterm": MIDTERM_FEATURES,
    "midterm_homework": MIDTERM_FEATURES + FEATURE_SETS["homework"],
    "midterm_activity": MIDTERM_FEATURES + FEATURE_SETS["activity"],
    "midterm_activity_homework": (
        MIDTERM_FEATURES + FEATURE_SETS["activity_homework"]
    ),
}


def load_midterm_data():
    """Load the original model dataset with added midterm features."""
    return pd.read_parquet(
        DATA_DIR / "model_data_added_midterm.parquet"
    )
