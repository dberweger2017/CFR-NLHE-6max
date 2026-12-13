"""One-step advantage transfer with common test traversals. Never exports a player."""
import csv
import json
from pathlib import Path
import sys

import numpy as np
import torch

from scripts import neural_deep_cfr as dcfr
from scripts.neural_target_noise import regret_match

ARMS = ("original", "wide6", "fixed", "band")
SEEDS = (49401, 49402, 49403)


def read(folder, split, arm, test_starts=2048):
    path = folder / f"{split}-{arm}.bin"
    arr = np.memmap(path, dtype=[("start", "<u8"), ("row", dcfr.dtype(612))], mode="r")
    with (folder / "traversals.csv").open() as f:
        audit = [r for r in csv.DictReader(f) if (r["split"], r["arm"]) == (split, arm)]
    n = len(audit)
    assert [int(r["start"]) for r in audit] == list(range(n))
    nodes = sum(int(r["nodes"]) for r in audit)
    if split == "train":
        assert nodes >= 1_600_000 > nodes - int(audit[-1]["nodes"])
    else:
        assert n == test_starts
    groups = np.repeat(np.arange(n), [int(r["rows"]) for r in audit])
    np.testing.assert_array_equal(groups, arr["start"])
    x = arr["row"]
    assert (x["kind"] == 0).all() and (x["iteration"] == 1375).all()
    assert arm == "original" or (x["players"] == 6).all()
    assert (x["street"] < 4).all() and np.isfinite(x["targets"]).all()
    mask = dcfr.legal_mask(x["legal"])
    assert mask.any(1).all() and (x["targets"][~mask] == 0).all()
    meta = dict(sha256=dcfr.sha_file(path), starts=n, rows=len(x), nodes=nodes)
    return x, groups, meta


def fit(rows, seed):
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    model = dcfr.network(torch, 612, [512, 256, 128])
    opt = torch.optim.AdamW(model.parameters(), lr=0.001, weight_decay=0.01)
    schedule = torch.optim.lr_scheduler.CosineAnnealingLR(opt, 512)
    for _ in range(512):
        sample = rows[rng.integers(len(rows), size=1024)]
        x = torch.from_numpy(sample["features"].astype(np.float32)/255.)
        y = torch.from_numpy(sample["targets"].copy())
        legal = torch.from_numpy(dcfr.legal_mask(sample["legal"]))
        value = dcfr.loss(torch, "advantage", model(x), y, legal, torch.ones(len(x)))
        if not torch.isfinite(value):
            raise ValueError("Nonfinite loss")
        opt.zero_grad(set_to_none=True)
        value.backward()
        opt.step()
        schedule.step()
    return model.eval()


@torch.no_grad()
def measure(model, test):
    pred = np.concatenate([model(torch.from_numpy(test["features"][i:i+4096].astype(np.float32)/255.)).numpy()
                           for i in range(0, len(test), 4096)]).astype(float)
    assert np.isfinite(pred).all()
    legal = dcfr.legal_mask(test["legal"])
    probs = regret_match(pred, legal)
    np.testing.assert_allclose(probs.sum(1), 1)
    assert (probs[~legal] == 0).all()
    target = test["targets"]
    value = (probs*target).sum(1)
    error = np.where(legal, (pred-target)**2, 0).sum(1)
    fallback = ~((pred > 0) & legal).any(1)
    return value, dict(bb=value.mean(), mse=error.mean(), nonpositive=fallback.mean(),
                       top=np.bincount(probs.argmax(1), minlength=6).tolist(),
                       street_bb=[value[test["street"] == j].mean() for j in range(4)])


def contrast(values, reference, groups, starts=2048):
    diff = np.array(values)-np.array(reference)
    per_row = diff.mean(0)
    # Cluster the row-weighted ratio by deal, including deals without records.
    sums = np.bincount(groups, weights=per_row-per_row.mean(), minlength=starts)
    se = sums.std(ddof=1)*np.sqrt(len(sums))/len(per_row)
    changes = diff.mean(1)
    return dict(changes=changes.tolist(), mean=per_row.mean(), conditional_se=se,
                screen=bool((changes > 0).all() and per_row.mean() > 2*se))


def main(folder):
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    tests = {k: read(folder, "test", k) for k in ARMS[1:]}
    out = dict(torch=torch.__version__, numpy=np.__version__, seeds=SEEDS, training={},
               tests={k: dict(data=v[2], fits={}, contrasts={}) for k, v in tests.items()})
    values = {k: {a: [] for a in ARMS} for k in tests}
    for arm in ARMS:
        train, _, meta = read(folder, "train", arm)
        out["training"][arm] = meta
        for seed in SEEDS:
            model = fit(train, seed)
            for k, (test, _, _) in tests.items():
                scores, stats = measure(model, test)
                values[k][arm].append(scores)
                out["tests"][k]["fits"].setdefault(arm, []).append(stats)
            print(arm, seed, "complete", file=sys.stderr, flush=True)
    for k, (_, groups, _) in tests.items():
        for arm in ARMS[1:]:
            out["tests"][k]["contrasts"][arm] = contrast(values[k][arm], values[k]["original"], groups)
    print(json.dumps(out, indent=2, allow_nan=False))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
