"""Re-score the original PR490 draws, without refitting any network."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from scripts.neural_target_noise import read, regret_match, stats


def compare(rows):
    # The two directions share draws. Reduce to one contrast per deal before
    # estimating uncertainty, including deals where the strategy never moves.
    data = np.asarray([r["regrets"] for r in rows], dtype=np.float64)
    mask = (np.array([r["legal"] for r in rows])[:, None] >> np.arange(6)) & 1
    if data.shape != (len(rows), 32, 6) or not np.isfinite(data).all() or not mask.any(1).all():
        raise ValueError("Invalid probe")
    scores = []
    for side in (0, 1):
        fit = data[:, side::2]
        test = data[:, 1-side::2].mean(1)
        p, q, ref = [regret_match(x, mask.astype(bool)) for x in
                     (fit[:, 0], fit[:, :8].mean(1), test)]
        scores.append(np.stack([abs(p-ref).sum(1)/2, abs(q-ref).sum(1)/2,
                                ((q-p)*test).sum(1)], axis=1))
    tv1, tv8, value = np.mean(scores, axis=0).T
    return dict(deals=len(rows), tv1=tv1.mean(), tv8=tv8.mean(), gain_bb=value.mean(),
                se_bb=value.std(ddof=1)/np.sqrt(len(rows)))


def analyze(folder, reference):
    entries = {r["run"]: r for r in json.loads(reference.read_text())["runs"]}
    results = {}
    for net in ("late", "uniform"):
        for street in range(4):
            name = f"{net}-b3-8-s{street}.jsonl.gz"
            path = folder / name
            rows = read(path)
            old = entries[name]
            if len(set(r["deal"] for r in rows)) != len(rows):
                raise ValueError("Repeated deal")
            result = {"sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
            for group in ("all", "3", "4", "5", "6"):
                sample = rows if group == "all" else [r for r in rows if r["players"] == int(group)]
                expected = old["all"] if group == "all" else old["by_players"][group]
                measured = stats(sample)
                for key, x in expected.items():
                    np.testing.assert_allclose(measured[key], x, rtol=1e-10, atol=1e-10)
                result[group] = compare(sample)
            results[name] = result
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("reference", type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze(args.folder, args.reference), allow_nan=False, indent=2))
