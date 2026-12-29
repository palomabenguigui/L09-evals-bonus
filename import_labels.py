# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Pasted answers ("c01y c02n ... min=12.3") -> labels/labels.csv, or labels-b.csv with argument b."""
import csv
import re
import sys
from pathlib import Path

D = Path(__file__).resolve().parent / "labels"
SUF = "-b" if "b" in sys.argv[1:] else ""
text = sys.stdin.read()
ans = dict(re.findall(r"(c\d\d)([yn])", text))
key = list(csv.DictReader(open(D / "key.csv", encoding="utf-8")))
missing = [k["card"] for k in key if k["card"] not in ans]
if missing:
    sys.exit(f"missing answers: {missing}")
with open(D / f"labels{SUF}.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["card", "id", "round", "label"])
    w.writerows([k["card"], k["id"], k["round"], ans[k["card"]]] for k in key)
if m := re.search(r"min=([\d.]+)", text):
    (D / f"time{SUF}.txt").write_text(f"{m.group(1)} minutes of labelling\n", encoding="utf-8")
print(f"labels/labels{SUF}.csv:", len(key), "answers")
