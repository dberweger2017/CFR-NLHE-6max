#!/bin/bash
# Use the private diagnostic build from run.sh.
set -euo pipefail
out=$1
crate=$out/native/hu20-trainer
cp docs/reports/six-max-review/allocation.rs "$crate/examples/allocation.rs"
cargo build --manifest-path "$crate/Cargo.toml" --locked --release --example allocation
export RAYON_NUM_THREADS=6
set -C
"$crate/target/release/examples/allocation" "$2/adv1375.npnet" "$3" > "$out/allocation.csv"
