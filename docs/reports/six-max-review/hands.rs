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
use std::{io::Read, path::Path};

fn play(
    mut hand: Hand,
    hero: usize,
    fit: Option<&Fast>,
    opponent: &Fast,
    tables: &EquityTables,
    mut rng: [StdRng; 6],
) -> [i64; 3] {
    let (mut entered, mut raised) = (false, false);
    let mut scratch = Scratch::default();
    while let Some(actor) = hand.actor() {
        let view = hand.observe(actor).unwrap();
        let legal = features::legal_mask(&view);
        let bytes = features::quantize(&features::encode(&view, Some(tables)).unwrap());
        if actor == hero && fit.is_none() {
            let passive = menu(&view)
                .into_iter()
                .find(|(label, _)| *label <= 1)
                .unwrap()
                .1;
            hand.apply_mut(passive).unwrap();
            continue;
        }
        let net = if actor == hero {
            fit.unwrap()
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
        hand.apply_mut(action).unwrap();
    }
    let result = hand.settlement().unwrap();
    assert_eq!(result.rewards.iter().sum::<i64>(), 0);
    assert!((-10000..=50000).contains(&result.rewards[hero]));
    [result.rewards[hero], entered as i64, raised as i64]
}

fn block(
    seed: u64,
    i: u64,
    fits: &[Fast],
    fields: &[Fast],
    tables: &EquityTables,
    control: bool,
) -> String {
    let mut rng = StdRng::seed_from_u64(stream_seed(seed, b"review-game", i, 0));
    let mut deck: Vec<u8> = (0..52).collect();
    deck.shuffle(&mut rng);
    let hand = Hand::from_deck(
        Config::new(&[10000; 6], 50, 100).unwrap(),
        rng.gen_range(0..6),
        &deck,
    )
    .unwrap();
    let streams = std::array::from_fn(|seat| {
        StdRng::seed_from_u64(stream_seed(seed, b"review-play", i, seat as u64))
    });
    let mut lines = Vec::new();
    for (f, opponent) in fields.iter().enumerate() {
        let seats = |net: Option<&Fast>| -> [[i64; 3]; 6] {
            std::array::from_fn(|hero| {
                play(hand.clone(), hero, net, opponent, tables, streams.clone())
            })
        };
        if i < 32 {
            assert_eq!(seats(Some(opponent)).iter().map(|x| x[0]).sum::<i64>(), 0)
        }
        for (a, net) in fits
            .iter()
            .map(Some)
            .chain(std::iter::once(None))
            .enumerate()
        {
            let scores = seats(net);
            let mut line = format!("{i},{f},{a},{}", scores.map(|x| x[0].to_string()).join(","));
            if control {
                for k in 1..=2 {
                    line.push(',');
                    line.push_str(&scores.map(|x| x[k].to_string()).join(","));
                }
            }
            lines.push(line);
            if !control && a == 3 {
                break;
            }
        }
    }
    lines.join("\n")
}
fn main() {
    let args: Vec<_> = std::env::args().collect();
    let nets = Path::new(&args[1]);
    let tables = EquityTables::load(Path::new(&args[2]), false).unwrap();
    let seed = args[3].parse().unwrap();
    let fields = [
        (
            "adv1375",
            "d57c79d81cf5656ce5a7c45912e2047817cb1dd715b8c50666accd90df87d9db",
        ),
        (
            "net1",
            "5e276263f7bbd3700a2ce652cbf6d1558072fb839628c7ea9b67ba2af442a1b5",
        ),
    ]
    .map(|(name, sha)| {
        PolicyNetwork::load(&nets.join(format!("{name}.npnet")), sha)
            .unwrap()
            .fast()
    });
    // Fits exist only in the researcher process and this pipe.
    let mut input = std::io::stdin().lock();
    let fits: Vec<_> = (0..4)
        .map(|_| {
            let mut size = [0; 8];
            input.read_exact(&mut size).unwrap();
            let n = u64::from_le_bytes(size);
            assert!(n < 2_000_000);
            let mut bytes = vec![0; n as usize];
            input.read_exact(&mut bytes).unwrap();
            PolicyNetwork::parse(&bytes).unwrap().fast()
        })
        .collect();
    assert_eq!(input.read(&mut [0]).unwrap(), 0);
    let control = args.get(4).map(String::as_str) == Some("control");
    let columns = if control {
        ",v0,v1,v2,v3,v4,v5,r0,r1,r2,r3,r4,r5"
    } else {
        ""
    };
    println!("block,field,arm,seat0,seat1,seat2,seat3,seat4,seat5{columns}");
    for part in 0..16 {
        let lines = (part * 256..(part + 1) * 256)
            .into_par_iter()
            .map(|i| block(seed, i, &fits, &fields, tables, control))
            .collect::<Vec<_>>();
        for line in lines {
            println!("{line}")
        }
        eprintln!("{seed} {} blocks complete", (part + 1) * 256);
    }
}
