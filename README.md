# ModelGuard

## Machine Learning Evaluation, Testing and Monitoring

Machine Learning Internship - Task 13  
Voidmain Technologies

## Objective

Evaluate the reliability, robustness, limitations
and generalization of the existing ExamPilot application.

## Key Findings

- Application tests passed: 9/9
- Training accuracy: 97%
- Testing accuracy: 24%
- Majority baseline accuracy: 36%
- Accuracy gap: 73 percentage points
- Severe overfitting identified

## Evaluation Topics

- Normal, invalid, boundary and unusual inputs
- Error analysis
- Bias and variance
- Overfitting
- Class imbalance
- Robustness
- Data and concept drift
- Retraining recommendations

## Project Structure

```text
ModelGuard/
├── input_testing.py
├── model_evaluation.py
├── ModelGuard_Report.md
├── ModelGuard_Report.pdf
├── README.md
└── results/
```

## Execution

Requires the ExamPilot and original Student Exam
Readiness Classification projects in sibling folders.

```bash
python input_testing.py
python model_evaluation.py
```

## Conclusion

The application handles inputs correctly, but the
machine learning model requires improved generalization
before reliable real-world use.

The monitoring plan is proposed, not implemented.

## Developer

Madduluri Lokesh Kumar
