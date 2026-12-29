# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Draw 40 blind items (5 per cosine octile) + 20 hidden repeats; write labels/label.html."""
import csv
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEED = 2026


def main():
    rows = sorted(csv.DictReader(open(ROOT / "results/loops.csv", encoding="utf-8")),
                  key=lambda r: float(r["cosine_sim"]))
    recs = {}
    for line in open(ROOT / "runs/log.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if "error" not in r:
            recs[r["id"]] = r
    rng, n, picked = random.Random(SEED), len(rows), []
    for k in range(8):
        picked += rng.sample([r["id"] for r in rows[k * n // 8:(k + 1) * n // 8]], 5)
    rng.shuffle(picked)
    first, rest = picked[:20], picked[20:]
    while True:  # each repeat comes at least 10 cards after its first showing
        tail = rest + first
        rng.shuffle(tail)
        seq = first + tail
        if all(20 + tail.index(x) - first.index(x) >= 10 for x in first):
            break
    out = ROOT / "labels"
    out.mkdir(exist_ok=True)
    if (out / "key.csv").exists():
        raise SystemExit("labels/key.csv already exists: not drawing again")
    seen, items = set(), []
    with open(out / "key.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["card", "id", "round"])
        for i, x in enumerate(seq, 1):
            w.writerow([f"c{i:02d}", x, 2 if x in seen else 1])
            seen.add(x)
            items.append({"c": f"c{i:02d}", "o": recs[x]["original"], "f": recs[x]["step3"]})
    page = (ROOT / "labels_template.html").read_text(encoding="utf-8")
    data = json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")
    (out / "label.html").write_text(page.replace("/*ITEMS*/[]", data), encoding="utf-8")
    print("labels/label.html ready:", len(items), "cards")


if __name__ == "__main__":
    main()
