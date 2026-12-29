# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib"]
# ///
"""Loops blocked by the translator's safety filter: missing data that is not random."""
from collections import Counter

from common import KINDS, RES, loops, plt, refusals, save

ref, rows = list(refusals().values()), loops()
total = len(ref) + len(rows)
fig, ax = plt.subplots(figsize=(7.5, 4))
L = [f"# Safety filter blocks: {len(ref)} of {total} loops\n",
     "All six texts are harmless. After noise, Haiku's safety filter blocked some of them, so those loops have no result. "
     "We did not rephrase anything to get past the filter.\n",
     "| noise | level | blocked | loops |", "|---|---|---|---|"]
for j, (k, (name, color)) in enumerate(KINDS.items()):
    ys = []
    for lv in (.1, .2, .3, .4, .5):
        b = sum(r["noise"] == k and r["level"] == lv for r in ref)
        n = b + sum(r["noise"] == k and r["level"] == lv for r in rows)
        ys.append(b)
        L.append(f"| {name} | {lv:.0%} | {b} | {n} |")
    bars = ax.bar([10 * i + 10 + (j - .5) * 3.6 for i in range(5)], ys, 3.4, color=color, label=name)
    ax.bar_label(bars, padding=2, fontsize=10)
z = sum(r["noise"] == "none" for r in ref)
L.append(f"| none | 0% | {z} | {z + sum(r['noise'] == 'none' for r in rows)} |")
for title, key in (("text", "text"), ("last step that worked", "last_ok")):
    L += ["", f"| {title} | blocked |", "|---|---|"] + [f"| {a} | {b} |" for a, b in sorted(Counter(r[key] for r in ref).items())]
ax.set(xlabel="noise level (%)", ylabel="blocked loops", ylim=(0, max(1, len(ref)) * .4))
ax.set_title("Harmless texts blocked by the safety filter")
ax.legend(loc="upper left")
save(fig, "refusals.png")
(RES / "refusals.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
