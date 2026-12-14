#!/bin/bash
# New destination, K50 tables, historical networks.
set -euo pipefail
export PYTHONPATH=. OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=6
d=docs/reports/run5
mkdir "$1"
bash "$d/build.sh" "$1/build"
HU20_K50_TABLES="$2" cargo test --manifest-path "$1/build/hu20-trainer/Cargo.toml" --release --locked --lib deep_cfr::tests
python "$d/check_fit.py"
bash "$d/arena.sh" "$1/build"
bash "$d/train.sh" "$1" "$2" > "$1/train.log" 2>&1
bash "$d/evaluate.sh" "$1" "$2" "$3" > "$1/evaluate.log" 2>&1
python "$d/analyze.py" "$1"
for f in "$1"/summary/*.csv; do
    cmp "$d/$(basename "$f")" "$f"
done
