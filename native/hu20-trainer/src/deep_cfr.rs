//! Deep CFR traversals over the menu abstraction (docs/neural-deep-cfr.md).
//!
//! One traversal deals a root (a player count from the run's list, wide-grid stacks, a shuffled
//! deck, a button and a traverser), then walks the hand by external sampling:
//! - at the traverser's decisions every menu action is explored, and the sampled regrets
//!   `v(a) − v` become one advantage sample;
//! - at other seats' decisions one action is drawn from the current strategy, which becomes one
//!   strategy sample.
//!
//! The current strategy is regret matching on the advantage network's outputs at the acting seat's
//! `policy_features` (quantized, as the networks train on them). Samples carry the iteration, which
//! is their linear-CFR weight. Everything is a function of (seed, iteration, traversal index).
use crate::cards::EquityTables;
use crate::multi_arena::stream_seed;
use crate::multi_holdem::menu;
use crate::multi_stacks::{live_draw, DepthGrid};
use crate::nplayer::{Action, Hand};
use crate::policy_features::{self as features, ACTIONS};
use crate::policy_network::Fast;
use rand::{seq::SliceRandom, Rng, SeedableRng};

pub const MAGIC: &[u8; 8] = b"NPDCF001";
pub const FORMAT: &str = "nplayer-deep-cfr-samples-v1";
pub const ADVANTAGE: u8 = 0;
pub const STRATEGY: u8 = 1;
/// A traversal that runs past this many nodes is an error, not a silent truncation.
pub const NODE_LIMIT: u64 = 50_000_000;

/// kind u8, players u8, street u8, legal mask u8, iteration u32, six f32 targets, features u8.
pub fn record_bytes() -> usize {
    8 + 4 * ACTIONS + features::len()
}
pub fn record_layout() -> serde_json::Value {
    serde_json::json!(["kind u8 (0 advantage: sampled regrets; 1 strategy: current strategy)", "players u8", "street u8",
        "legal_mask u8", "iteration u32 (linear weight)", "targets 6 f32 by menu label", "features u8 (x/255)"])
}

#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Counts {
    pub traversals: u64,
    pub nodes: u64,
    pub terminals: u64,
    pub advantage: u64,
    pub strategy: u64,
    /// Traverser decisions past the exploration bound, where one action was sampled instead.
    pub sampled: u64,
    /// Advantage samples and sampled traverser decisions by street (preflop..river).
    pub advantage_by_street: [u64; 4],
    pub sampled_by_street: [u64; 4],
    /// Nodes of the largest single traversal.
    pub max_nodes: u64,
}
impl Counts {
    pub fn add(&mut self, o: &Counts) {
        self.traversals += o.traversals;
        self.nodes += o.nodes;
        self.terminals += o.terminals;
        self.advantage += o.advantage;
        self.strategy += o.strategy;
        self.sampled += o.sampled;
        for k in 0..4 {
            self.advantage_by_street[k] += o.advantage_by_street[k];
            self.sampled_by_street[k] += o.sampled_by_street[k];
        }
        self.max_nodes = self.max_nodes.max(o.max_nodes);
    }
}

/// Where the traverser stops exploring every action: past `per_street` explored decisions in the
/// current betting round, or `total` on the whole path, it samples one action from the current
/// strategy instead. The per-street limit targets long raising sequences within a round without
/// starving later streets; the total bounds a traversal at 6^total explored paths.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Bound {
    pub per_street: u32,
    pub total: u32,
}
impl Bound {
    pub const NONE: Bound = Bound { per_street: u32::MAX, total: u32::MAX };
}

/// The traverser's explored decisions on the current path.
#[derive(Clone, Copy)]
struct Explored {
    total: u32,
    street: usize,
    in_street: u32,
}

