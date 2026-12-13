//! PR494 diagnostic, built only in the isolated copy created by run.sh.
use hu20_trainer::{
    cards::EquityTables,
    deep_cfr::{self, Bound, Traversal},
    multi_arena::stream_seed,
    multi_holdem::menu,
    multi_stacks::{live_draw, DepthGrid},
    nplayer::{Config, Hand},
    policy_features as features,
    policy_network::{Fast, PolicyNetwork, Scratch},
};
use rand::{rngs::StdRng, seq::SliceRandom, Rng, SeedableRng};
use rayon::prelude::*;
use std::path::Path;
const T: u32 = 1375;
const A: u64 = 20261213049401;
const B: u64 = 20261213049402;
const RUN: u64 = 20261110000001;
const MIX: &[usize] = &[3, 4, 5, 6];
const BOUND: Bound = Bound {
    per_street: 3,
    total: 8,
};

fn start(seed: u64, t: u32, i: u64, arm: &str) -> (Config, StdRng) {
    let mut rng = StdRng::seed_from_u64(stream_seed(seed, b"deep-cfr", t as u64, i));
    let players = if arm == "original" { MIX } else { &[6][..] };
    let n = players[rng.gen_range(0..players.len())];
    // Consume the production draws in every arm. Use a separate stream for the band.
    let wide = live_draw(n, DepthGrid::Wide, &mut rng, |_| {});
    let cfg = match arm {
        "original" | "wide6" => wide,
        "fixed" => Config::new(&[10000; 6], 50, 100).unwrap(),
        "short" => Config::new(&[500; 6], 50, 100).unwrap(),
        "band" => {
            let mut other = StdRng::seed_from_u64(stream_seed(seed, b"review-band", t as u64, i));
            let stacks: [u64; 6] =
                std::array::from_fn(|_| *[8000, 10000, 12500].choose(&mut other).unwrap());
            Config::new(&stacks, 50, 100).unwrap()
        }
        _ => panic!("unknown arm"),
    };
    (cfg, rng)
}
fn deal(seed: u64, i: u64, arm: &str) -> (Hand, usize, StdRng) {
    let (c, mut rng) = start(seed, T, i, arm);
    let mut deck: Vec<u8> = (0..52).collect();
    deck.shuffle(&mut rng);
    let b = rng.gen_range(0..c.players());
    let hero = rng.gen_range(0..c.players());
    (Hand::from_deck(c, b, &deck).unwrap(), hero, rng)
}
fn roots() {
    let mut counts = [0u64; 7];
    println!("iterations,six,all100,band,all50plus,all10plus,any_sub10,all5");
    for t in 1..=1500 {
        for i in 0..20000 {
            let (c, _) = start(RUN, t, i, "original");
            if i == 0 {
                let (h, _, _) = deep_cfr::root(RUN, t as u64, i, MIX).unwrap();
                assert_eq!(c.stacks(), h.config().stacks());
            }
            if c.players() != 6 {
                continue;
            }
            let s = c.stacks();
            for (total, flag) in counts.iter_mut().zip([
                true,
                s == [10000; 6],
                s.iter().all(|v| (8000..=12500).contains(v)),
                s.iter().all(|&v| v >= 5000),
                s.iter().all(|&v| v >= 1000),
                s.iter().any(|&v| v < 1000),
                s == [500; 6],
            ]) {
                *total += flag as u64;
            }
        }
        if t == 1375 || t == 1500 {
            println!("{t},{}", counts.map(|x| x.to_string()).join(","))
        }
    }
}
fn load(dir: &Path, name: &str, pin: &str) -> Fast {
    PolicyNetwork::load(&dir.join(format!("{name}.npnet")), pin)
        .unwrap()
        .fast()
}
fn tree(net: &Fast, tables: &EquityTables, arm: &str, i: u64, offset: usize) -> String {
    let (h, p, r) = deal(A, i, arm);
    let n = h.config().players();
    let mut tr = Traversal::bounded(net, tables, T, BOUND);
    let reward = tr.review_deal(h, p, r).unwrap();
    assert!(reward.is_finite());
    if i < 32 && matches!(arm, "original" | "wide6") {
        let mut original = Traversal::bounded(net, tables, T, BOUND);
        let value = original
            .run(A, i, if arm == "original" { MIX } else { &[6] })
            .unwrap();
        assert_eq!(reward, value);
        assert_eq!(original.out, tr.out);
        assert_eq!(original.counts, tr.counts);
    }
    let c = tr.counts;
    assert_eq!(c.nodes, c.terminals + c.advantage + c.strategy + c.sampled);
    assert_eq!(
        tr.out.len(),
        (c.advantage + c.strategy) as usize * deep_cfr::record_bytes()
    );
    let mut counts = [0u64; 16];
    for row in tr.out.chunks_exact(deep_cfr::record_bytes()) {
        let idx = row[0] as usize * 8 + row[2] as usize;
        assert_eq!(row[1] as usize, n);
        counts[idx] += 1;
        // 161 is round(255 * ln(51)/ln(501)), the encoder's bin containing 50 BB.
        if n == 6 && row[32 + offset] >= 161 {
            counts[idx + 4] += 1
        }
        for bytes in row[8..32].chunks_exact(4) {
            assert!(f32::from_le_bytes(bytes.try_into().unwrap()).is_finite());
        }
    }
    assert_eq!(&counts[..4], &c.advantage_by_street);
    assert_eq!(counts[8..12].iter().sum::<u64>(), c.strategy);
    format!(
        "{arm},{i},{n},{},{},{}",
        c.nodes,
        c.sampled,
        counts.map(|x| x.to_string()).join(",")
    )
}
fn policies(nets: &[Fast], arm: &str, i: u64) -> String {
    let (mut hand, _, _) = deal(B, i, arm);
    let mut lines = Vec::new();
    for spot in ["open", "facing"] {
        let v = hand.observe(hand.actor().unwrap()).unwrap();
        let bytes = features::quantize(&features::encode(&v, None).unwrap());
        let legal = features::legal_mask(&v);
        for (net, name) in nets.iter().zip(["net1", "avg800", "adv1375"]) {
            let probs = net.strategy(&bytes, legal, &mut Scratch::default());
            assert!((probs.iter().sum::<f64>() - 1.).abs() < 1e-6);
            assert!(probs
                .iter()
                .enumerate()
                .all(|(a, &x)| x >= 0. && (x == 0. || legal >> a & 1 == 1)));
            lines.push(format!(
                "{arm},{i},{spot},{name},{legal},{}",
                probs.map(|x| x.to_string()).join(",")
            ));
        }
        if spot == "open" {
            let action = menu(&v).into_iter().find(|x| x.0 == 4).unwrap().1;
            assert_eq!(action.raise_to, 350);
            hand.apply_mut(action).unwrap();
        }
    }
    lines.join("\n")
}
#[path = "review/transfer.rs"]
mod transfer;
fn main() {
    let args: Vec<_> = std::env::args().collect();
    if args[1] == "roots" {
        return roots();
    }
    let dir = Path::new(&args[2]);
    let late = load(
        dir,
        "adv1375",
        "d57c79d81cf5656ce5a7c45912e2047817cb1dd715b8c50666accd90df87d9db",
    );
    if args[1] == "policies" {
        let nets = [
            load(
                dir,
                "net1",
                "5e276263f7bbd3700a2ce652cbf6d1558072fb839628c7ea9b67ba2af442a1b5",
            ),
            load(
                dir,
                "strategy800-s4000",
                "2012022d2c170932b61a7ae7bdfe12de867ebea9c131ce4d7c577be0f0135835",
            ),
            late,
        ];
        println!("arm,deal,spot,model,legal,fold,check,call,min,pot,jam");
        for arm in ["short", "fixed"] {
            for line in (0..4096u64)
                .into_par_iter()
                .map(|i| policies(&nets, arm, i))
                .collect::<Vec<_>>()
            {
                println!("{line}")
            }
        }
        return;
    }
    let tables = EquityTables::load(Path::new(&args[3]), false).unwrap();
    if args[1] == "transfer" {
        return transfer::export(
            &late,
            tables,
            Path::new(&args[4]),
            args.get(5).map(|s| s.parse().unwrap()),
        );
    }
    assert_eq!(args[1], "trees");
    let offset = features::names()
        .iter()
        .position(|k| k == "global.effective")
        .unwrap();
    println!("arm,deal,seats,nodes,sampled,ap,af,at,ar,dp,df,dt,dr,sp,sf,st,sr,hp,hf,ht,hr");
    for arm in ["original", "wide6", "fixed", "band", "short"] {
        for block in 0..8 {
            let lines = (block * 512..(block + 1) * 512)
                .into_par_iter()
                .map(|i| tree(&late, &tables, arm, i, offset))
                .collect::<Vec<_>>();
            for line in lines {
                println!("{line}")
            }
            eprintln!("{arm} block {} complete", block + 1);
        }
    }
}
