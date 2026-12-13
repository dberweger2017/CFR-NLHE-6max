//! Optional module of the private review example. Each file retains only
//! training labels and the acting seat's existing encoded observation.
use super::{deal, deep_cfr, EquityTables, Fast, Path, Traversal, BOUND, T};
use rayon::prelude::*;
use std::io::{BufWriter, Write};

fn samples(net: &Fast, tables: &EquityTables, arm: &str, seed: u64, i: u64) -> (u64, Vec<u8>) {
    let (h, p, r) = deal(seed, i, arm);
    let mut tr = Traversal::bounded(net, tables, T, BOUND);
    assert!(tr.review_deal(h, p, r).unwrap().is_finite());
    let c = tr.counts;
    assert_eq!(c.nodes, c.terminals + c.advantage + c.strategy + c.sampled);
    assert_eq!(
        tr.out.len(),
        (c.advantage + c.strategy) as usize * deep_cfr::record_bytes()
    );
    let mut bytes = Vec::new();
    for row in tr.out.chunks_exact(deep_cfr::record_bytes()) {
        if row[0] == deep_cfr::ADVANTAGE {
            bytes.extend_from_slice(&i.to_le_bytes());
            bytes.extend_from_slice(row);
        }
    }
    assert_eq!(
        bytes.len(),
        (8 + deep_cfr::record_bytes()) * c.advantage as usize
    );
    (c.nodes, bytes)
}

pub fn export(net: &Fast, tables: &EquityTables, out: &Path, bank: Option<u64>) {
    let mut audit = BufWriter::new(std::fs::File::create_new(out.join("traversals.csv")).unwrap());
    writeln!(audit, "split,arm,start,nodes,rows").unwrap();
    let train_seed = bank.unwrap_or(20261213049404);
    for (split, seed) in [("train", train_seed), ("test", train_seed + 1)] {
        for arm in ["original", "wide6", "fixed", "band"] {
            let probe = bank.is_some() && split == "test";
            if split == "test" && (arm == "original" || (probe && arm != "fixed")) {
                continue;
            }
            let mut file = BufWriter::new(
                std::fs::File::create_new(out.join(format!("{split}-{arm}.bin"))).unwrap(),
            );
            let (mut start, mut total) = (0u64, 0u64);
            // Discard any parallel results past the first complete crossing.
            'chunks: loop {
                let chunk = (start..start + 32)
                    .into_par_iter()
                    .map(|i| {
                        if probe {
                            reached(net, tables, seed, i)
                        } else {
                            samples(net, tables, arm, seed, i)
                        }
                    })
                    .collect::<Vec<_>>();
                for (nodes, bytes) in chunk {
                    file.write_all(&bytes).unwrap();
                    let count = bytes.len() / (8 + deep_cfr::record_bytes());
                    writeln!(audit, "{split},{arm},{start},{nodes},{count}").unwrap();
                    total += nodes;
                    start += 1;
                    if (split == "train" && total >= 1600000)
                        || (split == "test" && start == if probe { 8192 } else { 2048 })
                    {
                        break 'chunks;
                    }
                }
            }
            file.flush().unwrap();
            eprintln!("{split} {arm} {start} starts {total} nodes");
        }
    }
    audit.flush().unwrap();
}
// Sample the actual path once. Each probe consumes a separate random stream
// and explores a clone, leaving the sampled hand and its RNG untouched.
fn reached(net: &Fast, tables: &EquityTables, seed: u64, i: u64) -> (u64, Vec<u8>) {
    use super::{features, menu, stream_seed, Scratch, StdRng};
    use rand::{Rng, SeedableRng};
    let (mut h, p, mut rng) = deal(seed, i, "fixed");
    let mut bytes = Vec::new();
    let mut seen = [false; 4];
    let mut nodes = 0;
    let mut scratch = Scratch::default();
    while let Some(actor) = h.actor() {
        let v = h.observe(actor).unwrap();
        let street = v.street as usize;
        let x = features::quantize(&features::encode(&v, Some(tables)).unwrap());
        let legal = features::legal_mask(&v);
        if actor == p && !seen[street] {
            seen[street] = true;
            let mut tr = Traversal::bounded(net, tables, T, BOUND);
            let below = StdRng::seed_from_u64(stream_seed(seed, b"review-reach", i, street as u64));
            let value = tr.review_deal(h.clone(), p, below).unwrap();
            let c = tr.counts;
            assert!(value.is_finite());
            assert_eq!(c.nodes, c.terminals + c.advantage + c.strategy + c.sampled);
            assert_eq!(
                tr.out.len(),
                (c.advantage + c.strategy) as usize * deep_cfr::record_bytes()
            );
            nodes += c.nodes;
            let decision = &tr.out[tr.out.len() - deep_cfr::record_bytes()..];
            assert_eq!(
                &decision[..4],
                &[deep_cfr::ADVANTAGE, 6, street as u8, legal]
            );
            assert_eq!(&decision[32..], x);
            bytes.extend_from_slice(&i.to_le_bytes());
            bytes.extend_from_slice(decision);
        }
        let probs = net.strategy(&x, legal, &mut scratch);
        assert!((probs.iter().sum::<f64>() - 1.).abs() < 1e-6);
        let draw = rng.gen::<f64>();
        let mut total = 0.;
        let mut selected = None;
        for (label, a) in menu(&v) {
            let q = probs[label as usize];
            if q > 0. {
                selected = Some(a);
                total += q;
                if draw < total {
                    break;
                }
            }
        }
        h.apply_mut(selected.unwrap()).unwrap();
    }
    assert_eq!(h.settlement().unwrap().rewards.iter().sum::<i64>(), 0);
    (nodes, bytes)
}
