"""Price first-action substitutions by holding every other probability fixed."""
import csv
from pathlib import Path
import sys

import numpy as np

SEEDS = (20261213049501, 20261213049502, 20261213049503)
BLOCKS = 32768
FIELDS = ("adv1375", "net1")
POLICIES = ("primary", "untouched", "current24", "average24", "strategy800")
SITUATIONS = ("clean", "shared", "multiple", "unopened", "limped", "walk")
SEATS = ("BTN", "SB", "BB", "UTG", "HJ", "CO")
MOVES = ("passive", "call", "pot")


def price(raw, mask, reference):
    # Rows are seat rotations. Each has ten learners and six menu labels.
    legal = (mask[:, None] >> np.arange(6)) & 1
    walk = mask == 0
    free = legal[:, 1].astype(bool)
    assert (legal[:, 0] + legal[:, 1] == ~walk).all()
    assert (legal[:, 2] == legal[:, 0]).all()
    p, chips = raw[:, :, 1:7], raw[:, :, 7:]
    assert np.isfinite(raw).all() and (p >= 0).all()
    assert not (p * (1-legal[:, None, :])).any()
    assert chips.min() >= -10000 and chips.max() <= 50000
    assert (chips[legal[:, 0] == 1, :, 0] == reference[legal[:, 0] == 1, None]).all()
    np.testing.assert_allclose(p.sum(2)+walk[:, None], 1, atol=1e-6)
    selected = raw[:, :, :1].astype(int)
    assert (np.take_along_axis(p, selected, 2)[~walk] > 0).all()
    sampled = np.take_along_axis(chips, selected, 2)[:, :, 0]
    baseline = (p*chips).sum(2)
    sampled[walk] = baseline[walk] = reference[walk, None]
    minimum = chips[:, :, 3]
    weight = p[:, :, 3]
    passive = np.where(free[:, None], chips[:, :, 1], chips[:, :, 0])
    call = np.where(free[:, None], chips[:, :, 1], chips[:, :, 2])
    available = legal[:, 4:5]
    scores = np.stack((baseline, weight*(passive-minimum), weight*(call-minimum),
                       weight*available*(chips[:, :, 4]-minimum), weight,
                       weight*(1-available), sampled), axis=-1)
    # Replicates are averaged within a deal. Each control remains separate.
    return np.concatenate((scores[:, :6].mean(1, keepdims=True), scores[:, 6:]), axis=1)


def read(path):
    chunk = 512*12
    n = BLOCKS*12
    result = np.empty((n, 5, 7))
    groups = np.empty(n, dtype=np.int8)
    masks = np.zeros(n, dtype=np.uint8)
    refs = np.empty(n)
    with path.open() as f:
        for start in range(0, n, chunk):
            raw = np.zeros((chunk, 10, 13))
            for j in range(chunk):
                i = start+j
                b, field, seat, group, ref, *rest = next(f).strip().split(",", 6)
                assert (int(b), int(field), int(seat)) == (i//12, i//6%2, i%6)
                groups[i] = SITUATIONS.index(group)
                refs[i] = int(ref)
                if group == "walk":
                    assert not rest and int(seat) == 2
                else:
                    masks[i] = int(rest[0])
                    assert 0 < masks[i] < 64
                    assert bool(masks[i] & 2) == (seat == "2" and group == "limped")
                    raw[j] = np.fromstring(rest[1], sep=",").reshape(10, 13)
            sl = slice(start, start+chunk)
            result[sl] = price(raw, masks[sl], refs[sl])
        assert not f.read()
    return tuple(a.reshape(BLOCKS, 2, 6, *a.shape[1:]) for a in (result, groups, masks, refs))


def estimate(x):
    assert x.shape == (3, BLOCKS) and np.isfinite(x).all()
    means = x.mean(1)
    se = x.std(1, ddof=1)/np.sqrt(BLOCKS)
    return dict(mean=means.mean(), conditional_se=np.linalg.norm(se)/3, seed_sd=means.std(ddof=1),
                **{f"seed{i+1}":v for i,v in enumerate(means)},
                **{f"se{i+1}":v for i,v in enumerate(se)})


def save(path, rows):
    with path.open("x") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:round(float(v), 9) if isinstance(v, (float,np.floating)) else v
                        for k,v in row.items()})


def analyze(root):
    assert __debug__
    bank, groups, masks, refs = [np.stack(parts) for parts in zip(*(
        read(root/"arena"/f"{seed}.csv") for seed in SEEDS))]
    returns, details, coverage = [], [], []
    for f, field in enumerate(FIELDS):
        check_fold = refs[:, :, f].mean(-1)
        for k, policy in enumerate(POLICIES):
            meta = dict(field=field, policy=policy)
            scores = bank[:, :, f, :, k, :]
            base, passive, call, pot, weight, missing, sampled = scores.mean(2).transpose(2, 0, 1)
            levels = dict(original=base, passive=base+passive, call=base+call, pot=base+pot,
                          check_fold=check_fold, sampled=sampled)
            pairs = [(a, "zero") for a in levels]
            pairs.extend((a, "check_fold") for a in ("original", *MOVES))
            pairs.extend((a, "original") for a in MOVES)
            pairs.extend((a, "passive") for a in ("call", "pot"))
            for a,b in pairs:
                diff = levels[a] - (0 if b == "zero" else levels[b])
                returns.append(dict(**meta, action=a, ref=b, **estimate(diff)))
            coverage.append(dict(**meta, frequency=weight.mean(), unavailable=missing.mean(),
                                 pot_coverage=1-missing.sum()/weight.sum() if weight.sum() else ""))
            if k:
                continue
            splits = {
                "situation": {s: groups[:, :, f] == i for i,s in enumerate(SITUATIONS)},
                "position": {s: np.arange(6) == i for i,s in enumerate(SEATS)},
                "menu": {"fold": (masks[:, :, f] & 1) != 0, "free": (masks[:, :, f] & 2) != 0},
            }
            for split, cases in splits.items():
                for j, action in enumerate(MOVES, 1):
                    total = np.zeros_like(base)
                    for name, mask in cases.items():
                        effect = (mask*scores[..., j]).mean(-1)
                        total += effect
                        details.append(dict(field=field, split=split, name=name, action=action,
                                            mass=(mask*scores[..., 4]).mean(), **estimate(effect)))
                    np.testing.assert_allclose(total, levels[action]-base, atol=1e-8)
    out = root/"summary"
    out.mkdir()
    for name, rows in (("returns", returns), ("details", details), ("coverage", coverage)):
        save(out/f"{name}.csv", rows)


if __name__ == "__main__":
    analyze(Path(sys.argv[1]))
