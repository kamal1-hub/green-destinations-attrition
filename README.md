# Green Destinations: Employee Attrition Analysis

![Green Destinations](images/Project_Logo.png)

## Objective
Find the attrition rate and check whether age, years at the company and income are linked to employees leaving.

## Key findings
- Attrition rate: **16.1%** (237 of 1,470 employees)

| Group | Attrition rate |
|---|---|
| Age 18–25 | 35.8% |
| 0–2 years at the company | 29.8% |
| Monthly income up to 3,000 | 28.6% |
| Works overtime | 30.5% (10.4% without) |

A logistic regression on age, tenure and income gives a 5-fold ROC AUC of 0.67. These are associations, not proof of cause.

## Files
- `analysis.py`: statistics and model
- `build_dashboard.py`: builds `index.html`
- `index.html`: dashboard
- `data/`: survey data
- `images/`: logo and project brief

## Run
```
pip install -r requirements.txt
python analysis.py
python build_dashboard.py
```

## Tools
Python, pandas, SciPy, scikit-learn, HTML/CSS