/// How a traversal root's stacks are drawn.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub enum Roots {
    /// Each seat's stack from the wide depth grid (runs 1–3).
    #[default]
    Wide,
    /// Six seats, each stack drawn independently from 80, 100 and 125 BB: the `band` sampler of
    /// docs/reports/six-max-review (#494), reproduced draw for draw. The wide draw is still made, so
    /// the deck, button and traverser equal the wide root's; the band stacks come from their own
    /// stream. Run 4 (docs/reports/deep-cfr-run4/protocol.md).
    Band,
}
impl Roots {
    pub const BAND_STACKS: [u64; 3] = [8_000, 10_000, 12_500];
    pub fn parse(s: &str) -> Result<Self, String> {
        match s {
            "wide" => Ok(Self::Wide),
            "band" => Ok(Self::Band),
            _ => Err("roots: wide or band".into()),
        }
    }
    /// The samples header's stack description.
    pub fn stacks(self) -> &'static str {
        match self {
            Self::Wide => "wide-depth-grid-v1",
            Self::Band => "six-seat-band-80-100-125bb-v1",
        }
    }
}

/// A traversal root: the dealt hand, the traverser and the traversal's own random stream.
pub fn root(seed: u64, iteration: u64, index: u64, players: &[usize]) -> Result<(Hand, usize, rand::rngs::StdRng), String> {
    root_with(seed, iteration, index, players, Roots::Wide)
}

/// `root` with a choice of stack sampler. `Roots::Band` needs `players == [6]`.
pub fn root_with(seed: u64, iteration: u64, index: u64, players: &[usize], roots: Roots) -> Result<(Hand, usize, rand::rngs::StdRng), String> {
    if players.is_empty() || players.iter().any(|n| !(2..=6).contains(n)) {
        return Err("player counts are 2..=6".into());
    }
    if roots == Roots::Band && players != [6] {
        return Err("band roots are six-seat: use players 6".into());
    }
    let mut rng = rand::rngs::StdRng::seed_from_u64(stream_seed(seed, b"deep-cfr", iteration, index));
    let n = players[rng.gen_range(0..players.len())];
    let wide = live_draw(n, DepthGrid::Wide, &mut rng, |_| {});
    let config = match roots {
        Roots::Wide => wide,
        Roots::Band => {
            // #494's stream tag, kept so the records match its pilot byte for byte.
            let mut other = rand::rngs::StdRng::seed_from_u64(stream_seed(seed, b"review-band", iteration, index));
            let stacks: [u64; 6] = std::array::from_fn(|_| *Roots::BAND_STACKS.choose(&mut other).unwrap());
            crate::nplayer::Config::new(&stacks, 50, 100)?
        }
    };
    let mut deck: Vec<u8> = (0..52).collect();
    deck.shuffle(&mut rng);
    let button = rng.gen_range(0..n);
    let traverser = rng.gen_range(0..n);
    Ok((Hand::from_deck(config, button, &deck)?, traverser, rng))
}

/// One probed decision of the target-noise study: its sampled regrets and the nodes explored below it.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Probe {
    pub players: u8,
    pub street: u8,
    pub legal: u8,
    pub regrets: [f32; ACTIONS],
    pub nodes: u64,
}

