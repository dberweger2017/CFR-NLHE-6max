//! Price all first actions with common continuation randomness.
#[allow(dead_code)]
mod parity {
    include!("facing/parity.rs");
}
use hu20_trainer::{
    cards::EquityTables,
    multi_arena::stream_seed,
    multi_holdem::menu,
    nplayer::{Action, Config, Hand},
    policy_features as features,
    policy_network::{Fast, PolicyNetwork, Scratch},
};
use rand::{rngs::StdRng, seq::SliceRandom, Rng, SeedableRng};
use rayon::prelude::*;
use std::{
    fmt::Write as _,
    io::{BufWriter, Write},
    path::Path,
};

fn pick(p: &[f64; 6], choices: &[(u8, Action)], draw: f64) -> u8 {
    let mut mass = 0.;
    let mut selected = None;
    for &(j, _) in choices {
        let q = p[j as usize];
        if q > 0. {
            mass += q;
            selected = Some(j);
            if draw < mass {
                break;
            }
        }
    }
    selected.unwrap()
}

fn strategy(
    hand: &Hand,
    actor: usize,
    net: &Fast,
    tables: &EquityTables,
    scratch: &mut Scratch,
) -> [f64; 6] {
    let obs = hand.observe(actor).unwrap();
    let mask = features::legal_mask(&obs);
    let x = features::quantize(&features::encode(&obs, Some(tables)).unwrap());
    let p = net.strategy(&x, mask, scratch);
    assert!((p.iter().sum::<f64>() - 1.).abs() < 1e-6);
    assert!(p
        .iter()
        .enumerate()
        .all(|(i, &v)| v >= 0. && (v == 0. || mask >> i & 1 == 1)));
    p
}

fn block(seed: u64, i: u64, nets: &[Fast], fields: &[Fast], tables: &EquityTables) -> String {
    let mut rng = StdRng::seed_from_u64(stream_seed(seed, b"review-game", i, 0));
    let mut deck: Vec<_> = (0..52).collect();
    deck.shuffle(&mut rng);
    let button = rng.gen_range(0..6);
    let root = Hand::from_deck(Config::new(&[10000; 6], 50, 100).unwrap(), button, &deck).unwrap();
    let streams: [StdRng; 6] = std::array::from_fn(|s| {
        StdRng::seed_from_u64(stream_seed(seed, b"review-play", i, s as u64))
    });
    let mut scratch = Scratch::default();
    let mut out = String::new();
    for (f, opp) in fields.iter().enumerate() {
        for pos in 0..6 {
            let hero = (button + pos) % 6;
            let mut h = root.clone();
            let mut rs = streams.clone();
            let (mut raises, mut calls) = (0, 0);
            // The entire prefix belongs to the field, before any learner action.
            while let Some(a) = h.actor() {
                if a == hero {
                    break;
                }
                let v = h.observe(a).unwrap();
                assert_eq!(v.street as usize, 0);
                let choices = menu(&v);
                let p = strategy(&h, a, opp, tables, &mut scratch);
                let j = pick(&p, &choices, rs[a].gen());
                raises += usize::from(j >= 3);
                calls += usize::from(j == 2);
                h.apply_mut(choices.into_iter().find(|x| x.0 == j).unwrap().1)
                    .unwrap();
            }
            let passive = parity::play(
                root.clone(),
                hero,
                (None, None),
                opp,
                tables,
                streams.clone(),
            )[0];
            let group = match (h.actor(), raises, calls) {
                (None, _, _) => "walk",
                (_, 0, 0) => "unopened",
                (_, 0, _) => "limped",
                (_, 1, 0) => "clean",
                (_, 1, _) => "shared",
                _ => "multiple",
            };
            write!(out, "{i},{f},{pos},{group},{passive}").unwrap();
            if h.actor().is_none() {
                assert_eq!(pos, 2);
                assert_eq!(passive, h.settlement().unwrap().rewards[hero]);
                writeln!(out).unwrap();
                continue;
            }
            let view = h.observe(hero).unwrap();
            assert_eq!(view.street as usize, 0);
            let choices = menu(&view);
            if raises > 0 {
                assert_eq!(choices[0].0, 0);
                assert_eq!(passive, -([0, 50, 100, 0, 0, 0][pos]));
            }
            // Consume exactly the draw each sampled policy would have used here.
            let draw = rs[hero].gen();
            for n in nets {
                let fit = (Some(n), Some(n));
                let p = strategy(&h, hero, n, tables, &mut scratch);
                let sampled = pick(&p, &choices, draw);
                let mut chips = [0i64; 6];
                for &(j, action) in &choices {
                    let mut child = h.clone();
                    child.apply_mut(action).unwrap();
                    chips[j as usize] = parity::play(child, hero, fit, opp, tables, rs.clone())[0];
                    if j == 0 {
                        assert_eq!(chips[0], passive);
                    }
                }
                if i < 32 {
                    assert_eq!(
                        chips[sampled as usize],
                        parity::play(root.clone(), hero, fit, opp, tables, streams.clone())[0]
                    );
                }
                write!(out, ",{sampled}").unwrap();
                for q in p {
                    write!(out, ",{q}").unwrap();
                }
                for r in chips {
                    write!(out, ",{r}").unwrap();
                }
            }
            writeln!(out).unwrap();
        }
    }
    out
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
    let seed: u64 = a[4].parse().unwrap();
    let dir = Path::new(&a[3]).join(&a[4]).join("band");
    let rec: serde_json::Value =
        serde_json::from_slice(&std::fs::read(dir.join("branches.json")).unwrap()).unwrap();
    let t = rec["k"].as_u64().unwrap() + 3;
    let mut nets = Vec::new();
    for name in [
        "order1",
        "order2",
        "order3",
        "retention1",
        "retention2",
        "retention3",
    ] {
        let pin = rec["branches"][name]["self"][2]["model"].as_str().unwrap();
        nets.push(
            PolicyNetwork::load(&dir.join(format!("{name}-self/adv-{t}.npnet")), pin)
                .unwrap()
                .fast(),
        );
    }
    let mut out = BufWriter::new(std::fs::File::create_new(&a[5]).unwrap());
    for base in (0..8192).step_by(32) {
        let batch: Vec<_> = (base..base + 32)
            .into_par_iter()
            .map(|i| block(seed + 9000000, i, &nets, &fields, &tables))
            .collect();
        for b in batch {
            write!(out, "{b}").unwrap();
        }
    }
    out.flush().unwrap();
}
