"""Exploratory same-input comparison of retained labels and raw network scores."""
from pathlib import Path
import subprocess
import sys

import numpy as np

from analyze import DT, INDEX, LABELS, ACTIONS, project, save
from run import ARMS, FIRST, SEEDS


def main(binary,root,pilot,prior):
    assert __debug__
    rows=[]
    for seed,starts in zip(SEEDS,FIRST):
        panel=np.loadtxt(prior/"probe"/str(seed)/"cards.csv",delimiter=",")[:,2:].reshape(1326,80,6)
        for j,(arm,start) in enumerate(zip(ARMS,starts)):
            base=2+26*j
            low,high=sorted((start,start+3),key=lambda k: 1-panel[:,base+k,0].mean())
            delta=(panel[:,base+high]-panel[:,base+low])[:,LABELS]
            folder=pilot/"train"/str(seed)/arm
            r=np.memmap(folder/"advantage/rows.u1",mode="r",dtype=DT)
            matched=r[(r["players"]==6)&(r["street"]==0)&(r["x"][:,-272]==0)&
                      (r["mask"]==29)&(r["t"]<=start+3)]
            pair=matched["x"][:,31:83].nonzero()[1].reshape(-1,2)
            card_index=[INDEX[tuple(x)] for x in pair]
            run=subprocess.run([binary,folder,str(high),str(low)],input=matched["x"].tobytes(),
                               stdout=subprocess.PIPE,check=True)
            z=np.frombuffer(run.stdout,dtype="<f4").astype(float).reshape(2,len(matched),6)
            y=matched["targets"][:,LABELS].astype(float)
            for name,k,scores in zip(("H","L"),(high,low),z):
                for subset,limit in (("through_k",k),("common",start)):
                    use=matched["t"]<=limit
                    w=matched["t"][use].astype(float)
                    d=delta[card_index][use]
                    raw=scores[:,LABELS][use]
                    labels=y[use]
                    for source,v in (("net",raw),("label",labels)):
                        # Hold the comparison direction fixed at the 100 BB policy difference.
                        by_action=np.average(d*v,axis=0,weights=w)
                        projected=np.average(project(d,v-v[:,:1]),weights=w)
                        np.testing.assert_allclose(projected,by_action.sum(),atol=1e-8)
                        rows.append(dict(seed=seed,arm=arm,endpoint=name,subset=subset,source=source,
                            rows=len(v),gain=projected,**dict(zip(ACTIONS,by_action)),
                            **dict(zip(("raw_"+a for a in ACTIONS),np.average(v,axis=0,weights=w)))))
    save(root/"summary/replay.csv",rows)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
