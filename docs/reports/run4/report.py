"""Aggregate complete paired deals. Only update 128 averages decide advancement."""
import csv
import json
from pathlib import Path
import sys

import numpy as np

from run4 import CHECKS, SEEDS, dcfr

FIELDS = ("adv1375", "net1")
HEADER = "block,button,field,policy,pos,chips,vpip,pfr,fold_pre,fold_post,free_win,paid,first"


def save(path, rows):
    with path.open("x") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:round(float(v), 9) if isinstance(v, (float,np.floating)) else v
                             for k,v in row.items()})


def training(root):
    totals, checkpoints = [], []
    for seed in SEEDS:
        for arm in ("A","B"):
            folder = root/"train"/str(seed)/arm
            pin = dcfr.sha_file(folder/"adv-0.npnet")
            values = dict.fromkeys(("nodes","starts","advantage","strategy","draws","pre_draws"), 0)
            for t in range(1,129):
                info = json.loads((folder/f"{t}.json").read_text())
                assert (info["seed"], info["arm"], info["t"], info["source"]) == (seed,arm,t,pin)
                if t == 1:
                    if arm == "A":
                        first = pin, info["stream"]
                    else:
                        assert first == (pin, info["stream"])
                assert info["nodes"] >= 1000000 > info["nodes"]-info["last"]
                assert info["draws"] == 256*1024
                assert arm == "A" or info["pre_draws"] == 256*256
                for key in values:
                    values[key] += info[key]
                for kind in ("strategy", "advantage"):
                    assert sum(info[kind+"_streets"]) == info[kind]
                    assert info[kind+"_retained"] == min(values[kind],1000000)
                pin = dcfr.sha_file(folder/f"adv-{t}.npnet")
                assert pin == info["adv"]
                if t in CHECKS:
                    assert dcfr.sha_file(folder/f"avg-{t}.npnet") == info["avg"]
                    checkpoints.append(dict(seed=seed, arm=arm, update=t, current=pin,
                                            average=info["avg"], preflop=info["pre_draws"]/info["draws"]))
            totals.append(dict(seed=seed, arm=arm, **values, preflop=values["pre_draws"]/values["draws"]))
    return totals, checkpoints


def read(path, names, n):
    dtype = [(k,"S16" if k=="policy" else "i4") for k in HEADER.split(",")]
    with path.open() as f:
        assert next(f).strip() == HEADER
        data = np.loadtxt(f, delimiter=",", dtype=dtype).reshape(n,2,len(names),6)
    assert (data["block"] == np.arange(n)[:,None,None,None]).all()
    assert (data["field"] == np.arange(2)[None,:,None,None]).all()
    assert (data["policy"] == np.array(names, dtype="S16")[None,None,:,None]).all()
    assert (data["pos"] == np.arange(6)).all()
    button = data["button"]
    assert (button == button[:,:1,:1,:1]).all() and button.min() >= 0 and button.max() < 6
    assert data["chips"].min() >= -10000 and data["chips"].max() <= 50000
    assert (data["pfr"] <= data["vpip"]).all() and not data["vpip"][:,:,0].any()
    assert (data["first"][:,:,0] == -1).all()
    assert (data["first"][:,:,1:,3] == data["first"][:,:1,1:,3]).all()
    assert ((data["first"] != 3) | (data["pfr"] == 1)).all()
    # Summarize only after matching the passive payout on the very same seat.
    chips = data["chips"]
    minimum = data["first"] == 3
    return np.stack((chips, data["vpip"], data["pfr"], data["first"] >= 2,
                     minimum, minimum*(chips-chips[:,:,:1])), axis=-1).mean(3)


def estimate(x):
    means = x.mean(1)
    errors = x.std(1, ddof=1)/np.sqrt(x.shape[1])
    return dict(mean=means.mean(), conditional_se=np.linalg.norm(errors)/5,
                seed_sd=means.std(ddof=1), positive=int((means > 0).sum()),
                **{f"seed{i+1}":v for i,v in enumerate(means)},
                **{f"se{i+1}":v for i,v in enumerate(errors)})


def checkpoint(root, t, seeds=SEEDS):
    n = 16384 if t == 128 else 2048
    names = ["passive", "strategy800"]
    for arm in ("A","B"):
        names.extend([arm+"-adv", arm+"-avg"])
        if t == 128:
            names.extend([arm+"-pre", arm+"-post"])
    bank = np.stack([read(root/"arena"/f"{seed}-{t}.csv", names, n) for seed in seeds])
    rows = []
    for f, field in enumerate(FIELDS):
        levels = dict(zip(names, bank[:,:,f,:,0].transpose(2,0,1)))
        for j, name in enumerate(names):
            meta = dict(update=t, field=field, policy=name)
            vpip, pfr, entry, freq, contribution = bank[:,:,f,j,1:].mean((0,1))
            rows.append(dict(**meta, ref="zero", **estimate(levels[name]), vpip=vpip, pfr=pfr,
                             first_entry=entry, first_minimum=freq, minimum_vs_passive=contribution))
            if j < 2:
                continue
            refs = ["passive","strategy800"]
            if name.startswith("B-"):
                refs.append("A"+name[1:])
            for ref in refs:
                rows.append(dict(**meta, ref=ref, **estimate(levels[name]-levels[ref])))
    return rows


if __name__ == "__main__":
    assert __debug__
    root = Path(sys.argv[1])
    totals, pins = training(root)
    out = root/"summary"
    out.mkdir()
    save(out/"training.csv", totals)
    save(out/"checkpoints.csv", pins)
    for t in CHECKS:
        rows = checkpoint(root,t)
        save(out/f"update-{t}.csv", rows)
        print(t, [(r["field"],round(r["mean"],2)) for r in rows
                  if r["policy"]=="B-avg" and r["ref"]=="A-avg"], flush=True)
