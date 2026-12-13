//! PR500. A common deal and seat streams for every opening and continuation.
#[allow(dead_code)]
mod parity {
    include!("values/parity.rs");
}
use hu20_trainer::{
    cards::EquityTables,
    multi_arena::stream_seed,
    multi_holdem::menu,
    nplayer::{Config, Hand},
    policy_features as features,
    policy_network::{Fast, PolicyNetwork, Scratch},
};
use rand::{rngs::StdRng, seq::SliceRandom, Rng, SeedableRng};
use rayon::prelude::*;
use std::{
    io::{BufWriter, Write},
    path::Path,
};

fn block(seed: u64, i: u64, profiles: &[(&Fast, &Fast)], tables: &EquityTables) -> Vec<u8> {
    let mut rng = StdRng::seed_from_u64(stream_seed(seed, b"review-game", i, 0));
    let mut deck: Vec<_> = (0..52).collect();
    deck.shuffle(&mut rng);
    let button = rng.gen_range(0..6);
    let hand = Hand::from_deck(Config::new(&[10000; 6], 50, 100).unwrap(), button, &deck).unwrap();
    let hero = (button + 3) % 6;
    assert_eq!(hand.actor(), Some(hero));
    let view = hand.observe(hero).unwrap();
    let mut cards = view.hole;
    cards.sort();
    let mut streams: [StdRng; 6] = std::array::from_fn(|s| {
        StdRng::seed_from_u64(stream_seed(seed, b"review-play", i, s as u64))
    });
    let original = streams.clone();
    let draw = streams[hero].gen::<f64>();
    let choices = menu(&view);
    assert_eq!(
        choices.iter().map(|x| x.0).collect::<Vec<_>>(),
        [0, 2, 3, 4]
    );
    let mask = features::legal_mask(&view);
    let x = features::quantize(&features::encode(&view, Some(tables)).unwrap());
    let mut row = Vec::new();
    for v in [i as i32, cards[0] as i32, cards[1] as i32] {
        row.extend(v.to_le_bytes());
    }
    for (index, &(hero_net, opponent)) in profiles.iter().enumerate() {
        let pair = (Some(hero_net), Some(hero_net));
        let mut rewards = [0; 4];
        for (j, &(_, action)) in choices.iter().enumerate() {
            let mut branch = hand.clone();
            branch.apply_mut(action).unwrap();
            let r = parity::play(branch, hero, pair, opponent, tables, streams.clone())[0];
            rewards[j] = r;
            row.extend((r as i32).to_le_bytes());
        }
        assert_eq!(rewards[0], 0);
        // Taking the unforced action must reproduce the complete original hand.
        if index < 2 || i < 8 {
            let p = hero_net.strategy(&x, mask, &mut Scratch::default());
            let mut mass = 0.;
            let mut chosen = None;
            for (j, &(label, _)) in choices.iter().enumerate() {
                let q = p[label as usize];
                if q > 0. {
                    chosen = Some(j);
                    mass += q;
                    if draw < mass {
                        break;
                    }
                }
            }
            let reward =
                parity::play(hand.clone(), hero, pair, opponent, tables, original.clone())[0];
            assert_eq!(reward, rewards[chosen.unwrap()]);
        }
    }
    row
}
fn main() {
    let a: Vec<_> = std::env::args().collect();
    let tables = EquityTables::load(Path::new(&a[1]), false).unwrap();
    let load = |name: &str, pin: &str| {
        PolicyNetwork::load(&Path::new(&a[2]).join(format!("{name}.npnet")), pin)
            .unwrap()
            .fast()
    };
    let fields = [
        load(
            "adv1375",
            "d57c79d81cf5656ce5a7c45912e2047817cb1dd715b8c50666accd90df87d9db",
        ),
        load(
            "net1",
            "5e276263f7bbd3700a2ce652cbf6d1558072fb839628c7ea9b67ba2af442a1b5",
        ),
    ];
    let reference = load(
        "strategy800-s4000",
        "2012022d2c170932b61a7ae7bdfe12de867ebea9c131ce4d7c577be0f0135835",
    );
    let seed: u64 = a[4].parse().unwrap();
    let n: u64 = a[5].parse().unwrap();
    let mut nets = Vec::new();
    for arm in ["original", "fixed", "band"] {
        let dir = Path::new(&a[3]).join(&a[4]).join(arm);
        for t in 0..24 {
            let info: serde_json::Value = serde_json::from_slice(
                &std::fs::read(dir.join(format!("{}.json", t + 1))).unwrap(),
            )
            .unwrap();
            nets.push(
                PolicyNetwork::load(
                    &dir.join(format!("adv-{t}.npnet")),
                    info["source"].as_str().unwrap(),
                )
                .unwrap()
                .fast(),
            );
        }
    }
    let mut profiles = vec![(&reference, &fields[0]), (&reference, &fields[1])];
    for (arm, group) in nets.chunks_exact(24).enumerate() {
        profiles.extend(group.iter().map(|p| (p, p)));
        let first: usize = a[7 + arm].parse().unwrap();
        let (a, b) = (&group[first - 1], &group[first + 2]);
        profiles.extend([(a, b), (b, a)]);
    }
    assert_eq!(profiles.len(), 80);
    let mut file = BufWriter::new(std::fs::File::create_new(&a[6]).unwrap());
    for start in (0..n).step_by(32) {
        let batch: Vec<_> = (start..n.min(start + 32))
            .into_par_iter()
            .map(|i| block(seed + 2000000, i, &profiles, &tables))
            .collect();
        for row in batch {
            file.write_all(&row).unwrap();
        }
        if start % 512 == 0 {
            eprintln!("{seed} {start}");
        }
    }
    file.flush().unwrap();
}
