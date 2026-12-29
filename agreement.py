# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib"]
# ///
"""Agreement % and Cohen's kappa: annotator with herself, and with each judge."""
import numpy as np

from common import RES, confusion, kappa, labels, loops, read

lab, lab_b, rows = labels(), labels("-b"), {r["id"]: r for r in loops()}
haiku = {r["id"]: r["meaning_preserved"] == "True" for r in read(RES / "judge-haiku.csv")}
both = [i for i in rows if i in haiku]
ids = sorted(lab)
rng = np.random.default_rng(0)


def line(name, a, b):
    a, b = np.array(a), np.array(b)
    po, k = kappa(a, b)
    bs = [kappa(a[i], b[i])[1] for i in (rng.integers(0, len(a), len(a)) for _ in range(5000))]
    lo, hi = np.nanpercentile(bs, [2.5, 97.5])
    c = confusion(b, a)
    return (f"| {name} | {len(a)} | {po:.0%} | {k:.2f} | {lo:.2f} to {hi:.2f} | "
            f"{c['tp']} / {c['fp']} / {c['fn']} / {c['tn']} |")


def pair(name, x, y):
    k = [i for i in sorted(x) if i in y]
    return line(name, [x[i] for i in k], [y[i] for i in k])


sonnet = {i: r["kept"] for i, r in rows.items()}
L = ["# Agreement\n", "| pair | n | agreement | Cohen's kappa | 95% CI | TP / FP / FN / TN |", "|---|---|---|---|---|---|",
     pair("**human_a vs human_b**", lab, lab_b),
     pair("human_a, 1st vs 2nd showing", lab, labels(rnd="2")),
     pair("human_b, 1st vs 2nd showing", lab_b, labels("-b", "2")),
     pair("human_a vs Sonnet judge", lab, sonnet), pair("human_a vs Haiku judge", lab, haiku),
     pair("human_b vs Sonnet judge", lab_b, sonnet), pair("human_b vs Haiku judge", lab_b, haiku),
     pair("Sonnet judge vs Haiku judge (all loops)", {i: sonnet[i] for i in both}, haiku),
     "\nThe reference in TP/FP/FN/TN is the first name of each pair. human_a is the author, human_b a friend.",
     "\n## Texts where the two people disagree\n", "| id | human_a | human_b | cosine | Sonnet judge score |", "|---|---|---|---|---|"]
yn = {True: "kept", False: "lost"}
L += [f"| {i} | {yn[lab[i]]} | {yn[lab_b[i]]} | {rows[i]['cosine_sim']:.2f} | {rows[i]['judge_score']:.0f} |"
      for i in ids if lab[i] != lab_b[i]]
(RES / "agreement.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
