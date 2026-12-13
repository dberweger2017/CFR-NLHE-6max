#!/bin/bash
# New output root, pilot, #504 root, K50, opponent networks, full or repeat.
set -euo pipefail
export RAYON_NUM_THREADS=6
case "$6" in full|repeat) ;; *) exit 2 ;; esac
mkdir "$1/arena"
for seed in 20261213049501 20261213049502 20261213049503; do
    test "$(df -kP "$1" | tail -1 | awk '{print $4}')" -ge 41943040
    dest=$1/arena/$seed.csv
    "$1/build/hu20-trainer/target/release/examples/minimum" "$4" "$5" "$3/data" "$seed" "$dest" "$2/train"
    test "$(wc -l < "$dest")" -eq 393216
    test "$(du -sk "$1" | awk '{print $1}')" -lt 12582912
    test "$SECONDS" -lt 86400
    echo "$SECONDS seconds, $seed complete"
    if test "$6" = repeat; then break; fi
done
