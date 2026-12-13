#!/bin/bash
# Add E to the private build from run.sh. Refuse an existing output folder.
set -euo pipefail
crate=$1/native/hu20-trainer
mkdir "$1/transfer"
cargo build --manifest-path "$crate/Cargo.toml" --locked --release --example review
export RAYON_NUM_THREADS=6
"$crate/target/release/examples/review" transfer "$2" "$3" "$1/transfer"
