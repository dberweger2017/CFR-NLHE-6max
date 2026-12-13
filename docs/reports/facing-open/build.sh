#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
mkdir "$1"
tar --exclude=target -C native -cf - hu20-buckets hu20-trainer | tar -xf - -C "$1"
crate=$1/hu20-trainer
mkdir "$crate/examples/facing"
sed '1d;s/^fn play(/pub fn play(/;s/^type Pair/pub type Pair/' "$d/../six-max-review/pilot/arena494.rs" > "$crate/examples/facing/parity.rs"
cp "$d/facing.rs" "$crate/examples/"
cargo build --manifest-path "$crate/Cargo.toml" --example facing --release --locked
