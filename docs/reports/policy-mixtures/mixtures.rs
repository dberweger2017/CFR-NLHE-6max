//! Group identical action prefixes, then split at the focal seat's choice.
#[allow(dead_code)]
mod parity {
    include!("mixtures/parity.rs");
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

struct Game<'a> {
    nets: &'a [Option<Fast>],
    opponent: &'a Fast,
    hero: usize,
    tables: &'a EquityTables,
}

type ResultRow = [i64; 3];
fn checked(net: &Fast, x: &[u8], mask: u8, scratch: &mut Scratch) -> [f64; 6] {
    let p = net.strategy(x, mask, scratch);
    assert!((p.iter().sum::<f64>() - 1.).abs() < 1e-6);
    assert!(p
        .iter()
        .enumerate()
        .all(|(j, &q)| q >= 0. && (q == 0. || mask >> j & 1 == 1)));
    p
}

impl Game<'_> {
    fn walk(
        &self,
        mut hand: Hand,
        mut rng: [StdRng; 6],
        ids: &[usize],
        out: &mut [ResultRow],
        mut flags: [i64; 2],
        scratch: &mut Scratch,
    ) {
        while let Some(actor) = hand.actor() {
            let view = hand.observe(actor).unwrap();
            let mask = features::legal_mask(&view);
            let x = features::quantize(&features::encode(&view, Some(self.tables)).unwrap());
            let choices = menu(&view);
            let draw = rng[actor].gen::<f64>();
            let mut pick = |net: &Fast| {
                let p = checked(net, &x, mask, scratch);
                let mut last = None;
                let mut total = 0.;
                for &(j, _) in &choices {
                    if p[j as usize] > 0. {
                        total += p[j as usize];
                        last = Some(j);
                        if draw < total {
                            break;
                        }
                    }
                }
                last.unwrap()
            };
            if actor != self.hero {
                let label = pick(self.opponent);
                let a = choices.into_iter().find(|&(j, _)| j == label).unwrap().1;
                hand.apply_mut(a).unwrap();
                continue;
            }
            let pre = view.street as usize == 0;
            let mut groups: [Vec<usize>; 6] = Default::default();
            for &id in ids {
                let j = match &self.nets[id] {
                    Some(n) => pick(n),
                    None => choices[0].0,
                };
                groups[j as usize].push(id);
            }
            for (j, a) in choices {
                let group = &groups[j as usize];
                if group.is_empty() {
                    continue;
                }
                let mut next = flags;
                if pre {
                    next[0] |= (j >= 2) as i64;
                    next[1] |= (j >= 3) as i64;
                }
                if group.len() == ids.len() {
                    hand.apply_mut(a).unwrap();
                    flags = next;
                    break;
                }
                let mut child = hand.clone();
                child.apply_mut(a).unwrap();
                self.walk(child, rng.clone(), group, out, next, scratch);
            }
            if groups.iter().all(|g| g.len() < ids.len()) {
                return;
            }
        }
        let rewards = hand.settlement().unwrap().rewards;
        assert_eq!(rewards.iter().sum::<i64>(), 0);
        for &id in ids {
            assert_eq!(out[id][0], i64::MIN);
            out[id] = [rewards[self.hero], flags[0], flags[1]];
        }
    }
}

fn deal(deck: &[u8], button: usize) -> Hand {
    Hand::from_deck(Config::new(&[10000; 6], 50, 100).unwrap(), button, deck).unwrap()
}

