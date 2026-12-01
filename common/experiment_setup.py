"""Shared setup for the supervised models in RQ2 and RQ3.

Every model notebook imports its data, feature sets, year splits and evaluation from here,
so that all models are trained and tested in exactly the same way.
"""
from pathlib import Path

import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
# the model dataset and the RQ2 results stay in RQ2/data
DATA_DIR = Path(__file__).resolve().parent.parent / "RQ2" / "data"
TARGET = "course_letter_grade"

# Targets for different prediction tasks
REGRESSION_TARGET = "course_numeric_grade"
CLASSIFICATION_TARGET = "course_letter_grade"

# Three non-overlapping grade categories
GRADE_GROUPS = {
    "A": "AB",
    "B": "AB",
    "C": "CD",
    "D": "CD",
    "E": "EF",
    "F": "EF",
}

# Feature sets from the team plan (set A / B / C in the plan document)
FEATURES_A = [
    "n_events_rank", "active_days_rank", "active_weeks_rank",
    "n_forum_rank", "n_grades_rank", "n_homework_rank", "n_materials_rank",
    "n_navigation_rank", "n_other_rank", "n_recordings_rank", "n_events_last2w_rank",
]
FEATURES_B = ["mean_homework_score", "homework_submissions"]
FEATURE_SETS = {
    "activity": FEATURES_A,                         # 11 Moodle activity ranks
    "homework": FEATURES_B,                         # mean homework score + number of submissions
    "activity_homework": FEATURES_A + FEATURES_B,   # both
}

# year splits: each item is one fit, (training years, test years)
# 2026 is the final holdout and is not part of these experiments
PRE_2023 = [2019, 2021, 2022]
EXPERIMENTS = {
    # experiment 1: train once, evaluate the same model on each later year
    "fixed": [(PRE_2023, [2023, 2024, 2025])],
    # experiment 2: a new model for every test year, trained on all earlier years
    "walk_forward": [
        (PRE_2023, [2023]),
        (PRE_2023 + [2023], [2024]),
        (PRE_2023 + [2023, 2024], [2025]),
    ],
}

# RQ3 step 4: a new model for every test year, trained only on the most recent years
# kept apart from EXPERIMENTS, because the RQ2 notebooks loop over EXPERIMENTS
# 2020 has no grades, so the window skips it
WINDOW_EXPERIMENTS = {
    "last_2_years": [
        ([2021, 2022], [2023]),
        ([2022, 2023], [2024]),
        ([2023, 2024], [2025]),
    ],
    "last_3_years": [
        ([2019, 2021, 2022], [2023]),
        ([2021, 2022, 2023], [2024]),
        ([2022, 2023, 2024], [2025]),
    ],
}

# the run functions accept the name of any experiment above
ALL_EXPERIMENTS = {**EXPERIMENTS, **WINDOW_EXPERIMENTS}


def load_model_data():
    # shared model dataset produced by 04b_model_dataset.ipynb
    return pd.read_parquet(DATA_DIR / "model_data.parquet")


def run_experiment(model, features, experiment, model_data):
    # fit the model on each training split and evaluate it on the split's test years
    # returns one row of metrics per test year and one row per student prediction
    metrics, predictions = [], []
    for train_years, test_years in ALL_EXPERIMENTS[experiment]:
        train = model_data[model_data["year"].isin(train_years)]
        model.fit(train[features], train[TARGET])

        for year in test_years:
            test = model_data[model_data["year"] == year]
            pred = model.predict(test[features])
            metrics.append({
                "experiment": experiment,
                "test_year": year,
                "n_test": len(test),
                "accuracy": accuracy_score(test[TARGET], pred),
                "macro_f1": f1_score(test[TARGET], pred, average="macro", zero_division=0),
            })
            predictions.append(pd.DataFrame({
                "experiment": experiment,
                "test_year": year,
                "actor_id": test["actor_id"].values,
                "true": test[TARGET].values,
                "pred": pred,
            }))
    return pd.DataFrame(metrics), pd.concat(predictions, ignore_index=True)

def run_regression_experiment(model, features, experiment, model_data):
    """Evaluate numeric final grade predictions using shared year splits."""
    metrics, predictions = [], []

    for train_years, test_years in ALL_EXPERIMENTS[experiment]:
        train = model_data[model_data["year"].isin(train_years)]

        model.fit(train[features], train[REGRESSION_TARGET])

        for year in test_years:
            test = model_data[model_data["year"] == year]
            pred = model.predict(test[features])
            true = test[REGRESSION_TARGET]

            metrics.append({
                "experiment": experiment,
                "test_year": year,
                "n_test": len(test),
                "mae": mean_absolute_error(true, pred),
                "rmse": mean_squared_error(true, pred) ** 0.5,
                "r2": r2_score(true, pred),
            })

            predictions.append(pd.DataFrame({
                "experiment": experiment,
                "test_year": year,
                "actor_id": test["actor_id"].values,
                "true": true.values,
                "pred": pred,
            }))

    return pd.DataFrame(metrics), pd.concat(predictions, ignore_index=True)

def run_group_classification_experiment(model, features, experiment, model_data):
    """Predict AB, CD or EF using the shared year splits."""
    metrics, predictions = [], []

    for train_years, test_years in ALL_EXPERIMENTS[experiment]:
        train = model_data[model_data["year"].isin(train_years)]
        train_target = train[CLASSIFICATION_TARGET].map(GRADE_GROUPS)

        model.fit(train[features], train_target)

        for year in test_years:
            test = model_data[model_data["year"] == year]
            true = test[CLASSIFICATION_TARGET].map(GRADE_GROUPS)
            pred = model.predict(test[features])

            metrics.append({
                "experiment": experiment,
                "test_year": year,
                "n_test": len(test),
                "accuracy": accuracy_score(true, pred),
                "macro_f1": f1_score(
                    true, pred, average="macro", zero_division=0
                ),
            })

            predictions.append(pd.DataFrame({
                "experiment": experiment,
                "test_year": year,
                "actor_id": test["actor_id"].values,
                "true": true.values,
                "pred": pred,
            }))

    return pd.DataFrame(metrics), pd.concat(predictions, ignore_index=True)