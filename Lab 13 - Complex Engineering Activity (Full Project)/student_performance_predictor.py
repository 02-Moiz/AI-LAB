"""
LAB 13: Complex Engineering Activity (Full Project)
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)

PROJECT: AI-Based Student Performance Predictor
------------------------------------------------------------------
An end-to-end machine-learning pipeline that:
  1. Generates / loads a student dataset (Lab 8)
  2. Explores & cleans data with Pandas (Lab 7)
  3. Computes statistical measures (Lab 9)
  4. Trains a Linear Regression model (Lab 12)
  5. Evaluates the model (R^2, RMSE)
  6. Visualises results with Matplotlib (Lab 7)
  7. Uses a rule-based AI agent to give study advice (Lab 1)
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RANDOM_SEED = 42
N_STUDENTS = 300


# ==================================================================
# STEP 1 - DATASET CREATION & LOADING (Labs 8)
# ==================================================================
def create_dataset(path="students_dataset.csv", n=N_STUDENTS):
    """Synthetic but realistic student dataset."""
    rng = np.random.default_rng(RANDOM_SEED)

    hours_study   = rng.normal(5, 2, n).clip(0, 12).round(1)
    hours_sleep   = rng.normal(6.5, 1.5, n).clip(3, 10).round(1)
    attendance    = rng.normal(80, 12, n).clip(40, 100).round(0)
    assignments   = rng.integers(0, 11, n)          # out of 10

    # final score = linear signal + noise
    score = (20
             + 5.5 * hours_study
             + 1.8 * hours_sleep
             + 0.25 * attendance
             + 1.5 * assignments
             + rng.normal(0, 6, n))
    score = score.clip(0, 100).round(1)

    df = pd.DataFrame({
        "student_id":  np.arange(1, n + 1),
        "hours_study": hours_study,
        "hours_sleep": hours_sleep,
        "attendance":  attendance,
        "assignments": assignments,
        "final_score": score,
    })

    # inject ~5% missing values to practice cleaning (Lab 7 step 3)
    for col in ["hours_study", "hours_sleep", "attendance"]:
        idx = rng.choice(n, size=max(1, n // 20), replace=False)
        df.loc[idx, col] = np.nan

    df.to_csv(path, index=False)
    return path


def load_and_clean(path):
    df = pd.read_csv(path)
    print(f"  Loaded '{path}'  shape={df.shape}")
    print(f"  Missing values before cleaning:\n{df.isnull().sum().to_string()}")

    df["hours_study"] = df["hours_study"].fillna(df["hours_study"].median())
    df["hours_sleep"] = df["hours_sleep"].fillna(df["hours_sleep"].median())
    df["attendance"] = df["attendance"].fillna(df["attendance"].median())

    print(f"  Missing values after cleaning : {int(df.isnull().sum().sum())}")
    return df


# ==================================================================
# STEP 3 - STATISTICAL MEASURES (Lab 9)
# ==================================================================
def descriptive_stats(df):
    print("\n" + "=" * 60)
    print("DESCRIPTIVE STATISTICS")
    print("=" * 60)
    for col in ["hours_study", "attendance", "final_score"]:
        data = df[col].values
        print(f"\n  {col}:")
        print(f"    Mean     = {np.mean(data):.2f}")
        print(f"    Median   = {np.median(data):.2f}")
        vals, counts = np.unique(data, return_counts=True)
        print(f"    Mode     = {vals[np.argmax(counts)]}")
        print(f"    Variance = {np.var(data):.2f}")
        print(f"    Std Dev  = {np.std(data):.2f}")
    print(f"\n  Correlation(hours_study, final_score) = "
          f"{np.corrcoef(df['hours_study'], df['final_score'])[0, 1]:.4f}")


# ==================================================================
# STEP 4-5 - MULTIPLE LINEAR REGRESSION (from scratch, Lab 12 idea)
# ==================================================================
def train_test_split(df, features, target, test_ratio=0.2):
    rng = np.random.default_rng(RANDOM_SEED)
    idx = rng.permutation(len(df))
    cut = int(len(df) * (1 - test_ratio))
    train_idx, test_idx = idx[:cut], idx[cut:]
    X_train = df.iloc[train_idx][features].to_numpy()
    y_train = df.iloc[train_idx][target].to_numpy()
    X_test  = df.iloc[test_idx][features].to_numpy()
    y_test  = df.iloc[test_idx][target].to_numpy()
    return X_train, X_test, y_train, y_test


def fit_ols(X, y):
    """Ordinary least squares via the normal equation with bias term."""
    X_b = np.hstack([np.ones((len(X), 1)), X])
    theta = np.linalg.pinv(X_b.T @ X_b) @ X_b.T @ y
    return theta


def predict_ols(X, theta):
    X_b = np.hstack([np.ones((len(X), 1)), X])
    return X_b @ theta


def evaluate(y_true, y_pred):
    residuals = y_true - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = float(np.sqrt(np.mean(residuals ** 2)))
    return r2, rmse


# ==================================================================
# STEP 6 - VISUALISATION (Lab 7)
# ==================================================================
def plots(df, theta, features, X_test, y_test, y_pred):
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))

    # 1. histogram of final scores
    axes[0, 0].hist(df["final_score"], bins=20, color="steelblue",
                    edgecolor="white")
    axes[0, 0].set_title("Distribution of Final Scores")
    axes[0, 0].set_xlabel("Score"); axes[0, 0].set_ylabel("Frequency")

    # 2. scatter: hours studied vs score + regression line
    axes[0, 1].scatter(df["hours_study"], df["final_score"], s=14,
                       alpha=0.5, color="royalblue")
    xs = np.linspace(df["hours_study"].min(), df["hours_study"].max(), 50)
    coef = np.polyfit(df["hours_study"], df["final_score"], 1)
    axes[0, 1].plot(xs, np.polyval(coef, xs), color="red", linewidth=2)
    axes[0, 1].set_title("Hours Studied vs Final Score")
    axes[0, 1].set_xlabel("Hours Study"); axes[0, 1].set_ylabel("Score")

    # 3. actual vs predicted
    axes[1, 0].scatter(y_test, y_pred, s=18, alpha=0.6, color="seagreen")
    lims = [min(y_test.min(), y_pred.min()) - 2,
            max(y_test.max(), y_pred.max()) + 2]
    axes[1, 0].plot(lims, lims, "r--", linewidth=2)
    axes[1, 0].set_title("Actual vs Predicted")
    axes[1, 0].set_xlabel("Actual"); axes[1, 0].set_ylabel("Predicted")

    # 4. bar chart of feature importance (|theta|)
    names = ["bias"] + features
    colors = ["gray"] + ["coral"] * len(features)
    axes[1, 1].bar(names, np.abs(theta), color=colors)
    axes[1, 1].set_title("Feature Importance (|coefficient|)")
    axes[1, 1].tick_params(axis="x", rotation=20)

    plt.tight_layout()
    plt.savefig("project_results.png", dpi=120)
    plt.close()
    print("  Saved: project_results.png")


# ==================================================================
# STEP 7 - AI ADVISE AGENT (rule-based, Lab 1 idea)
# ==================================================================
def advise_agent(row):
    """Rule-based rational agent that gives study advice."""
    advice = []
    if row["hours_study"] < 4:
        advice.append("Increase daily study hours to at least 4-5.")
    if row["hours_sleep"] < 5:
        advice.append("Sleep at least 6-7 hours; memory consolidates during sleep.")
    if row["attendance"] < 70:
        advice.append("Attendance is low - attend classes regularly.")
    if row["assignments"] < 7:
        advice.append("Complete all assignments; they carry easy marks.")
    if not advice:
        advice.append("Great habits - keep the same routine!")
    return " ".join(advice)


# ==================================================================
# MAIN PIPELINE
# ==================================================================
def main():
    print("=" * 60)
    print("PROJECT: AI-Based Student Performance Predictor")
    print("=" * 60)

    # 1-2. dataset creation + loading/cleaning
    print("\n[1] Creating dataset ...")
    csv_path = create_dataset()
    df = load_and_clean(csv_path)

    # 3. statistics
    descriptive_stats(df)

    # 4-5. model training & evaluation
    features = ["hours_study", "hours_sleep", "attendance", "assignments"]
    target = "final_score"
    X_train, X_test, y_train, y_test = train_test_split(df, features, target)

    print("\n" + "=" * 60)
    print("MODEL TRAINING (Multiple Linear Regression, from scratch)")
    print("=" * 60)
    theta = fit_ols(X_train, y_train)
    print("  Learned parameters:")
    for name, t in zip(["intercept"] + features, theta):
        print(f"    {name:<14} = {t:+.4f}")

    y_pred = predict_ols(X_test, theta)
    r2, rmse = evaluate(y_test, y_pred)
    print(f"\n  Test R^2  = {r2:.4f}")
    print(f"  Test RMSE = {rmse:.4f}")

    # 6. plots
    print("\n[6] Generating plots ...")
    plots(df, theta, features, X_test, y_test, y_pred)

    # 7. advise agent demo
    print("\n" + "=" * 60)
    print("AI ADVISE AGENT (rule-based)")
    print("=" * 60)
    weakest = df.nsmallest(3, "final_score")
    for _, row in weakest.iterrows():
        print(f"\n  Student {int(row['student_id'])}: "
              f"study={row['hours_study']}h, sleep={row['hours_sleep']}h, "
              f"attend={row['attendance']}%, assignments={int(row['assignments'])}, "
              f"score={row['final_score']}")
        print(f"    Advice: {advise_agent(row)}")

    print("\n" + "=" * 60)
    print("PROJECT COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
