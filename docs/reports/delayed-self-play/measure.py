"""Measure learner dispersion and paired whole-hand payoffs in the band histories."""
from itertools import combinations
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "multi-update-forks"))
from analyze import FIELDS, SOURCES, NAMES, SEEDS, FIRST, dcfr, save, tv


def panel(folder, count):
    data = np.fromfile(folder / "panel.bin", dtype="<f8").reshape(count, 1326, 12)
    assert np.isfinite(data).all()
    p = data[..., 6:]
    np.testing.assert_allclose(p.sum(-1), 1)
    assert (p >= 0).all() and not p[..., [1, 5]].any()
    return p


def trajectory(folder, prior, seed, k, fits, rows):
    old = panel(prior, 46)
    new = panel(folder, 21).reshape(7, 3, 1326, 6)
    before = json.loads((prior / "branches.json").read_text())
    after = json.loads((folder / "runs.json").read_text())
    assert k == after["k"] == before["k"]
    for i, name in enumerate(NAMES):
        ref = before["branches"][name]["self" if i else "fixed"]
        runs = after["branches"][name]
        for j, r in enumerate(runs):
            t = k + j + 1
            assert r["t"] == t and r["nodes"] >= 1000000
            assert r["source"] == (runs[j-1]["model"] if j else ref[0]["source"])
            assert r["teacher"] == (runs[0]["source"] if j < 2 else r["source"])
            assert r["model"] == dcfr.sha_file(folder / name / f"adv-{t}.npnet")
            baseline = old[8 + 7*(i-1) + j if i else j+1]
            if j == 0:
                np.testing.assert_array_equal(new[i, j], baseline)
            fits.append(dict(seed=seed, name=name, step=j+1, t=t, teacher=r["teacher_k"],
                             nodes=r["nodes"], starts=r["starts"], immediate_nodes=ref[j]["nodes"],
                             immediate_starts=ref[j]["starts"], entry=1-new[i,j,:,0].mean(),
                             immediate_entry=1-baseline[:,0].mean(), matched=tv(new[i,j], baseline),
                             model=r["model"]))
    for s, source in enumerate(SOURCES):
        idx = 4 + 7*np.arange(3*s, 3*s+3)
        for step in range(4):
            fixed = old[idx + step]
            immediate = old[idx + step + 3] if step else fixed
            delayed = new[1+3*s:4+3*s, step-1] if step else fixed
            row = dict(seed=seed, source=source, step=step)
            for key, policies in zip(("fixed", "immediate", "delayed"), (fixed, immediate, delayed)):
                row[key] = np.mean([tv(a,b) for a,b in combinations(policies, 2)])
                row[key+"_entry"] = 1-policies[...,0].mean()
            row["reduction"] = row["immediate"] - row["delayed"]
            row["matched"] = tv(immediate, delayed)
            rows.append(row)


def games(path):
    raw = np.loadtxt(path, delimiter=",", dtype=np.int32).reshape(8192, 2, 6, 69)
    for i, n in enumerate((8192, 2, 6)):
        assert (raw[..., i] == np.arange(n).reshape([n if j == i else 1 for j in range(3)])).all()
    x = raw[..., 3:].reshape(8192, 2, 6, 22, 3)
    assert x[...,0].min() >= -10000 and x[...,0].max() <= 50000
    assert (x[...,1] >= x[...,2]).all() and not x[:,:,:,0,1:].any()
    np.testing.assert_array_equal(x[:,0,3,:,1], x[:,1,3,:,1])
    return x[...,0].mean(2)


def arena(root):
    bank = np.stack([games(root / "arena" / f"{seed}.csv") for seed in SEEDS])
    rows = []
    for i, field in enumerate(FIELDS):
        chips = bank[:,:,i]
        paths = dict(passive=chips[:,:,0], strategy=chips[:,:,1],
                     natural_immediate=chips[:,:,2], natural_delayed=chips[:,:,3])
        pairs = [("natural_delayed", "natural_immediate")]
        for group, start, end in (("order",4,13), ("retention",13,22), ("both",4,22)):
            for offset, mode in enumerate(("fixed", "immediate", "delayed")):
                paths[group+"_"+mode] = chips[:,:,start+offset:end:3].mean(-1)
            pairs.append((group+"_delayed", group+"_immediate"))
        for a,b in [(a,"zero") for a in paths] + [(a,"passive") for a in paths if a!="passive"] + pairs:
            # One chip per hand equals one BB per hundred hands.
            d = paths[a] - (0 if b == "zero" else paths[b])
            means = d.mean(1)
            se = d.std(1, ddof=1) / np.sqrt(d.shape[1])
            rows.append(dict(field=field, policy=a, ref=b, mean=means.mean(),
                             conditional_se=np.linalg.norm(se)/3, seed_sd=means.std(ddof=1),
                             **{f"seed{j+1}":v for j,v in enumerate(means)},
                             **{f"se{j+1}":v for j,v in enumerate(se)}))
    return rows


if __name__ == "__main__":
    assert __debug__
    root, previous = map(Path, sys.argv[1:])
    fits, rows, means = [], [], []
    for seed, starts in zip(SEEDS, FIRST):
        trajectory(root/"data"/str(seed), previous/"data"/str(seed)/"band", seed, starts[2], fits, rows)
    assert len(fits) == 63
    for source in SOURCES:
        for step in range(4):
            group = [r for r in rows if r["source"] == source and r["step"] == step]
            values = {key:np.mean([r[key] for r in group]) for key in group[0]
                      if key not in ("seed", "source", "step")}
            means.append(dict(source=source, step=step, **values,
                              reduction_sd=np.std([r["reduction"] for r in group], ddof=1)))
    out = root/"summary"
    out.mkdir()
    save(out/"models.csv", fits)
    save(out/"trajectories.csv", rows)
    save(out/"means.csv", means)
    save(out/"returns.csv", arena(root))
