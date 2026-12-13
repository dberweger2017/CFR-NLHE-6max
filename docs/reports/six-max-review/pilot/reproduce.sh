#!/bin/bash
# Invoke from repository root with a new output directory, network and K50 paths.
set -euo pipefail
out=$1
nets=$2
tables=$3
d=docs/reports/six-max-review/pilot
export PYTHONPATH=. OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=6
mkdir "$out"
bash "$d/build.sh" "$out/build"
bin=$out/build/hu20-trainer/target/release/examples
for i in a b; do
    python "$d/train.py" "$bin/pilot" "$tables" "$out/smoke$i" smoke
done
diff -qr "$out/smokea" "$out/smokeb"
python "$d/train.py" "$bin/pilot" "$tables" "$out/train" full > "$out/train.log" 2>&1
python "$d/evaluate.py" "$bin/arena494" "$tables" "$nets" "$out"
python "$d/report.py" "$out"
python "$d/audit.py" "$out"
python "$d/opening.py" "$out"
for file in "$out"/report/*.csv; do
    cmp "$d/$(basename "$file")" "$file"
done
python "$d/verify.py" "$out"
