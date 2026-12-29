# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib"]
# ///
"""results/noise.png: mean +- sd over the 3 repeats, per noise level."""
import numpy as np

from common import KINDS, loops, plt, save, with_zero

rows = loops()
METRICS = [("judge_score", 5, "Judge score / 5"), ("cosine_sim", 1, "Cosine similarity"),
           ("levenshtein_sim", 1, "Levenshtein similarity")]
fig, axes = plt.subplots(1, 3, figsize=(13, 4.3), sharey=True)
print("| metric | noise | level | mean | sd over seeds |\n|---|---|---|---|---|")
for ax, (m, div, title) in zip(axes, METRICS):
    for j, (kind, (name, color)) in enumerate(KINDS.items()):
        sub = with_zero(rows, kind)
        lv = sorted({r["level"] for r in sub})
        mu, sd = [], []
        for v in lv:  # one value per seed = mean over the 6 texts
            s = [np.mean([r[m] / div for r in sub if r["level"] == v and r["seed"] == q])
                 for q in ("42", "43", "44")]
            mu.append(np.mean(s)); sd.append(np.std(s, ddof=1))
            print(f"| {title} | {kind} | {v:.0%} | {mu[-1]:.3f} | {sd[-1]:.3f} |")
        x = np.array(lv) * 100 + (j - .5) * .8
        ax.errorbar(x, mu, yerr=sd, color=color, lw=2, marker="o", ms=7, capsize=4,
                    markeredgecolor="white", label=name)
    ax.set_title(title); ax.set_xlabel("noise level (%)"); ax.set_ylim(0, 1.05)
axes[0].legend(loc="upper right")
fig.suptitle("Fidelity after three translations (mean of 6 texts, bars = sd over 3 repeats)",
             x=.07, ha="left", fontsize=13)
fig.tight_layout()
save(fig, "noise.png")
