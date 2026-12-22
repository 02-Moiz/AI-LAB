# Lab 9 — Mean, Median, Mode, Variance and Standard Deviation

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To create a Python program that computes Mean, Median, Mode, Variance and Standard
Deviation from a given dataset, using the `statistics` module (mean/median/mode) and
`numpy` (variance/standard deviation).

## Working Steps (as per manual) → Mapping in `statistics_lab.py`

| Step | Topic | Implementation |
|---|---|---|
| 1 | Understanding statistical measures | comments + report |
| 2 | Dataset selection | 4 datasets in `__main__` |
| 3 | Mean, Median, Mode with `statistics` | `mean()`, `median()`, `mode()` |
| 4 | Handling mode exceptions | `statistics.StatisticsError` + `multimode()` |
| 5 | Variance & Standard Deviation with `numpy` | `variance()`, `std_dev()` |
| 6 | Input validation | `validate_dataset()` |
| 7 | Program testing | 4 datasets + validation tests + cross-check |

## How to Run
```
python statistics_lab.py
```
Dependencies: `numpy` (rest is standard library)

## Sample Output
```
--- Dataset 1 (exam marks of 10 students) ---
  Dataset            : [12, 15, 18, 20, 21, 21, 24, 25, 28, 30]
  Mean               : 21.4000
  Median             : 21.0000
  Mode               : 21
  Variance           : 31.4400
  Standard Deviation : 5.6071
--- Dataset 3 (multimodal) ---
  Mode               : [2, 3]
--- Dataset 4 (identical values) ---
  Mode               : 7

INPUT VALIDATION TESTS
  empty list: rejected -> ValueError: Dataset must not be empty.
  non-numeric value: rejected -> TypeError: Dataset must contain only numeric values.
  wrong type: rejected -> TypeError: Dataset must be a list or tuple.
```

## Conclusion
The program correctly computes all five statistical measures, handles the special case of
no-unique/multiple modes, validates input, and its results are cross-verified against
numpy — demonstrating practical data analysis in Python.
