"""
LAB 12: Simple Linear Regression and Plot the Graph
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ------------------------------------------------------------------
# 4. Simple linear regression using the least-squares formulas
#    slope     b = Σ(x-x̄)(y-ȳ) / Σ(x-x̄)^2
#    intercept a = ȳ - b·x̄
# ------------------------------------------------------------------
def fit_linear_regression(X, y):
    x_mean = np.mean(X)
    y_mean = np.mean(y)
    b = np.sum((X - x_mean) * (y - y_mean)) / np.sum((X - x_mean) ** 2)
    a = y_mean - b * x_mean
    return a, b


def predict(X, a, b):
    return a + b * X


# ------------------------------------------------------------------
# 8. Evaluation - residuals and R^2
# ------------------------------------------------------------------
def evaluate(y_true, y_pred):
    residuals = y_true - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(np.mean(residuals ** 2))
    return residuals, r2, rmse


# ------------------------------------------------------------------
# 3 + 5 + 7. Exploration, train/test split, plotting
# ------------------------------------------------------------------
def main():
    # 2. Dataset: hours studied vs exam score
    X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], dtype=float)
    y = np.array([45, 52, 58, 63, 68, 72, 77, 81, 86, 92], dtype=float)

    print("=" * 60)
    print("SIMPLE LINEAR REGRESSION")
    print("=" * 60)
    print(f"  X (hours studied) : {X.tolist()}")
    print(f"  y (exam score)    : {y.tolist()}")
    print(f"\n  Correlation r = {np.corrcoef(X, y)[0, 1]:.4f} "
          "-> strong positive linear trend")

    # 5. Train / test split (first 8 train, last 2 test)
    X_train, y_train = X[:8], y[:8]
    X_test, y_test = X[8:], y[8:]

    # 4. Train the model
    a, b = fit_linear_regression(X_train, y_train)
    print(f"\n  Regression line: y = {a:.4f} + {b:.4f} * x")
    print(f"  Interpretation : each extra study hour adds ~{b:.2f} marks")

    # 6. Prediction on the test set
    y_pred = predict(X_test, a, b)
    print("\n  Test predictions:")
    for xi, yt, yp in zip(X_test, y_test, y_pred):
        print(f"    x={xi:.0f}  actual={yt:.0f}  predicted={yp:.2f}  "
              f"error={yt - yp:+.2f}")

    # 8. Evaluation on the whole dataset
    residuals, r2, rmse = evaluate(y, predict(X, a, b))
    print(f"\n  R^2  = {r2:.4f}  (model explains {r2*100:.1f}% of variance)")
    print(f"  RMSE = {rmse:.4f}")
    print(f"  Residuals = {np.round(residuals, 2).tolist()}")

    # ---- 3 & 7. PLOTS ----
    # Figure 1: scatter plot of raw data
    plt.figure(figsize=(7, 5))
    plt.scatter(X, y, color="royalblue", s=90, edgecolors="k", zorder=3,
                label="Data points")
    plt.title("Scatter Plot: Hours Studied vs Exam Score")
    plt.xlabel("Hours Studied")
    plt.ylabel("Exam Score")
    plt.grid(True, alpha=0.4)
    plt.legend()
    plt.tight_layout()
    plt.savefig("scatter_plot.png")
    plt.close()

    # Figure 2: scatter + regression line on the same graph
    plt.figure(figsize=(7, 5))
    plt.scatter(X, y, color="royalblue", s=90, edgecolors="k", zorder=3,
                label="Observed data")
    line_x = np.linspace(0, 11, 100)
    plt.plot(line_x, a + b * line_x, color="red", linewidth=2,
             label=f"Fit: y = {a:.2f} + {b:.2f}x")
    plt.scatter(X_test, y_pred, color="orange", marker="s", s=90,
                edgecolors="k", zorder=4, label="Test predictions")
    plt.title("Simple Linear Regression with Best-Fit Line")
    plt.xlabel("Hours Studied")
    plt.ylabel("Exam Score")
    plt.grid(True, alpha=0.4)
    plt.legend()
    plt.tight_layout()
    plt.savefig("regression_line.png")
    plt.close()

    # Figure 3: residual plot
    plt.figure(figsize=(7, 4))
    plt.bar([str(int(x)) for x in X], residuals, color="seagreen")
    plt.axhline(0, color="black", linewidth=1)
    plt.title("Residuals (observed - predicted)")
    plt.xlabel("Hours Studied")
    plt.ylabel("Residual")
    plt.tight_layout()
    plt.savefig("residuals.png")
    plt.close()

    print("\n  Saved plots: scatter_plot.png, regression_line.png, residuals.png")


if __name__ == "__main__":
    main()
