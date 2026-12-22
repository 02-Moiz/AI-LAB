# Lab 7 — Pandas and Matplotlib for ML Applications

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To implement Python libraries commonly used in machine learning — `Pandas` for data
manipulation/analysis and `Matplotlib` for data visualization.

## Working Steps (as per manual) → Mapping in `pandas_matplotlib.py`

| Step | Topic | Function |
|---|---|---|
| 1 | Introduction to Pandas (Series, DataFrame, CSV reading) | `pandas_intro()` |
| 2 | Data manipulation — filter, group, join, head/describe/info | `data_manipulation()` |
| 3 | Handling missing data — fillna / dropna | `missing_data()` |
| 4 | Introduction to Matplotlib | header of `matplotlib_plots()` |
| 5 | Line, scatter, bar plots | `matplotlib_plots()` |
| 6 | Pandas built-in visualization | `pandas_plot()` |
| 7 | Advanced plots — subplots, histogram, pie chart | `advanced_plots()` |
| 8 | Combining Pandas + Matplotlib | `real_world_analysis()` |
| 9 | Real-world dataset analysis | `real_world_analysis()` |

## How to Run
```
python pandas_matplotlib.py
```
Dependencies: `pip install pandas matplotlib numpy`

Generated image files:
`line_plot.png`, `scatter_plot.png`, `bar_plot.png`, `pandas_bar_plot.png`,
`advanced_plots.png`, `sales_analysis.png`

## Sample Output
```
  head():
   Name  Age  Marks Grade
   Ali   22     85     A
  ...
  Missing values per column:
  Marks    2
  Age      1
  Total Sales   : 1875
  Average Profit: 83.3
  Saved: sales_analysis.png
All steps completed ✔
```

## Conclusion
Pandas efficiently handles loading, exploration, filtering, grouping and missing data,
while Matplotlib (and Pandas' built-in plotting) provides clear visualizations — the
essential toolkit for any ML/data-science workflow.
