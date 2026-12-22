# Lab 8 — Creation and Loading Different Datasets in Python

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To gain hands-on experience in creating and loading different types of datasets —
synthetic data, CSV, JSON, built-in library datasets, SQL databases, images and
time series.

## Working Steps (as per manual) → Mapping in `datasets.py`

| Step | Topic | Function |
|---|---|---|
| 1 | Synthetic dataset generation (numpy/pandas) | `synthetic_dataset()` |
| 2 | CSV dataset creation | `csv_dataset()` |
| 3 | Loading CSV into pandas DataFrame (head/info/describe) | `csv_dataset()` |
| 4 | JSON dataset creation | `json_dataset()` |
| 5 | Loading JSON dataset | `json_dataset()` |
| 6 | Built-in dataset (scikit-learn Iris) | `builtin_dataset()` |
| 7 | SQL dataset creation (SQLite) | `sql_dataset()` |
| 8 | Loading SQL dataset + queries with pandas | `sql_dataset()` |
| 9 | Image dataset loading (PIL) | `image_dataset()` |
| 10 | Time series dataset creation (CSV) | `timeseries_dataset()` |
| 11 | Loading & exploring time series data | `timeseries_dataset()` |

## How to Run
```
python datasets.py
```
Dependencies: `pip install pandas numpy scikit-learn Pillow`

**Generated data files:**
`students.csv`, `employees.json`, `lab8.db`, `sample_image.png`, `time_series.csv`

## Sample Output
```
  Shape: (50, 4)
     age  income  score     city
  Created: students.csv
  Loaded structure:
   name     dept  salary
    Ali       AI  120000
  Iris dataset shape: (150, 5)
  Loaded from SQL:
  id                   name  credits  marks
  Connection closed.
  Size    : (64, 64)
  Monthly mean temperature: ...
All 11 steps completed ✔
```

## Conclusion
Datasets can be created synthetically or stored in CSV, JSON, SQL and image formats, and
all of them can be loaded uniformly into pandas DataFrames — a versatile skill set for
machine learning and data analysis tasks.
