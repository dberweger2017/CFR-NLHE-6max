//! Run 4's evaluation (docs/reports/deep-cfr-run4/protocol.md).
//!
//! `play TABLES NETS CANDIDATE SHA256 SEED BLOCKS`: #494's six-seat 100 BB arena
//! (docs/reports/six-max-review/pilot/arena494.rs), with its `play` and seat streams unchanged.
//! Focal policies: check-fold, run 1's strategy800 and strategy1375, and the candidate. Fields: five
//! adv1375 and five net1. One CSV row per block, field, policy and position.
//!
//! `panel NET SHA256`: the first-to-act opening panel of docs/reports/replay-sensitivity/panel.rs,
//! 1,326 hands at 100 BB, six f64 probabilities each, little-endian on stdout.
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

const ADV1375: &str = "d57c79d81cf5656ce5a7c45912e2047817cb1dd715b8c50666accd90df87d9db";
const NET1: &str = "5e276263f7bbd3700a2ce652cbf6d1558072fb839628c7ea9b67ba2af442a1b5";
const STRATEGY800: &str = "2012022d2c170932b61a7ae7bdfe12de867ebea9c131ce4d7c577be0f0135835";
const STRATEGY1375: &str = "b3f67d45e6fcb468fbab4a4a3248fbd02c404beacd4d8f948d165dbe3fc4c606";

type Pair<'a> = (Option<&'a Fast>, Option<&'a Fast>);

