#!/bin/bash
set -euo pipefail
export RAYON_NUM_THREADS=6 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
d=docs/reports/advantage-values
mkdir "$5"
bash "$d/inputs.sh" "$1" "$2" >"$5/inputs.log"
bash "$d/build.sh" "$5/build"
python "$d/run.py" "$5/build/hu20-trainer/target/release/examples/values" "$3" "$4" "$1" "$5/returns"
python "$d/analyze.py" "$5" "$1" "$2"
python "$d/verify.py" "$5" "$1" "$2"
python "$d/replay.py" "$5/build/hu20-trainer/target/release/examples/rescore" "$5" "$1" "$2"
for f in "$5"/summary/*.csv; do
    cmp "$d/$(basename "$f")" "$f"
done
