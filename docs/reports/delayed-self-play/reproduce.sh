#!/bin/bash
# Pilot, #498, #500, #502 main, #504, K50, historical networks, new output path.
set -euo pipefail
export PYTHONPATH=. OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=6
d=docs/reports/delayed-self-play
mkdir "$8"
bash "$d/inputs.sh" "$1" "$2" "$3" "$4" "$5" > "$8/inputs.log"
bash "$d/../multi-update-forks/build.sh" "$8/build"
bash "$d/arena.sh" "$8/build"
python "$d/delay.py" "$8/build/hu20-trainer/target/release/examples" "$6" "$1" "$5" "$8/data" full
bash "$d/evaluate.sh" "$8" "$6" "$7" "$5"
for f in "$8"/summary/*.csv; do
    cmp "$d/$(basename "$f")" "$f"
done
