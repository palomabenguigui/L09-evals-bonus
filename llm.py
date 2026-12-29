"""One `claude -p` call: fresh process, no tools, empty cwd, JSON output."""
import json
import re
import shutil
import subprocess
import tempfile
import time

CLAUDE = shutil.which("claude") or "claude"
LIMIT = re.compile(r"(hit|reach|exceed|usage|rate|session|weekly)[^.\n]{0,40}limit|limit[^.\n]{0,20}(reach|reset)", re.I)
AUTH = re.compile(r"authenticat|not signed in|isn't signed in|/login|invalid api key", re.I)
WAIT_S, MAX_WAITS = 300, 150   # plan limit: sleep and continue (up to 12.5 h)


class AuthError(RuntimeError):
    pass


class Refusal(RuntimeError):
    """The model's safety filter blocked the text. A result: recorded, never retried."""


def first_json(text: str) -> dict | None:
    """First JSON object found in text, or None."""
    dec, i = json.JSONDecoder(), text.find("{")
    while i != -1:
        try:
            return dec.raw_decode(text[i:])[0]
        except ValueError:
            i = text.find("{", i + 1)
    return None


def _once(model: str, system: str, text: str) -> dict:
    cmd = [CLAUDE, "-p", "--model", model, "--system-prompt", system,
           "--output-format", "json", "--safe-mode", "--tools", "",
           "--no-session-persistence"]
    t0 = time.time()
    with tempfile.TemporaryDirectory() as empty:  # nothing to leak
        r = subprocess.run(cmd, input=text, capture_output=True, text=True,
                           cwd=empty, timeout=300, encoding="utf-8")
    out = first_json(r.stdout) or {}
    if r.returncode != 0 or out.get("is_error") or "result" not in out:
        msg = str(out.get("result") or r.stderr or r.stdout).strip()[:300]
        if AUTH.search(msg):
            raise AuthError(msg)
        if "can't help with this" in msg or "legal/aup" in msg:
            raise Refusal(msg.replace("\n", " "))
        raise RuntimeError(f"claude error: {msg}")
    u = out.get("usage", {})
    return {"text": out["result"].strip(), "model": model,
            "in": sum(u.get(k, 0) for k in ("input_tokens",
                      "cache_creation_input_tokens", "cache_read_input_tokens")),
            "out": u.get("output_tokens", 0),
            "cost": out.get("total_cost_usd", 0.0),
            "seconds": round(time.time() - t0, 2)}


def call(model: str, system: str, text: str) -> dict:
    """Run; wait out plan limits; on another failure retry once, then raise."""
    waits, retried = 0, False
    while True:
        try:
            return _once(model, system, text)
        except (AuthError, Refusal):
            raise
        except Exception as e:
            if LIMIT.search(str(e)) and waits < MAX_WAITS:
                waits += 1
                print(f"  plan limit, waiting {WAIT_S // 60} min ({e})", flush=True)
                time.sleep(WAIT_S)
            elif not retried:
                retried = True
                time.sleep(3)
            else:
                raise
