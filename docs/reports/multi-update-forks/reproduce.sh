#!/bin/bash
# Pilot, #498, #500, #502 main, K50, historical networks, new output path.
set -euo pipefail
export PYTHONPATH=. OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=6
d=docs/reports/multi-update-forks
mkdir "$7"
bash "$d/inputs.sh" "$1" "$2" "$3" "$4" > "$7/inputs.log"
bash "$d/build.sh" "$7/build"
bash "$d/arena.sh" "$7/build"
python "$d/forks.py" "$7/build/hu20-trainer/target/release/examples" "$5" "$1" "$4" "$7/data" full
bash "$d/evaluate.sh" "$7" "$5" "$6" "$2"
for f in "$7"/summary/*.csv; do
    cmp "$d/$(basename "$f")" "$f"
done
