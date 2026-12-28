#!/bin/sh
# Runs the tests on small graphs; exit code 0 only if all pass. Python 3, standard library only. About 1 minute.
# PYTHON=... selects the interpreter. The proof does not depend on them.
cd "$(dirname "$0")" || exit 1
PY=${PYTHON:-python3}; mkdir -p logs
log=logs/check.log
"$PY" -B src/check.py 8 9 7 > "$log" 2>&1; rc=$?
cat "$log"
if [ $rc -ne 0 ] || ! grep -q "^ALL CHECKS PASSED" "$log"; then echo "FAILED (exit code $rc)"; exit 1; fi
echo "run_all: everything passed"
