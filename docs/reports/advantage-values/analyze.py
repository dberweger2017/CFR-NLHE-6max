"""Price the same opening-policy difference under every continuation."""
import csv
from itertools import combinations
from pathlib import Path
import sys

import numpy as np

from run import ARMS, FIRST, N, SEEDS

LABELS = [0,2,3,4]
ACTIONS = ("fold","call","min","pot")
PAIRS = list(combinations(range(52),2))
INDEX = {p:i for i,p in enumerate(PAIRS)}
DT = np.dtype([("kind","u1"),("players","u1"),("street","u1"),("mask","u1"),
               ("t","<u4"),("targets","<f4",6),("x","u1",612)])


def save(path,rows):
    with path.open("x") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:round(float(v),8) if isinstance(v,float) else v for k,v in row.items()})


def replay(pilot,seed,arm):
    data=np.memmap(pilot/"train"/str(seed)/arm/"advantage/rows.u1",mode="r",dtype=DT)
    # Feature layout v1. Empty public history, six seats, preflop, first actor.
    r=data[(data["players"]==6)&(data["street"]==0)&(data["x"][:,-272]==0)]
    assert len(data)==1000000 and (r["kind"]==0).all() and (r["x"][:,13]==255).all()
    counts=np.bincount(r["t"],minlength=25)[1:]
    assert len(counts)==24 and counts.min()>0
    # Short stacks can have a different menu. Only compare like labels here.
    matched=r[r["mask"]==29]
    assert arm=="original" or len(matched)==len(r)
    holes=matched["x"][:,31:83]
    assert ((holes>0).sum(1)==2).all()
    idx=np.array([INDEX[tuple(pair)] for pair in holes.nonzero()[1].reshape(-1,2)])
    a=matched["targets"][:,LABELS].astype(float)
    return counts,matched["t"],idx,a-a[:,:1]


def inputs(root,prior,seed):
    raw=np.fromfile(root/"returns"/f"{seed}.bin",dtype="<i4").reshape(N,323)
    np.testing.assert_array_equal(raw[:,0],np.arange(N))
    idx=np.array([INDEX[tuple(pair)] for pair in raw[:,1:3]])
    y=raw[:,3:].reshape(N,80,4)/100.
    assert not y[:,:,0].any() and y.min()>=-100 and y.max()<=500
    for j in (28,54):
        np.testing.assert_array_equal(y[:,2],y[:,j])
    folder=prior/"probe"/str(seed)
    scores=np.fromfile(folder/"scores.bin",dtype="<f4").astype(float).reshape(1326,3,25,6)
    csv_data=np.loadtxt(folder/"cards.csv",delimiter=",")
    np.testing.assert_array_equal(csv_data[:,:2],PAIRS)
    probs=csv_data[:,2:].reshape(1326,80,6)
    assert np.isfinite(scores).all() and not probs[:,:,[1,5]].any()
    np.testing.assert_allclose(probs.sum(2),1)
    return idx,y,scores[:,:,:,LABELS],probs[:,:,LABELS]


def project(delta,actions):
    return (delta*actions).sum(-1)


def paired(x):
    means=x.mean(1)
    se=x.std(axis=1,ddof=1)/np.sqrt(x.shape[1])
    return dict(mean=means.mean(),conditional_se=np.linalg.norm(se)/3,seed_sd=means.std(ddof=1),
                **{f"seed{i+1}":v for i,v in enumerate(means)},
                **{f"se{i+1}":v for i,v in enumerate(se)})