pub struct Traversal<'a> {
    pub net: &'a Fast,
    pub tables: &'a EquityTables,
    pub iteration: u32,
    pub out: Vec<u8>,
    pub counts: Counts,
    pub bound: Bound,
    pub roots: Roots,
    scratch: crate::policy_network::Scratch,
}
impl<'a> Traversal<'a> {
    pub fn new(net: &'a Fast, tables: &'a EquityTables, iteration: u32) -> Self {
        Self { net, tables, iteration, out: Vec::new(), counts: Counts::default(), bound: Bound::NONE, roots: Roots::Wide, scratch: Default::default() }
    }
    /// A traversal whose traverser stops exploring at `bound`.
    ///
    /// Past the bound the traverser's action is drawn from the current strategy, so the value
    /// returned upward is still an unbiased estimate of the node's value under the current profile;
    /// those decisions write no advantage sample. Unbounded exploration grows sixfold with each
    /// traverser decision, which long raising sequences at deep stacks turn into tens of millions
    /// of nodes.
    pub fn bounded(net: &'a Fast, tables: &'a EquityTables, iteration: u32, bound: Bound) -> Self {
        Self { bound, ..Self::new(net, tables, iteration) }
    }
    /// Runs traversal `index` of `iteration`; returns the traverser's value in big blinds.
    pub fn run(&mut self, seed: u64, index: u64, players: &[usize]) -> Result<f64, String> {
        let (mut hand, traverser, mut rng) = root_with(seed, self.iteration as u64, index, players, self.roots)?;
        self.counts.traversals += 1;
        let before = self.counts.nodes;
        let value = self.visit(&mut hand, traverser, Explored { total: 0, street: 0, in_street: 0 }, &mut rng);
        self.counts.max_nodes = self.counts.max_nodes.max(self.counts.nodes - before);
        value
    }
    /// Target-noise study (docs/reports/advantage-target-noise): walks traversal `index`'s root along
    /// sampled actions, the traverser's too, to the traverser's first decision on `street`. There it
    /// reseeds the random stream with `reseed` and explores as `run` does, with a fresh exploration
    /// budget. Returns that decision's sampled regrets, or `None` if the traverser never acts on
    /// `street`. Repeats with other `reseed` values see the same decision with independent samples
    /// below it. Writes no records and leaves `run` untouched.
    pub fn probe(&mut self, seed: u64, index: u64, players: &[usize], street: usize, reseed: u64) -> Result<Option<Probe>, String> {
        let (mut hand, traverser, mut rng) = root(seed, self.iteration as u64, index, players)?;
        loop {
            let Some(actor) = hand.actor() else { return Ok(None) };
            let view = hand.observe(actor)?;
            if view.street as usize > street {
                return Ok(None);
            }
            let legal = features::legal_mask(&view);
            if actor == traverser && view.street as usize == street {
                let (out, nodes) = (self.out.len(), self.counts.nodes);
                let mut below = rand::rngs::StdRng::seed_from_u64(reseed);
                self.visit(&mut hand, traverser, Explored { total: 0, street: 0, in_street: 0 }, &mut below)?;
                // Children record first, so the decision's own advantage record is the last one written.
                let rec = &self.out[self.out.len() - record_bytes()..];
                debug_assert_eq!(rec[0], ADVANTAGE);
                let mut regrets = [0f32; ACTIONS];
                for (k, r) in regrets.iter_mut().enumerate() {
                    *r = f32::from_le_bytes(rec[8 + 4 * k..12 + 4 * k].try_into().unwrap());
                }
                let p = Probe { players: rec[1], street: rec[2], legal: rec[3], regrets, nodes: self.counts.nodes - nodes };
                self.out.truncate(out);
                return Ok(Some(p));
            }
            let choices = menu(&view);
            let bytes = features::quantize(&features::encode(&view, Some(self.tables))?);
            let sigma = self.net.strategy(&bytes, legal, &mut self.scratch);
            let draw: f64 = rng.gen();
            let (mut sum, mut pick) = (0., None);
            for (i, (label, _)) in choices.iter().enumerate() {
                let p = sigma[*label as usize];
                if p > 0. {
                    pick = Some(i);
                    sum += p;
                    if draw < sum {
                        break;
                    }
                }
            }
            hand.apply_mut(choices[pick.ok_or("empty strategy")?].1)?;
        }
    }
    fn record(&mut self, kind: u8, players: usize, street: usize, legal: u8, targets: &[f64; ACTIONS], bytes: &[u8]) {
        self.out.extend_from_slice(&[kind, players as u8, street as u8, legal]);
        self.out.extend_from_slice(&self.iteration.to_le_bytes());
        for t in targets {
            self.out.extend_from_slice(&(*t as f32).to_le_bytes());
        }
        self.out.extend_from_slice(bytes);
    }
    fn visit(&mut self, hand: &mut Hand, traverser: usize, explored: Explored, rng: &mut rand::rngs::StdRng) -> Result<f64, String> {
        self.counts.nodes += 1;
        if self.counts.nodes > NODE_LIMIT {
            return Err("traversal node limit".into());
        }
        let Some(actor) = hand.actor() else {
            self.counts.terminals += 1;
            let s = hand.settlement().ok_or("finished hand without settlement")?;
            return Ok(s.rewards[traverser] as f64 / hand.config().big_blind() as f64);
        };
        let view = hand.observe(actor)?;
        let choices = menu(&view);
        let legal = features::legal_mask(&view);
        let bytes = features::quantize(&features::encode(&view, Some(self.tables))?);
        let sigma = self.net.strategy(&bytes, legal, &mut self.scratch);
        let players = hand.config().players();
        let street = view.street as usize;
        if actor != traverser {
            self.record(STRATEGY, players, street, legal, &sigma, &bytes);
            self.counts.strategy += 1;
            return self.follow(hand, traverser, explored, &choices, &sigma, rng);
        }
        let in_street = if explored.street == street { explored.in_street } else { 0 };
        if in_street >= self.bound.per_street || explored.total >= self.bound.total {
            self.counts.sampled += 1;
            self.counts.sampled_by_street[street.min(3)] += 1;
            return self.follow(hand, traverser, explored, &choices, &sigma, rng);
        }
        let below = Explored { total: explored.total + 1, street, in_street: in_street + 1 };
        let mut values = [0.; ACTIONS];
        for (label, action) in &choices {
            let saved = hand.save();
            hand.apply_mut(*action)?;
            values[*label as usize] = self.visit(hand, traverser, below, rng)?;
            hand.restore(saved);
        }
        let value: f64 = choices.iter().map(|(l, _)| sigma[*l as usize] * values[*l as usize]).sum();
        let mut regrets = [0.; ACTIONS];
        for (label, _) in &choices {
            regrets[*label as usize] = values[*label as usize] - value;
        }
        self.record(ADVANTAGE, players, street, legal, &regrets, &bytes);
        self.counts.advantage += 1;
        self.counts.advantage_by_street[street.min(3)] += 1;
        Ok(value)
    }
    /// Plays one action drawn from `sigma` and continues the traversal below it.
    fn follow(&mut self, hand: &mut Hand, traverser: usize, explored: Explored, choices: &[(u8, Action)], sigma: &[f64; ACTIONS],
              rng: &mut rand::rngs::StdRng) -> Result<f64, String> {
        let draw: f64 = rng.gen();
        let mut sum = 0.;
        let mut pick = None;
        for (i, (label, _)) in choices.iter().enumerate() {
            let p = sigma[*label as usize];
            if p > 0. {
                pick = Some(i);
                sum += p;
                if draw < sum {
                    break;
                }
            }
        }
        let action = choices[pick.ok_or("empty strategy")?].1;
        let saved = hand.save();
        hand.apply_mut(action)?;
        let value = self.visit(hand, traverser, explored, rng)?;
        hand.restore(saved);
        Ok(value)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::policy_network::PolicyNetwork;

    fn tables() -> Option<&'static EquityTables> {
        let dir = std::env::var("HU20_K50_TABLES").ok()?;
        Some(EquityTables::load(std::path::Path::new(&dir), false).unwrap())
    }

