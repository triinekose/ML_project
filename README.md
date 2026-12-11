# P2 — Longitudinal Changes in Moodle Activity

Machine Learning course project (University of Tartu, 2026) on the Moodle logs and grades of the course *Theoretical
Computer Science*, 2019–2026.

- **RQ1.** How did student and teacher Moodle activity change between 2019 and 2026?
- **RQ2.** How well can students' final results be predicted from their activity and homework?
- **RQ3.** Do models trained on earlier cohorts work for later cohorts?

The dataset itself is described in [`data/README.md`](data/README.md) (partner's description, Estonian and English),
[`docs/`](docs) and [`manifest.csv`](manifest.csv).

## Repository layout

| Path                         | Contents                                                                                                |
|------------------------------|---------------------------------------------------------------------------------------------------------|
| `data/`                      | Raw dataset: `course_runs.csv` and one folder per year (`events.parquet`, `calendar.csv`, `grades.csv`) |
| `RQ1/`                       | Data cleaning and descriptive statistics                                                                |
| `RQ2/`                       | Features, models and the final test on 2026                                                             |
| `RQ3/`                       | Data drift, error analysis, mitigation and the midterm experiment                                       |
| `common/experiment_setup.py` | Shared feature sets, year splits and evaluation for the models in RQ2 and RQ3                           |
| `RQ*/data/`                  | Files created by the notebooks. **Not in git**: run the notebooks to create them                        |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Every notebook is run from its own folder (the default in Jupyter and PyCharm), because the paths are relative,
for example `../data` or `data/`.

## Run everything

```bash
python run_all.py
```

Runs all notebooks below in this order, starting from the raw `data/`, and stops at the first error.
The notebooks themselves are not changed; `python run_all.py --save` also saves the new outputs into them.
When a new notebook is added, add it to `NOTEBOOKS` in `run_all.py` and to the tables below.

## Run order

Run the folders in the order **RQ1 → RQ2 → RQ3**, and the notebooks inside a folder **by their number**.
Every notebook only reads files created by the notebooks before it.

### RQ1 — cleaning

The three cleaning notebooks are independent of each other and only read the raw `data/`.

| Notebook                    | Writes to `RQ1/data/`                                              |
|-----------------------------|--------------------------------------------------------------------|
| `grades_all_years_cleaning` | `students_cleaned.parquet`                                         |
| `calendar_cleaning`         | `calendar_all_cleaned.parquet`                                     |
| `events_cleaning`           | `student_events_cleaned.parquet`, `teacher_events_cleaned.parquet` |
| `general_statistics`        | Charts only; needs the three notebooks above                       |

### RQ2 — features and models

| Notebook                                  | Reads                                                  | Writes to `RQ2/data/`                                                                    |
|-------------------------------------------|--------------------------------------------------------|------------------------------------------------------------------------------------------|
| `01_cutoffs`                              | RQ1 students, calendar                                 | `cutoffs.csv`                                                                            |
| `02_activity_features`                    | RQ1 student events, students; `cutoffs.csv`            | `activity_features.parquet`                                                              |
| `03_normalisation`                        | `activity_features.parquet`                            | `activity_features_ranked.parquet`                                                       |
| `04_homework_features`                    | RQ1 students, calendar; `cutoffs.csv`                  | `homework_features.parquet`                                                              |
| `04b_model_dataset`                       | `03`, `04`, RQ1 students                               | `model_data.parquet` — the dataset for every model                                       |
| `05_baselines`                            | `model_data`                                           | `results_baselines`, `predictions_baselines`                                             |
| `06_random_forest`                        | `model_data`, results of `05`                          | `results_random_forest[_regression]`, `predictions_random_forest[_regression]`           |
| `07_decision_tree`                        | `model_data`                                           | `results_decision_tree`, `predictions_decision_tree`                                     |
| `08_k_means_clustering`                   | `activity_features`, `homework_features`, `model_data` | Nothing (clustering, optional)                                                           |
| `09_decision_tree_2026_test`              | `model_data`                                           | `results_2026_decision_tree[_regression]`, `predictions_2026_decision_tree[_regression]` |
| `10_logistic_linear_regression`           | `model_data`, results of `05` and `06`                 | `results_logistic_regression`, `results_linear_regression`, predictions                  |
| `11_logistic_linear_regression_2026_test` | `model_data`                                           | `results_2026_logistic_regression`, `results_2026_linear_regression`, predictions        |
| `12_random_forest_2026_test`              | `model_data`, results of `06` and `11`                 | `results_2026_random_forest[_regression]`, predictions                                   |
| `13_homework_grade_correlation`           | `model_data`                                           | Nothing (charts: homework vs final grade by year)                                        |
| `14_weekly_cutoffs`                       | `cutoffs.csv`, reruns `02`–`04b`; results of `06`, `10`–`12` | `cutoffs_week_N`, `model_data_week_N`, `results_weekly_cutoffs`, `results_2026_weekly_cutoffs` (N = 4, 8, 12) |

### RQ3 — does the model transfer to later years?

| Notebook                 | Reads                                              | Writes to `RQ3/data/`                                                                                |
|--------------------------|----------------------------------------------------|------------------------------------------------------------------------------------------------------|
| `02_data_drift`          | RQ1 students                                       | `drift_table.csv`                                                                                    |
| `03_error_analysis`      | Predictions of `06`, `07`, `09`–`12`; `model_data` | `error_shares`, `error_weak_students`, `error_predictions`                                           |
| `04_mitigation`          | `model_data`, results of `06`                      | `results_mitigation[_regression]`, `results_mitigation_2026`, predictions                            |
| `05_midterm`             | `model_data`, raw `grades.csv`                     | `model_data_added_midterm.parquet`                                                                   |
| `05_midterm_experiments` | `model_data`, `05_midterm`                         | `results_midterm_validation`, `results_midterm_2026`, `results_midterm_rule`, predictions, summaries |

`RQ3/midterm_setup.py` holds the midterm feature sets used by the two `05_midterm` notebooks.

## Notes

- **2026 is the final test year.** Models and settings are chosen on 2023–2025 only. 2026 is used once, in
  `09`, `11`, `12` and in the final sections of `RQ3/04_mitigation` and `RQ3/05_midterm_experiments`.
- **Running time.** The whole project runs in about 5 minutes; most of it is the parameter search in
  `06_random_forest` (about 3 minutes).
