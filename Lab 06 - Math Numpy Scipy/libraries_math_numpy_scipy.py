"""
LAB 6: Python Basic Libraries - math, numpy, scipy
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

import math
import numpy as np
from scipy import stats, integrate, optimize


# ------------------------------------------------------------------
# 1. MATH LIBRARY
# ------------------------------------------------------------------
def math_demo():
    print("=" * 60)
    print("1. MATH LIBRARY")
    print("=" * 60)
    print(f"  sqrt(16)      = {math.sqrt(16)}")
    print(f"  sin(pi/2)     = {math.sin(math.pi / 2)}")
    print(f"  cos(0)        = {math.cos(0)}")
    print(f"  tan(pi/4)     = {math.tan(math.pi / 4):.6f}")
    print(f"  log(e)        = {math.log(math.e)}")
    print(f"  log(100, 10)  = {math.log(100, 10)}")
    print(f"  exp(1)        = {math.exp(1):.6f}")
    print(f"  constants: pi = {math.pi}, e = {math.e}")
    print(f"  factorial(5)  = {math.factorial(5)}")
    print(f"  ceil(4.2) / floor(4.8) = {math.ceil(4.2)} / {math.floor(4.8)}")
    print()


# ------------------------------------------------------------------
# 2-4. NUMPY
# ------------------------------------------------------------------
def numpy_demo():
    print("=" * 60)
    print("2-4. NUMPY")
    print("=" * 60)

    # array creation
    a = np.array([1, 2, 3, 4, 5])
    b = np.arange(0, 10, 2)
    z = np.zeros((2, 3))
    o = np.ones((2, 2))
    r = np.random.randint(1, 100, size=(2, 3))
    print(f"  array a        = {a}  (dtype={a.dtype})")
    print(f"  arange(0,10,2) = {b}")
    print(f"  zeros(2x3)     =\n{z}")
    print(f"  random 2x3     =\n{r}")

    # element-wise operations, slicing, reshaping
    print(f"\n  a * 2          = {a * 2}")
    print(f"  a ** 2         = {a ** 2}")
    print(f"  a[1:4]         = {a[1:4]}")
    print(f"  a.reshape(5,1) =\n{a.reshape(5, 1)}")
    print(f"  Python list [1,2,3]*2 = {[1, 2, 3] * 2}  "
          "<- NumPy repeats elements, list repeats items")

    # linear algebra
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    print(f"\n  A =\n{A}\n  B =\n{B}")
    print(f"  A @ B (matmul) =\n{A @ B}")
    print(f"  det(A)         = {np.linalg.det(A):.1f}")
    # solving linear equations: 1x + 2y = 5 ; 3x + 4y = 11
    sol = np.linalg.solve(np.array([[1, 2], [3, 4]]), np.array([5, 11]))
    print(f"  solve x+2y=5, 3x+4y=11 -> x={sol[0]:.1f}, y={sol[1]:.1f}")
    print()


# ------------------------------------------------------------------
# 5-8. SCIPY
# ------------------------------------------------------------------
def scipy_demo():
    print("=" * 60)
    print("5-8. SCIPY")
    print("=" * 60)

    data = np.array([12, 15, 15, 18, 20, 21, 21, 22, 25, 30])

    # 6. statistics
    print(f"  mean   = {np.mean(data):.2f}")
    print(f"  median = {np.median(data):.2f}")
    print(f"  std    = {np.std(data):.2f}")
    print(f"  var    = {np.var(data):.2f}")
    x = np.arange(1, 11)
    y = np.array([2.1, 3.9, 6.2, 7.8, 10.1, 12.0, 13.9, 16.2, 17.8, 20.1])
    print(f"  correlation(x, y) = {stats.pearsonr(x, y)[0]:.4f}")

    # 7. optimization - minimise f(x) = (x-3)^2 + 2
    result = optimize.minimize_scalar(lambda t: (t - 3) ** 2 + 2)
    print(f"\n  minimize (x-3)^2 + 2  -> x = {result.x:.4f}, "
          f"f(x) = {result.fun:.4f} (analytic: x=3, f=2)")

    # 8. numerical integration - integral of x^2 from 0 to 5 = 125/3
    val, err = integrate.quad(lambda t: t ** 2, 0, 5)
    print(f"  integrate x^2 dx [0,5] = {val:.4f}  (exact = {125/3:.4f})")
    print()


# ------------------------------------------------------------------
# 9. PRACTICAL APPLICATION - optimise a simple cost function
# ------------------------------------------------------------------
def practical_application():
    print("=" * 60)
    print("9. PRACTICAL APPLICATION")
    print("=" * 60)
    # Find the best price p that maximises profit = p * (100 - 2p)
    profit = lambda p: -(p * (100 - 2 * p))       # negated for minimisation
    res = optimize.minimize_scalar(profit, bounds=(0, 50), method="bounded")
    best_price = res.x
    print(f"  Demand model: q = 100 - 2p")
    print(f"  Best price   = {best_price:.2f}")
    print(f"  Max profit   = {best_price * (100 - 2 * best_price):.2f}")
    print("  (analytics: p = 25 gives profit 1250)")


if __name__ == "__main__":
    math_demo()
    numpy_demo()
    scipy_demo()
    practical_application()
