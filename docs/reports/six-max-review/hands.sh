#!/bin/bash
set -euo pipefail
d=docs/reports/six-max-review
crate=$1/native/hu20-trainer
cp "$d/hands.rs" "$crate/examples/hands.rs"
cargo build --manifest-path "$crate/Cargo.toml" --locked --release --example hands
export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PYTHONPATH=. python "$d/hands.py" "$@"
