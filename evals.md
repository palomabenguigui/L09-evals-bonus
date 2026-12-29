# Evals: round-trip translation, bonus version

## 1. Setup
- **Chain:** EN → FR → HE → EN for t1-t5, HE → EN → FR → HE for t6. Translators: Haiku. Judge: Sonnet, and Haiku in A/B test 2.
- **Grid:** 6 texts × 11 noise conditions × 3 seeds = 198 loops. 163 finished, 35 were blocked by a safety filter.
- **Metrics:** cosine, Levenshtein and a judge score from 0 to 5, always against the clean original.
- **Rules fixed before the data:** [PREREGISTRATION.md](PREREGISTRATION.md).

## 2. Results
| Question | Answer | Files |
|---|---|---|
| How does fidelity fall with noise? | Judge/5 from 0.79 to 0.09 (letters) and 0.00 (words) at 50% | [noise.png](results/noise.png), [loops.csv](results/loops.csv) |
| At what noise is half of the meaning lost? | 5.4% letters, 0.4% words | [halflife.md](results/halflife.md), [halflife.png](results/halflife.png) |
| Where in the chain? | At the noise; translators undo most letter noise and about half or less of heavy word noise | [autopsy.md](results/autopsy.md), [autopsy.png](results/autopsy.png) |
| Which cosine threshold? | 0.80: 3 FP, 2 FN, 85.0% leave-one-out accuracy | [threshold.md](results/threshold.md), [threshold.png](results/threshold.png) |
| Are the labels stable? | Same person twice: 20 of 20, kappa 1.00. No second annotator | [agreement.md](results/agreement.md), [labels.csv](labels/labels.csv) |
| Can we trust the judges? | 0 FP, 11 FN, kappa 0.43, both judges | [agreement.md](results/agreement.md) |
| Do longer prompts help? (A/B 1, class) | Not shown: p = 0.992, effect -0.48 | [ab.md](results/ab.md) |
| Is a cheaper judge different? (A/B 2) | Not shown for the score: p = 0.242, effect +0.10 | [ab.md](results/ab.md), [judge-haiku.csv](results/judge-haiku.csv) |
| What did the safety filter block? | 35 loops, all at 30% noise or more | [refusals.md](results/refusals.md), [refusals.png](results/refusals.png) |

## 3. Predictions
| Prediction | Outcome |
|---|---|
| Word noise has a shorter half-life than letter noise | Supported: difference 5.0 points, 95% CI 0.3 to 10.1 |
| H0 of A/B test 2: same mean judge score | Not rejected |
| The damage comes from the noise, not from the translators | Half right: the translators also repair it |

## 4. When does each metric lie?
- **Cosine:** it likes fluent text. The judge rejected 27 of the 42 loops above 0.90.
- **Levenshtein:** it measures wording. With no noise it is only 0.65, because a good translation uses other words.
- **Judge:** it is too strict. It rejected 11 of the 19 texts that the human accepted, often for one changed name.
- **All three** miss a broken middle step. In `t1-none-0.0-s44` the Hebrew step came out in Arabic, and the judge gave 5 of 5. `hebrew_ok` caught it, and 15 others.

## 5. 10/90 audit
Product / testing: tokens 55 / 45, cost 14 / 86, minutes 52 / 48. Total: $1.81 (API-equivalent) and 74.5 minutes of calls and labelling. See [audit.md](results/audit.md).

## 6. What we would use
Cosine ≥ 0.80 and `hebrew_ok` on every text, because they are free. Then the Haiku judge, which costs 14 times less than Sonnet, as a strict second opinion on names, numbers and negations.

## 7. Next steps
- A second annotator, with the same page.
- Split "name changed" from "meaning lost" in the judge prompt.
- Repeat the Hebrew step when `hebrew_ok` is false.
