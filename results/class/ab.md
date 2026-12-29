# A/B test: version B vs version A

**H0:** B is not better than A (paired, one-sided, B > A).

Method: paired permutation test on the 20 pairs matched by id; 10,000 random sign flips, seed 0; p = (1 + #flips with mean >= observed) / (1 + 10,000).

| set | metric | n | mean A | mean B | mean diff (B-A) | p (one-sided) | effect size (diff/sd) | B higher / equal / lower |
|---|---|---|---|---|---|---|---|---|
| all 20 pairs (main) | judge_score | 20 | 2.100 | 1.650 | -0.450 | 0.9920 | -0.48 | 2 / 10 / 8 |
| all 20 pairs (main) | cosine_sim | 20 | 0.682 | 0.679 | -0.003 | 0.5349 | -0.01 | 9 / 0 / 11 |
| without t1-none-0.0 (sensitivity check) | judge_score | 19 | 2.000 | 1.684 | -0.316 | 0.9822 | -0.42 | 2 / 10 / 7 |
| without t1-none-0.0 (sensitivity check) | cosine_sim | 19 | 0.667 | 0.708 | +0.042 | 0.1272 | +0.28 | 9 / 0 / 10 |

**Conclusion:** No improvement was shown: with all 20 pairs, p > 0.05 for judge_score and cosine_sim, so H0 is not rejected.
