#!/usr/bin/env bash
# Run from any directory: replay_a2.sh EXTRACTED_ARCHIVE DRAT_TRIM OUTPUT_DIR [case...]
set -euo pipefail
src=$(realpath "$1")
checker=$(realpath "$2")
out=$(realpath -m "$3")
script=$(dirname "$(realpath "$0")")/audit_a2.py
shift 3
if (($# == 0)); then mapfile -t cases < <(seq 1 66); else cases=("$@"); fi
mkdir -p "$out"
for n in "${cases[@]}"; do
    [[ "$n" =~ ^([1-9]|[1-5][0-9]|6[0-6])$ ]]
    (
        cd "$src"
        sha256sum "cnf/a2.$n.check.cnf" "out/a2.$n.proof"
    ) > "$out/$n.sha256"
    "$checker" "$src/cnf/a2.$n.check.cnf" "$src/out/a2.$n.proof" > "$out/$n.drat.log" 2>&1
    tr -d '\r' < "$out/$n.drat.log" | grep -Fx 's VERIFIED'
    python3 "$script" "$src" "$n" | tee "$out/$n.audit.tsv"
done
