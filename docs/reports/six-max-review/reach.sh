#!/bin/bash
# Run F in the same isolated copy as A. Files are created exclusively.
set -euo pipefail
crate=$1/native/hu20-trainer
cargo build --manifest-path "$crate/Cargo.toml" --locked --release --example review
export RAYON_NUM_THREADS=6
for seed in 20261213049411 20261213049413 20261213049415; do
    mkdir "$1/$seed"
    "$crate/target/release/examples/review" transfer "$2" "$3" "$1/$seed" "$seed"
done
