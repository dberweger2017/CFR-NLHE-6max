//! Reuse the complete PR498 block with #504's final policies.
#[allow(dead_code)]
mod previous {
    include!("previous.rs");
}
use hu20_trainer::{cards::EquityTables, policy_network::PolicyNetwork};
use rayon::prelude::*;
use std::{
    io::{BufWriter, Write},
    path::Path,
};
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
    let old = Path::new(&a[3]).join(&a[4]).join("band");
    let new = Path::new(&a[6]).join(&a[4]);
    let read =
        |file| serde_json::from_slice::<serde_json::Value>(&std::fs::read(file).unwrap()).unwrap();
    let before = read(old.join("branches.json"));
    let after = read(new.join("runs.json"));
    assert_eq!(before["k"], after["k"]);
    let t = after["k"].as_u64().unwrap() + 3;
    for name in [
        "control",
        "order1",
        "order2",
        "order3",
        "retention1",
        "retention2",
        "retention3",
    ] {
        // For the untouched historical network, immediate and fixed are identical.
        for mode in ["fixed", "self", "delay"] {
            if name == "control" && mode == "self" {
                continue;
            }
            let (folder, record) = if mode == "delay" {
                (new.join(name), &after["branches"][name][2])
            } else {
                (
                    old.join(format!("{name}-{mode}")),
                    &before["branches"][name][mode][2],
                )
            };
            let pin = record["model"].as_str().unwrap();
            let file = folder.join(format!("adv-{t}.npnet"));
            nets.push(Some(PolicyNetwork::load(&file, pin).unwrap().fast()));
        }
    }
    assert_eq!(nets.len(), 22);
    let mut out = BufWriter::new(std::fs::File::create_new(&a[5]).unwrap());
    for start in (0..8192).step_by(32) {
        let batch: Vec<_> = (start..start + 32)
            .into_par_iter()
            .map(|i| previous::block(seed + 8000000, i, &nets, &fields, &tables))
            .collect();
        for block in batch {
            // Only the six rotated whole hands are endpoints in this study.
            for line in block.lines().filter(|s| s.split(',').nth(2) != Some("6")) {
                writeln!(out, "{line}").unwrap();
            }
        }
    }
    out.flush().unwrap();
}
