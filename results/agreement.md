# Agreement

| pair | n | agreement | Cohen's kappa | 95% CI | TP / FP / FN / TN |
|---|---|---|---|---|---|
| **human_a vs human_b** | 40 | 78% | 0.54 | 0.31 to 0.77 | 10 / 0 / 9 / 21 |
| human_a, 1st vs 2nd showing | 20 | 100% | 1.00 | 1.00 to 1.00 | 9 / 0 / 0 / 11 |
| human_b, 1st vs 2nd showing | 20 | 100% | 1.00 | 1.00 to 1.00 | 6 / 0 / 0 / 14 |
| human_a vs Sonnet judge | 40 | 72% | 0.43 | 0.20 to 0.68 | 8 / 0 / 11 / 21 |
| human_a vs Haiku judge | 40 | 72% | 0.43 | 0.21 to 0.68 | 8 / 0 / 11 / 21 |
| human_b vs Sonnet judge | 40 | 85% | 0.57 | 0.22 to 0.86 | 6 / 2 / 4 / 28 |
| human_b vs Haiku judge | 40 | 90% | 0.71 | 0.41 to 0.94 | 7 / 1 / 3 / 29 |
| Sonnet judge vs Haiku judge (all loops) | 163 | 87% | 0.59 | 0.43 to 0.74 | 21 / 18 / 3 / 121 |

The reference in TP/FP/FN/TN is the first name of each pair. human_a is the author, human_b a friend.

## Texts where the two people disagree

| id | human_a | human_b | cosine | Sonnet judge score |
|---|---|---|---|---|
| t1-char-0.4-s43 | kept | lost | 0.87 | 3 |
| t2-char-0.3-s43 | kept | lost | 0.81 | 1 |
| t3-word-0.1-s42 | kept | lost | 0.80 | 2 |
| t4-char-0.3-s42 | kept | lost | 0.76 | 2 |
| t5-word-0.1-s42 | kept | lost | 0.71 | 2 |
| t5-word-0.1-s43 | kept | lost | 0.96 | 3 |
| t6-char-0.1-s42 | kept | lost | 0.97 | 3 |
| t6-char-0.2-s44 | kept | lost | 0.87 | 0 |
| t6-word-0.2-s43 | kept | lost | 0.83 | 3 |
