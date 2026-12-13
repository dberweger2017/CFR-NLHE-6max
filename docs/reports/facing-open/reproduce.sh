#!/bin/bash
# #504 root, K50 tables, historical networks, fresh destination.
set -euo pipefail
export RAYON_NUM_THREADS=6 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
d=docs/reports/facing-open
mkdir "$4"
(
    cd "$1"
    echo "9473f9eb0c7d311e98afc464125f18c43d25bdb9185f1444c5af984c0fd14761  complete.sha256" | shasum -a 256 -c -
    shasum -a 256 -c complete.sha256
) > "$4/inputs.log"
bash "$d/build.sh" "$4/build"
mkdir "$4/arena"
for seed in 20261213049501 20261213049502 20261213049503; do
    "$4/build/hu20-trainer/target/release/examples/facing" "$2" "$3" "$1/data" "$seed" "$4/arena/$seed.csv"
done
python "$d/analyze.py" "$4"
python "$d/verify.py" "$4"
for f in "$4"/summary/*.csv; do
    cmp "$d/$(basename "$f")" "$f"
done
