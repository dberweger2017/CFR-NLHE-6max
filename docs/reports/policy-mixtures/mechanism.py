"""Exploratory attribution on the same saved models, identical cards and measured outcomes."""
import csv
from pathlib import Path
import sys

import numpy as np

from analyze import ARMS, FIELDS, PILOT, SEEDS, save, tv, weights


def main(root):
    assert __debug__
    dest = root/"data/summary"
    with (dest/"changes.csv").open() as f:
        changes = list(csv.DictReader(f))
    with (PILOT/"training.csv").open() as f:
        training = list(csv.DictReader(f))
    moves, chunks = [], []
    for seed in SEEDS:
        folder = root/"probe"/str(seed)
        observed = np.loadtxt(folder/"cards.csv",delimiter=",")[:,2:].reshape(1326,80,6)
        raw = np.fromfile(folder/"scores.bin",dtype="<f4").astype(float).reshape(1326,3,25,6)
        for j,arm in enumerate(ARMS):
            z = raw[:,j][:,:,[0,2,3,4]]
            pos = np.maximum(0,z)
            total = pos.sum(-1)
            fallback = total == 0
            p = pos / np.where(fallback,1,total)[:,:,None]
            p[fallback] = np.eye(4)[z.argmax(-1)[fallback]]
            expected = observed[:,2+j*26:27+j*26][:,:,[0,2,3,4]]
            np.testing.assert_allclose(p,expected,rtol=1e-12,atol=1e-12)
            for i in range(25):
                prev = max(0,i-1)
                shift = tv(p[:,i],p[:,prev])
                either = fallback[:,i] | fallback[:,prev]
                enter = p[:,prev,0]-p[:,i,0]
                moves.append(dict(arm=arm,seed=seed,checkpoint=i,enter=1-p[:,i,0].mean(),
                    fallback=fallback[:,i].mean(),one_positive=((pos[:,i]>0).sum(1)==1).mean(),
                    fold_positive=(z[:,i,0]>0).mean(),mean_fold=z[:,i,0].mean(),
                    tv=shift.mean(),tv_touching_fallback=(shift*either).mean(),
                    entering_more=(enter>1e-6).mean(),entering_less=(enter < -1e-6).mean()))
            w = weights(seed,arm)
            def select(rows):
                return [r for r in rows if r["arm"]==arm and int(r["seed"])==seed]
            c = select(changes)[:24]
            tr = select(training)
            for lo in range(0,24,6):
                sl = slice(lo,lo+6)
                row = dict(seed=seed,arm=arm,first=lo,last=lo+5,
                           nodes=sum(int(r["nodes"]) for r in tr[sl]),
                           deals=sum(int(r["starts"]) for r in tr[sl]),
                           **{name:v[sl].sum() for name,v in w.items()})
                for field in FIELDS:
                    reward = np.array([float(r[field]) for r in c])
                    row[field+"_linear_minus_history"] = (w["linear"]-w["history"])[sl] @ reward[sl]
                chunks.append(row)
    save(dest/"scores.csv",moves)
    save(dest/"exposure.csv",chunks)


if __name__=="__main__":
    main(Path(sys.argv[1]))
