#!/bin/zsh
# Publish the final state: commit, push, switch on the web page (GitHub Pages).
cd "${0:A:h}" || exit 1
git add -A && git commit -qm "${1:-Blind labels, analysis, README and interactive page}"
git push -u origin main || exit 1
gh api -X POST repos/palomabenguigui/L09-evals-bonus/pages -f 'source[branch]=main' -f 'source[path]=/docs' >/dev/null 2>&1 \
  || echo "(page already on, or switch it on in Settings > Pages)"
echo "DONE: https://github.com/palomabenguigui/L09-evals-bonus"
