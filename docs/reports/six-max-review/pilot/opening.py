"""Trace the stored pre-update opening strategies without generating new deals."""
from pathlib import Path
import sys

import numpy as np

from report import write
from train import ARMS, SEEDS, dcfr


def trace(root, seed, arm):
    path = root/"train"/str(seed)/arm/"strategy/rows.u1"
    r = np.memmap(path, dtype=dcfr.dtype(612), mode="r")
    # Same six-seat, preflop, empty-history slice as audit.py.
    rows = r[(r["players"] == 6) & (r["street"] == 0) & (r["features"][:, -272] == 0)]
    assert (rows["features"][:, 13] == 255).all()
    for t in range(1, 25):
        a = rows[rows["iteration"] == t]["targets"].astype(float)
        assert len(a)
        fold, check, call, low, pot, jam = a.mean(0)
        assert check == 0
        yield dict(seed=seed, arm=arm, update=t, rows=len(a), enter=1-fold, call=call,
                   min_raise=low, pot=pot, jam=jam, weight=t*len(a))


if __name__ == "__main__":
    assert __debug__
    root = Path(sys.argv[1])
    write(root/"report/opening.csv", [r for s in SEEDS for a in ARMS for r in trace(root, s, a)])
