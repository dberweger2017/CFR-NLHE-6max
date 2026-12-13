#!/bin/bash
set -euo pipefail
export PYTHONPATH=. OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=6
d=$(dirname "$0")
bin=$1/build/hu20-trainer/target/release/examples/street
for trial in a b; do
    python "$d/run5.py" "$bin" "$2" "$1/smoke$trial" 20261214514001 smoke
done
diff -qr "$1/smokea" "$1/smokeb"
echo "Smoke matched"
for seed in 20261214514001 20261214514002 20261214514003 20261214514004 20261214514005; do
    python "$d/run5.py" "$bin" "$2" "$1/train" "$seed" full
done
