# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib"]
# ///
"""Agreement % and Cohen's kappa: annotator with herself, and with each judge."""
import numpy as np

from common import RES, ROOT, confusion, kappa, labels, loops, read

lab, rows = labels(), {r["id"]: r for r in loops()}
haiku = {r["id"]: r["meaning_preserved"] == "True" for r in read(RES / "judge-haiku.csv")}
both = [i for i in rows if i in haiku]
second = {r["id"]: r["label"] == "y" for r in read(ROOT / "labels/labels.csv") if r["round"] == "2"}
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


H = [lab[i] for i in ids]
L = ["# Agreement\n", "| pair | n | agreement | Cohen's kappa | 95% CI | TP / FP / FN / TN |", "|---|---|---|---|---|---|",
     line("human, 1st vs 2nd showing (same person)", [lab[i] for i in sorted(second)], [second[i] for i in sorted(second)]),
     line("human vs Sonnet judge", H, [rows[i]["kept"] for i in ids]),
     line("human vs Haiku judge", [lab[i] for i in ids if i in haiku], [haiku[i] for i in ids if i in haiku]),
     line("Sonnet judge vs Haiku judge (all loops)", [rows[i]["kept"] for i in both], [haiku[i] for i in both]),
     "\nThe first row is **intra-annotator** agreement: one person, 20 hidden repeats. It measures how stable the labels are, "
     "not whether two people would agree. The reference in TP/FP/FN/TN is the first name of each pair."]
(RES / "agreement.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
