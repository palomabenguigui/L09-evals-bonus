# A/B tests

## Test 1 (class data): longer translator prompts

**One change:** A = one-line prompts, B = role, checklist and self-check. **H0:** B is not better than A (one-sided).

| metric | n | mean A | mean B | B - A | p | effect size (diff/sd) | B higher / equal / lower |
|---|---|---|---|---|---|---|---|
| judge_score | 20 | 2.100 | 1.650 | -0.450 | 0.9920 | -0.48 | 2 / 10 / 8 |
| cosine_sim | 20 | 0.682 | 0.679 | -0.003 | 0.5349 | -0.01 | 9 / 0 / 11 |

## Test 2 (new): a cheaper judge

**One change:** A = Sonnet judge, B = Haiku judge; same final texts, same prompt. **H0:** the mean does not differ (two-sided).

| metric | n | mean A | mean B | B - A | p | effect size (diff/sd) | B higher / equal / lower |
|---|---|---|---|---|---|---|---|
| judge_score | 163 | 1.933 | 2.012 | +0.080 | 0.2417 | +0.10 | 34 / 101 / 28 |
| meaning kept (0/1) | 163 | 0.147 | 0.239 | +0.092 | 0.0015 | +0.26 | 18 / 142 / 3 |

Flipping whole texts (exact, 64 combinations; the smallest possible p is 0.031): judge_score p = 0.406, meaning kept p = 0.031.

Method for the tables: paired permutation, 10,000 sign flips, seed 0.
