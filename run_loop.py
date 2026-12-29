# /// script
# requires-python = ">=3.12"
# dependencies = ["sentence-transformers", "rapidfuzz"]
# ///
"""198 loops: noise -> 3 blind translators -> judge. Resumes where it stopped."""
import argparse
import csv
import json
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import judge_tools as jt
import noise
from llm import AuthError, call, first_json

ROOT = Path(__file__).resolve().parent
SEEDS = (42, 43, 44)
CONDS = [("none", 0.0)] + [(k, n / 10) for k in ("char", "word") for n in range(1, 6)]
# translator prompt used at each step; the Hebrew text runs the same ring, rotated
CHAINS = {"en": ("fr", "he", "en"), "he": ("en", "fr", "he")}
CHECKS = ["meaning_preserved", "names_ok", "numbers_ok", "negation_ok", "invented"]
COS = ["cos_noisy", "cos_step1", "cos_step2"]
FIELDS = ["id", "text", "lang", "noise", "level", "seed", "cosine_sim", "levenshtein_sim",
          "judge_score", *CHECKS, "hebrew_ok", *COS, "input_tokens", "output_tokens",
          "cost_usd", "seconds"]
LOCK, EMB = threading.Lock(), threading.Lock()


def lang_of(text: str) -> str:
    return "he" if noise.is_hebrew(next(c for c in text if c.isalpha())) else "en"


def hebrew_ok(text: str) -> bool:
    """True if >= 80% of the letters are in the Hebrew Unicode block."""
    letters = [c for c in text if c.isalpha()]
    return bool(letters) and sum("\u0590" <= c <= "\u05ff" for c in letters) >= 0.8 * len(letters)


def judge_input(orig: str, final: str, cos: float, lev: float) -> str:
    return (f"ORIGINAL:\n{orig}\n\nFINAL:\n{final}\n\n"
            f"levenshtein_sim: {lev}\ncosine_sim: {cos}")


def verdict(reply: str) -> dict:
    j = first_json(reply)
    if not j or "score" not in j or any(k not in j for k in CHECKS):
        raise ValueError("no complete JSON verdict in judge reply")
    return j


def refused(path) -> set:
    """Ids blocked by a safety filter: missing data, not errors to try again."""
    if not path.exists():
        return set()
    rs = [json.loads(x) for x in open(path, encoding="utf-8")]
    return {r["id"] for r in rs if "can't help with this" in r.get("error", "")}


def log_call(f, lid, step, role, r):
    with LOCK:
        f.write(json.dumps({"id": lid, "step": step, "role": role, "model": r["model"],
                            "in": r["in"], "out": r["out"], "cost": r["cost"],
                            "seconds": r["seconds"]}) + "\n")
        f.flush()


def do_loop(job, prompts, files):
    lid, tname, orig, kind, level, seed = job
    log_f, calls_f, csv_f = files
    lang = lang_of(orig)
    rec, steps, t0 = {"id": lid, "lang": lang, "original": orig}, [], time.time()
    try:
        fn = {"char": noise.char_noise, "word": noise.word_noise}.get(kind)
        cur = rec["noisy"] = fn(orig, level, seed) if fn else orig
        chain = CHAINS[lang]
        for n, to in enumerate(chain, 1):
            r = call("haiku", prompts[to], cur)
            steps.append(r)
            log_call(calls_f, lid, f"step{n}-{to}", "product", r)
            cur = rec[f"step{n}"] = r["text"]
        he_text = rec[f"step{chain.index('he') + 1}"]
        with EMB:  # one shared model; always compare with the CLEAN original
            t1 = time.time()
            c = [jt.cosine_sim(orig, rec[k]) for k in ("noisy", "step1", "step2", "step3")]
        log_call(calls_f, lid, "embeddings", "test", {"model": "MiniLM (local)", "in": 0,
                 "out": 0, "cost": 0.0, "seconds": round(time.time() - t1, 2)})
        lev = jt.levenshtein_sim(orig, cur)
        r = call("sonnet", prompts["judge"], judge_input(orig, cur, c[3], lev))
        steps.append(r)
        log_call(calls_f, lid, "judge", "test", r)
        rec["judge_reply"] = r["text"]
        j = verdict(r["text"])
        row = {"id": lid, "text": tname, "lang": lang, "noise": kind, "level": level,
               "seed": seed, "cosine_sim": c[3], "levenshtein_sim": lev,
               "judge_score": j["score"], **{k: j[k] for k in CHECKS},
               "hebrew_ok": hebrew_ok(he_text), **dict(zip(COS, c)),
               "input_tokens": sum(s["in"] for s in steps),
               "output_tokens": sum(s["out"] for s in steps),
               "cost_usd": sum(s["cost"] for s in steps),
               "seconds": round(time.time() - t0, 1)}
    except AuthError as e:
        sys.exit(f"Claude Code is not signed in: {e}")
    except Exception as e:  # recorded, never invented; not in the CSV, so a rerun retries
        rec["error"], row = f"{type(e).__name__}: {e}", None
    with LOCK:
        log_f.write(json.dumps(rec, ensure_ascii=False) + "\n"); log_f.flush()
        if row:
            csv.DictWriter(csv_f, FIELDS).writerow(row); csv_f.flush()
        print("ERROR" if not row else "OK   ", lid, rec.get("error", "") if not row else
              f"judge={row['judge_score']} cos={row['cosine_sim']:.2f} hebrew_ok={row['hebrew_ok']}",
              flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--texts", nargs="*", help="only these, e.g. t1")
    a = ap.parse_args()
    prompts = {k: (ROOT / "prompts" / f).read_text(encoding="utf-8") for k, f in
               [("judge", "judge.md")] + [(x, f"translator-{x}.md") for x in ("fr", "he", "en")]}
    jobs = []
    for f in sorted((ROOT / "texts").glob("t*.txt")):
        if a.texts and f.stem not in a.texts:
            continue
        txt = f.read_text(encoding="utf-8").strip()
        jt.warn_if_long(txt, f.name)
        jobs += [(f"{f.stem}-{k}-{lv}-s{s}", f.stem, txt, k, lv, s) for k, lv in CONDS for s in SEEDS]
    out = ROOT / "results" / "loops.csv"
    if not out.exists():
        with open(out, "w", encoding="utf-8", newline="") as f:
            csv.DictWriter(f, FIELDS).writeheader()
    for attempt in range(3):  # loops that failed get two more passes
        with open(out, encoding="utf-8", newline="") as f:
            done = {r["id"] for r in csv.DictReader(f)} | refused(ROOT / "runs/log.jsonl")
        todo = [j for j in jobs if j[0] not in done]
        print(f"pass {attempt + 1}: {len(todo)} loop(s) to run, {len(jobs) - len(todo)} done", flush=True)
        if not todo:
            return
        with open(ROOT / "runs/log.jsonl", "a", encoding="utf-8") as lf, \
             open(ROOT / "runs/calls.jsonl", "a", encoding="utf-8") as kf, \
             open(out, "a", encoding="utf-8", newline="") as cf, ThreadPoolExecutor(4) as ex:
            list(ex.map(lambda j: do_loop(j, prompts, (lf, kf, cf)), todo))


if __name__ == "__main__":
    main()
