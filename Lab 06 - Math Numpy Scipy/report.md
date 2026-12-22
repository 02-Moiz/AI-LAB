# Lab 6 — Implementation of Python Libraries: Math, NumPy, SciPy

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To explore and implement basic functionalities of `math`, `numpy` and `scipy` — libraries
providing tools for mathematical and scientific computing.

## Working Steps (as per manual) → Mapping

| Step | Topic | Where in `libraries_math_numpy_scipy.py` |
|---|---|---|
| 1 | Math library — sqrt, sin, cos, tan, log, π, e | `math_demo()` |
| 2 | Introduction to NumPy — arrays | `numpy_demo()` array creation |
| 3 | Array operations — element-wise, slicing, reshaping | `numpy_demo()` |
| 4 | Linear algebra — matmul, determinant, solving equations | `numpy_demo()` |
| 5 | Introduction to SciPy | `scipy_demo()` header |
| 6 | SciPy statistics — mean, median, std, correlation | `scipy_demo()` |
| 7 | SciPy optimization | `optimize.minimize_scalar` |
| 8 | SciPy integration | `integrate.quad` |
| 9 | Practical application — price/profit optimisation | `practical_application()` |

## How to Run
```
python libraries_math_numpy_scipy.py
```
Dependencies: `numpy`, `scipy` (`pip install numpy scipy`)

## Sample Output
```
  sqrt(16)      = 4.0
  constants: pi = 3.141592653589793, e = 2.718281828459045
  det(A)         = -2.0
  mean   = 19.90
  minimize (x-3)^2 + 2  -> x = 3.0000, f(x) = 2.0000
  integrate x^2 dx [0,5] = 41.6667  (exact = 41.6667)
  Best price   = 25.00
  Max profit   = 1250.00
```

## Conclusion
All three libraries were exercised: `math` for elementary functions, `numpy` for array and
linear-algebra operations, and `scipy` for statistics, optimization and integration. SciPy
builds on NumPy and adds scientific capabilities needed for ML/AI tasks.
