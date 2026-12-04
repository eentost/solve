#!/usr/bin/env bash
set -euo pipefail
[[ $# == 3 ]] || { echo "usage: $0 A2_DIR GRATGEN OUTPUT_LOG" >&2; exit 2; }
root=$(realpath "$1")
checker=$(realpath "$2")
out=$(realpath -m "$3")
cd "$root"
sha256sum -c <<'SUMS'
a22147579a7ced01a03475b6b0641fd04d0f9ca077ae1f7dab2037cd11eb482a  cnf/a2.6.check.cnf
5b5732445047aa017230f1ee1472889c36c9f17169bb33ba03cc1ad884484bed  out/a2.6.proof
SUMS
"$checker" cnf/a2.6.check.cnf out/a2.6.proof -j 4 --no-progress-bar > "$out" 2>&1
grep -Fx 's VERIFIED' "$out"
