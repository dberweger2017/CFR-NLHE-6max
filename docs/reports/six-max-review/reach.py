"""Fresh-bank opportunity check. Requires reach.sh outputs."""
import json
from pathlib import Path
import sys

import numpy as np
import torch

from transfer import ARMS, contrast, fit, measure, read

BANKS = (20261213049411, 20261213049413, 20261213049415)
STARTS = 8192


def bank_scores(folder, seed):
    test, deals, metadata = read(folder, "test", "fixed", STARTS)
    streets = test["street"]
    assert np.unique(deals*4 + streets).size == len(test)
    out = dict(test=metadata, reached=np.bincount(streets, minlength=4).tolist(),
               fit_seed=seed, training={}, fits={}, contrasts={})
    values = {}
    for arm in ARMS:
        train, _, info = read(folder, "train", arm)
        out["training"][arm] = info
        values[arm], out["fits"][arm] = measure(fit(train, seed), test)
        print(folder.name, arm, "complete", file=sys.stderr, flush=True)
    for arm in ARMS[1:]:
        def paired(mask):
            stats = contrast([values[arm][mask]], [values["original"][mask]], deals[mask], STARTS)
            return [stats["mean"], stats["conditional_se"]]
        out["contrasts"][arm] = dict(all_rows=paired(streets < 4),
                                     streets=[paired(streets == j) for j in range(4)])
    return out


def combine(banks):
    summary = {}
    for arm in ARMS[1:]:
        stats = np.array([b["contrasts"][arm]["all_rows"] for b in banks])
        se = np.linalg.norm(stats[:, 1])/len(banks)
        avg = stats[:, 0].mean()
        summary[arm] = dict(mean=avg, conditional_se=se)
        if arm == "fixed":
            summary[arm]["advance"] = bool((stats[:, 0] > 0).all() and avg > 2*se)
    return summary


if __name__ == "__main__":
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    banks = [bank_scores(Path(sys.argv[1])/str(b), b % 100000) for b in BANKS]
    print(json.dumps(dict(banks=banks, summary=combine(banks)), indent=2, allow_nan=False))
