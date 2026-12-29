"""Shared loading, statistics and chart style for the analysis scripts."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, MUTED, GRID = "#191919", "#666666", "#e7e7e7"
KINDS = {"char": ("letter noise", BLUE), "word": ("word noise", ORANGE)}
plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 11, "axes.edgecolor": "#c2c2c2",
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": GRID, "axes.axisbelow": True, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK,
                     "axes.titlelocation": "left", "axes.titlesize": 12, "legend.frameon": False,
                     "savefig.dpi": 160, "savefig.bbox": "tight"})


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def loops():
    out = read(RES / "loops.csv")
    for r in out:
        for k in ("level", "cosine_sim", "levenshtein_sim", "judge_score", "cos_noisy",
                  "cos_step1", "cos_step2"):
            r[k] = float(r[k])
        r["kept"] = r["meaning_preserved"] == "True"
        r["hebrew_ok"] = r["hebrew_ok"] == "True"
    return out


def with_zero(rows, kind):
    """Rows of one noise type; the no-noise loops are level 0 of both."""
    return [r for r in rows if r["noise"] in (kind, "none")]


def refusals():
    """Loops blocked by Haiku's safety filter and never completed: id -> dict."""
    done, out = {r["id"] for r in read(RES / "loops.csv")}, {}
    for line in open(ROOT / "runs/log.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if "can't help with this" in r.get("error", "") and r["id"] not in done:
            text, kind, level, seed = r["id"].split("-")
            step = [k for k in ("noisy", "step1", "step2", "step3") if k in r][-1]
            out[r["id"]] = {"id": r["id"], "text": text, "noise": kind, "level": float(level),
                            "seed": seed[1:], "last_ok": step, "kept": False, "noisy": r["noisy"],
                            "original": r["original"]}
    return out


def labels(suffix="", rnd="1"):
    """id -> True/False. suffix "" = human_a, "-b" = human_b; rnd "2" = hidden repeats."""
    return {r["id"]: r["label"] == "y" for r in read(ROOT / f"labels/labels{suffix}.csv") if r["round"] == rnd}


def confusion(pred, truth):
    p, t = np.array(pred, bool), np.array(truth, bool)
    return {"tp": int((p & t).sum()), "fp": int((p & ~t).sum()),
            "fn": int((~p & t).sum()), "tn": int((~p & ~t).sum())}


def kappa(a, b):
    a, b = np.array(a, bool), np.array(b, bool)
    po = (a == b).mean()
    pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return po, ((po - pe) / (1 - pe) if pe < 1 else float("nan"))


def save(fig, name):
    fig.savefig(RES / name)
    plt.close(fig)
    print("wrote results/" + name)
