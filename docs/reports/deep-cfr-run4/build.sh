#!/bin/bash
# Builds run 4's binaries into OUT: the trainer's nplayer_deep_cfr from this checkout, and the
# evaluation (arena.rs) in a private copy of the crate, so production files stay untouched.
# Usage, from the repository root: bash docs/reports/deep-cfr-run4/build.sh OUT
set -euo pipefail
d=$(cd "$(dirname "$0")" && pwd)
out=$1
mkdir -p "$out"
export RUSTFLAGS='-C target-cpu=native'   # byte-identical records (PR484)
cargo build --manifest-path native/hu20-trainer/Cargo.toml --release --locked --example nplayer_deep_cfr
cp native/hu20-trainer/target/release/examples/nplayer_deep_cfr "$out/"
rm -rf "$out/crate" && mkdir "$out/crate"
tar --exclude=target -C native -cf - hu20-buckets hu20-trainer | tar -xf - -C "$out/crate"
cp "$d/arena.rs" "$out/crate/hu20-trainer/examples/run4_arena.rs"
cargo build --manifest-path "$out/crate/hu20-trainer/Cargo.toml" --release --locked --example run4_arena
cp "$out/crate/hu20-trainer/target/release/examples/run4_arena" "$out/"
(cd "$out" && sha256sum nplayer_deep_cfr run4_arena 2>/dev/null || shasum -a 256 nplayer_deep_cfr run4_arena) > "$out/binaries.sha256"
