# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib", "scipy"]
# ///
"""Half-life of meaning (ED50): the noise level at which half of the loops lose the meaning."""
import numpy as np
from scipy.optimize import minimize

from common import KINDS, RES, loops, plt, refusals, save, with_zero

rng = np.random.default_rng(0)
rows = loops()


def fit(x, y):
    """Logistic P(kept) = 1/(1+exp(a+b*x)), tiny ridge so separated samples still converge."""
    def nll(p):
        z = p[0] + p[1] * x
        return np.sum(np.where(y, np.logaddexp(0, z), np.logaddexp(0, -z))) + .005 * p[1] ** 2
    return minimize(nll, [-1, 5], method="BFGS").x


def ed50(p):
    """Level where P = 0.5; 0 if already below half without noise."""
    return max(0.0, -p[0] / p[1]) if p[1] > 1e-6 else float("nan")


fig, ax = plt.subplots(figsize=(8, 4.8))
texts, boot, est = sorted({r["text"] for r in rows}), {k: [] for k in KINDS}, {}
data = {k: with_zero(rows, k) for k in KINDS}
xy = lambda rs: (np.array([r["level"] for r in rs]), np.array([r["kept"] for r in rs]))
for _ in range(1000):  # bootstrap whole texts: loops of one text are not independent
    pick = rng.choice(texts, len(texts))
    for k in KINDS:
        boot[k].append(ed50(fit(*xy([r for t in pick for r in data[k] if r["text"] == t]))))
grid = np.linspace(0, .5, 101)
lines = ["# Half-life of meaning (ED50)\n", "| noise | ED50 | 95% CI (bootstrap over texts) |", "|---|---|---|"]
for k, (name, color) in KINDS.items():
    x, y = xy(data[k])
    p = fit(x, y)
    est[k] = ed50(p)
    lo, hi = np.nanpercentile(boot[k], [2.5, 97.5])
    ax.plot(grid * 100, 100 / (1 + np.exp(p[0] + p[1] * grid)), color=color, lw=2, label=name)
    for v in sorted(set(x)):
        ax.plot(v * 100, 100 * y[x == v].mean(), "o", ms=8, color=color, mec="white")
    ax.plot([est[k] * 100] * 2, [0, 50], color=color, lw=1.2, ls=":")
    ax.annotate(f"{est[k]:.1%}", (est[k] * 100, 0), xytext=(4, 6), textcoords="offset points")
    lines.append(f"| {name} | {est[k]:.1%} | {lo:.1%} to {hi:.1%} |")
d = np.array(boot["char"]) - np.array(boot["word"])
lo, hi = np.nanpercentile(d, [2.5, 97.5])
lines.append(f"\nDifference (letter - word): {est['char'] - est['word']:+.1%}, 95% CI {lo:+.1%} to {hi:+.1%}.")
lines.append("Meaning kept = the Sonnet judge's `meaning_preserved`. Points in the chart are observed shares, curves are the logistic fit.")
ref = list(refusals().values())
lines += ["", f"## Sensitivity: the {len(ref)} blocked loops counted as 'meaning lost'\n", "| noise | ED50 |", "|---|---|"]
for k, (name, _) in KINDS.items():
    lines.append(f"| {name} | {ed50(fit(*xy(with_zero(rows + ref, k)))):.1%} |")
ax.axhline(50, color="#c2c2c2", lw=1)
ax.set(xlabel="noise level (%)", ylabel="loops that keep the meaning (%)", ylim=(0, 104))
ax.set_title("Half-life of meaning: noise that breaks half of the translations")
ax.legend(loc="upper right")
save(fig, "halflife.png")
(RES / "halflife.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
