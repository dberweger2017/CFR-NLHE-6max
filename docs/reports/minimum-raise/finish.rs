{
    let pilot = Path::new(&a[6]).join(&a[4]).join("band");
    let receipt = |update| {
        serde_json::from_slice::<serde_json::Value>(
            &std::fs::read(pilot.join(format!("{update}.json"))).unwrap(),
        )
        .unwrap()
    };
    let original = receipt(t);
    assert_eq!(original["adv"], rec["branches"]["control"]["fixed"][2]["model"]);
    let last = receipt(24);
    for (name, pin) in [
        (format!("adv-{t}"), &original["adv"]),
        ("adv-24".into(), &last["adv"]),
        ("avg-24".into(), &last["avg"]),
    ] {
        nets.push(
            PolicyNetwork::load(&pilot.join(format!("{name}.npnet")), pin.as_str().unwrap())
                .unwrap()
                .fast(),
        );
    }
    nets.push(load(
        "strategy800-s4000",
        "2012022d2c170932b61a7ae7bdfe12de867ebea9c131ce4d7c577be0f0135835",
    ));
    assert_eq!(nets.len(), 10);
    let mut out = BufWriter::new(std::fs::File::create_new(&a[5]).unwrap());
    for base in (0..32768).step_by(32) {
        let batch: Vec<_> = (base..base + 32)
            .into_par_iter()
            .map(|i| block(seed + 10000000, i, &nets, &fields, &tables))
            .collect();
        for b in batch {
            write!(out, "{b}").unwrap();
        }
    }
    out.flush().unwrap();
}
