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

pub fn export(net: &Fast, tables: &EquityTables, out: &Path) {
    let mut audit = BufWriter::new(std::fs::File::create_new(out.join("traversals.csv")).unwrap());
    writeln!(audit, "split,arm,start,nodes,rows").unwrap();
    for (split, seed) in [("train", 20261213049404), ("test", 20261213049405)] {
        for arm in ["original", "wide6", "fixed", "band"] {
            if split == "test" && arm == "original" {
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
                    .map(|i| samples(net, tables, arm, seed, i))
                    .collect::<Vec<_>>();
                for (nodes, bytes) in chunk {
                    file.write_all(&bytes).unwrap();
                    let count = bytes.len() / (8 + deep_cfr::record_bytes());
                    writeln!(audit, "{split},{arm},{start},{nodes},{count}").unwrap();
                    total += nodes;
                    start += 1;
                    if (split == "train" && total >= 1600000) || (split == "test" && start == 2048)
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
