#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
mkdir "$1/arena"
for seed in 20261213049501 20261213049502 20261213049503; do
    "$1/build/hu20-trainer/target/release/examples/arena" "$2" "$3" "$4/data" "$seed" "$1/arena/$seed.csv" "$1/data"
done
python "$d/measure.py" "$1" "$4"
python "$d/verify.py" "$1" "$4"
