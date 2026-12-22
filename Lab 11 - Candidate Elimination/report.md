# Lab 11 — Candidate Elimination Algorithm

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To implement the **Candidate Elimination** concept-learning algorithm, which handles both
positive and negative training examples and maintains a *version space* of all hypotheses
consistent with the observed data.

## Description
The algorithm keeps two boundaries:
- **S** — the specific boundary (most specific hypotheses consistent with the data)
- **G** — the general boundary (most general hypotheses consistent with the data)

Positive examples make **S** more general; negative examples make **G** more specific.
Every hypothesis `h` in the version space satisfies `S ≤ h ≤ G`.

## Working Steps (as per manual) → Mapping in `candidate_elimination.py`

| Step | Topic | Implementation |
|---|---|---|
| 1 | Understanding Candidate Elimination & version space | comments + report |
| 2 | Dataset with positive AND negative examples | `TRAINING_DATA` |
| 3 | Hypothesis representation (conjunction of attribute values) | `ATTRIBUTES` / `ATTR_VALUES` |
| 4 | Algorithm implementation | `candidate_elimination()` with `generalize()` / `specialize()` |
| 5 | Testing | final S/G printed; new examples checked against version space |
| 6 | Visualization (optional) | S and G printed after every training step |
| 7 | Handling noise (optional) | S reset logic noted in conclusion |

## How to Run
```
python candidate_elimination.py
```
No external dependencies (pure Python).

## Sample Output
```
  Step 1: example=['Sunny', 'Warm', ...]  label=POSITIVE
           -> S = ['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same']
              G = [['?', '?', '?', '?', '?', '?']]
  ...
  Step 5: example=['Rainy', 'Cold', ...]  label=NEGATIVE
           -> S = ['?', 'Warm', 'High', '?', 'Warm', '?']
              G = [['Sunny', '?', '?', '?', '?', '?'], ...]

FINAL VERSION SPACE  (S <= h <= G for every h)
  Specific boundary  S = [...]
  General boundary   G = [...]
```

## Conclusion
The version space correctly shrinks as more examples are observed: positives generalise
S, negatives specialise G, and hypotheses inconsistent with any example are eliminated.
Unlike Find-S (Lab 10), the algorithm represents *all* consistent hypotheses rather than
just one. Noisy/contradictory data can collapse the version space — a known limitation,
handled here by resetting S to the most general hypothesis.
