//! Evaluate the preselected networks on the unmodified byte inputs from replay.
use hu20_trainer::policy_network::{PolicyNetwork, Scratch};
use std::io::{self, Read, Write};
use std::path::Path;
fn main() {
    let args: Vec<_> = std::env::args().collect();
    let mut x = Vec::new();
    io::stdin().read_to_end(&mut x).unwrap();
    assert!(!x.is_empty() && x.len() % 612 == 0);
    let mut out = io::BufWriter::new(io::stdout().lock());
    for k in &args[2..] {
        let dir = Path::new(&args[1]);
        let meta: serde_json::Value =
            serde_json::from_slice(&std::fs::read(dir.join(format!("{k}.json"))).unwrap()).unwrap();
        let net = PolicyNetwork::load(
            &dir.join(format!("adv-{k}.npnet")),
            meta["adv"].as_str().unwrap(),
        )
        .unwrap()
        .fast();
        let mut scratch = Scratch::default();
        for row in x.chunks_exact(612) {
            for z in net.logits(row, &mut scratch) {
                assert!(z.is_finite());
                out.write_all(&z.to_le_bytes()).unwrap();
            }
        }
    }
    out.flush().unwrap();
}
