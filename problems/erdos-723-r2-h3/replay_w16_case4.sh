#!/usr/bin/env bash
# Usage: replay_w16_case4.sh EXTRACTED_CASE4_DIMACS CADICAL CAKE_LPR OUTPUT_DIR
set -euo pipefail
cnf=$(realpath "$1")
cadical=$(realpath "$2")
cake=$(realpath "$3")
out=$(realpath -m "$4")
mkdir -p "$out"
test "$(sha256sum "$cnf" | cut -d ' ' -f 1)" = 302bff9dc96c68be29a2ad10bff3518274cc9376e56c33bd3adc6a9e7f389d7c
rc=0
"$cadical" --lrat "$cnf" "$out/case4.lrat" > "$out/solve.log" 2>&1 || rc=$?
test "$rc" -eq 20
grep -Fx 's UNSATISFIABLE' "$out/solve.log"
sha256sum "$out/case4.lrat" > "$out/proof.sha256"
"$cake" "$cnf" "$out/case4.lrat" --CML_HEAP_SIZE=2048 --CML_STACK_SIZE=2048 > "$out/check.out" 2> "$out/check.err"
test ! -s "$out/check.err"
grep -Fx 's VERIFIED UNSAT' "$out/check.out"
