# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib"]
# ///
"""Autopsy: at which step of the chain does the meaning die?"""
import numpy as np

from common import KINDS, RES, loops, plt, save

rows = loops()
STEPS = ["cos_noisy", "cos_step1", "cos_step2", "cosine_sim"]
NAMES = ["after noise", "translation 1", "translation 2", "translation 3"]
base = {}  # no-noise value per text and step: removes the cross-language offset
for t in {r["text"] for r in rows}:
    b = [r for r in rows if r["text"] == t and r["noise"] == "none"]
    base[t] = [np.mean([r[s] for r in b]) for s in STEPS]
L = ["# Autopsy: where is the meaning lost?\n",
     "Loss = cosine of the no-noise loops of the same text minus cosine of the noisy loop, at the same step.\n",
     "| noise | level | " + " | ".join(NAMES) + " | loss undone by the translators |", "|---" * 7 + "|"]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
BLUES, ORANGES = ["#9dc8f7", "#6aabf1", "#338ced", "#1b64be", "#0f4a96"], ["#fbc7a4", "#f8a676", "#f47230", "#c9541a", "#8f3a10"]
for ax, (k, (name, _)), ramp in zip(axes, KINDS.items(), (BLUES, ORANGES)):
    for lv, color in zip((.1, .2, .3, .4, .5), ramp):
        sub = [r for r in rows if r["noise"] == k and r["level"] == lv]
        loss = np.mean([[base[r["text"]][i] - r[s] for i, s in enumerate(STEPS)] for r in sub], axis=0)
        ax.plot(NAMES, loss, color=color, lw=2, marker="o", ms=7, mec="white", label=f"{lv:.0%}")
        share = f"{min(1, 1 - loss[3] / loss[0]):.0%}"
        L.append(f"| {name} | {lv:.0%} | " + " | ".join(f"{v:.3f}" for v in loss) + f" | {share} |")
    ax.set_title(name.capitalize()); ax.legend(title="noise level", loc="upper right", ncol=2)
    ax.margins(x=.08)
axes[0].set_ylabel("similarity lost vs no-noise loops")
fig.suptitle("Autopsy: similarity lost at each step of the chain", x=.06, ha="left", fontsize=13)
fig.tight_layout()
save(fig, "autopsy.png")
bad = [r for r in rows if not r["hebrew_ok"]]
L += ["", f"## Broken Hebrew step (`hebrew_ok` false): {len(bad)} of {len(rows)} loops", "",
      "| condition | broken | loops | judge still says 'meaning kept' |", "|---|---|---|---|"]
for k in ("none", "char", "word"):
    s = [r for r in rows if r["noise"] == k]; b = [r for r in s if not r["hebrew_ok"]]
    L.append(f"| {k} | {len(b)} | {len(s)} | {sum(r['kept'] for r in b)} |")
(RES / "autopsy.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
