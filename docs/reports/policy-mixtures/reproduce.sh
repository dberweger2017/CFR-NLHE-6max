#!/bin/bash
# From the repository root, with the pilot directory, K50, opponents and new output path.
set -euo pipefail
export RAYON_NUM_THREADS=6 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
d=docs/reports/policy-mixtures
mkdir "$4"
bash "$d/build.sh" "$4/build"
python "$d/run.py" "$4/build/hu20-trainer/target/release/examples/mixtures" "$1" "$2" "$3" "$4/data"
python "$d/analyze.py" "$4/data"
python "$d/verify.py" "$4/data"
bash "$d/probe.sh" "$4/build/hu20-trainer/target/release/examples/mixtures" "$2" "$3" "$1/train" "$4"
python "$d/mechanism.py" "$4"
for f in "$4"/data/summary/*.csv; do
    cmp "$d/$(basename "$f")" "$f"
done
