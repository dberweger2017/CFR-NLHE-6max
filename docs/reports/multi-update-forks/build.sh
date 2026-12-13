#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
bash "$d/../six-max-review/pilot/build.sh" "$1"
crate=$1/hu20-trainer
# Use the same native panel with a variable number of model/hash pairs.
sed 's/assert_eq!(a.len(), 38);/assert_eq!(a.len() % 2, 0);/' "$d/../replay-sensitivity/panel.rs" > "$crate/examples/panel.rs"
cargo build --manifest-path "$crate/Cargo.toml" --locked --release --example panel
