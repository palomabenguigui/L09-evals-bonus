# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib"]
# ///
"""10/90 audit: tokens, money and minutes spent on the product and on testing it."""
import json
import re

from common import RES, ROOT

calls = [json.loads(x) for x in open(ROOT / "runs/calls.jsonl", encoding="utf-8")]
G = {"Product: 3 translators": lambda c: c["role"] == "product",
     "Test: Sonnet judge": lambda c: c["step"] == "judge",
     "Test: Haiku judge (A/B)": lambda c: c["step"] == "judge-haiku",
     "Test: embeddings (local)": lambda c: c["step"] == "embeddings"}
S = {n: [len(s := [c for c in calls if f(c)]), sum(c["in"] for c in s), sum(c["out"] for c in s),
         sum(c["cost"] for c in s), sum(c["seconds"] for c in s) / 60] for n, f in G.items()}
for who, suf in (("human_a", ""), ("human_b", "-b")):
    m = float(re.search(r"[\d.]+", (ROOT / f"labels/time{suf}.txt").read_text()).group())
    S[f"Test: labels by {who}"] = [60, 0, 0, 0.0, m]
tot = [sum(v[i] for v in S.values()) for i in range(5)]
L = ["# 10/90 audit\n", "| part | calls or items | tokens in | tokens out | cost (API-equivalent) | minutes |", "|---|---|---|---|---|---|"]
L += [f"| {n} | {v[0]} | {v[1]:,} | {v[2]:,} | ${v[3]:.3f} | {v[4]:.1f} |" for n, v in S.items()]
L.append(f"| **total** | {tot[0]} | {tot[1]:,} | {tot[2]:,} | ${tot[3]:.3f} | {tot[4]:.1f} |")
p = S["Product: 3 translators"]
sh = lambda x, t: f"{x / t:.0%} / {1 - x / t:.0%}"
L.append(f"\n**Product / testing:** tokens {sh(p[1] + p[2], tot[1] + tot[2])}, cost {sh(p[3], tot[3])}, minutes {sh(p[4], tot[4])}.")
L.append("\nMinutes are the sum of all calls; four run in parallel, so the clock time was shorter. Every accepted call is counted, "
         "including loops that later failed. Failed attempts inside a call and the time spent writing code are not counted.")
(RES / "audit.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
