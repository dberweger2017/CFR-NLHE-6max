"""Descriptive follow-up. How much of the selected contrast persists across refits?"""
import csv
from pathlib import Path
import sys

import numpy as np

from analyze import ARMS, SEEDS, save


def main(root):
    assert __debug__
    with (root/"summary/fits.csv").open() as f:
        fits=list(csv.DictReader(f))
    rows=[]
    for arm in ARMS:
        for seed in SEEDS:
            group=[r for r in fits if r["arm"]==arm and int(r["seed"])==seed]
            def values(side,key):
                return np.array([float(r[key]) for r in group if r["endpoint"]==side])
            for metric in ("gain","entry","adv1375","net1"):
                high,low=(values(side,metric) for side in ("H","L"))
                assert high.shape==low.shape==(19,)
                for label,idx in (("order",[1,2,3]),("retention",[4,8,12]),("draw",[16,17,18]),
                                  ("cross_new",[4*i+j for i in range(1,4) for j in range(1,4)])):
                    # All cross-endpoint combinations. Seeds for orders/draws depend on k.
                    h,l=high[idx],low[idx]
                    diff=h[:,None]-l[None,:]
                    rows.append(dict(arm=arm,seed=seed,metric=metric,source=label,
                        historic=high[0]-low[0],high=h.mean(),low=l.mean(),
                        mean=diff.mean(),minimum=diff.min(),maximum=diff.max(),
                        positive=int((diff>0).sum()),pairs=diff.size))
    save(root/"summary/persistence.csv",rows)


if __name__=="__main__":
    main(Path(sys.argv[1]))
