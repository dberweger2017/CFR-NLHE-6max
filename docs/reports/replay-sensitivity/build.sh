#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
bash "$d/../six-max-review/pilot/build.sh" "$1"
crate=$1/hu20-trainer
cp "$d/panel.rs" "$crate/examples/"
cargo build --manifest-path "$crate/Cargo.toml" --locked --release --example panel
