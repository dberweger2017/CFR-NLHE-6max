#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
mkdir "$1"
tar --exclude=target -C native -cf - hu20-buckets hu20-trainer | tar -xf - -C "$1"
crate=$1/hu20-trainer
mkdir "$crate/examples/facing"
sed '1d;s/^fn play(/pub fn play(/;s/^type Pair/pub type Pair/' "$d/../six-max-review/pilot/arena494.rs" > "$crate/examples/facing/parity.rs"
# Reuse #508 through its six primary loaders. Record menu availability
# explicitly since a legal zero-probability action can still be a replacement.
src=$d/../facing-open/facing.rs
test "$(grep -c 'let mut out = BufWriter' "$src")" = 1
sed '/let mut out = BufWriter/,$d; /let draw = rs\[hero\].gen();/a\
            write!(out, ",{}", features::legal_mask(&view)).unwrap();
' "$src" > "$crate/examples/minimum.rs"
echo 'include!("facing/finish.rs");' >> "$crate/examples/minimum.rs"
echo '}' >> "$crate/examples/minimum.rs"
cp "$d/finish.rs" "$crate/examples/facing/finish.rs"
cargo build --manifest-path "$crate/Cargo.toml" --example minimum --release --locked
