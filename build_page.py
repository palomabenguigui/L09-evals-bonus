# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy", "matplotlib"]
# ///
"""docs/index.html: every run, playable in the browser (GitHub Pages)."""
import json
import shutil

from common import RES, ROOT, loops, refusals
from llm import first_json

CHAIN = {"en": ["fr", "he"], "he": ["en", "fr"]}
recs = {}
for line in open(ROOT / "runs/log.jsonl", encoding="utf-8"):
    r = json.loads(line)
    if "error" not in r:
        recs[r["id"]] = r
data = {}
for x in loops():
    r = recs[x["id"]]
    data[x["id"]] = {"o": r["original"], "n": r["noisy"], "a": r["step1"], "b": r["step2"],
                     "f": r["step3"], "k": x["kept"], "j": int(x["judge_score"]), "s": x["cosine_sim"],
                     "h": x["hebrew_ok"], "c": CHAIN[x["lang"]],
                     "r": str(first_json(r["judge_reply"]).get("reason", ""))}
for i, x in refusals().items():
    data[i] = {"o": x["original"], "n": x["noisy"], "x": 1}
docs = ROOT / "docs"
docs.mkdir(exist_ok=True)
js = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
(docs / "index.html").write_text((ROOT / "page_template.html").read_text(encoding="utf-8")
                                 .replace("/*DATA*/{}", js), encoding="utf-8")
for f in ("halflife.png", "autopsy.png"):
    shutil.copy(RES / f, docs / f)
print("docs/index.html:", len(data), "runs")
