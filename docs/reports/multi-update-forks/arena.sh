#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
crate=$1/hu20-trainer
cp "$d/arena.rs" "$crate/examples/"
mkdir "$crate/examples/mixtures"
sed '1d;s/^fn play(/pub fn play(/;s/^type Pair/pub type Pair/' "$d/../six-max-review/pilot/arena494.rs" > "$crate/examples/mixtures/parity.rs"
sed '1d;s/^fn block(/pub fn block(/' "$d/../policy-mixtures/mixtures.rs" > "$crate/examples/previous.rs"
cargo build --manifest-path "$crate/Cargo.toml" --example arena --release --locked
