# Cosine threshold vs 40 human labels (19 kept, 21 lost)

| threshold | TP | FP | FN | TN | cost 3·FP+FN |
|---|---|---|---|---|---|
| 0.60 | 19 | 15 | 0 | 6 | 45 |
| 0.65 | 19 | 10 | 0 | 11 | 30 |
| 0.70 | 19 | 6 | 0 | 15 | 18 |
| 0.75 | 18 | 5 | 1 | 16 | 16 |
| **0.80** | 17 | 3 | 2 | 18 | 11 |
| 0.85 | 11 | 3 | 8 | 18 | 17 |
| 0.90 | 9 | 1 | 10 | 20 | 13 |
| 0.95 | 8 | 1 | 11 | 20 | 14 |

**Chosen: 0.80** (rule fixed before the data, see PREREGISTRATION.md). Same minimum cost at: 0.77, 0.78, 0.79, 0.80.

Accuracy at 0.80: 87.5% on the same 40 texts used to choose it; 85.0% with leave-one-out, which is the fairer figure.

Sensitivity, human_b's labels (n=40): the same rule gives 0.94; at 0.80 there are 10 FP and 0 FN, accuracy 75.0%.

Sensitivity, only the texts where both people agree (n=31): the same rule gives 0.94; at 0.80 there are 3 FP and 0 FN, accuracy 90.3%.
