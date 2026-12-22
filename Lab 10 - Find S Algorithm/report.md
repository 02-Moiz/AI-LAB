# Lab 10 — Find-S Algorithm

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To implement the **Find-S** concept-learning algorithm, which finds the *most specific
hypothesis* consistent with a set of positive training examples.

## Description
Find-S works by starting from the most specific hypothesis (`0` for every attribute) and
generalising it — replacing any attribute value that conflicts with a positive example
by `?`. After processing all positives, the result is the most specific hypothesis
consistent with them.

## Working Steps (as per manual) → Mapping in `find_s.py`

| Step | Topic | Implementation |
|---|---|---|
| 1 | Understanding Find-S | comments in code |
| 2 | Dataset selection (positive examples) | `POSITIVE_EXAMPLES` |
| 3 | Hypothesis representation (conjunction of attribute values) | `ATTRIBUTES` + list of values/`?` |
| 4 | Find-S implementation | `find_s()` + `generalize()` |
| 5 | Testing the algorithm | classification of positive/negative/unseen examples |
| 6 | Visualization (optional) | step-by-step hypothesis printed after each example |
| 7 | Handling noise (optional) | noted in conclusion |

## How to Run
```
python find_s.py
```
No external dependencies (pure Python).

## Sample Output
```
--- Running Find-S ---
  Step 0 - initial (most specific) h = ['0', '0', '0', '0', '0', '0']
  Step 1 - after example ['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same']
            h = ['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same']
  Step 2 - after example ['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same']
            h = ['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same']
  Step 3 - after example ['Cloudy', 'Warm', 'High', 'Strong', 'Warm', 'Same']
            h = ['?', 'Warm', 'High', 'Strong', 'Warm', 'Same']
  Step 4 - after example ['Sunny', 'Warm', 'High', 'Weak', 'Warm', 'Change']
            h = ['?', 'Warm', 'High', '?', 'Warm', '?']

--- Testing the learned hypothesis ---
  Positive ... -> classified positive: True
  Negative ... -> classified positive: False (correct)
```

## Conclusion
Find-S successfully produced a hypothesis consistent with every positive example and
rejecting the negative examples. Limitation: it ignores negative examples and cannot
distinguish between equally specific hypotheses (version-space methods such as
Candidate Elimination — Lab 11 — address this). With noisy data the algorithm may
over-generalise; smoothing/exception handling can be added for that case.
