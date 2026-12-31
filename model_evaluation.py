from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    classification_report,
    confusion_matrix
)

BASE = Path(__file__).resolve().parent
RESULTS = BASE / "results"

RESULTS.mkdir(exist_ok=True)

DATA_FILE = (
    BASE.parent
    / "Student_Exam_Readiness_Classification"
    / "exam_preparation_survey_250_respondents.xlsx"
)

MODEL_FILE = (
    BASE.parent
    / "ExamPilot"
    / "models"
    / "best_readiness_model.pkl"
)

# Load the original dataset and trained model
df = pd.read_excel(DATA_FILE)

saved = joblib.load(MODEL_FILE)

model = saved["model"]
features = saved["feature_columns"]
target = saved["target_column"]
classes = saved["class_names"]

# Preserve original data cleaning
df = df.dropna(subset=[target]).copy()

for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

X = df[features]
y = df[target].astype(str)

# Reproduce the original training and testing split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Generate predictions without retraining
train_pred = model.predict(X_train)
test_pred = model.predict(X_test)

# Majority class benchmark
majority = y_train.mode().iloc[0]
baseline_pred = np.repeat(majority, len(y_test))


def calculate_metrics(name, actual, predicted):

    return {
        "Dataset": name,
        "Accuracy": accuracy_score(actual, predicted),
        "Balanced_Accuracy": balanced_accuracy_score(
            actual, predicted
        ),
        "Macro_F1": f1_score(
            actual,
            predicted,
            average="macro",
            zero_division=0
        ),
        "Weighted_F1": f1_score(
            actual,
            predicted,
            average="weighted",
            zero_division=0
        )
    }


# Compare training and testing performance
comparison = pd.DataFrame([
    calculate_metrics("Training", y_train, train_pred),
    calculate_metrics("Testing", y_test, test_pred),
    calculate_metrics(
        "Majority Baseline",
        y_test,
        baseline_pred
    )
])

print("\nMODEL PERFORMANCE COMPARISON")

print(comparison.round(4).to_string(index=False))

comparison.to_csv(
    RESULTS / "model_performance.csv",
    index=False
)

gap = (
    accuracy_score(y_train, train_pred)
    - accuracy_score(y_test, test_pred)
)

print("\nTraining-Testing Accuracy Gap:", round(gap * 100, 2),
      "percentage points")


# Class imbalance analysis
distribution = pd.DataFrame({
    "Total": y.value_counts(),
    "Training": y_train.value_counts(),
    "Testing": y_test.value_counts()
}).reindex(classes).fillna(0).astype(int)

distribution["Percentage"] = (
    distribution["Total"] / len(y) * 100
).round(2)

print("\nCLASS DISTRIBUTION")
print(distribution)

distribution.to_csv(
    RESULTS / "class_distribution.csv"
)


# Classification report
report = classification_report(
    y_test,
    test_pred,
    labels=classes,
    output_dict=True,
    zero_division=0
)

report_df = pd.DataFrame(report).transpose()

print("\nTEST CLASSIFICATION REPORT")
print(report_df.round(4))

report_df.to_csv(
    RESULTS / "classification_report.csv"
)


# Confusion matrix
matrix = pd.DataFrame(
    confusion_matrix(
        y_test,
        test_pred,
        labels=classes
    ),
    index=classes,
    columns=classes
)

matrix.index.name = "Actual"

print("\nCONFUSION MATRIX")
print(matrix)

matrix.to_csv(
    RESULTS / "confusion_matrix.csv"
)


# Error analysis across education levels
errors = pd.DataFrame({
    "Education_Level": X_test["Current education level"],
    "Correct": y_test.to_numpy() == test_pred
})

group_results = errors.groupby(
    "Education_Level"
).agg(
    Samples=("Correct", "size"),
    Accuracy=("Correct", "mean")
)

group_results["Accuracy"] = (
    group_results["Accuracy"] * 100
).round(2)

print("\nACCURACY BY EDUCATION LEVEL (%)")
print(group_results)

group_results.to_csv(
    RESULTS / "education_level_evaluation.csv"
)

print("\nModel evaluation completed successfully!")