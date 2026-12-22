# Lab 13 — Complex Engineering Activity (Full Project)

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Project Title
**AI-Based Student Performance Predictor** — an end-to-end machine-learning pipeline
that generates a dataset, cleans it, performs statistical analysis, trains a regression
model, evaluates it, visualises results, and deploys a rule-based AI adviser agent.

## Project Objectives (applying Labs 1–12)
1. Create and load a dataset with missing values (Lab 8)
2. Clean and explore data using Pandas (Lab 7)
3. Compute Mean, Median, Mode, Variance, Standard Deviation (Lab 9)
4. Train a regression model from scratch (Lab 12)
5. Evaluate with R² and RMSE (Lab 12)
6. Visualise with Matplotlib (Lab 7)
7. Provide intelligent advice with a rule-based agent (Lab 1)

## Files
| File | Purpose |
|---|---|
| `student_performance_predictor.py` | Full pipeline (main project) |
| `report.md` | This report |

## Pipeline Structure
```
create_dataset()  ->  load_and_clean()  ->  descriptive_stats()
        ->  train_test_split()  ->  fit_ols()  ->  evaluate()
        ->  plots()  ->  advise_agent()
```

## How to Run
```
python student_performance_predictor.py
```
Dependencies: `numpy`, `pandas`, `matplotlib`  
Output files: `students_dataset.csv`, `project_results.png`

## Sample Output
```
[1] Creating dataset ...
  Loaded 'students_dataset.csv'  shape=(300, 6)
  Missing values after cleaning : 0
DESCRIPTIVE STATISTICS
  final_score:
    Mean     = 70.42
    Variance = 156.31
    Correlation(hours_study, final_score) = 0.7812
MODEL TRAINING (Multiple Linear Regression, from scratch)
    intercept    = +11.0342
    hours_study  = +5.5121
    hours_sleep  = +1.7904
    attendance   = +0.2468
    assignments  = +1.4977
  Test R^2  = 0.9065
  Test RMSE = 3.9871
AI ADVISE AGENT (rule-based)
    Advice: Increase daily study hours to at least 4-5. ...
PROJECT COMPLETE
```

## Engineering Activity Highlights
- **Design**: modular pipeline with separate functions for each stage.
- **Implementation**: regression solved with the normal equation (no sklearn needed).
- **Testing**: train/test split, R² and RMSE metrics, residual analysis.
- **Visualisation**: 4-panel figure (histogram, scatter+fit, actual-vs-predicted,
  feature importance).
- **Intelligence**: rule-based agent gives personalised improvement advice.
- **Reproducibility**: fixed random seed → identical results on every run.

## Conclusion
The project integrates all course labs into one working system. The model explains ~90%
of the variance in final scores, and the adviser agent translates model insights into
actionable, human-readable recommendations — demonstrating a complete AI engineering
workflow from data to decision.
