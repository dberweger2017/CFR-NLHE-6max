//! D. Each observation fixes the two cards of the opening seat. No samples
//! from hidden worlds are fed back into a network or used to select test deals.
use hu20_trainer::{
    cards::EquityTables,
    deep_cfr::{self, Bound, Traversal},
    multi_arena::stream_seed,
    nplayer::{Config, Hand},
    policy_features as features,
    policy_network::{Fast, PolicyNetwork},
};
use rand::{rngs::StdRng, seq::SliceRandom, SeedableRng};
use rayon::prelude::*;
use std::path::Path;
const SEED: u64 = 20261213049403;

fn classes() -> Vec<Vec<[u8; 2]>> {
    let mut groups = vec![vec![]; 169];
    for i in 0u8..52 {
        for j in 0..i {
            let (hi, lo) = (i / 4, j / 4);
            let idx = if i % 4 == j % 4 {
                13 * lo + hi
            } else {
                13 * hi + lo
            };
            groups[idx as usize].push([i, j]);
        }
    }
    for (k, g) in groups.iter().enumerate() {
        assert_eq!(
            g.len(),
            match (k / 13).cmp(&(k % 13)) {
                std::cmp::Ordering::Equal => 6,
                std::cmp::Ordering::Less => 4,
                std::cmp::Ordering::Greater => 12,
            }
        );
    }
    groups
}

fn evaluate(
    net: &Fast,
    tables: &EquityTables,
    class: usize,
    cards: &[[u8; 2]],
    world: u64,
) -> String {
    let mut rng = StdRng::seed_from_u64(stream_seed(SEED, b"review-deal", class as u64, world));
    let mut hole = *cards.choose(&mut rng).unwrap();
    hole.shuffle(&mut rng);
    let mut deck: Vec<_> = (0..52u8).filter(|x| !hole.contains(x)).collect();
    deck.shuffle(&mut rng);
    // With button zero the first actor (seat 3) receives offsets 2 and 8.
    deck.insert(2, hole[0]);
    deck.insert(8, hole[1]);
    let cfg = Config::new(&[10000; 6], 50, 100).unwrap();
    let mut out = Vec::new();
    // 0..128 form four disjoint blocks of 32 deals. 128..256 are held out.
    let repeats = if world < 128 && world % 32 < 4 { 8 } else { 1 };
    for k in 0..repeats {
        let hand = Hand::from_deck(cfg, 0, &deck).unwrap();
        assert_eq!(hand.actor(), Some(3));
        let v = hand.observe(3).unwrap();
        assert_eq!(v.hole, hole);
        assert_eq!(features::legal_mask(&v), 29);
        let mut tr = Traversal::bounded(
            net,
            tables,
            1375,
            Bound {
                per_street: 3,
                total: 8,
            },
        );
        let stream = StdRng::seed_from_u64(stream_seed(
            SEED,
            b"review-action",
            class as u64,
            world * 8 + k,
        ));
        let reward = tr.review_deal(hand, 3, stream).unwrap();
        assert!(reward.is_finite());
        let c = tr.counts;
        assert_eq!(c.nodes, c.terminals + c.advantage + c.strategy + c.sampled);
        assert_eq!(
            tr.out.len(),
            (c.advantage + c.strategy) as usize * deep_cfr::record_bytes()
        );
        // Postorder recording puts the opening decision last, as in Traversal::probe.
        let root = &tr.out[tr.out.len() - deep_cfr::record_bytes()..];
        assert_eq!(&root[..4], &[deep_cfr::ADVANTAGE, 6, 0, 29]);
        let values = [0, 2, 3, 4]
            .map(|j: usize| f32::from_le_bytes(root[8 + 4 * j..12 + 4 * j].try_into().unwrap()));
        assert!(values.iter().all(|v| v.is_finite()));
        out.push(format!(
            "{class},{},{world},{k},{},{}",
            cards.len(),
            c.nodes,
            values.map(|v| v.to_string()).join(",")
        ));
    }
    out.join("\n")
}
fn main() {
    let args: Vec<_> = std::env::args().collect();
    let net = PolicyNetwork::load(
        Path::new(&args[1]),
        "d57c79d81cf5656ce5a7c45912e2047817cb1dd715b8c50666accd90df87d9db",
    )
    .unwrap()
    .fast();
    let tables = EquityTables::load(Path::new(&args[2]), false).unwrap();
    println!("class,combinations,world,repeat,nodes,fold,call,min,pot");
    for (class, cards) in classes().iter().enumerate() {
        let rows = (0..256u64)
            .into_par_iter()
            .map(|world| evaluate(&net, &tables, class, cards, world))
            .collect::<Vec<_>>();
        for row in rows {
            println!("{row}")
        }
        if class % 13 == 12 {
            eprintln!("{} classes complete", class + 1)
        }
    }
}
