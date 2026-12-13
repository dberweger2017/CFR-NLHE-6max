"""Aggregate PR494 tree and policy opportunities. No model files required."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np


def blocks(m):
    return m.reshape(8, 512).sum(1)


def trees(path):
    data = np.genfromtxt(path, delimiter=",", names=True, dtype=None, encoding="utf-8")
    assert len(data) == 5 * 4096
    report = {}
    for arm in ("original", "wide6", "fixed", "band", "short"):
        rows = data[data["arm"] == arm]
        np.testing.assert_array_equal(rows["deal"], np.arange(4096))
        if arm != "original":
            assert (rows["seats"] == 6).all()
        nodes = rows["nodes"]
        counts = {k: np.stack([rows[k+s] for s in "pftr"], axis=1) for k in "adsh"}
        assert (counts["d"] <= counts["a"]).all() and (counts["h"] <= counts["s"]).all()
        assert arm != "short" or counts["d"].sum()+counts["h"].sum() == 0
        deep = counts["d"].sum(1)
        report[arm] = {
            "six_starts": int((rows["seats"] == 6).sum()),
            "nodes": int(nodes.sum()), "mean_nodes": nodes.mean(),
            "median_p95_p99_max": np.percentile(nodes, [50, 95, 99, 100]).tolist(),
            "past_bound": int(rows["sampled"].sum()),
            "street_counts": {k: v.sum(0).tolist() for k, v in counts.items()},
            "deep_per_million": 1e6*deep.sum()/nodes.sum(),
            "block_density": (1e6*blocks(deep)/blocks(nodes)).tolist(),
            "starts_with_deep": int((deep > 0).sum()),
        }
    return report


def actions(path):
    with path.open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2*2*3*4096
    report = {}
    for arm in ("short", "fixed"):
        for spot in ("open", "facing"):
            out = report[f"{arm}-{spot}"] = {}
            strategies = []
            for name in ("net1", "avg800", "adv1375"):
                subset = [r for r in rows if (r["arm"], r["spot"], r["model"]) == (arm, spot, name)]
                assert [int(r["deal"]) for r in subset] == list(range(4096))
                p = np.array([[float(r[k]) for k in ("fold", "check", "call", "min", "pot", "jam")]
                              for r in subset])
                np.testing.assert_allclose(p.sum(1), 1., atol=1e-6)
                assert (p >= 0).all() and (p[:, 1] == 0).all()
                strategies.append(p)
                out[name] = {"mean": p.mean(0).tolist(), "top": np.bincount(p.argmax(1), minlength=6).tolist()}
            a, b, _ = strategies
            out["strategy_tv"] = np.abs(a-b).sum(1).mean()/2
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    names = ("roots.csv", "trees.csv", "policies.csv")
    hashes = {name: hashlib.sha256((folder/name).read_bytes()).hexdigest() for name in names}
    print(json.dumps(dict(trees=trees(folder/"trees.csv"), actions=actions(folder/"policies.csv"),
                          hashes=hashes), allow_nan=False, indent=2))
