# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib"]
# ///
"""Sweep the cosine threshold against the human labels; choose the lowest 3*FP + FN."""
from common import AQUA, BLUE, ORANGE, RES, confusion, labels, loops, plt, save

cos = {r["id"]: r["cosine_sim"] for r in loops()}
lab = labels()
ids = sorted(lab)
truth = [lab[i] for i in ids]
T = [t / 100 for t in range(60, 96)]
C = [confusion([cos[i] >= t for i in ids], truth) for t in T]
cost = [3 * c["fp"] + c["fn"] for c in C]
best = max(i for i, v in enumerate(cost) if v == min(cost))  # tie: highest threshold
fig, ax = plt.subplots(figsize=(8.5, 4.6))
ax.step(T, [c["fp"] for c in C], where="mid", color=ORANGE, lw=2, label="FP: accepts a broken text")
ax.step(T, [c["fn"] for c in C], where="mid", color=BLUE, lw=2, label="FN: rejects a good text")
ax.step(T, cost, where="mid", color=AQUA, lw=2, ls="--", label="cost = 3·FP + FN")
ax.axvline(T[best], color="#666666", lw=1)
ax.annotate(f"chosen {T[best]:.2f}", (T[best], ax.get_ylim()[1]), xytext=(5, -12), textcoords="offset points")
ax.set(xlabel="cosine threshold", ylabel=f"texts (out of {len(ids)})", ylim=(0, None))
ax.set_title("Which cosine threshold agrees best with a human?")
ax.legend(loc="upper center", bbox_to_anchor=(.5, -.16), ncol=3)
save(fig, "threshold.png")
L = [f"# Cosine threshold vs {len(ids)} human labels ({sum(truth)} kept, {len(ids) - sum(truth)} lost)\n",
     "| threshold | TP | FP | FN | TN | cost 3·FP+FN |", "|---|---|---|---|---|---|"]
for t, c, v in zip(T, C, cost):
    if round(t * 100) % 5 == 0 or t == T[best]:
        b = "**" if t == T[best] else ""
        L.append(f"| {b}{t:.2f}{b} | {c['tp']} | {c['fp']} | {c['fn']} | {c['tn']} | {v} |")
L.append(f"\n**Chosen: {T[best]:.2f}** (rule fixed before the data, see PREREGISTRATION.md). "
         f"Same minimum cost at: {', '.join(f'{t:.2f}' for t, v in zip(T, cost) if v == min(cost))}.")
hit = 0  # leave-one-out: choose the threshold without the text it is tested on
for n in range(len(ids)):
    rest = [i for i in range(len(ids)) if i != n]
    cs = [confusion([cos[ids[i]] >= t for i in rest], [truth[i] for i in rest]) for t in T]
    v = [3 * c["fp"] + c["fn"] for c in cs]
    hit += (cos[ids[n]] >= T[max(i for i, x in enumerate(v) if x == min(v))]) == truth[n]
c = C[best]
L.append(f"\nAccuracy at {T[best]:.2f}: {(c['tp'] + c['tn']) / len(ids):.1%} on the same 40 texts used to choose it; "
         f"{hit / len(ids):.1%} with leave-one-out, which is the fairer figure.")
for name, lb in (("human_b's labels", labels("-b")), ("only the texts where both people agree",
                 {i: lab[i] for i in ids if lab[i] == labels("-b")[i]})):
    k = sorted(lb)
    cs = [confusion([cos[i] >= t for i in k], [lb[i] for i in k]) for t in T]
    v = [3 * c["fp"] + c["fn"] for c in cs]
    b = max(i for i, x in enumerate(v) if x == min(v))
    at = cs[best]
    L.append(f"\nSensitivity, {name} (n={len(k)}): the same rule gives {T[b]:.2f}; at {T[best]:.2f} there are "
             f"{at['fp']} FP and {at['fn']} FN, accuracy {(at['tp'] + at['tn']) / len(k):.1%}.")
(RES / "threshold.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
