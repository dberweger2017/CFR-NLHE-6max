#!/bin/bash
# Pilot, mixture study, paired study, K50 tables, fresh destination.
set -euo pipefail
export PYTHONPATH=. OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=6
d=docs/reports/replay-sensitivity
mkdir "$5"
bash "$d/inputs.sh" "$1" "$2" "$3" >"$5/inputs.log"
bash "$d/build.sh" "$5/build"
python "$d/experiment.py" "$5/build/hu20-trainer/target/release/examples" "$4" "$1" "$2" "$5/data" full
python "$d/analyze.py" "$5" "$2" "$3"
python "$d/verify.py" "$5" "$2"
python "$d/persistence.py" "$5"
for f in "$5"/summary/*.csv; do
    cmp "$d/$(basename "$f")" "$f"
done
