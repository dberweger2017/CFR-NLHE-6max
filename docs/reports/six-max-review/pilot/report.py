"""Aggregate H. Each block contains a shared button and six focal positions."""
import csv
import json
from pathlib import Path
import sys

import numpy as np

from train import ARMS, CHECKS, SEEDS, dcfr

FIELDS = ("adv1375", "net1")
POS = ("BTN", "SB", "BB", "UTG", "HJ", "CO")


def write(path, rows):
    with path.open("x") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(float(v), 6) if isinstance(v, float) else v for k, v in row.items()})


def training(root):
    reports = []
    for seed in SEEDS:
        for arm in ARMS:
            folder = root/"train"/str(seed)/arm
            previous = dcfr.sha_file(folder/"adv-0.npnet")
            for t in range(1, 25):
                r = json.loads((folder/f"{t}.json").read_text())
                assert (seed, arm, t, previous) == (r["seed"], r["arm"], r["t"], r["source"])
                assert r["nodes"] >= 1000000 > r["nodes"]-r["last"]
                previous = dcfr.sha_file(folder/f"adv-{t}.npnet")
                assert previous == r["adv"]
                if t in CHECKS:
                    assert r["avg"] == dcfr.sha_file(folder/f"avg-{t}.npnet")
                for k in ("advantage", "strategy"):
                    counts = r.pop(k+"_streets")
                    assert sum(counts) == r[k]
                    r.update({k+"_"+s: n for s, n in zip(("pre", "flop", "turn", "river"), counts)})
                for k in ("loss", "ce"):
                    for i, v in enumerate(r.pop(k, [""]*4)):
                        r[k+str(i+1)] = v
                reports.append(r)
            for k in ("advantage", "strategy"):
                state = json.loads((folder/k/"state.json").read_text())
                data = np.memmap(folder/k/"rows.u1", dtype=dcfr.dtype(612), mode="r")
                weights = np.memmap(folder/k/"weights.f4", dtype="<f4", mode="r")
                np.testing.assert_array_equal(weights, data["iteration"])
                assert len(data) == state["filled"] == 1000000
                assert state["seen"] == sum(r[k] for r in reports[-24:])
    return reports


def read(path, t):
    n = 4096 if t == 24 else 512
    kinds = ["adv", "avg", "pre", "post"] if t == 24 else ["adv", "avg"]
    names = ["passive", "strategy800"] + [f"{a}-{k}" for a in ARMS for k in kinds]
    if t == 24:
        assert dcfr.sha_file(path) == dcfr.sha_file(path.with_suffix(".replay"))
    with path.open() as f:
        dt = [(k, "S20" if k == "policy" else "i4") for k in f.readline().strip().split(",")]
    x = np.loadtxt(path, delimiter=",", skiprows=1, dtype=dt).reshape(n, 2, len(names), 6)
    assert (x["policy"] == np.array(names, dtype="S20")[None,None,:,None]).all()
    assert (x["pos"] == np.arange(6)).all() and (x["block"] == np.arange(n)[:,None,None,None]).all()
    assert (x["field"] == np.arange(2)[None,:,None,None]).all()
    assert (x["button"] == x["button"][:,:1,:1,:1]).all()
    assert (x["pfr"] <= x["vpip"]).all() and (x["vpip"] <= x["paid"]).all()
    assert (x["fold_pre"] + x["fold_post"] <= x["vpip"]).all()
    assert (x["free_win"] == ((x["paid"] == 0) & (x["chips"] > 0))).all()
    assert not x["paid"][:,:,0].any()
    assert (x["chips"][:,:,0,[0,3,4,5]] == 0).all()
    if t == 24:
        for a in ARMS:
            for k in ("vpip", "pfr", "fold_pre"):
                for left, right in [(a+"-pre", a+"-avg"), (a+"-post", "strategy800")]:
                    np.testing.assert_array_equal(x[k][:,:,names.index(left)], x[k][:,:,names.index(right)])
    return {f: {name: x[:,i,j] for j, name in enumerate(names)} for i, f in enumerate(FIELDS)}


def describe(x):
    r = x["chips"].astype(float)
    entered = x["vpip"].astype(bool)
    return dict(bb=r.mean(), **{k: 100*x[k].mean() for k in ("vpip","pfr","fold_pre","fold_post","free_win")},
                entered_bb=(r*entered).mean(), other_bb=(r*~entered).mean(),
                free_win_bb=(r*x["free_win"]).mean(), fold_pre_bb=(r*x["fold_pre"]).mean(),
                fold_post_bb=(r*x["fold_post"]).mean())


def main(folder):
    assert __debug__
    root = Path(folder)
    out = root/"report"
    out.mkdir()
    write(out/"training.csv", training(root))
    results, positions, comparisons = [], [], []
    for t in CHECKS:
        by_seed = [read(root/"arena"/f"{seed}-{t}.csv", t) for seed in SEEDS]
        for field in FIELDS:
            samples = {name: np.stack([d[field][name] for d in by_seed]) for name in by_seed[0][field]}
            values = {k: v["chips"].mean(2) for k, v in samples.items()}
            for name, x in samples.items():
                meta = dict(t=t, field=field, policy=name)
                for seed, row in zip(SEEDS, x):
                    results.append(dict(**meta, seed=seed, **describe(row)))
                results.append(dict(**meta, seed="mean", **describe(x)))
                if t == 24:
                    for j, pos in enumerate(POS):
                        positions.append(dict(**meta, pos=pos, **describe(x[:,:,j])))
                arm = name.split("-")[0]
                refs = ["zero", "passive", "strategy800", "original-avg"]
                if name.endswith("-avg"):
                    refs += [arm+"-adv"]
                    if t == 24:
                        refs += [arm+"-pre", arm+"-post"]
                for ref in refs:
                    if ref == name:
                        continue
                    d = values[name] - (0 if ref == "zero" else values[ref])
                    means = d.mean(1)
                    se = d.std(1, ddof=1)/np.sqrt(d.shape[1])
                    pooled = np.linalg.norm(se)/3
                    comparisons.append(dict(**meta, ref=ref, delta=means.mean(), se=pooled,
                        seed_sd=means.std(ddof=1), **{f"delta{i+1}": v for i,v in enumerate(means)},
                        **{f"se{i+1}": v for i,v in enumerate(se)},
                        positive=int((means > 0).all() and means.mean() > 2*pooled)))
    write(out/"policies.csv", results)
    write(out/"positions.csv", positions)
    write(out/"contrasts.csv", comparisons)
    for arm in ("fixed", "band"):
        primary = [r for r in comparisons if r["t"] == 24 and r["policy"] == arm+"-avg"
                   and r["ref"] in ("passive", "original-avg")]
        assert len(primary) == 4
        print(arm, "advance" if all(r["positive"] for r in primary) else "hold")


if __name__ == "__main__":
    main(*sys.argv[1:])