    /// A one-layer advantage network whose regrets are its biases.
    fn constant(biases: [f32; ACTIONS]) -> PolicyNetwork {
        let n = features::len();
        let header = serde_json::to_vec(&serde_json::json!({"format":crate::policy_network::FORMAT,"layout_sha256":features::layout_sha256(),
            "features":n,"layers":[{"in":n,"out":ACTIONS}],"activation":"relu","output":"advantage-6"})).unwrap();
        let mut f = crate::policy_network::MAGIC.to_vec();
        f.extend_from_slice(&(header.len() as u64).to_le_bytes());
        f.extend_from_slice(&header);
        for _ in 0..n * ACTIONS {
            f.extend_from_slice(&0f32.to_le_bytes());
        }
        for b in biases {
            f.extend_from_slice(&b.to_le_bytes());
        }
        PolicyNetwork::parse(&f).unwrap()
    }

    #[test]
    fn roots_are_a_function_of_seed_iteration_and_index() {
        let (a, ta, _) = root(5, 3, 7, &[3, 4, 5, 6]).unwrap();
        let (b, tb, _) = root(5, 3, 7, &[3, 4, 5, 6]).unwrap();
        assert_eq!((a.config().stacks(), a.button(), ta), (b.config().stacks(), b.button(), tb));
        let counts: std::collections::BTreeSet<usize> = (0..200).map(|i| root(5, 3, i, &[3, 6]).unwrap().0.config().players()).collect();
        assert_eq!(counts.into_iter().collect::<Vec<_>>(), vec![3, 6]);
        assert!(root(5, 3, 7, &[7]).is_err() && root(5, 3, 7, &[]).is_err());
    }

