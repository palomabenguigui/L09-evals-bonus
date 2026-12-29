# Hypotheses and rules, written before any data

This file is committed before the first bonus loop runs, so the git history shows that nothing was chosen after seeing the results.

## Design
- 6 texts (t1-t5 English, t6 Hebrew) × 11 noise conditions (none; char and word at 10, 20, 30, 40, 50%) × 3 seeds (42, 43, 44) = 198 loops.
- English texts run EN → FR → HE → EN. The Hebrew text runs HE → EN → FR → HE with the same three prompts.
- Translators: Haiku. Judge: Sonnet. Every call is a new process with no tools and an empty folder.
- With no noise the three seeds give the same input, so they measure only the randomness of the models.

## Hypotheses
1. **Half-life of meaning (new idea).** For each noise type, a logistic curve gives the noise level at which the meaning survives in 50% of the loops (ED50). Prediction: word noise has a lower ED50 than char noise.
2. **A/B test 2, the judge.** One change only: Haiku instead of Sonnet as judge, on the same final texts and with the same prompt. H0: the mean judge score does not differ. Paired permutation test, two-sided, 10,000 sign flips, seed 0, alpha 0.05. Because loops of the same text are not independent, a second version flips whole texts (64 combinations).
3. **Autopsy (new idea).** The multilingual embedding compares every middle step with the original, so we can see at which step the meaning is lost. Prediction: most of the damage is already there after the noise, not added by the translators.

## Cosine threshold
Sweep 0.60 to 0.95 in steps of 0.01 against the human labels.
- FP: the cosine accepts a text whose meaning was lost. FN: it rejects a good one.
- An FN costs a second look. An FP sends a wrong translation to the reader. So an FP counts 3 times an FN.
- Chosen threshold: the lowest 3·FP + FN. In a tie, the highest one.

## Human labels
- 40 final texts, 5 from each eighth of the cosine range, drawn at random with a fixed seed. No condition, score or metric is shown.
- One annotator. 20 of the 40 come back later in the same session without notice, so we can measure whether she agrees with herself (intra-annotator kappa). This is **not** the agreement between two people, and it will be reported as a limit.
- Criterion: "yes" if a reader of the final text would come away with the same main facts and decisions as from the original. Altered names or clumsy wording are acceptable if the main message survives. A lost or added negation, or a changed key number, is a "no".
