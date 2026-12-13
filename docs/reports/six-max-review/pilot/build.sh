#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
mkdir "$1"
tar --exclude=target -C native -cf - hu20-buckets hu20-trainer | tar -xf - -C "$1"
crate=$1/hu20-trainer
# Use A's exact traversal hook and root sampler in a private build.
sed -n '/^impl Traversal/,/^}/p' "$d/../run.sh" >> "$crate/src/deep_cfr.rs"
mkdir "$crate/examples/pilot"
sed -n '/^fn start(/,/^}/p' "$d/../review.rs" > "$crate/examples/pilot/start.rs"
for example in pilot arena494; do
    if test -f "$d/$example.rs"; then
        cp "$d/$example.rs" "$crate/examples/"
        cargo build --manifest-path "$crate/Cargo.toml" --locked --release --example "$example"
    fi
done