    /// #494's private `band` root (docs/reports/six-max-review/review.rs `fn start` and
    /// pilot/pilot.rs), copied verbatim so the production sampler is checked against it.
    fn pilot_band(seed: u64, t: u32, i: u64) -> (Hand, usize, rand::rngs::StdRng) {
        use crate::nplayer::Config;
        let mut rng = rand::rngs::StdRng::seed_from_u64(stream_seed(seed, b"deep-cfr", t as u64, i));
        let players = &[6][..];
        let n = players[rng.gen_range(0..players.len())];
        let _wide = live_draw(n, DepthGrid::Wide, &mut rng, |_| {});
        let mut other = rand::rngs::StdRng::seed_from_u64(stream_seed(seed, b"review-band", t as u64, i));
        let stacks: [u64; 6] = std::array::from_fn(|_| *[8000, 10000, 12500].choose(&mut other).unwrap());
        let c = Config::new(&stacks, 50, 100).unwrap();
        let mut deck: Vec<u8> = (0..52).collect();
        deck.shuffle(&mut rng);
        let b = rng.gen_range(0..c.players());
        let hero = rng.gen_range(0..c.players());
        (Hand::from_deck(c, b, &deck).unwrap(), hero, rng)
    }

    #[test]
    fn band_roots_match_the_494_pilot_draw_for_draw() {
        for seed in [20261213049501u64, 20261213049502, 20261214040001] {
            for t in [1u32, 7, 1375] {
                for i in 0..64 {
                    let (h, hero, mut r) = root_with(seed, t as u64, i, &[6], Roots::Band).unwrap();
                    let (ph, phero, mut pr) = pilot_band(seed, t, i);
                    assert_eq!((&h, hero), (&ph, phero), "seed {seed} iteration {t} root {i}");
                    // The traversal continues on the same stream.
                    assert_eq!(r.gen::<u64>(), pr.gen::<u64>());
                }
            }
        }
    }

    #[test]
    fn band_roots_are_six_seats_on_the_three_depths() {
        let mut seen = std::collections::BTreeSet::new();
        for i in 0..500 {
            let (h, _, _) = root_with(9, 4, i, &[6], Roots::Band).unwrap();
            assert_eq!(h.config().players(), 6);
            for &s in h.config().stacks() {
                assert!(Roots::BAND_STACKS.contains(&s), "stack {s}");
                seen.insert(s);
            }
        }
        assert_eq!(seen.into_iter().collect::<Vec<_>>(), Roots::BAND_STACKS.to_vec());
        assert!(root_with(9, 4, 0, &[3, 4, 5, 6], Roots::Band).is_err());
        assert!(root_with(9, 4, 0, &[5], Roots::Band).is_err());
        // Same deck, button and traverser as the wide root: only the stacks differ.
        let (w, tw, mut rw) = root(9, 4, 11, &[6]).unwrap();
        let (b, tb, mut rb) = root_with(9, 4, 11, &[6], Roots::Band).unwrap();
        assert_eq!((w.button(), tw), (b.button(), tb));
        assert_eq!(rw.gen::<u64>(), rb.gen::<u64>());
    }

    #[test]
    fn wide_roots_are_the_default() {
        for i in 0..100 {
            assert_eq!(root(5, 3, i, &[3, 4, 5, 6]).unwrap().0, root_with(5, 3, i, &[3, 4, 5, 6], Roots::Wide).unwrap().0);
        }
        assert_eq!(Roots::default(), Roots::Wide);
        assert_eq!(Roots::parse("band").unwrap(), Roots::Band);
        assert!(Roots::parse("fixed").is_err());
    }

