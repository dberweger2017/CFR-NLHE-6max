#!/bin/bash
# Pilot, #504, K50, historical networks, fresh output directory.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
d=docs/reports/minimum-raise
python "$d/check_price.py"
mkdir "$5"
bash "$d/inputs.sh" "$1" "$2" > "$5/inputs.log"
bash "$d/build.sh" "$5/build"
bash "$d/arena.sh" "$5" "$1" "$2" "$3" "$4" full
python "$d/analyze.py" "$5"
python "$d/verify.py" "$5"
for f in "$5"/summary/*.csv; do
    cmp "$d/$(basename "$f")" "$f"
done
