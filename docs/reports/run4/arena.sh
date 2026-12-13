#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
crate=$1/hu20-trainer
examples=$crate/examples
src=$d/../six-max-review/pilot/arena494.rs
mkdir "$examples/run4"
sed '1d;s/^fn play(/pub fn play(/;s/^type Pair/pub type Pair/' "$src" > "$examples/run4/parity.rs"
patch -s -o "$examples/run4.rs" "$src" < "$d/arena.patch"
cargo build --manifest-path "$crate/Cargo.toml" --example run4 --release --locked
