
"""Export three compact result tables from existing ML_project outputs.

Run from the project root:
    python RQ3/all_results.py

The script creates three CSV files:
1. key_results_midterm.csv
   Original vs. midterm features and a simple baseline.

2. key_results_strategies.csv
   Fixed vs. walk-forward training strategies.

3. key_results_weekly.csv
   Early prediction in weeks 4, 8, 12 and at the end of the course.

All results are based on the 2026 final test.
Existing result files are read-only inputs.
No notebooks are executed or models retrained.
"""

from pathlib import Path
import pandas as pd


# ------------------------------------------------------------
# Project directories
# ------------------------------------------------------------

ROOT = Path(__file__).resolve().parent

# Support running the script from either ML_project or RQ3.
if ROOT.name == "RQ3":
    ROOT = ROOT.parent

RQ2 = ROOT / "RQ2" / "data"
RQ3 = ROOT / "RQ3" / "data"


# ------------------------------------------------------------
# Helper functions
# ------------------------------------------------------------

def load(path):
    """Load an existing Parquet result file."""
    if not path.exists():
        print(f"MISSING: {path.relative_to(ROOT)}")
        return pd.DataFrame()

    return pd.read_parquet(path)


def save(name, table):
    """Save a result table and display its description and values."""

    if table.empty:
        print(f"SKIPPED: {name} (no matching results)")
        return

    descriptions = {
        "key_results_midterm.csv":
            "Original vs. midterm features and baseline (2026)",

        "key_results_strategies.csv":
            "Fixed vs. walk-forward training (2026)",

        "key_results_weekly.csv":
            "Early prediction: weeks 4, 8, 12 and final (2026)",
    }

    output = ROOT / name

    table.to_csv(
        output,
        index=False,
        encoding="utf-8-sig",
        float_format="%.4f"
    )

    print()
    print("=" * 70)
    print(f"TABLE: {descriptions.get(name, name)}")
    print(f"SAVED: {output.name} ({len(table)} rows)")
    print("=" * 70)

    print(
        table.to_string(
            index=False,
            float_format=lambda x: f"{x:.4f}"
        )
    )
    print()


# ============================================================
# TABLE 1: Impact of midterm features
# ============================================================

# Compares original models with models using midterm information.
#
# Random Forest predicts final grade groups (AB / CD / EF).
# Linear Regression predicts the numeric final grade (0-100).
# A simple midterm-homework rule is included as a baseline.
#
# Evaluation: 2026 final test.
# Training strategy: walk_forward for machine learning models.
#
# Metrics:
# - accuracy: higher is better
# - macro_f1: higher is better
# - mae: lower is better
#
# Output: key_results_midterm.csv

mid = load(RQ3 / "results_midterm_2026.parquet")
rule = load(RQ3 / "results_midterm_rule.parquet")

if not mid.empty:

    # Select the two models used in the main comparison.
    models = mid[
        (mid["experiment"] == "walk_forward")
        & (mid["model"].isin([
            "random_forest",
            "linear_regression"
        ]))
        & (
            (
                (mid["model"] == "random_forest")
                & (mid["task"] == "group")
            )
            |
            (
                (mid["model"] == "linear_regression")
                & (mid["task"] == "regression")
            )
        )
    ].copy()

    # Show the actual original feature set.
    models["feature_set"] = models["feature_set"].replace({
        "original": "original (activity_homework)"
    })

    models["comparison"] = "original_vs_midterm"

    columns = [
        "comparison",
        "model",
        "task",
        "feature_set",
        "experiment",
        "test_year",
        "accuracy",
        "macro_f1",
        "mae"
    ]

    # Add the simple course-formula baseline.
    if not rule.empty:

        rules = rule[
            (rule["test_year"] == 2026)
            & (rule["task"] == "group")
        ].copy()

        rules["comparison"] = "baseline"
        rules["feature_set"] = "midterm_homework"

        # The rule does not require model training.
        rules["experiment"] = "not_applicable"

        models = pd.concat(
            [models, rules],
            ignore_index=True,
            sort=False
        )

    save(
        "key_results_midterm.csv",
        models.reindex(columns=columns)
    )