/// #494's `play`, unchanged.
fn play(mut hand: Hand, hero: usize, fit: Pair, opponent: &Fast, tables: &EquityTables, mut rng: [StdRng; 6]) -> [i64; 7] {
    let (mut entered, mut raised) = (false, false);
    let (mut folded_pre, mut folded_post, mut paid) = (false, false, false);
    let mut scratch = Scratch::default();
    while let Some(actor) = hand.actor() {
        let view = hand.observe(actor).unwrap();
        let legal = features::legal_mask(&view);
        let bytes = features::quantize(&features::encode(&view, Some(tables)).unwrap());
        if actor == hero && fit.0.is_none() {
            let passive = menu(&view).into_iter().find(|(label, _)| *label <= 1).unwrap().1;
            hand.apply_mut(passive).unwrap();
            continue;
        }
        let net = if actor == hero {
            if view.street as usize == 0 { fit.0.unwrap() } else { fit.1.unwrap() }
        } else {
            opponent
        };
        let p = net.strategy(&bytes, legal, &mut scratch);
        assert!((p.iter().sum::<f64>() - 1.).abs() < 1e-6);
        assert!(p.iter().enumerate().all(|(j, &q)| q >= 0. && (q == 0. || legal >> j & 1 == 1)));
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

/// #494's `block`, unchanged: one deck and button, identical seat streams for every focal policy.
fn block(seed: u64, i: u64, fits: &[(String, Pair)], fields: &[Fast], tables: &EquityTables) -> String {
    let mut rng = StdRng::seed_from_u64(stream_seed(seed, b"review-game", i, 0));
    let mut deck: Vec<u8> = (0..52).collect();
    deck.shuffle(&mut rng);
    let button = rng.gen_range(0..6);
    let hand = Hand::from_deck(Config::new(&[10000; 6], 50, 100).unwrap(), button, &deck).unwrap();
    let streams = std::array::from_fn(|seat| StdRng::seed_from_u64(stream_seed(seed, b"review-play", i, seat as u64)));
    let mut lines = String::new();
    for (f, opponent) in fields.iter().enumerate() {
        let run = |hero, pair| play(hand.clone(), hero, pair, opponent, tables, streams.clone());
        if i < 32 {
            // The field against itself nets zero across the six seats: conservation.
            assert_eq!((0..6).map(|h| run(h, (Some(opponent), Some(opponent)))[0]).sum::<i64>(), 0);
        }
        for (name, pair) in fits {
            for pos in 0..6 {
                let [r, v, p, a, b, w, x] = run((button + pos) % 6, *pair);
                lines.push_str(&format!("{i},{button},{f},{name},{pos},{r},{v},{p},{a},{b},{w},{x}\n"));
            }
        }
    }
    lines
}

fn load(path: &Path, pin: &str) -> Fast {
    PolicyNetwork::load(path, pin).unwrap_or_else(|e| panic!("{}: {e}", path.display())).fast()
}

fn arena(a: &[String]) {
    let tables = EquityTables::load(Path::new(&a[0]), false).unwrap();
    let nets = Path::new(&a[1]);
    let fields = [load(&nets.join("adv1375.npnet"), ADV1375), load(&nets.join("net1.npnet"), NET1)];
    let s800 = load(&nets.join("strategy800-s4000.npnet"), STRATEGY800);
    // Run 1's final is on bb128's disk only; it joins whenever it is in NETS (each focal policy
    // plays its own copy of every block, so the others' rows do not change).
    let s1375_path = nets.join("strategy1375-s20000.npnet");
    let s1375 = s1375_path.exists().then(|| load(&s1375_path, STRATEGY1375));
    let candidate = load(Path::new(&a[2]), &a[3]);
    let seed: u64 = a[4].parse().unwrap();
    let n: u64 = a[5].parse().unwrap();
    let mut fits: Vec<(String, Pair)> = vec![
        ("passive".into(), (None, None)),
        ("strategy800".into(), (Some(&s800), Some(&s800))),
    ];
    if let Some(s) = s1375.as_ref() {
        fits.push(("strategy1375".into(), (Some(s), Some(s))));
    }
    fits.push(("candidate".into(), (Some(&candidate), Some(&candidate))));
    let mut out = BufWriter::new(std::io::stdout().lock());
    writeln!(out, "block,button,field,policy,pos,chips,vpip,pfr,fold_pre,fold_post,free_win,paid").unwrap();
    for start in (0..n).step_by(64) {
        let batch: Vec<_> = (start..n.min(start + 64)).into_par_iter().map(|i| block(seed, i, &fits, &fields, &tables)).collect();
        for line in batch {
            out.write_all(line.as_bytes()).unwrap();
        }
    }
    out.flush().unwrap();
}

fn panel(a: &[String]) {
    let net = load(Path::new(&a[0]), &a[1]);
    let mut scratch = Scratch::default();
    let mut out = BufWriter::new(std::io::stdout().lock());
    for lo in 0u8..52 {
        for hi in lo + 1..52 {
            let mut deck: Vec<_> = (0..52).collect();
            deck.swap(2, lo as usize);
            let ix = deck.iter().position(|&x| x == hi).unwrap();
            deck.swap(8, ix);
            let h = Hand::from_deck(Config::new(&[10000; 6], 50, 100).unwrap(), 0, &deck).unwrap();
            let view = h.observe(3).unwrap();
            assert_eq!(view.hole, [lo, hi]);
            assert_eq!(features::legal_mask(&view), 29);
            let x = features::quantize(&features::encode(&view, None).unwrap());
            let p = net.strategy(&x, 29, &mut scratch);
            assert!(p[1] == 0. && p[5] == 0. && p.iter().all(|v| *v >= 0.) && (p.iter().sum::<f64>() - 1.).abs() < 1e-8);
            for v in p {
                out.write_all(&v.to_le_bytes()).unwrap();
            }
        }
    }
    out.flush().unwrap();
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    match a.first().map(String::as_str) {
        Some("play") if a.len() == 7 => arena(&a[1..]),
        Some("panel") if a.len() == 3 => panel(&a[1..]),
        _ => {
            eprintln!("usage: run4_arena play TABLES NETS CANDIDATE SHA256 SEED BLOCKS | panel NET SHA256");
            std::process::exit(2);
        }
    }
}
