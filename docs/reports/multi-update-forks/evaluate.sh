#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
mkdir "$1/arena"
for seed in 20261213049501 20261213049502 20261213049503; do
    "$1/build/hu20-trainer/target/release/examples/arena" "$2" "$3" "$1/data" "$seed" "$1/arena/$seed.csv"
done
python "$d/analyze.py" "$1" "$4"
python "$d/verify.py" "$1"
python "$d/check_returns.py" "$1"
