# runs every notebook of the project in the order of README.md, starting from the raw data in data/
#
#   python run_all.py          run all notebooks; the notebooks themselves are not changed
#   python run_all.py --save   also save the new outputs (tables, charts) into the notebooks
#
# stops at the first notebook that fails and prints the error

import argparse
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

ROOT = Path(__file__).resolve().parent

# the same order as in README.md: every notebook only reads files created by the notebooks before it
NOTEBOOKS = [
    "RQ1/grades_all_years_cleaning",
    "RQ1/calendar_cleaning",
    "RQ1/events_cleaning",
    "RQ1/general_statistics",
    "RQ2/01_cutoffs",
    "RQ2/02_activity_features",
    "RQ2/03_normalisation",
    "RQ2/04_homework_features",
    "RQ2/04b_model_dataset",
    "RQ2/05_baselines",
    "RQ2/06_random_forest",
    "RQ2/07_decision_tree",
    "RQ2/08_k_means_clustering",
    "RQ2/09_decision_tree_2026_test",
    "RQ2/10_logistic_linear_regression",
    "RQ2/11_logistic_linear_regression_2026_test",
    "RQ2/12_random_forest_2026_test",
    "RQ2/13_homework_grade_correlation",
    "RQ2/14_weekly_cutoffs",
    "RQ3/02_data_drift",
    "RQ3/03_error_analysis",
    "RQ3/04_mitigation",
    "RQ3/05_midterm",
    "RQ3/05_midterm_experiments",
]


def run_notebook(name, save):
    path = ROOT / f"{name}.ipynb"
    notebook = nbformat.read(path, as_version=4)

    # run from the notebook's own folder, because the notebooks use relative paths
    client = NotebookClient(notebook, kernel_name="python3", timeout=None,
                            resources={"metadata": {"path": str(path.parent)}})
    client.execute()

    if save:
        nbformat.write(notebook, path)


def main():
    parser = argparse.ArgumentParser(description="Run all project notebooks in order.")
    parser.add_argument("--save", action="store_true", help="save the new outputs into the notebooks")
    args = parser.parse_args()

    missing = [name for name in NOTEBOOKS if not (ROOT / f"{name}.ipynb").exists()]
    if missing:
        sys.exit(f"Notebooks not found: {missing}")

    total_start = time.time()
    for number, name in enumerate(NOTEBOOKS, start=1):
        start = time.time()
        print(f"[{number}/{len(NOTEBOOKS)}] {name} ... ", end="", flush=True)
        try:
            run_notebook(name, args.save)
        except CellExecutionError as error:
            print("FAILED")
            print(error)
            sys.exit(1)
        print(f"ok ({time.time() - start:.0f}s)")

    print(f"All {len(NOTEBOOKS)} notebooks ran in {(time.time() - total_start) / 60:.1f} min.")


if __name__ == "__main__":
    main()
