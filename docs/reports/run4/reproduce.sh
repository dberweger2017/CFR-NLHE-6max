#!/bin/bash
# New output directory, K50 tables, historical networks.
set -euo pipefail
export PYTHONPATH=. OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=6
d=docs/reports/run4
mkdir "$1"
bash "$d/../six-max-review/pilot/build.sh" "$1/build"
bash "$d/arena.sh" "$1/build"
bash "$d/train.sh" "$1" "$2" > "$1/train.log" 2>&1
bash "$d/evaluate.sh" "$1" "$2" "$3" > "$1/evaluate.log" 2>&1
python "$d/report.py" "$1"
python "$d/verify.py" "$1"
for f in "$1"/summary/*.csv; do
    cmp "$d/$(basename "$f")" "$f"
done
