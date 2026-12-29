# Autopsy: where is the meaning lost?

Loss = cosine of the no-noise loops of the same text minus cosine of the noisy loop, at the same step.

| noise | level | after noise | translation 1 | translation 2 | translation 3 | loss undone by the translators |
|---|---|---|---|---|---|---|
| letter noise | 10% | 0.309 | 0.039 | -0.030 | -0.054 | 100% |
| letter noise | 20% | 0.502 | 0.069 | -0.005 | -0.014 | 100% |
| letter noise | 30% | 0.682 | 0.055 | -0.010 | 0.006 | 99% |
| letter noise | 40% | 0.740 | 0.145 | 0.106 | 0.119 | 84% |
| letter noise | 50% | 0.773 | 0.208 | 0.115 | 0.094 | 88% |
| word noise | 10% | 0.156 | 0.102 | 0.060 | 0.040 | 74% |
| word noise | 20% | 0.334 | 0.268 | 0.144 | 0.166 | 50% |
| word noise | 30% | 0.404 | 0.351 | 0.260 | 0.241 | 40% |
| word noise | 40% | 0.477 | 0.384 | 0.298 | 0.312 | 35% |
| word noise | 50% | 0.508 | 0.388 | 0.268 | 0.265 | 48% |

## Broken Hebrew step (`hebrew_ok` false): 16 of 163 loops

| condition | broken | loops | judge still says 'meaning kept' |
|---|---|---|---|
| none | 4 | 18 | 1 |
| char | 5 | 76 | 0 |
| word | 7 | 69 | 0 |