fn block(
    seed: u64,
    i: u64,
    nets: &[Option<Fast>],
    fields: &[Fast],
    tables: &EquityTables,
) -> String {
    let mut rng = StdRng::seed_from_u64(stream_seed(seed, b"review-game", i, 0));
    let mut deck: Vec<_> = (0..52).collect();
    deck.shuffle(&mut rng);
    let button = rng.gen_range(0..6);
    let hand = deal(&deck, button);
    let streams: [StdRng; 6] = std::array::from_fn(|s| {
        StdRng::seed_from_u64(stream_seed(seed, b"review-play", i, s as u64))
    });
    let mut lines = String::new();
    let ids: Vec<_> = (0..nets.len()).collect();
    let mut scratch = Scratch::default();
    for (f, opponent) in fields.iter().enumerate() {
        let mut symmetry = 0;
        for pos in 0..6 {
            let hero = (button + pos) % 6;
            let game = Game {
                nets,
                opponent,
                hero,
                tables,
            };
            let mut out = vec![[i64::MIN; 3]; nets.len()];
            game.walk(
                hand.clone(),
                streams.clone(),
                &ids,
                &mut out,
                [0, 0],
                &mut scratch,
            );
            if i < 2 {
                for (row, n) in out.iter().zip(nets) {
                    let p = n.as_ref();
                    let single = parity::play(
                        hand.clone(),
                        hero,
                        (p, p),
                        opponent,
                        tables,
                        streams.clone(),
                    );
                    assert_eq!(row, &single[..3]);
                }
            }
            if i < 32 {
                symmetry += parity::play(
                    hand.clone(),
                    hero,
                    (Some(opponent), Some(opponent)),
                    opponent,
                    tables,
                    streams.clone(),
                )[0];
            }
            lines.push_str(&format!("{i},{f},{pos}"));
            for [r, v, p] in out {
                assert!((-10000..=50000).contains(&r));
                lines.push_str(&format!(",{r},{v},{p}"));
            }
            lines.push('\n');
        }
        assert_eq!(symmetry, 0);
        let hero = (button + 3) % 6;
        assert_eq!(hand.actor(), Some(hero));
        let view = hand.observe(hero).unwrap();
        let mut cards = view.hole;
        cards.sort();
        lines.push_str(&format!("{i},{f},6,{},{}", cards[0], cards[1]));
        let control = nets[1].as_ref();
        for (j, a) in menu(&view) {
            let mut h = hand.clone();
            h.apply_mut(a).unwrap();
            let mut rs = streams.clone();
            let _: f64 = rs[hero].gen();
            let r = parity::play(h, hero, (control, control), opponent, tables, rs)[0];
            lines.push_str(&format!(",{j},{r}"));
        }
        lines.push('\n');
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
    let mut nets = vec![
        None,
        Some(load(
            "strategy800-s4000",
            "2012022d2c170932b61a7ae7bdfe12de867ebea9c131ce4d7c577be0f0135835",
        )),
    ];
    let seed: u64 = a[4].parse().unwrap();
    let n: u64 = a[5].parse().unwrap();
    for arm in ["original", "fixed", "band"] {
        let dir = Path::new(&a[3]).join(&a[4]).join(arm);
        for t in 0..=25 {
            let (stem, key) = match t {
                0 => ("adv-0".to_string(), "source"),
                25 => ("avg-24".to_string(), "avg"),
                _ => (format!("adv-{t}"), "adv"),
            };
            let info: serde_json::Value = serde_json::from_slice(
                &std::fs::read(dir.join(format!("{}.json", t.clamp(1, 24)))).unwrap(),
            )
            .unwrap();
            nets.push(Some(
                PolicyNetwork::load(
                    &dir.join(format!("{stem}.npnet")),
                    info[key].as_str().unwrap(),
                )
                .unwrap()
                .fast(),
            ));
        }
    }
    let out = Path::new(&a[6]);
    let mut file = BufWriter::new(std::fs::File::create_new(out.join("games.csv")).unwrap());
    for start in (0..n).step_by(32) {
        let batch: Vec<_> = (start..n.min(start + 32))
            .into_par_iter()
            .map(|i| block(seed + 1000000, i, &nets, &fields, &tables))
            .collect();
        for s in batch {
            file.write_all(s.as_bytes()).unwrap();
        }
        if start % 512 == 0 {
            eprintln!("{seed} {start}");
        }
    }
    file.flush().unwrap();
    let mut file = BufWriter::new(std::fs::File::create_new(out.join("cards.csv")).unwrap());
    let mut scratch = Scratch::default();
    // A zero-block pass audits the same openings without resimulating hands.
    let mut scores = (n == 0)
        .then(|| BufWriter::new(std::fs::File::create_new(out.join("scores.bin")).unwrap()));
    for c in 0u8..52 {
        for d in c + 1..52 {
            let mut deck: Vec<_> = (0..52).collect();
            deck.swap(2, c as usize);
            let ix = deck.iter().position(|&x| x == d).unwrap();
            deck.swap(8, ix);
            let hand = deal(&deck, 0);
            let v = hand.observe(3).unwrap();
            assert_eq!(v.hole, [c, d]);
            let mask = features::legal_mask(&v);
            let x = features::quantize(&features::encode(&v, Some(&tables)).unwrap());
            write!(file, "{c},{d}").unwrap();
            for (id, net) in nets.iter().enumerate() {
                if id >= 2 && (id - 2) % 26 < 25 {
                    if let Some(f) = scores.as_mut() {
                        for value in net.as_ref().unwrap().logits(&x, &mut scratch) {
                            assert!(value.is_finite());
                            f.write_all(&value.to_le_bytes()).unwrap();
                        }
                    }
                }
                let p = match net {
                    None => [1., 0., 0., 0., 0., 0.],
                    Some(m) => checked(m, &x, mask, &mut scratch),
                };
                for q in p {
                    write!(file, ",{q}").unwrap();
                }
            }
            writeln!(file).unwrap();
        }
    }
    file.flush().unwrap();
    if let Some(mut f) = scores {
        f.flush().unwrap();
    }
}
