import sys
import time
from pathlib import Path

import pandas as pd
from werkzeug.datastructures import MultiDict

BASE = Path(__file__).resolve().parent

# Connect to the existing ExamPilot application
sys.path.insert(0, str(BASE.parent / "ExamPilot"))

from app import app, model, features, options

client = app.test_client()

results = []

# Normal student profile
normal = dict(zip(features, [
    "B.Tech",
    "Third Year",
    "2 days",
    "4-6 hours",
    "Follow a timetable",
    "5-10 minutes",
    "Walk or exercise",
    "1-2 hours",
    "7-8 hours",
    "Sometimes",
    "6-7 AM",
    "Medium",
    "Often",
    "Confident"
]))


def run_test(name, input_type, answers, expected_status):

    start = time.perf_counter()

    response = client.post("/", data=answers)

    elapsed = (time.perf_counter() - start) * 1000

    actual_status = response.status_code
    html = response.get_data(as_text=True)

    prediction = "N/A"
    passed = actual_status == expected_status

    if expected_status == 200 and actual_status == 200:

        input_data = pd.DataFrame(
            [answers],
            columns=features
        )

        prediction = str(model.predict(input_data)[0])

        passed = passed and (
            f"<h2>{prediction}</h2>" in html
        )

    elif expected_status != 200:

        passed = passed and (
            "YOUR ESTIMATED READINESS" not in html
        )

    results.append({
        "Test": name,
        "Input_Type": input_type,
        "Expected_Status": expected_status,
        "Actual_Status": actual_status,
        "Prediction": prediction,
        "Response_Time_ms": round(elapsed, 2),
        "Result": "PASS" if passed else "FAIL"
    })

    response.close()


# 1. Normal input
run_test(
    "Regular student profile",
    "Normal",
    normal,
    200
)


# 2. Invalid input
invalid = normal.copy()
invalid["Study hours per day"] = "Mango"

run_test(
    "Unsupported study hours",
    "Invalid",
    invalid,
    400
)


# 3. Missing input
missing = normal.copy()
missing.pop("Revision frequency")

run_test(
    "Missing revision answer",
    "Invalid",
    missing,
    400
)


# 4. Empty form
run_test(
    "Empty submission",
    "Invalid",
    {},
    400
)


# 5. Lower boundary categories
lower = normal.copy()

lower["Study hours per day"] = "Less than 2 hours"
lower["Mobile phone usage per day"] = "Less than 1 hour"
lower["Days between examinations"] = "No holiday"

run_test(
    "Lower supported categories",
    "Boundary",
    lower,
    200
)


# 6. Upper boundary categories
upper = normal.copy()

upper["Study hours per day"] = "More than 8 hours"
upper["Mobile phone usage per day"] = "More than 6 hours"
upper["Days between examinations"] = "More than 3 days"

run_test(
    "Upper supported categories",
    "Boundary",
    upper,
    200
)


# 7. Unusual combination
unusual = normal.copy()

unusual["Study hours per day"] = "Less than 2 hours"
unusual["Mobile phone usage per day"] = "More than 6 hours"
unusual["Revision frequency"] = "Never"
unusual["Confidence about completing preparation"] = "Very confident"

run_test(
    "Unusual confidence and study habits",
    "Unusual",
    unusual,
    200
)


# 8. Duplicate answer
duplicate = MultiDict(normal.items())

duplicate.add(
    "Study hours per day",
    "6-8 hours"
)

run_test(
    "Multiple answers for one question",
    "Invalid",
    duplicate,
    400
)


# 9. Oversized request
run_test(
    "Oversized form submission",
    "Robustness",
    {"oversized": "x" * 20000},
    413
)


# Save testing results
report = pd.DataFrame(results)

print("\nAPPLICATION INPUT TESTING")
print("=" * 60)

print(report.to_string(index=False))

print("\nTotal Tests:", len(report))
print("Passed:", (report["Result"] == "PASS").sum())
print("Failed:", (report["Result"] == "FAIL").sum())

(BASE / "results").mkdir(exist_ok=True)

report.to_csv(
    BASE / "results" / "application_tests.csv",
    index=False
)

print("\nTesting report saved successfully!")