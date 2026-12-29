# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib"]
# ///
"""Two paired A/B permutation tests, each with one change. Writes results/ab.md."""
from itertools import product

import numpy as np

from common import RES, loops, read

N = 10_000


def perm(d, two_sided):
    d = np.array(d, float)
    m = (np.random.default_rng(0).choice([-1., 1.], (N, len(d))) * d).mean(1)
    obs, m = (abs(d.mean()), abs(m)) if two_sided else (d.mean(), m)
    return (1 + (m >= obs - 1e-12).sum()) / (N + 1)


def by_text(d, text):
    """Exact two-sided test flipping the sign of whole texts."""
    d, names = np.array(d, float), sorted(set(text))
    s = np.array([d[[t == n for t in text]].sum() for n in names])
    allm = [abs((np.array(f) * s).sum()) for f in product([-1, 1], repeat=len(s))]
    return np.mean(np.array(allm) >= abs(s.sum()) - 1e-9)


def row(name, a, b, two):
    d = np.array(b, float) - np.array(a, float)
    sd = d.std(ddof=1)
    return (f"| {name} | {len(d)} | {np.mean(a):.3f} | {np.mean(b):.3f} | {d.mean():+.3f} | {perm(d, two):.4f} | "
            f"{d.mean() / sd if sd else float('nan'):+.2f} | {(d > 1e-12).sum()} / {(abs(d) <= 1e-12).sum()} / {(d < -1e-12).sum()} |")


HEAD = ("| metric | n | mean A | mean B | B - A | p | effect size (diff/sd) | B higher / equal / lower |\n" + "|---" * 8 + "|")
A = {r["id"]: r for r in read(RES / "class/A.csv")}
B = {r["id"]: r for r in read(RES / "class/B.csv")}
k = sorted(A)
L = ["# A/B tests\n", "## Test 1 (class data): longer translator prompts\n",
     "**One change:** A = one-line prompts, B = role, checklist and self-check. **H0:** B is not better than A (one-sided).\n", HEAD]
L += [row(m, [float(A[i][m]) for i in k], [float(B[i][m]) for i in k], False) for m in ("judge_score", "cosine_sim")]
h = {r["id"]: r for r in read(RES / "judge-haiku.csv")}
rows = [r for r in loops() if r["id"] in h]  # pairs only
a, b = [r["judge_score"] for r in rows], [float(h[r["id"]]["judge_score"]) for r in rows]
ka, kb = [r["kept"] for r in rows], [h[r["id"]]["meaning_preserved"] == "True" for r in rows]
txt = [r["text"] for r in rows]
L += ["\n## Test 2 (new): a cheaper judge\n",
      "**One change:** A = Sonnet judge, B = Haiku judge; same final texts, same prompt. **H0:** the mean does not differ (two-sided).\n",
      HEAD, row("judge_score", a, b, True), row("meaning kept (0/1)", ka, kb, True),
      f"\nFlipping whole texts (exact, 64 combinations; the smallest possible p is 0.031): judge_score p = "
      f"{by_text(np.subtract(b, a), txt):.3f}, meaning kept p = {by_text(np.subtract(kb, ka, dtype=float), txt):.3f}.",
      f"\nMethod for the tables: paired permutation, {N:,} sign flips, seed 0."]
(RES / "ab.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
