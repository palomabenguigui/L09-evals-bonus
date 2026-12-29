# 10/90 audit

| part | calls or items | tokens in | tokens out | cost (API-equivalent) | minutes |
|---|---|---|---|---|---|
| Product: 3 translators | 489 | 433,163 | 327,476 | $0.250 | 38.4 |
| Test: Sonnet judge | 163 | 228,519 | 54,285 | $1.456 | 10.8 |
| Test: Haiku judge (A/B) | 163 | 231,945 | 116,257 | $0.104 | 13.2 |
| Test: embeddings (local) | 163 | 0 | 0 | $0.000 | 0.3 |
| Test: labels by human_a | 60 | 0 | 0 | $0.000 | 11.8 |
| Test: labels by human_b | 60 | 0 | 0 | $0.000 | 8.0 |
| **total** | 1098 | 893,627 | 498,018 | $1.811 | 82.5 |

**Product / testing:** tokens 55% / 45%, cost 14% / 86%, minutes 47% / 53%.

Minutes are the sum of all calls; four run in parallel, so the clock time was shorter. Every accepted call is counted, including loops that later failed. Failed attempts inside a call and the time spent writing code are not counted.
