#!/bin/bash
# Existing Run 5 root, K50, historical networks.
set -euo pipefail
export RAYON_NUM_THREADS=6
bin=$1/build/hu20-trainer/target/release/examples/run5
mkdir "$1/arena"
for t in 12 24 48 80 128; do
    n=2048
    policies=6
    if test "$t" = 128; then n=16384; policies=10; fi
    for seed in 20261214514001 20261214514002 20261214514003 20261214514004 20261214514005; do
        test "$(df -kP "$1" | tail -1 | awk '{print $4}')" -ge 41943040
        path=$1/arena/$seed-$t.csv
        "$bin" "$2" "$3" "$1/train" "$seed" "$t" "$n" > "$path"
        test "$(wc -l < "$path")" -eq "$((1+n*12*policies))"
        test "$(du -sk "$1" | awk '{print $1}')" -lt 29296875
        echo "$SECONDS seconds, $seed update $t complete"
    done
done
