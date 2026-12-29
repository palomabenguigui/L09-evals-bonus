#!/bin/zsh
# Whole experiment, unattended. Safe to start again: every step resumes.
cd "${0:A:h}" || exit 1
mkdir -p runs results
exec > >(tee -a runs/terminal.log) 2>&1
echo "=== start $(date '+%Y-%m-%d %H:%M:%S')"
for c in claude uv git python3; do command -v $c >/dev/null || { echo "MISSING: $c"; exit 1; }; done
PY=(uv run --python 3.12)

cost() { python3 -c "
import json
r=[json.loads(l) for l in open('runs/calls.jsonl')]
print(f\"{sum(x['cost'] for x in r):.4f}\")"; }

save() {  # commit, and push if GitHub is reachable
  git add -A && git commit -qm "$1"
  git remote get-url origin >/dev/null 2>&1 && git push -q -u origin main || echo "(not pushed)"
}

if [[ ! -d .git ]]; then
  git init -q -b main
  git add -A && git commit -qm "Hypotheses, texts and code, before any data"
  if command -v gh >/dev/null; then
    gh repo create L09-evals-bonus --public --source . --push || echo "(repo not created)"
  else echo "(gh not installed: repo not created)"; fi
fi

set -e
echo "=== 1/5 metrics selftest";       $PY judge_tools.py --selftest
echo "=== 2/5 pilot: one text";        $PY run_loop.py --texts t1
C=$(cost); echo "Pilot cost so far: \$$C (API-equivalent). Projection for 6 texts: \$$(python3 -c "print(round($C*6,2))")"
python3 -c "import sys; sys.exit($C*6 > 8)" || { echo "STOP: projection above \$8"; exit 1; }
echo "=== 3/5 all texts";              $PY run_loop.py
echo "=== 4/5 second judge (Haiku)";   $PY rejudge.py
echo "=== 5/5 blind labels";           [[ -f labels/key.csv ]] || $PY make_labels.py
echo "Total cost: \$$(cost) (API-equivalent)"
echo "=== DONE $(date '+%Y-%m-%d %H:%M:%S')"
set +e; save "Raw results of 198 loops and the second judge"
