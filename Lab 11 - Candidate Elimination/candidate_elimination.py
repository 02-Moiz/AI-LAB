"""
LAB 11: Candidate Elimination Algorithm (Concept Learning)
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
"""

# ------------------------------------------------------------------
# Hypothesis representation
#   general boundary G : list of most-general values ('?' everywhere)
#   specific boundary S : list of most-specific values ('0' everywhere)
# ------------------------------------------------------------------
N_ATTR = 6
ATTRIBUTES = ["Sky", "AirTemp", "Humidity", "Wind", "Water", "Forecast"]

TRAINING_DATA = [
    # (example, label)  label = True -> positive, False -> negative
    (["Sunny",  "Warm",  "High",  "Strong", "Warm",  "Same"],  True),
    (["Sunny",  "Warm",  "High",  "Strong", "Warm",  "Same"],  True),
    (["Cloudy", "Warm",  "High",  "Strong", "Warm",  "Same"],  True),
    (["Sunny",  "Warm",  "High",  "Weak",   "Warm",  "Change"], True),
    (["Rainy",  "Cold",  "High",  "Strong", "Cold",  "Change"], False),
    (["Sunny",  "Cold",  "High",  "Strong", "Cold",  "Change"], False),
]


def new_version_space():
    S = ["0"] * N_ATTR                 # most specific hypothesis
    G = [["?"] * N_ATTR]               # most general hypothesis (one member)
    return S, G


def generalize(specific, example):
    """Make S more general so it covers the positive example."""
    new_s = []
    for s_val, e_val in zip(specific, example):
        if s_val == "0":                 # not yet set -> adopt example value
            new_s.append(e_val)
        elif s_val == "?" or s_val == e_val:
            new_s.append(s_val)          # already general / matches
        else:
            new_s.append("?")            # conflict -> generalize
    return new_s


def specialize(general, example):
    """Make a general hypothesis G more specific so it NO LONGER covers the
       negative `example` (Candidate-Elimination specialization operator)."""
    results = []
    for i in range(N_ATTR):
        # positions where G still covers the example ('?' or equal value)
        if general[i] == "?" or general[i] == example[i]:
            for value in ATTR_VALUES[i]:
                if value != example[i]:
                    new_g = list(general)
                    new_g[i] = value
                    results.append(new_g)
    return results


ATTR_VALUES = [
    ["Sunny", "Cloudy", "Rainy"],     # Sky
    ["Warm", "Cold"],                 # AirTemp
    ["High", "Normal"],               # Humidity
    ["Strong", "Weak"],               # Wind
    ["Warm", "Cold"],                 # Water
    ["Same", "Change"],               # Forecast
]


def covers(hypothesis, example):
    return all(h == "?" or h == e for h, e in zip(hypothesis, example))


def candidate_elimination(data):
    S, G = new_version_space()
    print(f"  Initial  S = {S}\n           G = {G}\n")

    for step, (example, label) in enumerate(data, 1):
        print(f"  Step {step}: example={example}  label="
              f"{'POSITIVE' if label else 'NEGATIVE'}")

        if label:                                   # --- positive example ---
            # S := generalize(S, example) so it covers the new positive
            S = generalize(S, example)
            # remove from G any hypothesis that is no longer >= S
            G = [g for g in G if covers(g, S)]
            print(f"           -> S = {S}")
            print(f"              G = {G}")
        else:                                       # --- negative example ---
            # replace every G that covers the negative with its specializations
            new_G = []
            for g in G:
                if not covers(g, example):
                    new_G.append(g)                 # already consistent
                else:
                    new_G.extend(specialize(g, example))
            # keep only unique hypotheses that still generalise S
            G = list({tuple(g) for g in new_G if covers(g, S)})
            G = [list(g) for g in G]
            # if S itself covers the negative example, specialise it too
            if covers(S, example):
                positives = [e for e, lab in data[:step] if lab]
                for c in specialize(S, example):
                    # candidate must still cover every positive example
                    if all(covers(c, p) for p in positives):
                        S = c
                        break
            print(f"           -> S = {S}")
            print(f"              G = {G}")
        print()
    return S, G


if __name__ == "__main__":
    print("=" * 70)
    print("CANDIDATE ELIMINATION ALGORITHM")
    print("=" * 70)
    print(f"Attributes: {ATTRIBUTES}\n")

    S, G = candidate_elimination(TRAINING_DATA)

    print("=" * 70)
    print("FINAL VERSION SPACE  (S <= h <= G for every h)")
    print("=" * 70)
    print(f"  Specific boundary  S = {S}")
    print(f"  General boundary   G = {G}")
    print(f"  Number of hypotheses in G: {len(G)}")

    print("\n  Interpretation:")
    print("   ", " AND ".join(f"{a}={v}" for a, v in zip(ATTRIBUTES, S)
                              if v != "0"), "  <- most specific")
    for g in G:
        print("   ", " AND ".join(f"{a}={v}" for a, v in zip(ATTRIBUTES, g)
                                  if v != "?"), "  <- most general")

    # Testing: which hypotheses classify new examples consistently?
    print("\n--- Testing new examples against S and G ---")
    test = [
        (["Sunny", "Warm", "High", "Strong", "Warm", "Same"], True),
        (["Rainy", "Cold", "High", "Strong", "Cold", "Change"], False),
    ]
    for ex, label in test:
        print(f"  {ex}\n     covered by S: {covers(S, ex)} | "
              f"covered by some G: {any(covers(g, ex) for g in G)} | "
              f"true label: {'+' if label else '-'}")
