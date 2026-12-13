//! Complete-hand stress test. Same cards, button and seat streams for all arms.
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

fn play(
    mut hand: Hand,
    hero: usize,
    fit: Pair,
    opponent: &Fast,
    tables: &EquityTables,
    mut rng: [StdRng; 6],
) -> [i64; 7] {
    let (mut entered, mut raised) = (false, false);
    let (mut folded_pre, mut folded_post, mut paid) = (false, false, false);
    let mut scratch = Scratch::default();
    while let Some(actor) = hand.actor() {
        let view = hand.observe(actor).unwrap();
        let legal = features::legal_mask(&view);
        let bytes = features::quantize(&features::encode(&view, Some(tables)).unwrap());
        if actor == hero && fit.0.is_none() {
            let passive = menu(&view)
                .into_iter()
                .find(|(label, _)| *label <= 1)
                .unwrap()
                .1;
            hand.apply_mut(passive).unwrap();
            continue;
        }
        let net = if actor == hero {
            if view.street as usize == 0 {
                fit.0.unwrap()
            } else {
                fit.1.unwrap()
            }
        } else {
            opponent
        };
        let p = net.strategy(&bytes, legal, &mut scratch);
        assert!((p.iter().sum::<f64>() - 1.).abs() < 1e-6);
        assert!(p
            .iter()
            .enumerate()
            .all(|(j, &q)| q >= 0. && (q == 0. || legal >> j & 1 == 1)));
        let draw = rng[actor].gen::<f64>();
        let mut mass = 0.;
        let mut selected = None;
        for (label, a) in menu(&view) {
            let q = p[label as usize];
            if q > 0. {
                mass += q;
                selected = Some((label, a));
                if draw < mass {
                    break;
                }
            }
        }
        let (label, action) = selected.unwrap();
        if actor == hero && view.street as usize == 0 {
            entered |= label >= 2;
            raised |= label >= 3;
        }
        if actor == hero {
            paid |= label >= 2;
            if entered && label == 0 {
                folded_pre = view.street as usize == 0;
                folded_post = !folded_pre;
            }
        }
        hand.apply_mut(action).unwrap();
    }
    let result = hand.settlement().unwrap();
    assert_eq!(result.rewards.iter().sum::<i64>(), 0);
    assert!((-10000..=50000).contains(&result.rewards[hero]));
    [
        result.rewards[hero],
        entered as i64,
        raised as i64,
        folded_pre as i64,
        folded_post as i64,
        (!paid && result.rewards[hero] > 0) as i64,
        paid as i64,
    ]
}

type Pair<'a> = (Option<&'a Fast>, Option<&'a Fast>);

fn block(
    seed: u64,
    i: u64,
    fits: &[(String, Pair)],
    fields: &[Fast],
    tables: &EquityTables,
) -> String {
    let mut rng = StdRng::seed_from_u64(stream_seed(seed, b"review-game", i, 0));
    let mut deck: Vec<u8> = (0..52).collect();
    deck.shuffle(&mut rng);
    let button = rng.gen_range(0..6);
    let hand = Hand::from_deck(Config::new(&[10000; 6], 50, 100).unwrap(), button, &deck).unwrap();
    let streams = std::array::from_fn(|seat| {
        StdRng::seed_from_u64(stream_seed(seed, b"review-play", i, seat as u64))
    });
    let mut lines = String::new();
    for (f, opponent) in fields.iter().enumerate() {
        let run = |hero, pair| play(hand.clone(), hero, pair, opponent, tables, streams.clone());
        if i < 32 {
            assert_eq!(
                (0..6)
                    .map(|h| run(h, (Some(opponent), Some(opponent)))[0])
                    .sum::<i64>(),
                0
            );
        }
        for (name, pair) in fits {
            for pos in 0..6 {
                let [r, v, p, a, b, w, x] = run((button + pos) % 6, *pair);
                lines.push_str(&format!(
                    "{i},{button},{f},{name},{pos},{r},{v},{p},{a},{b},{w},{x}\n"
                ));
            }
        }
    }
    lines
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
    let t: u64 = a[5].parse().unwrap();
    let n: u64 = a[6].parse().unwrap();
    let mut nets = Vec::new();
    for arm in ["original", "fixed", "band"] {
        let dir = Path::new(&a[3]).join(seed.to_string()).join(arm);
        let info: serde_json::Value =
            serde_json::from_slice(&std::fs::read(dir.join(format!("{t}.json"))).unwrap()).unwrap();
        for kind in ["adv", "avg"] {
            let net = PolicyNetwork::load(
                &dir.join(format!("{kind}-{t}.npnet")),
                info[kind].as_str().unwrap(),
            )
            .unwrap()
            .fast();
            nets.push((arm, kind, net));
        }
    }
    let base = Some(&reference);
    let mut fits = vec![
        ("passive".to_string(), (None, None)),
        ("strategy800".to_string(), (base, base)),
    ];
    for (arm, kind, net) in &nets {
        fits.push((format!("{arm}-{kind}"), (Some(net), Some(net))));
        if *kind == "avg" && t == 24 {
            fits.push((format!("{arm}-pre"), (Some(net), base)));
            fits.push((format!("{arm}-post"), (base, Some(net))));
        }
    }
    let mut out = BufWriter::new(std::io::stdout().lock());
    writeln!(
        out,
        "block,button,field,policy,pos,chips,vpip,pfr,fold_pre,fold_post,free_win,paid"
    )
    .unwrap();
    for start in (0..n).step_by(64) {
        let batch: Vec<_> = (start..n.min(start + 64))
            .into_par_iter()
            .map(|i| block(seed + 1000 * t, i, &fits, &fields, &tables))
            .collect();
        for line in batch {
            out.write_all(line.as_bytes()).unwrap();
        }
    }
    out.flush().unwrap();
}
