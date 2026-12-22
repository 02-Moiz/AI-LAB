"""
LAB 9: Mean, Median, Mode, Variance and Standard Deviation using Datasets
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

import statistics
import numpy as np


# ------------------------------------------------------------------
# 1 + 6. INPUT VALIDATION
# ------------------------------------------------------------------
def validate_dataset(data):
    """Ensures the dataset is a non-empty list/tuple of numbers."""
    if not isinstance(data, (list, tuple)):
        raise TypeError("Dataset must be a list or tuple.")
    if len(data) == 0:
        raise ValueError("Dataset must not be empty.")
    if not all(isinstance(x, (int, float)) and not isinstance(x, bool)
               for x in data):
        raise TypeError("Dataset must contain only numeric values.")
    return list(data)


# ------------------------------------------------------------------
# 3. MEAN, MEDIAN, MODE  (statistics module)
# ------------------------------------------------------------------
def mean(data):
    return statistics.mean(data)


def median(data):
    return statistics.median(data)


# ------------------------------------------------------------------
# 4. MODE WITH EXCEPTION HANDLING (no unique mode / multiple modes)
# ------------------------------------------------------------------
def mode(data):
    try:
        return statistics.mode(data)
    except statistics.StatisticsError:
        # no single mode - report all modes (multimodal)
        try:
            return statistics.multimode(data)
        except Exception:
            return None


# ------------------------------------------------------------------
# 5. VARIANCE & STANDARD DEVIATION (numpy)
# ------------------------------------------------------------------
def variance(data):
    return float(np.var(data))


def std_dev(data):
    return float(np.std(data))


# ------------------------------------------------------------------
# 7. PROGRAM TESTING on multiple datasets
# ------------------------------------------------------------------
def analyse(name, data):
    print(f"\n--- {name} ---")
    print(f"  Dataset            : {data}")
    print(f"  Count              : {len(data)}")
    print(f"  Mean               : {mean(data):.4f}")
    print(f"  Median             : {median(data):.4f}")
    print(f"  Mode               : {mode(data)}")
    print(f"  Variance           : {variance(data):.4f}")
    print(f"  Standard Deviation : {std_dev(data):.4f}")


if __name__ == "__main__":
    print("=" * 60)
    print("STATISTICAL MEASURES USING DATASETS")
    print("=" * 60)

    # Dataset 1 - simple numeric list
    dataset1 = [12, 15, 18, 20, 21, 21, 24, 25, 28, 30]
    analyse("Dataset 1 (exam marks of 10 students)", dataset1)

    # Dataset 2 - even count (median = average of two middle values)
    dataset2 = [2, 4, 4, 6, 8, 10]
    analyse("Dataset 2 (even count)", dataset2)

    # Dataset 3 - multimodal (no single mode)
    dataset3 = [1, 2, 2, 3, 3, 4]
    analyse("Dataset 3 (multimodal)", dataset3)

    # Dataset 4 - all identical values
    dataset4 = [7, 7, 7, 7]
    analyse("Dataset 4 (identical values)", dataset4)

    # --- 6. Input validation tests ---
    print("\n" + "=" * 60)
    print("INPUT VALIDATION TESTS")
    print("=" * 60)
    for bad, desc in [([], "empty list"),
                      ([1, "two", 3], "non-numeric value"),
                      ("not a list", "wrong type")]:
        try:
            validate_dataset(bad)
            print(f"  {desc}: accepted (unexpected!)")
        except (ValueError, TypeError) as e:
            print(f"  {desc}: rejected -> {type(e).__name__}: {e}")

    # verify statistics module agrees with numpy
    print("\n" + "=" * 60)
    print("CROSS-CHECK")
    print("=" * 60)
    print(f"  statistics.mean vs np.mean : {mean(dataset1):.4f} vs "
          f"{np.mean(dataset1):.4f}")
    print(f"  statistics.stdev vs np.std : {statistics.stdev(dataset1):.4f} vs "
          f"{std_dev(dataset1):.4f}")
    print("  (sample std dev uses n-1, population std dev uses n - expected "
          "difference)")
