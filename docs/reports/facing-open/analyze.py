"""Express all effects per hundred dealt hands, including unreached decisions."""
import csv
from pathlib import Path
import sys

import numpy as np

SEEDS = (20261213049501, 20261213049502, 20261213049503)
GROUPS = ("clean", "shared", "multiple", "unopened", "limped", "walk")
FIELDS = ("adv1375", "net1")
ACTIONS = ("fold", "check", "call", "minimum", "pot", "maximum")
SEATS = ("BTN", "SB", "BB", "UTG", "HJ", "CO")


def read(path):
    # Every first decision is shared across the six learner variants.
    n = 8192*2*6
    groups = np.empty(n, dtype=int)
    passive = np.empty(n)
    raw = np.zeros((n, 6, 13))
    with path.open() as f:
        for i, line in enumerate(f):
            b, field, seat, group, baseline, *data = line.strip().split(",", 5)
            assert (int(b), int(field), int(seat)) == (i//12, i//6%2, i%6)
            groups[i] = GROUPS.index(group)
            passive[i] = int(baseline)
            if group == "walk":
                assert not data and int(seat) == 2
            else:
                raw[i] = np.fromstring(data[0], sep=",").reshape(6, 13)
    assert i+1 == n and np.isfinite(raw).all()
    p, reward = raw[:,:,1:7], raw[:,:,7:]
    assert (p >= 0).all() and reward.min() >= -10000 and reward.max() <= 50000
    np.testing.assert_allclose(p.sum(2), np.broadcast_to((groups != 5)[:,None], p.shape[:2]), atol=1e-6)
    idx = raw[:,:,:1].astype(int)
    assert (np.take_along_axis(p, idx, 2)[groups != 5] > 0).all()
    sampled = passive - np.take_along_axis(reward, idx, 2).mean((1,2))
    sampled[groups == 5] = 0
    loss = (p * (passive[:,None,None]-reward)).mean(1)
    assert not loss[:,0].any()
    return [x.reshape(8192, 2, 6, -1) for x in (groups, passive, sampled, p.mean(1), loss)]


def save(path, rows):
    with path.open("x") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:round(float(v), 9) if isinstance(v, (float,np.floating)) else v
                        for k,v in row.items()})


def estimate(blocks):
    assert blocks.shape == (3, 8192)
    means = blocks.mean(1)
    se = blocks.std(1, ddof=1)/np.sqrt(8192)
    return dict(loss=means.mean(), conditional_se=np.linalg.norm(se)/3, seed_sd=means.std(ddof=1),
                **{f"seed{i+1}":x for i,x in enumerate(means)},
                **{f"se{i+1}":x for i,x in enumerate(se)})


def main(root):
    assert __debug__
    data = [np.stack(parts) for parts in zip(*(read(root/"arena"/f"{s}.csv") for s in SEEDS))]
    groups, actions, positions, pooled = [], [], [], []
    for field, name in enumerate(FIELDS):
        g, passive, sampled, p, loss = [x[:,:,field] for x in data]
        # Exploratory after reviewing the prefix breakdown. Pool within a deal
        # first so that correlated contributions keep their covariance.
        for a,label in enumerate(ACTIONS):
            pooled.append(dict(field=name, action=label, frequency=p[...,a].mean(),
                               **estimate(loss[...,a].mean(-1))))
        for j, group in enumerate(GROUPS+("all",)):
            mask = (g == j) if group != "all" else np.ones_like(g, dtype=bool)
            n = int(mask.sum())
            blocks = (mask*loss).sum(-1).mean(-1)
            groups.append(dict(field=name, group=group, opportunities=n, frequency=mask.mean(),
                               bb_per_spot=blocks.mean()/mask.mean()/100 if n else "",
                               **estimate(blocks), sampled_loss=(mask*sampled).mean(),
                               passive=(mask*passive).mean(), learner=(mask*passive).mean()-blocks.mean()))
            if group in ("all", "walk"):
                continue
            for a,label in enumerate(ACTIONS):
                weights = mask[...,0]*p[...,a]
                contribution = mask[...,0]*loss[...,a]
                actions.append(dict(field=name, group=group, action=label,
                                    share=weights.sum()/n if n else "",
                                    **estimate(contribution.mean(-1))))
            for k,seat in enumerate(SEATS):
                reached = mask[:,:,k,0]
                value = reached*loss[:,:,k].sum(-1)
                positions.append(dict(field=name, group=group, position=seat,
                                      frequency_at_seat=reached.mean(),
                                      bb_per_spot=value.sum()/reached.sum()/100 if reached.any() else "",
                                      **estimate(value/6)))
        for table in (groups, actions, positions, pooled):
            subtotal = sum(r["loss"] for r in table if r["field"]==name and r.get("group")!="all")
            assert abs(subtotal-groups[-1]["loss"]) < 1e-8
    out = root/"summary"
    out.mkdir()
    for filename, rows in (("groups",groups), ("actions",actions), ("positions",positions),
                           ("pooled",pooled)):
        save(out/f"{filename}.csv", rows)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
