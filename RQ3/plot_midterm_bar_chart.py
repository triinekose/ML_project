from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# --------------------------------------------------
# Load predictions
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent
file_path = ROOT / "data" / "predictions_midterm_2026.parquet"

df = pd.read_parquet(file_path)

# --------------------------------------------------
# Select the model you want to visualise
# Random Forest, group prediction, midterm_homework, walk_forward, 2026
# --------------------------------------------------

selected = df[
    (df["model"] == "random_forest")
    & (df["task"] == "group")
    & (df["variant"] == "midterm_homework")
    & (df["experiment"] == "walk_forward")
    & (df["test_year"] == 2026)
].copy()

# --------------------------------------------------
# Count actual and predicted grade groups
# --------------------------------------------------

grade_order = ["AB", "CD", "EF"]

actual_counts = (
    selected["true"]
    .value_counts()
    .reindex(grade_order, fill_value=0)
)

predicted_counts = (
    selected["pred"]
    .value_counts()
    .reindex(grade_order, fill_value=0)
)

comparison = pd.DataFrame({
    "Actual": actual_counts,
    "Predicted": predicted_counts
})

print(comparison)

# --------------------------------------------------
# Accuracy
# --------------------------------------------------

accuracy = (selected["true"] == selected["pred"]).mean()
print(f"\nStudents: {len(selected)}")
print(f"Accuracy: {accuracy:.4f}")

# --------------------------------------------------
# Plot grouped bar chart
# --------------------------------------------------

x = np.arange(len(grade_order))
width = 0.35

plt.figure(figsize=(9, 6), facecolor="white")

actual_color = "#7B2CBF"      # purple
predicted_color = "#FF9F1C"   # yellow-orange

plt.bar(
    x - width / 2,
    comparison["Actual"],
    width=width,
    label="Actual",
    color=actual_color
)

plt.bar(
    x + width / 2,
    comparison["Predicted"],
    width=width,
    label="Predicted",
    color=predicted_color
)

plt.title("Actual vs Predicted Grade Groups (2026)")
plt.xlabel("Grade Group")
plt.ylabel("Number of Students")
plt.xticks(x, grade_order)
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

output_path = ROOT / "actual_vs_predicted_midterm_2026.png"
plt.savefig(output_path, dpi=300, bbox_inches="tight", facecolor="white")
plt.show()

print(f"Saved: {output_path}")