def main(root,pilot,prior):
    assert __debug__
    dest=root/"summary"
    dest.mkdir()
    panels,shifts,labels,weights=[],[],[],[]
    for seed,starts in zip(SEEDS,FIRST):
        idx,y,scores,probs=inputs(root,prior,seed)
        for j,(arm,start) in enumerate(zip(ARMS,starts)):
            base=2+26*j
            line=y[:,base:base+26]
            lo,hi=sorted([start,start+3],key=lambda k: 1-probs[:,base+k,0].mean())
            p=probs[:,base+hi]
            q=probs[:,base+lo]
            delta=p-q
            assert -delta[:,0].mean()>.1
            meta=dict(seed=seed,arm=arm,H=hi,L=lo,entry_H=1-p[:,0].mean(),entry_L=1-q[:,0].mean())
            counts,t,cards,targets=replay(pilot,seed,arm)
            values=dict(adv1375=y[:,0],net1=y[:,1])
            for name,k in (("H",hi),("L",lo)):
                z=scores[:,j,k]
                values["pred_"+name]=z-z[:,:1]
                for kind,mass in (("hist",counts[:k]),("linear",np.ones(k))):
                    w=mass*np.arange(1,k+1)
                    values[kind+"_"+name]=np.einsum("ntj,t->nj",line[:,:k],w/w.sum())
                values["last_"+name]=line[:,k-1]
                use=t<=k
                w=t[use].astype(float)
                v=targets[use]
                labels.append(dict(**meta,endpoint=name,rows=len(v),all_rows=counts[:k].sum(),
                    projected=np.average(project(delta[cards[use]],v),weights=w),
                    **dict(zip(ACTIONS,np.average(v,axis=0,weights=w)))))
            # Crossed latest teachers, holding one side fixed at a time.
            values["HL"]=line[:,24 if hi==start else 25]
            values["LH"]=line[:,25 if hi==start else 24]
            for k,count in enumerate(counts):
                weights.append(dict(seed=seed,arm=arm,teacher=k,rows=count,
                    gain=project(delta[idx],line[:,k]).mean(),**dict(zip(ACTIONS,line[:,k].mean(0)))))
            gain={}
            for name,v in values.items():
                exact=name.startswith("pred")
                take=slice(None) if exact else idx
                g=project(delta[take],v)
                gain[name]=g
                panels.append(dict(**meta,profile=name,gain=g.mean(),se=0. if exact else g.std(ddof=1)/np.sqrt(N),
                    H_value=project(p[take],v).mean(),L_value=project(q[take],v).mean(),
                    **dict(zip(ACTIONS,v.mean(0)))))
            for kind in ("pred","hist","linear","last"):
                gain[kind+"_shift"]=gain[kind+"_H"]-gain[kind+"_L"]
            gain["hero_effect"]=(gain["last_H"]-gain["LH"]+gain["HL"]-gain["last_L"])/2
            gain["field_effect"]=(gain["last_H"]-gain["HL"]+gain["LH"]-gain["last_L"])/2
            np.testing.assert_allclose(gain["hero_effect"]+gain["field_effect"],gain["last_shift"],atol=1e-10)
            for name,g in gain.items():
                # Exact prediction means use all 1,326 starting hands, with no simulation error.
                shifts.append((arm,name,np.full(N,g.mean()) if name.startswith("pred") else g))
    aggregate=[]
    for arm in ARMS:
        for name in sorted({s[1] for s in shifts}):
            x=np.stack([g for a,n,g in shifts if a==arm and n==name])
            assert x.shape==(3,N) and np.isfinite(x).all()
            aggregate.append(dict(arm=arm,measure=name,**paired(x)))
    for title,rows in zip(("profiles","retained","teachers","paired"),(panels,labels,weights,aggregate)):
        save(dest/(title+".csv"),rows)
    primary={r["measure"]:r for r in aggregate if r["arm"]=="band"}
    h=primary["hist_shift"]
    half=primary["pred_shift"]["mean"]/2
    decision="unresolved"
    if half>0 and min(h[f"seed{i}"] for i in range(1,4))>0 and h["mean"]>2*h["conditional_se"] and h["mean"]>=half:
        decision="feedback"
    elif half>0 and h["mean"]+2*h["conditional_se"]<half:
        decision="replay and fitting"
    print(decision)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
