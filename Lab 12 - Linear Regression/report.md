# Lab 12 — Simple Linear Regression and Plot the Graph

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To implement simple linear regression in Python and visualise the regression line on a
scatter plot — modelling the relationship between one independent variable (X) and a
dependent variable (Y).

## Description
Simple linear regression fits `y = a + b·x` by minimising the sum of squared differences
between observed and predicted values (least squares):
- `b = Σ(x−x̄)(y−ȳ) / Σ(x−x̄)²`
- `a = ȳ − b·x̄`

## Working Steps (as per manual) → Mapping in `linear_regression.py`

| Step | Topic | Implementation |
|---|---|---|
| 1 | Understanding simple linear regression | formulas in docstring |
| 2 | Dataset selection (X = hours studied, Y = exam score) | `main()` arrays |
| 3 | Data exploration + scatter plot | `scatter_plot.png` |
| 4 | Implementation with math formulas | `fit_linear_regression()` |
| 5 | Train/test split & training | `X[:8]` / `X[8:]` in `main()` |
| 6 | Prediction on test set | `predict()` |
| 7 | Plot scatter + regression line on same graph | `regression_line.png` |
| 8 | Evaluation via residuals | `evaluate()` → residuals, R², RMSE + `residuals.png` |

## How to Run
```
python linear_regression.py
```
Dependencies: `numpy`, `matplotlib`

## Sample Output
```
  Correlation r = 0.9981 -> strong positive linear trend
  Regression line: y = 40.0357 + 5.2619 * x
  Interpretation : each extra study hour adds ~5.26 marks
  Test predictions:
    x=9   actual=86   predicted=91.39  error=-5.39
    x=10  actual=92   predicted=96.65  error=-4.65
  R^2  = 0.9961  (model explains 99.6% of variance)
  RMSE = 1.1708
  Saved plots: scatter_plot.png, regression_line.png, residuals.png
```

## Conclusion
The best-fit line closely follows the data (R² ≈ 0.996), confirming a strong linear
relationship between study hours and marks. Residuals are small and randomly
distributed, indicating the linear model is appropriate for this dataset.
