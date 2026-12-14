#!/bin/bash
set -euo pipefail
d=$(dirname "$0")
bash "$d/../six-max-review/pilot/build.sh" "$1"
crate=$1/hu20-trainer
# Use the pilot's exact root/deck streams and accounting in both arms.
sed -e 's/let a: Vec/let mut a: Vec/' -e '/let seed = a\[4\]/i\
    let later = if a.len() == 10 {\
        let post = PolicyNetwork::load(Path::new(\&a[4]), \&a[5]).unwrap().fast();\
        a.drain(4..6);\
        Some(post)\
    } else { assert_eq!(a.len(), 8); None };
' -e '/let mut tr = Traversal::bounded/a\
                if let Some(post) = \&later { tr = tr.with_postflop(post); }
' "$crate/examples/pilot.rs" > "$crate/examples/street.rs"
cargo build --manifest-path "$crate/Cargo.toml" --example street --release --locked
