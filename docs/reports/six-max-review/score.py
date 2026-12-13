"""Score independent hidden deals versus repeated action draws at a frozen opening."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np


def policy(regrets):
    # Input ordering is fold/call/minimum/pot, the legal subset of labels 0..5.
    pos = np.maximum(0, regrets)
    total = pos.sum(-1, keepdims=True)
    best = np.eye(4)[regrets.argmax(-1)]
    return np.divide(pos, total, out=best, where=total > 0)


def score(path):
    data = np.loadtxt(path, delimiter=",", skiprows=1)
    if not np.isfinite(data).all() or (data[:, 4] <= 0).any():
        raise ValueError("Invalid observations")
    # Index every expected ordered observation before selecting any contrasts.
    combos = np.array([6 if k//13 == k%13 else 4 if k//13 < k%13 else 12 for k in range(169)])
    ids = [(world, rep) for world in range(256)
           for rep in range(8 if world < 128 and world%32 < 4 else 1)]
    rows = data.reshape(169, len(ids), 9)
    np.testing.assert_array_equal(rows[:, :, 0], np.repeat(np.arange(169)[:, None], len(ids), 1))
    np.testing.assert_array_equal(rows[:, :, 1], np.repeat(combos[:, None], len(ids), 1))
    np.testing.assert_array_equal(rows[:, :, 2:4], np.tile(ids, (169, 1, 1)))
    weights = combos / 1326
    fresh = rows[:, (rows[0, :, 2] < 128) & (rows[0, :, 3] == 0)].reshape(169, 4, 32, 9)
    repeated = rows[:, :240].reshape(169, 4, 60, 9)[:, :, :32]
    np.testing.assert_array_equal(fresh[:, :, :4], repeated[:, :, ::8])
    test = rows[:, 240:, 5:]
    assert test.shape == (169, 128, 4)
    a, b = [policy(arm[:, :, :, 5:].mean(2)) for arm in (fresh, repeated)]
    # Each test deal is shared by all construction blocks. Average across blocks
    # before computing a conditional SE with independent strata (hand classes).
    diff = np.einsum("cba,cta->cbt", a-b, test)
    block = weights @ diff.mean(2)
    per_deal = diff.mean(1)
    se = np.sqrt((weights**2) @ per_deal.var(axis=1, ddof=1) / 128)
    draws = repeated[:, :, :, 5:].reshape(169, 16, 8, 4)
    within = draws.var(2, ddof=1).mean(1).sum(1)
    between = draws.mean(2).var(1, ddof=1).sum(1) - within/8
    costs = [int(x[:, :, :, 4].sum()) for x in (fresh, repeated)]
    verdict = "unresolved"
    if max(costs) < 1.2*min(costs):
        if (block > 0).all():
            verdict = "fresh"
        if (block < 0).all():
            verdict = "repeat"
    return dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                unique_traversals=len(data), nodes_fresh_repeat=costs,
                test_nodes=int(rows[:, 240:, 4].sum()), unique_nodes=int(data[:, 4].sum()),
                fresh_minus_repeat_bb=block.tolist(), mean_bb=block.mean(),
                conditional_test_se_bb=se, within_bb2=weights @ within,
                between_bb2=weights @ between, planning_read=verdict)


if __name__ == "__main__":
    print(json.dumps(score(Path(sys.argv[1])), indent=2, allow_nan=False))
