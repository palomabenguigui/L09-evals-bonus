# /// script
# requires-python = ">=3.12"
# dependencies = ["sentence-transformers", "rapidfuzz"]
# ///
"""A/B test 2, data: Haiku judges the same final texts Sonnet judged. One change only."""
import csv
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from run_loop import CHECKS, ROOT, judge_input, log_call, refused, verdict
from llm import AuthError, Refusal, call

FIELDS = ["id", "judge_score", *CHECKS]
OUT = ROOT / "results" / "judge-haiku.csv"
PROMPT = (ROOT / "prompts" / "judge.md").read_text(encoding="utf-8")


def one(row, rec, files):
    cf, kf, lf = files
    try:
        r = call("haiku", PROMPT, judge_input(rec["original"], rec["step3"],
                 float(row["cosine_sim"]), float(row["levenshtein_sim"])))
        log_call(kf, row["id"], "judge-haiku", "test", r)
        j = verdict(r["text"])
        csv.DictWriter(cf, FIELDS).writerow(
            {"id": row["id"], "judge_score": j["score"], **{k: j[k] for k in CHECKS}})
        lf.write(json.dumps({"id": row["id"], "judge_reply": r["text"]}, ensure_ascii=False) + "\n")
        cf.flush(); lf.flush()
        print("OK   ", row["id"], j["score"], flush=True)
    except AuthError as e:
        sys.exit(f"Claude Code is not signed in: {e}")
    except Refusal as e:
        lf.write(json.dumps({"id": row["id"], "error": str(e)}, ensure_ascii=False) + "\n"); lf.flush()
        print("REFUSED", row["id"], flush=True)
    except Exception as e:
        print("ERROR", row["id"], e, flush=True)


def main():
    rows = list(csv.DictReader(open(ROOT / "results/loops.csv", encoding="utf-8")))
    recs = {}
    for line in open(ROOT / "runs/log.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if "error" not in r:
            recs[r["id"]] = r
    if not OUT.exists():
        with open(OUT, "w", encoding="utf-8", newline="") as f:
            csv.DictWriter(f, FIELDS).writeheader()
    for _ in range(3):
        done = {r["id"] for r in csv.DictReader(open(OUT, encoding="utf-8"))} | refused(ROOT / "runs/log-judge-haiku.jsonl")
        todo = [r for r in rows if r["id"] not in done]
        print(f"{len(todo)} to judge again, {len(done)} done", flush=True)
        if not todo:
            return
        with open(OUT, "a", encoding="utf-8", newline="") as cf, \
             open(ROOT / "runs/calls.jsonl", "a", encoding="utf-8") as kf, \
             open(ROOT / "runs/log-judge-haiku.jsonl", "a", encoding="utf-8") as lf, \
             ThreadPoolExecutor(4) as ex:
            list(ex.map(lambda r: one(r, recs[r["id"]], (cf, kf, lf)), todo))


if __name__ == "__main__":
    main()
