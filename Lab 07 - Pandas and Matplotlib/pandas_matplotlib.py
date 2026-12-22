"""
LAB 7: Python Libraries for ML - Pandas and Matplotlib
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")            # non-interactive backend (safe on any OS)
import matplotlib.pyplot as plt

CSV_FILE = "students.csv"


# ------------------------------------------------------------------
# 1. INTRODUCTION TO PANDAS - Series & DataFrame, reading CSV
# ------------------------------------------------------------------
def pandas_intro():
    print("=" * 60)
    print("1. PANDAS BASICS")
    print("=" * 60)

    # Series
    s = pd.Series([85, 90, 78, 92], index=["Math", "Physics", "CS", "English"])
    print("  Series:\n", s, sep="\n  ")

    # DataFrame
    df = pd.DataFrame({
        "Name":   ["Ali", "Sara", "Hamza", "Ayesha", "Bilal"],
        "Age":    [22, 21, 23, 22, 24],
        "Marks":  [85, 90, 78, 92, 70],
        "Grade":  ["A", "A", "B", "A+", "C"],
    })
    print("\n  DataFrame:\n", df.to_string(index=False), sep="\n  ")
    return df


# ------------------------------------------------------------------
# 2. DATA MANIPULATION - filtering, grouping, head/describe/info
# ------------------------------------------------------------------
def data_manipulation(df):
    print("\n" + "=" * 60)
    print("2. DATA MANIPULATION")
    print("=" * 60)

    print("\n  head():\n", df.head().to_string(index=False), sep="\n  ")
    print("\n  info():")
    df.info()

    print("\n  describe():\n", df.describe().to_string(), sep="\n  ")

    # filtering
    top = df[df["Marks"] >= 85]
    print("\n  Filter (Marks >= 85):\n", top.to_string(index=False), sep="\n  ")

    # grouping (create a group column first)
    df["Dept"] = ["CS", "EE", "CS", "EE", "CS"]
    grouped = df.groupby("Dept")["Marks"].mean()
    print("\n  Group mean by Dept:\n", grouped.to_string(), sep="\n  ")

    # joining / concatenating
    extra = pd.DataFrame({"Name": ["Ali", "Sara"], "Scholarship": [5000, 3000]})
    merged = pd.merge(df, extra, on="Name", how="left")
    print("\n  Merged (left join):\n", merged[["Name", "Scholarship"]]
          .to_string(index=False), sep="\n  ")


# ------------------------------------------------------------------
# 3. HANDLING MISSING DATA
# ------------------------------------------------------------------
def missing_data():
    print("\n" + "=" * 60)
    print("3. HANDLING MISSING DATA")
    print("=" * 60)

    df = pd.DataFrame({
        "Name":  ["Ali", "Sara", "Hamza", "Ayesha"],
        "Marks": [85, np.nan, 78, np.nan],
        "Age":   [22, 21, np.nan, 22],
    })
    print("\n  With NaN:\n", df.to_string(index=False), sep="\n  ")
    print(f"\n  Missing values per column:\n{df.isnull().sum().to_string()}")

    filled = df.fillna({"Marks": df["Marks"].mean(),
                        "Age": df["Age"].median()})
    print("\n  After fillna (mean for Marks, median for Age):\n",
          filled.to_string(index=False), sep="\n  ")

    dropped = df.dropna()
    print("\n  After dropna():\n", dropped.to_string(index=False), sep="\n  ")


# ------------------------------------------------------------------
# 4-5. MATPLOTLIB - line, scatter, bar plots
# ------------------------------------------------------------------
def matplotlib_plots(df):
    print("\n" + "=" * 60)
    print("4-5. MATPLOTLIB PLOTS (saved as PNG files)")
    print("=" * 60)

    x = np.arange(1, 11)
    y = 2 * x + np.random.randn(10) * 2

    # line plot
    plt.figure(figsize=(6, 4))
    plt.plot(x, y, marker="o", color="royalblue", label="y = 2x + noise")
    plt.title("Line Plot")
    plt.xlabel("X"); plt.ylabel("Y"); plt.legend(); plt.grid(True)
    plt.tight_layout(); plt.savefig("line_plot.png"); plt.close()

    # scatter plot
    plt.figure(figsize=(6, 4))
    plt.scatter(df["Age"], df["Marks"], s=80, c="coral", edgecolors="k")
    plt.title("Scatter: Age vs Marks")
    plt.xlabel("Age"); plt.ylabel("Marks"); plt.grid(True)
    plt.tight_layout(); plt.savefig("scatter_plot.png"); plt.close()

    # bar plot
    plt.figure(figsize=(6, 4))
    plt.bar(df["Name"], df["Marks"], color="seagreen")
    plt.title("Bar Plot: Marks by Student")
    plt.xlabel("Student"); plt.ylabel("Marks")
    plt.tight_layout(); plt.savefig("bar_plot.png"); plt.close()

    print("  Saved: line_plot.png, scatter_plot.png, bar_plot.png")


# ------------------------------------------------------------------
# 6. PANDAS BUILT-IN VISUALIZATION
# ------------------------------------------------------------------
def pandas_plot(df):
    df.plot(kind="bar", x="Name", y="Marks", title="Pandas Bar Plot",
            legend=False, figsize=(6, 4))
    plt.ylabel("Marks")
    plt.tight_layout(); plt.savefig("pandas_bar_plot.png"); plt.close()
    print("  Saved: pandas_bar_plot.png")


# ------------------------------------------------------------------
# 7. ADVANCED MATPLOTLIB - subplots, histogram, pie chart
# ------------------------------------------------------------------
def advanced_plots(df):
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))

    # histogram
    axes[0].hist(df["Marks"], bins=5, color="steelblue", edgecolor="white")
    axes[0].set_title("Histogram of Marks")
    axes[0].set_xlabel("Marks"); axes[0].set_ylabel("Frequency")

    # pie chart
    axes[1].pie(df["Marks"], labels=df["Name"], autopct="%1.1f%%")
    axes[1].set_title("Marks Share (Pie)")

    # subplot line plot
    x = np.linspace(0, 10, 50)
    axes[2].plot(x, np.sin(x), label="sin(x)")
    axes[2].plot(x, np.cos(x), label="cos(x)")
    axes[2].set_title("Subplot: sin & cos")
    axes[2].legend(); axes[2].grid(True)

    plt.tight_layout(); plt.savefig("advanced_plots.png"); plt.close()
    print("  Saved: advanced_plots.png")


# ------------------------------------------------------------------
# 8-9. COMBINING PANDAS + MATPLOTLIB / REAL-WORLD ANALYSIS
# ------------------------------------------------------------------
def real_world_analysis():
    print("\n" + "=" * 60)
    print("8-9. REAL-WORLD DATA ANALYSIS")
    print("=" * 60)

    # create a CSV, reload it with pandas (simulates real dataset loading)
    sales = pd.DataFrame({
        "Month":   ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Sales":   [220, 280, 310, 295, 360, 410],
        "Expenses":[180, 200, 220, 215, 250, 270],
    })
    sales.to_csv(CSV_FILE, index=False)

    df = pd.read_csv(CSV_FILE)
    print(f"\n  Loaded '{CSV_FILE}':\n", df.to_string(index=False), sep="\n  ")

    df["Profit"] = df["Sales"] - df["Expenses"]
    print(f"\n  With Profit column:\n", df.to_string(index=False), sep="\n  ")
    print(f"\n  Total Sales   : {df['Sales'].sum()}")
    print(f"  Average Profit: {df['Profit'].mean():.1f}")

    # combined pandas + matplotlib visualisation
    ax = df.plot(x="Month", y=["Sales", "Expenses", "Profit"],
                 marker="o", figsize=(7, 4), title="Monthly Sales vs Expenses")
    ax.set_ylabel("Amount (PKR)")
    ax.grid(True)
    plt.tight_layout(); plt.savefig("sales_analysis.png"); plt.close()
    print("  Saved: sales_analysis.png")


if __name__ == "__main__":
    df = pandas_intro()
    data_manipulation(df)
    missing_data()
    matplotlib_plots(df)
    pandas_plot(df)
    advanced_plots(df)
    real_world_analysis()
    print("\nAll steps completed OK")
