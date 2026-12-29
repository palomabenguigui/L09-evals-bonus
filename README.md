# Does the meaning survive? Round-trip translation evals, scaled up

Bonus assignment, lesson 09, Generative AI course (Dr. Yoram Segal, Bar-Ilan University). Individual code: `palomabc`.

A text is damaged with noise and translated three times by models that never see the original. How much noise can it take before the meaning is lost, and which metric can we trust to notice?

**[Try it in the browser](https://palomabenguigui.github.io/L09-evals-bonus/)**: read a final text, decide if the meaning survived, and compare your answer with the judge.

## Main findings
1. **Two people do not fully agree on what "meaning kept" is.** On 40 blind texts they agreed in 31 (77.5%, Cohen's kappa 0.54), although each was perfectly consistent with herself.
2. **So an AI judge can only be as right as the person it is compared with.** Both judges look too strict next to human_a (72.5% agreement) and close to human_b (85% Sonnet, 90% Haiku). In class, with 10 labels from one person, the judge looked perfect.
3. **Word noise hurts more than letter noise.** By the judge, half of the texts lose their meaning at 5.4% letter noise and at 0.4% word noise.
4. **Translators repair the surface.** Letter noise of 30% cost 0.68 of cosine similarity, and by the end of the chain almost all of it was back. Our prediction that the damage would stay was wrong.
5. **A cheap judge did the same job.** Haiku cost 14 times less than Sonnet and agreed with both people at least as often.
6. **A safety filter blocked 35 of 198 loops**, although every text is harmless. All 35 had at least 30% noise.

## What changed since class
| | Class | Here |
|---|---|---|
| Texts | 4, English | 6, one in Hebrew (HE → EN → FR → HE) |
| Noise | 5 conditions | 11: none, and 10 to 50% of letters or words |
| Repeats | 1 | 3 (seeds 42, 43, 44) |
| Loops | 20 per version | 198, of which 163 finished and 35 were blocked |
| Human labels | 10, one person | 40 by each of two people, plus 20 hidden repeats |
| Cosine threshold | 0.85, assumed | 0.80, chosen with a rule fixed in advance |
| Cost log | per loop | per call |

Two problems from class were fixed first. The noise only changed the letters A-Z, so `noise.py` now also has a Hebrew keyboard and Hebrew words. Tokens were only saved per loop, so the 10/90 audit was impossible; now every call is logged.

**The hypotheses came before the data.** [PREREGISTRATION.md](PREREGISTRATION.md) was pushed in the first commit, before any loop ran.

## Results

### 1. Noise, with 3 repeats
![Judge, cosine and Levenshtein against noise level, with error bars](results/noise.png)

Each point is the mean of 6 texts; each bar is the standard deviation over 3 repeats. The judge falls from 0.79 to 0.09 with letter noise and to 0.00 with word noise. Levenshtein hardly separates the two kinds of noise. With no noise, the cosine bar is wide (sd 0.10) because two of the 18 loops collapsed in the Hebrew or final step.

### 2. The half-life of meaning
![Share of loops that keep the meaning against noise level](results/halflife.png)

Pharmacology describes a dose by the level at which half of the cases respond (ED50). We did the same with noise.

| noise | half-life | 95% CI |
|---|---|---|
| letters | 5.4% | 0.9% to 10.9% |
| words | 0.4% | 0.0% to 2.3% |

The difference is 5.0 points (95% CI 0.3 to 10.1), as predicted. The values are low because even with no noise the judge accepted only 11 of 18 loops. For a more tolerant reader, such as human_a, the half-lives would probably be higher. Details: [halflife.md](results/halflife.md).

### 3. Autopsy: where is the meaning lost?
![Similarity lost at each step](results/autopsy.png)

The embedding model is multilingual, so every middle step can be compared with the original. We predicted that the damage would come from the noise and stay. The first half is right, the second is not: the first translator already undoes most of the letter noise. Word noise is harder, because "penguin" is a real word and there is no spelling error to correct: at 50% only 48% of the loss was undone.

A repaired text can still be wrong. Of the 42 loops with cosine above 0.90, the judge rejected 27. Details: [autopsy.md](results/autopsy.md).

### 4. Cosine threshold
![False positives and false negatives against the threshold](results/threshold.png)

**Which error is more expensive?** A false positive sends a wrong translation to a reader who does not know it is wrong. A false negative only costs a second look. We counted a false positive as three false negatives, before seeing any data.

**Chosen: 0.80**, with 3 FP and 2 FN in 40 texts. The 0.85 used in class has the same 3 FP but 8 FN. Any value from 0.77 to 0.80 costs the same, and the rule takes the highest. Accuracy is 87.5% on the texts used to choose it and 85.0% with leave-one-out.

**The threshold depends on the reader.** It was chosen with the labels of human_a, before human_b took part. With the stricter labels of human_b, the same rule gives 0.94, and 0.80 would let 10 broken texts through. On the 31 texts where both agree, 0.80 is right in 90.3%. We keep 0.80 because the rule was fixed for the first set of labels, but for a leaflet like t5 we would use the stricter value. Details: [threshold.md](results/threshold.md).

### 5. Agreement
| pair | n | agreement | Cohen's kappa | 95% CI |
|---|---|---|---|---|
| **human_a vs human_b** | 40 | 77.5% | **0.54** | 0.31 to 0.77 |
| human_a, first vs second showing | 20 | 100% | 1.00 | |
| human_b, first vs second showing | 20 | 100% | 1.00 | |
| human_a vs Sonnet / Haiku | 40 | 72.5% / 72.5% | 0.43 / 0.43 | |
| human_b vs Sonnet / Haiku | 40 | 85% / 90% | 0.57 / 0.71 | |
| Sonnet vs Haiku | 163 | 87% | 0.59 | |

A kappa of 0.54 is usually called moderate. The 9 disagreements all go the same way: human_a accepted the text and human_b did not. This is not carelessness, because each of them repeated all of her 20 answers. They draw the line in different places, for example when a name is damaged or a detail shifts ("every other week" became "last week").

The two people disagree about as much as a person and a judge do. More labels from one person would not have shown this. Details and the list of disagreements: [agreement.md](results/agreement.md).

### 6. Two A/B tests
| test | one change | H0 | difference | p | effect size | result |
|---|---|---|---|---|---|---|
| 1 (class) | longer translator prompts | B is not better | -0.450 points | 0.992 | -0.48 | H0 not rejected |
| 2 (new) | Haiku judge instead of Sonnet | same mean score | +0.080 points | 0.242 | +0.10 | H0 not rejected |

Not rejecting H0 does not prove that the judges are equal. In a second look that was not planned, Haiku said "meaning kept" more often than Sonnet (23.9% against 14.7%, p = 0.0015; p = 0.031 when whole texts are flipped, the smallest value possible with 6 texts). Details: [ab.md](results/ab.md).

### 7. The safety filter
![Blocked loops by noise level](results/refusals.png)

We did not expect this. Haiku refused to translate 35 noisy versions of harmless texts, always at the first step. We did not try to get past the filter. The gaps are not random, because they are at the highest noise, so the averages at 40% and 50% describe only the texts that got through. Counting the blocked loops as "meaning lost" moves the half-life by 0.1 points or less. Details: [refusals.md](results/refusals.md).

### 8. 10/90 audit
| | product (3 translators) | testing |
|---|---|---|
| tokens | 55% | 45% |
| cost | 14% | 86% |
| minutes | 47% | 53% |

In money the project is close to 10/90, almost entirely because of the Sonnet judge ($1.46 of $1.81). Details: [audit.md](results/audit.md).

## Screenshots
![Run log](screenshots/01-run-log.png)
*Extract of the real run, drawn from [runs/terminal.log](runs/terminal.log): selftest, one-text pilot with its cost, all texts, second judge.*

![Labelling page](screenshots/02-blind-labels.png)
*Blind labelling: only the original and the final text, without condition, score or metric.*

![Interactive page](screenshots/03-web-page.png)
*The web page. Here the judge rejects a text because of two damaged names.*

## Run it again
You need macOS or Linux with zsh, [uv](https://docs.astral.sh/uv/) and the `claude` CLI, signed in.

```sh
./run_all.sh                                   # all model calls; continues where it stopped
# open labels/label.html, label the 60 cards, copy the answers
pbpaste | uv run --python 3.12 import_labels.py     # human_a; add "b" at the end for human_b
for s in plot halflife autopsy threshold agreement ab_test audit refusals build_page; do
  uv run --python 3.12 $s.py
done
```

Seeds are fixed, prompts are in [prompts/](prompts), and every middle text is in [runs/log.jsonl](runs/log.jsonl). The models themselves are not deterministic, so a new run will give similar numbers, not the same ones.

## Limits
- human_a is the author. During her session she asked whether a slightly changed name counts, and was given the written criterion again. human_b did not get that extra explanation, which may explain part of the difference.
- human_b is a friend of the author, added after the first analysis. PREREGISTRATION.md planned one annotator and has not been changed. Her answers were sent as text and her time (8 minutes) is self-reported.
- 40 texts from 6 originals, so the intervals are wide.
- Haiku is both translator and second judge. Each call is a new process, but it may be kinder to its own style.
- The judge reads the cosine value in its input, so the two are not fully independent.
- In the pilot (t1), blocked texts were tried again several times. From the second text on, each was tried once. The rule changed after the pilot.

## How it was made
The code, analysis and text were produced with Claude under my direction. The labels of human_a are mine and those of human_b are a friend's.
