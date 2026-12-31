# ModelGuard

## Machine Learning Evaluation, Testing and Monitoring

**Intern:** Madduluri Lokesh Kumar  
**Organization:** Voidmain Technologies  
**Task:** 13  
**Application Evaluated:** ExamPilot

## 1. Objective

Evaluate the reliability, robustness, generalization
and limitations of an existing machine learning application.

## 2. Application Overview

ExamPilot is a Flask web application that estimates
student examination readiness using a previously
trained Random Forest classifier.

- Total survey records: 250
- Input features: 14
- Output categories: 5
- Training records: 200
- Testing records: 50

## 3. Input Testing

| Test | Result |
|---|---|
| Normal student profile | PASS |
| Invalid input | PASS |
| Missing input | PASS |
| Empty form | PASS |
| Lower boundary categories | PASS |
| Upper boundary categories | PASS |
| Unusual input combination | PASS |
| Duplicate answer | PASS |
| Oversized request | PASS |

Total tests: 9

Passed: 9

Failed: 0

The application successfully accepted supported inputs
and rejected invalid requests.

These tests verify application functionality,
not predictive accuracy.

## 4. Model Evaluation

| Dataset | Accuracy | Balanced Accuracy | Macro F1 |
|---|---:|---:|---:|
| Training | 97% | 97.33% | 96.78% |
| Testing | 24% | 18.41% | 18.19% |
| Majority baseline | 36% | 20% | 10.59% |

The Random Forest model achieved higher macro F1
than the majority baseline, but lower test accuracy
and balanced accuracy.

## 5. Overfitting and Bias-Variance Analysis

Training accuracy: 97%

Testing accuracy: 24%

Accuracy gap: 73 percentage points

The large performance gap indicates severe overfitting
and is consistent with high variance.

The model learns training patterns but struggles
to generalize to unseen student records.

Potential causes include:

- Small training dataset
- Complex model relative to dataset size
- Limited representation of student populations
- Noisy or subjective survey responses

## 6. Class Imbalance

| Category | Records | Percentage |
|---|---:|---:|
| Not at all ready | 21 | 8.4% |
| Not ready | 45 | 18.0% |
| Partly ready | 88 | 35.2% |
| Ready | 62 | 24.8% |
| Very ready | 34 | 13.6% |

The dataset has unequal class representation.
Minority categories may be difficult for the model
to identify reliably.

The model achieved zero recall for the
Not at all ready category in the test set.

## 7. Error Analysis

An unusual input profile included:

- Less than two hours of study
- More than six hours of mobile usage
- No revision
- Very high confidence

The model predicted Very ready.

This prediction raises reliability concerns, but its
correctness cannot be established without a true label.

## 8. Group-Level Evaluation

| Education Level | Test Samples | Accuracy |
|---|---:|---:|
| B.Tech | 38 | 26.32% |
| Degree | 5 | 40% |
| Intermediate | 2 | 0% |
| Postgraduate | 5 | 0% |

Performance varies across education levels.

However, the small subgroup sizes are insufficient
to establish systematic bias or fairness.

## 9. Robustness

The application successfully handles missing,
invalid, duplicate and oversized inputs.

Valid boundary and unusual categories are accepted.

Software robustness does not guarantee model reliability.

## 10. Data Drift

Data drift occurs when the distribution of incoming
inputs changes over time.

Example:

Future students may use AI study tools more frequently,
changing their study habits and mobile usage patterns.

The original training dataset may no longer represent
the current student population.

## 11. Concept and Model Performance Drift

Concept drift occurs when the relationship between
input features and the target changes.

For example, changes in examination methods may
alter how study hours relate to readiness.

Model performance drift occurs when prediction quality
declines over time. It can be measured using new
labeled evaluation data.

## 12. Proposed Monitoring Plan

| Monitoring area | Action |
|---|---|
| Input validation | Track invalid requests |
| Data drift | Compare new and original input distributions |
| Prediction distribution | Track changes in predicted categories |
| Model accuracy | Evaluate using new labeled records |
| Class imbalance | Monitor class representation |
| Application reliability | Track errors and response times |

This is a proposed monitoring plan.
Continuous production monitoring has not been implemented.

## 13. Retraining Recommendations

- Collect more representative labeled student data.
- Improve minority-class representation.
- Tune and regularize model complexity.
- Use suitable cross-validation.
- Reserve an independent test set.
- Compare the new model against simple baselines.
- Deploy a replacement only after satisfactory validation.

## 14. Limitations

- Small survey dataset.
- Low test accuracy.
- Severe overfitting.
- Subjective readiness labels.
- Unverified generalization.
- Original model selection used test F1-score.
- No independent external validation.
- No observed production drift measurements.

## 15. Conclusion

ModelGuard successfully evaluated the ExamPilot
application using nine input tests and model
performance analysis.

Although the application functions correctly,
the underlying model has serious generalization
limitations and should remain an educational prototype.

Improved data collection, validation and monitoring
are necessary before reliable real-world use.

## Developer

Madduluri Lokesh Kumar

Machine Learning Internship
Voidmain Technologies