    #[test]
    fn band_traversals_match_the_494_pilot_records() {
        let Some(t) = tables() else { return };
        let net = constant([0.1, 0.2, 1.0, -1.0, 0.5, -0.3]);
        let fast = net.fast();
        let bound = Bound { per_street: 3, total: 8 };
        for i in 0..32 {
            let mut a = Traversal::bounded(&fast, t, 3, bound);
            a.roots = Roots::Band;
            let va = a.run(20261213049501, i, &[6]).unwrap();
            // The pilot's path: its root, then the same visit from the traverser's seat.
            let (mut hand, hero, mut rng) = pilot_band(20261213049501, 3, i);
            let mut b = Traversal::bounded(&fast, t, 3, bound);
            b.counts.traversals += 1;
            let vb = b.visit(&mut hand, hero, Explored { total: 0, street: 0, in_street: 0 }, &mut rng).unwrap();
            assert_eq!(va, vb);
            assert_eq!(a.out, b.out, "root {i}");
            assert_eq!(a.counts.nodes, b.counts.nodes);
        }
    }

    #[test]
    fn traversals_are_deterministic_and_regrets_are_centred() {
        let Some(t) = tables() else { return };
        // Regrets favor calling and the pot raise: a mixed current strategy everywhere they're legal.
        let net = constant([0.1, 0.2, 1.0, -1.0, 0.5, -0.3]);
        let fast = net.fast();
        let mut a = Traversal::new(&fast, t, 4);
        let mut b = Traversal::new(&fast, t, 4);
        for i in 0..20 {
            assert_eq!(a.run(11, i, &[3, 6]).unwrap(), b.run(11, i, &[3, 6]).unwrap());
        }
        assert_eq!(a.out, b.out);
        assert_eq!(a.counts, b.counts);
        assert_eq!(a.out.len() as u64, (a.counts.advantage + a.counts.strategy) * record_bytes() as u64);
        assert!(a.counts.advantage > 0 && a.counts.strategy > 0);
        let r = record_bytes();
        for rec in a.out.chunks_exact(r) {
            assert_eq!(u32::from_le_bytes(rec[4..8].try_into().unwrap()), 4);
            let legal = rec[3];
            let targets: Vec<f64> = (0..ACTIONS).map(|k| f32::from_le_bytes(rec[8 + 4 * k..12 + 4 * k].try_into().unwrap()) as f64).collect();
            let mut regrets = [0.; ACTIONS];
            for k in 0..ACTIONS {
                regrets[k] = [0.1, 0.2, 1.0, -1.0, 0.5, -0.3][k];
            }
            let sigma = crate::policy_network::regret_match(&regrets, legal);
            for k in 0..ACTIONS {
                if legal >> k & 1 == 0 {
                    assert_eq!(targets[k], 0., "illegal labels carry no target");
                }
            }
            if rec[0] == STRATEGY {
                for k in 0..ACTIONS {
                    assert!((targets[k] - sigma[k]).abs() < 1e-6);
                }
            } else {
                // The strategy-weighted regret is zero: v = sum of sigma(a) v(a).
                let centred: f64 = (0..ACTIONS).map(|k| sigma[k] * targets[k]).sum();
                assert!(centred.abs() < 1e-3, "{centred}");
            }
        }
    }

    fn bound(per_street: u32, total: u32) -> Bound {
        Bound { per_street, total }
    }

    #[test]
    fn exploration_bounds_limit_the_tree_and_only_drop_bounded_advantage_samples() {
        let Some(t) = tables() else { return };
        // Positive regrets on every label: a uniform current strategy.
        let net = constant([1.; ACTIONS]);
        let fast = net.fast();
        let run = |b: Option<Bound>| {
            let mut x = match b { Some(b) => Traversal::bounded(&fast, t, 1, b), None => Traversal::new(&fast, t, 1) };
            for i in 0..30 {
                x.run(9, i, &[3, 6]).unwrap();
            }
            x
        };
        let (free, none) = (run(None), run(Some(Bound::NONE)));
        // No bound is the original traversal, byte for byte.
        assert_eq!(free.out, none.out);
        assert_eq!((free.counts, free.counts.sampled), (none.counts, 0));
        assert!(free.counts.max_nodes > 0 && free.counts.max_nodes <= free.counts.nodes);
        assert_eq!(free.counts.advantage_by_street.iter().sum::<u64>(), free.counts.advantage);
        // A zero bound samples everywhere: no advantage samples.
        let zero = run(Some(bound(0, u32::MAX)));
        assert_eq!(zero.counts.advantage, 0);
        assert!(zero.counts.sampled > 0 && zero.counts.strategy > 0);
        // One explored decision per street still writes samples after preflop.
        let street = run(Some(bound(1, u32::MAX)));
        assert!(street.counts.advantage_by_street[1..].iter().sum::<u64>() > 0);
        assert!(street.counts.nodes < free.counts.nodes && street.counts.sampled > 0);
        assert_eq!(street.counts.sampled_by_street.iter().sum::<u64>(), street.counts.sampled);
        // A total of two explored decisions bounds the whole path.
        let total = run(Some(bound(u32::MAX, 2)));
        assert!(zero.counts.nodes < total.counts.nodes && total.counts.nodes < free.counts.nodes);
        // Bounded traversals stay deterministic.
        assert_eq!(run(Some(bound(1, 3))).out, run(Some(bound(1, 3))).out);
    }

