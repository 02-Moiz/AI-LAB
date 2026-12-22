"""
LAB 10: Find-S Algorithm (Concept Learning)
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

# ------------------------------------------------------------------
# Dataset: EnjoySport-like concept
# Attributes: Sky, AirTemp, Humidity, Wind, Water, Forecast
# ------------------------------------------------------------------
ATTRIBUTES = ["Sky", "AirTemp", "Humidity", "Wind", "Water", "Forecast"]
VALUES = {
    "Sky":      ["Sunny", "Cloudy", "Rainy"],
    "AirTemp":  ["Warm", "Cold"],
    "Humidity": ["High", "Normal"],
    "Wind":     ["Strong", "Weak"],
    "Water":    ["Warm", "Cold"],
    "Forecast": ["Same", "Change"],
}

POSITIVE_EXAMPLES = [
    ["Sunny",  "Warm",  "High",   "Strong", "Warm",  "Same"],
    ["Sunny",  "Warm",  "High",   "Strong", "Warm",  "Same"],
    ["Cloudy", "Warm",  "High",   "Strong", "Warm",  "Same"],
    ["Sunny",  "Warm",  "High",   "Weak",   "Warm",  "Change"],
]

NEGATIVE_EXAMPLES = [
    ["Rainy",  "Cold",  "High",   "Strong", "Cold",  "Change"],
    ["Sunny",  "Cold",  "High",   "Strong", "Cold",  "Change"],
]


def generalize(general_hypothesis, positive_example):
    """
    Find-S: for each attribute position,
      - if the hypothesis value is '0' (not yet set), adopt the example's value
      - if it is '?', keep '?' (already generalized)
      - if it matches the positive example, keep the value
      - otherwise replace with '?' (generalize)
    """
    result = []
    for g, e in zip(general_hypothesis, positive_example):
        if g == "0":
            result.append(e)          # most specific: take the example's value
        elif g == "?" or g == e:
            result.append(g)
        else:
            result.append("?")        # conflict -> generalize
    return result


def find_s(positive_examples):
    """Returns the MOST SPECIFIC hypothesis consistent with all positives."""
    # Step 1: start with the most specific hypothesis (null)
    h = ["0"] * len(positive_examples[0])
    print(f"  Step 0 - initial (most specific) h = {h}")

    # Step 2..n: generalize for each positive example
    for i, example in enumerate(positive_examples, 1):
        h = generalize(h, example)
        print(f"  Step {i} - after example {example}\n            h = {h}")
    return h


def classify(hypothesis, example):
    """hypothesis is consistent with example if every value matches or is '?'."""
    return all(g == "?" or g == e for g, e in zip(hypothesis, example))


if __name__ == "__main__":
    print("=" * 65)
    print("FIND-S ALGORITHM")
    print("=" * 65)
    print(f"Attributes: {ATTRIBUTES}\n")

    print("POSITIVE examples:")
    for e in POSITIVE_EXAMPLES:
        print("  ", e)
    print("NEGATIVE examples:")
    for e in NEGATIVE_EXAMPLES:
        print("  ", e)

    print("\n--- Running Find-S ---")
    h = find_s(POSITIVE_EXAMPLES)

    print("\n--- Final most specific hypothesis ---")
    print("  ", "  ".join(f"{a}={v}" for a, v in zip(ATTRIBUTES, h)))

    # Step 5: testing
    print("\n--- Testing the learned hypothesis ---")
    for e in POSITIVE_EXAMPLES:
        print(f"  Positive {e} -> classified positive: {classify(h, e)}")
    for e in NEGATIVE_EXAMPLES:
        print(f"  Negative {e} -> classified positive: {classify(h, e)} "
              f"{'(correct)' if not classify(h, e) else '(WRONG)'}")

    # unseen examples
    unseen = [["Sunny", "Warm", "High", "Strong", "Warm", "Same"],
              ["Rainy", "Cold", "Normal", "Weak",   "Cold", "Change"]]
    print("\n  Unseen examples:")
    for e in unseen:
        print(f"    {e} -> {classify(h, e)}")
