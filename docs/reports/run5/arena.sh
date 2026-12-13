#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
bash "$d/../run4/arena.sh" "$1"
crate=$1/hu20-trainer
patch -s -o "$crate/examples/run5.rs" "$crate/examples/run4.rs" < "$d/arena.patch"
cargo build --manifest-path "$crate/Cargo.toml" --example run5 --release --locked
