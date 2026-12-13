//! Evaluate the complete first-to-act panel with the game's own inference kernel.
use hu20_trainer::{
    nplayer::{Config, Hand},
    policy_features as features,
    policy_network::{PolicyNetwork, Scratch},
};
use std::{
    io::{self, Write},
    path::Path,
};
fn main() {
    let a: Vec<_> = std::env::args().skip(1).collect();
    assert_eq!(a.len(), 38);
    let mut out = io::BufWriter::new(io::stdout().lock());
    let mut panel = Vec::new();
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
            panel.push(features::quantize(&features::encode(&view, None).unwrap()));
        }
    }
    let mut scratch = Scratch::default();
    for pair in a.chunks_exact(2) {
        let net = PolicyNetwork::load(Path::new(&pair[0]), &pair[1])
            .unwrap()
            .fast();
        for x in &panel {
            let p = net.strategy(x, 29, &mut scratch);
            assert!(
                p[1] == 0.
                    && p[5] == 0.
                    && p.iter().all(|v| *v >= 0.)
                    && (p.iter().sum::<f64>() - 1.).abs() < 1e-8
            );
            for v in net
                .logits(x, &mut scratch)
                .map(f64::from)
                .into_iter()
                .chain(p)
            {
                assert!(v.is_finite());
                out.write_all(&v.to_le_bytes()).unwrap();
            }
        }
    }
    out.flush().unwrap();
}
