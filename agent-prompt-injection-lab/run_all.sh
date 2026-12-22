#!/usr/bin/env bash
# Runs the attack, then each fix. Needs OPENAI_API_KEY set.
set -uo pipefail
cd "$(dirname "$0")"
for m in attack.run fixes.fix1_least_privilege fixes.fix2_human_approval fixes.fix3_quarantine; do
  echo; echo "================ $m ================"; python -m "$m" || echo "($m exited with an error)"
done