    /// The traverser's root value under the current profile is the same whether it explores or
    /// samples below the bound: averaged over many sampled continuations of one fixed root, the two
    /// estimates agree within sampling error.
    fn unbiased(players: usize, b: Bound) {
        let Some(t) = tables() else { return };
        let net = constant([0.1, 0.2, 1.0, -1.0, 0.5, -0.3]);
        let fast = net.fast();
        let n = 4000;
        let (mut full, mut cut) = (Vec::with_capacity(n), Vec::with_capacity(n));
        let start = Explored { total: 0, street: 0, in_street: 0 };
        for k in 0..n as u64 {
            let (mut hand, traverser, _) = root(17, 2, 3, &[players]).unwrap();
            let mut ra = rand::rngs::StdRng::seed_from_u64(1_000_000 + k);
            let mut rb = rand::rngs::StdRng::seed_from_u64(2_000_000 + k);
            full.push(Traversal::new(&fast, t, 2).visit(&mut hand, traverser, start, &mut ra).unwrap());
            cut.push(Traversal::bounded(&fast, t, 2, b).visit(&mut hand, traverser, start, &mut rb).unwrap());
        }
        let stats = |v: &[f64]| {
            let m = v.iter().sum::<f64>() / v.len() as f64;
            (m, v.iter().map(|x| (x - m).powi(2)).sum::<f64>() / (v.len() - 1) as f64 / v.len() as f64)
        };
        let ((full, va), (cut, vb)) = (stats(&full), stats(&cut));
        let se = (va + vb).sqrt();
        assert!(se > 0. && (full - cut).abs() < 4. * se, "explored {full} sampled {cut} se {se}");
    }


    #[test]
    fn probes_repeat_one_decision_with_independent_samples_below() {
        let Some(t) = tables() else { return };
        let net = constant([0.1, 0.2, 1.0, -1.0, 0.5, -0.3]);
        let fast = net.fast();
        let mut x = Traversal::bounded(&fast, t, 3, bound(3, 8));
        for street in 0..4 {
            let mut seen = 0;
            for i in 0..40 {
                let a = x.probe(21, i, &[3, 6], street, 1).unwrap();
                assert_eq!(a, x.probe(21, i, &[3, 6], street, 1).unwrap(), "a probe is a function of its reseed");
                let Some(a) = a else { continue };
                seen += 1;
                assert_eq!(a.street as usize, street);
                let b = x.probe(21, i, &[3, 6], street, 2).unwrap().unwrap();
                assert_eq!((a.players, a.street, a.legal), (b.players, b.street, b.legal), "the same decision");
                for k in 0..ACTIONS {
                    if a.legal >> k & 1 == 0 {
                        assert_eq!(a.regrets[k], 0.);
                    }
                }
            }
            assert!(seen > 0, "street {street}");
        }
        assert!(x.out.is_empty(), "probes write no records");
    }

    #[test]
    fn sampling_past_the_bound_keeps_the_root_value_unbiased() {
        unbiased(3, bound(u32::MAX, 1));
        unbiased(6, bound(u32::MAX, 2));
        unbiased(6, bound(1, 3));
    }
}
