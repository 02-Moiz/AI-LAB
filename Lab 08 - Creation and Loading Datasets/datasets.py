"""
LAB 8: Creation and Loading Different Datasets in Python
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
Covers: synthetic, CSV, JSON, built-in (sklearn), SQL/SQLite, image, time-series
"""

import json
import sqlite3
import numpy as np
import pandas as pd


# ------------------------------------------------------------------
# 1. SYNTHETIC DATASET GENERATION (numpy + pandas)
# ------------------------------------------------------------------
def synthetic_dataset():
    print("=" * 60)
    print("1. SYNTHETIC DATASET")
    print("=" * 60)
    np.random.seed(42)
    df = pd.DataFrame({
        "age":     np.random.randint(18, 60, size=50),
        "income":  np.random.normal(50000, 12000, size=50).round(0),
        "score":   np.random.uniform(0, 100, size=50).round(1),
        "city":    np.random.choice(["Karachi", "Lahore", "Islamabad"], 50),
    })
    print(f"  Shape: {df.shape}")
    print(df.head().to_string(index=False))
    return df


# ------------------------------------------------------------------
# 2-3. CSV DATASET: create + load
# ------------------------------------------------------------------
def csv_dataset():
    print("\n" + "=" * 60)
    print("2-3. CSV DATASET")
    print("=" * 60)
    df = pd.DataFrame({
        "Student": ["Ali", "Sara", "Hamza", "Ayesha", "Bilal"],
        "Marks":   [85, 90, 78, 92, 70],
        "Grade":   ["A", "A", "B", "A+", "C"],
    })
    df.to_csv("students.csv", index=False)
    print("  Created: students.csv")

    loaded = pd.read_csv("students.csv")
    print(f"\n  head():\n{loaded.head().to_string(index=False)}")
    print(f"\n  info():")
    loaded.info()
    print(f"\n  describe():\n{loaded.describe().to_string()}")
    return loaded


# ------------------------------------------------------------------
# 4-5. JSON DATASET: create + load
# ------------------------------------------------------------------
def json_dataset():
    print("\n" + "=" * 60)
    print("4-5. JSON DATASET")
    print("=" * 60)
    data = [
        {"name": "Ali",    "dept": "AI",      "salary": 120000},
        {"name": "Sara",   "dept": "HR",      "salary": 95000},
        {"name": "Hamza",  "dept": "AI",      "salary": 135000},
        {"name": "Ayesha", "dept": "Finance", "salary": 105000},
    ]
    with open("employees.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print("  Created: employees.json")

    loaded = pd.read_json("employees.json")
    print(f"\n  Loaded structure:\n{loaded.to_string(index=False)}")
    print(f"\n  Department counts:\n{loaded['dept'].value_counts().to_string()}")
    return loaded


# ------------------------------------------------------------------
# 6. BUILT-IN DATASET (scikit-learn)
# ------------------------------------------------------------------
def builtin_dataset():
    print("\n" + "=" * 60)
    print("6. BUILT-IN DATASET (scikit-learn)")
    print("=" * 60)
    try:
        from sklearn.datasets import load_iris
        iris = load_iris()
        df = pd.DataFrame(iris.data, columns=iris.feature_names)
        df["species"] = pd.Categorical.from_codes(iris.target, iris.target_names)
        print(f"  Iris dataset shape: {df.shape}")
        print(f"  Features: {list(iris.feature_names)}")
        print(f"  Target names: {list(iris.target_names)}")
        print(df.head().to_string(index=False))
        return df
    except ImportError:
        print("  scikit-learn not installed -> using seaborn-style fallback")
        print("  Install with: pip install scikit-learn")


# ------------------------------------------------------------------
# 7-8. SQL DATASET: create table in SQLite + load with pandas
# ------------------------------------------------------------------
def sql_dataset():
    print("\n" + "=" * 60)
    print("7-8. SQL DATASET (SQLite)")
    print("=" * 60)
    conn = sqlite3.connect("lab8.db")
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS courses")
    cur.execute("""
        CREATE TABLE courses (
            id     INTEGER PRIMARY KEY,
            name   TEXT NOT NULL,
            credits INTEGER,
            marks  REAL
        )
    """)
    cur.executemany("INSERT INTO courses VALUES (?,?,?,?)", [
        (1, "Artificial Intelligence", 3, 88.5),
        (2, "Machine Learning",        4, 91.0),
        (3, "Data Structures",         3, 79.5),
        (4, "Computer Vision",         2, 85.0),
    ])
    conn.commit()

    # load into pandas
    df = pd.read_sql_query("SELECT * FROM courses", conn)
    print(f"  Loaded from SQL:\n{df.to_string(index=False)}")

    # explore with SQL queries
    avg = pd.read_sql_query(
        "SELECT name, marks FROM courses WHERE marks > 85 ORDER BY marks DESC", conn)
    print(f"\n  Query: marks > 85\n{avg.to_string(index=False)}")

    conn.close()
    print("  Connection closed.")


# ------------------------------------------------------------------
# 9. IMAGE DATASET LOADING (PIL)
# ------------------------------------------------------------------
def image_dataset():
    print("\n" + "=" * 60)
    print("9. IMAGE DATASET LOADING")
    print("=" * 60)
    try:
        from PIL import Image
        # create a small synthetic image, then reload it
        arr = np.zeros((64, 64, 3), dtype=np.uint8)
        arr[:, :32] = [255, 120, 0]      # orange left half
        arr[:, 32:] = [0, 120, 255]      # blue right half
        img = Image.fromarray(arr)
        img.save("sample_image.png")

        loaded = Image.open("sample_image.png")
        print(f"  Created & loaded: sample_image.png")
        print(f"  Size    : {loaded.size}")
        print(f"  Mode    : {loaded.mode}")
        print(f"  Format  : {loaded.format}")
        print(f"  Pixels  : {loaded.width * loaded.height}")
        print("  (For OpenCV: pip install opencv-python -> cv2.imread())")
    except ImportError:
        print("  Pillow not installed -> pip install Pillow")


# ------------------------------------------------------------------
# 10-11. TIME SERIES DATASET: create + load
# ------------------------------------------------------------------
def timeseries_dataset():
    print("\n" + "=" * 60)
    print("10-11. TIME SERIES DATASET")
    print("=" * 60)
    dates = pd.date_range(start="2026-01-01", periods=90, freq="D")
    ts = pd.DataFrame({
        "date":  dates,
        "temperature": (25 + 8 * np.sin(np.arange(90) * 2 * np.pi / 365)
                        + np.random.normal(0, 1.5, 90)).round(2),
        "visitors": np.random.poisson(150, 90),
    })
    ts.to_csv("time_series.csv", index=False)
    print("  Created: time_series.csv")

    loaded = pd.read_csv("time_series.csv", parse_dates=["date"])
    loaded = loaded.set_index("date")
    print(f"\n  Shape: {loaded.shape} | Range: {loaded.index.min().date()}"
          f" -> {loaded.index.max().date()}")
    print(f"\n  First 5 rows:\n{loaded.head().to_string()}")
    print(f"\n  Monthly mean temperature:\n"
          f"{loaded['temperature'].resample('ME').mean().round(2).to_string()}")
    return loaded


if __name__ == "__main__":
    synthetic_dataset()
    csv_dataset()
    json_dataset()
    builtin_dataset()
    sql_dataset()
    image_dataset()
    timeseries_dataset()
    print("\nAll 11 steps completed OK  (files: students.csv, employees.json, "
          "lab8.db, sample_image.png, time_series.csv)")
