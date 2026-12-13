#!/bin/bash
# Run from the repository root with a fresh directory, original network folder and K50 folder.
set -euo pipefail
out=$1
nets=$2
tables=$3
mkdir "$out"
out=$(cd "$out" && pwd)
probe=docs/reports/six-max-review
mkdir "$out/native"
tar --exclude=target -C native -cf - hu20-buckets hu20-trainer | tar -xf - -C "$out/native"
crate=$out/native/hu20-trainer
cp "$probe/review.rs" "$crate/examples/review.rs"
mkdir "$crate/examples/review"
cp "$probe/transfer.rs" "$crate/examples/review/transfer.rs"
# Access the private traversal only in this throwaway build. The production API stays unchanged.
cat >> "$crate/src/deep_cfr.rs" <<'RS'

impl Traversal<'_> {
    pub fn review_deal(&mut self, mut hand: Hand, seat: usize, mut rng: rand::rngs::StdRng) -> Result<f64,String> {
        self.counts.traversals += 1;
        let v = self.visit(&mut hand, seat, Explored {total:0, street:0, in_street:0}, &mut rng)?;
        self.counts.max_nodes = self.counts.nodes;
        Ok(v)
    }
}
RS
export RAYON_NUM_THREADS=6
cargo build --manifest-path "$crate/Cargo.toml" --locked --release --example review
for test in roots policies trees; do
    "$crate/target/release/examples/review" "$test" "$nets" "$tables" > "$out/$test.csv"
done