# ============================================================
# TABLE 2: Fixed vs. walk-forward training
# ============================================================

# Compares two training strategies using the same model
# and the same selected midterm feature set.
#
# fixed:
#   Training years: 2019, 2021, 2022
#
# walk_forward:
#   Training years: 2019, 2021, 2022, 2023, 2024, 2025
#
# Both strategies are evaluated on the same 2026 students.
#
# Models:
# - Random Forest: grade group classification (AB / CD / EF)
# - Linear Regression: numeric grade prediction (0-100)
#
# Metrics:
# - accuracy and macro_f1: higher is better
# - mae: lower is better
#
# Output: key_results_strategies.csv

if not mid.empty:

    strategy = mid[
        (mid["feature_set"] != "original")
        & (
            (
                (mid["model"] == "random_forest")
                & (mid["task"] == "group")
            )
            |
            (
                (mid["model"] == "linear_regression")
                & (mid["task"] == "regression")
            )
        )
    ].copy()

    strategy_columns = [
        "model",
        "task",
        "feature_set",
        "experiment",
        "test_year",
        "accuracy",
        "macro_f1",
        "mae"
    ]

    strategy = (
        strategy
        .reindex(columns=strategy_columns)
        .sort_values(["task", "model", "experiment"])
    )

    save(
        "key_results_strategies.csv",
        strategy
    )


# ============================================================
# TABLE 3: Early prediction during the semester
# ============================================================

# Evaluates how accurately final grade groups (AB / CD / EF)
# can be predicted at different points during the course.
#
# Prediction checkpoints:
# - Week 4: early Moodle activity and available homework data
# - Week 8: more activity and homework information
# - Week 12: later-semester activity and homework information
# - Final: full-semester features
#
# Models:
# - Random Forest
# - Logistic Regression
#
# Feature set: activity_homework
# Training strategy: walk_forward
# Test year: 2026
#
# Metrics:
# - accuracy: higher is better
# - macro_f1: higher is better
#
# Output: key_results_weekly.csv

weekly = load(RQ2 / "results_2026_weekly_cutoffs.parquet")

if not weekly.empty:

    # Select the main models and feature set.
    mask = (
        (weekly["experiment"] == "walk_forward")
        & (weekly["feature_set"] == "activity_homework")
        & (weekly["model"].isin([
            "random_forest",
            "logistic_regression"
        ]))
    )

    weekly = weekly.loc[mask].copy()

    weekly["test_year"] = 2026
    weekly["week"] = weekly["week"].astype(str)

    # Add full-semester results for comparison.
    # These are read from the original RQ2 final-test files.
    full_parts = []

    for model, filename in [
        ("random_forest", "results_2026_random_forest.parquet"),
        ("logistic_regression", "results_2026_logistic_regression.parquet"),
    ]:

        full = load(RQ2 / filename)

        if full.empty:
            continue

        selected = full.loc[
            (full["model"] == model)
            & (full["task"] == "group")
            & (full["feature_set"] == "activity_homework")
            & (full["experiment"] == "walk_forward")
        ].copy()

        selected["week"] = "final"
        selected["test_year"] = 2026

        full_parts.append(selected)

    if full_parts:
        weekly = pd.concat(
            [weekly, *full_parts],
            ignore_index=True,
            sort=False
        )

    # Sort checkpoints chronologically.
    weekly["week_order"] = weekly["week"].map({
        "4": 4,
        "8": 8,
        "12": 12,
        "final": 99
    })

    weekly = weekly.sort_values([
        "model",
        "week_order"
    ])

    weekly_columns = [
        "model",
        "feature_set",
        "experiment",
        "test_year",
        "week",
        "accuracy",
        "macro_f1"
    ]

    save(
        "key_results_weekly.csv",
        weekly.reindex(columns=weekly_columns)
    )


# ------------------------------------------------------------
# Completion message
# ------------------------------------------------------------

print("Done. Three compact CSV summary tables were generated.")
