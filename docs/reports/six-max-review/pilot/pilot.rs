use hu20_trainer::{
    cards::EquityTables,
    deep_cfr::{self, Bound, Traversal},
    multi_arena::stream_seed,
    multi_stacks::{live_draw, DepthGrid},
    nplayer::{Config, Hand},
    policy_network::PolicyNetwork,
};
use rand::{rngs::StdRng, seq::SliceRandom, Rng, SeedableRng};
use rayon::prelude::*;
use std::path::Path;
const MIX: &[usize] = &[3, 4, 5, 6];
const BOUND: Bound = Bound {
    per_street: 3,
    total: 8,
};
use std::io::{BufWriter, Write};
include!("pilot/start.rs");

fn main() {
    let a: Vec<_> = std::env::args().collect();
    let tables = EquityTables::load(Path::new(&a[1]), false).unwrap();
    let net = PolicyNetwork::load(Path::new(&a[2]), &a[3]).unwrap().fast();
    let seed = a[4].parse().unwrap();
    let t = a[5].parse().unwrap();
    let arm = a[6].as_str();
    let limit: u64 = a[7].parse().unwrap();
    let mut out = BufWriter::new(std::io::stdout().lock());
    let (mut starts, mut nodes, mut advantage, mut strategy) = (0u64, 0, 0, 0);
    loop {
        let batch: Vec<_> = (starts..starts + 32)
            .into_par_iter()
            .map(|i| {
                let (c, mut rng) = start(seed, t, i, arm);
                let mut deck: Vec<u8> = (0..52).collect();
                deck.shuffle(&mut rng);
                let b = rng.gen_range(0..c.players());
                let hero = rng.gen_range(0..c.players());
                let h = Hand::from_deck(c, b, &deck).unwrap();
                let mut tr = Traversal::bounded(&net, &tables, t, BOUND);
                let reward = tr.review_deal(h, hero, rng).unwrap();
                assert!(reward.is_finite());
                if arm == "original" && i < 32 {
                    let mut check = Traversal::bounded(&net, &tables, t, BOUND);
                    assert_eq!(reward, check.run(seed, i, MIX).unwrap());
                    assert_eq!(check.out, tr.out);
                    assert_eq!(check.counts, tr.counts);
                }
                let c = tr.counts;
                assert_eq!(c.nodes, c.terminals + c.advantage + c.strategy + c.sampled);
                assert_eq!(
                    tr.out.len(),
                    (c.advantage + c.strategy) as usize * deep_cfr::record_bytes()
                );
                (c, tr.out)
            })
            .collect();
        for (c, bytes) in batch {
            out.write_all(&bytes).unwrap();
            starts += 1;
            nodes += c.nodes;
            advantage += c.advantage;
            strategy += c.strategy;
            if nodes >= limit {
                out.flush().unwrap();
                eprintln!(
                    "{}",
                    serde_json::json!({"starts":starts,"nodes":nodes,"last":c.nodes,"advantage":advantage,"strategy":strategy})
                );
                return;
            }
        }
    }
}
