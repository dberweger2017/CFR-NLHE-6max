"""Summarize within-update sensitivity. Selected reference fits stay outside primary pairs."""
import csv
from itertools import combinations
import json
from pathlib import Path
import sys

import numpy as np

from experiment import ARMS, CASES, FIRST, SEEDS, dcfr, digest, schedule

PAIRS=list(combinations(range(52),2))
INDEX={c:i for i,c in enumerate(PAIRS)}
METRICS=("gain","entry","tv","adv1375","net1","pre","flop","turn","river")
TYPES=("order","retention","draw")
LIMIT=3.3014/4


def save(path,rows):
    with path.open("x") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:round(float(v),9) if isinstance(v,float) else v for k,v in row.items()})


def pairs():
    # r, j and d denote reservoir, order and draw. Zero denotes the pilot setting.
    def match(cases):
        return list(combinations([CASES.index(c) for c in cases],2))
    yield "order",match([(0,j,0) for j in (1,2,3)])
    yield "retention",match([(r,0,0) for r in (1,2,3)])
    yield "draw",match([(0,0,d) for d in (1,2,3)])
    yield "cross_order",sum((match([(r,j,0) for j in range(4)]) for r in range(4)),[])
    yield "cross_retention",sum((match([(r,j,0) for r in range(4)]) for j in range(4)),[])


def endpoint(folder,meta,delta,index,values,prior):
    rec=json.loads((folder/"receipt.json").read_text())
    assert all(rec[k]==meta[k] for k in ("seed","arm","k"))
    fits=rec["fits"]
    assert [(r["r"],r["order"],r["draw"]) for r in fits]==CASES
    a=np.fromfile(folder/"panel.bin",dtype="<f8").reshape(19,1326,12)
    z,p=a[:,:,:6],a[:,:,6:]
    np.testing.assert_array_equal(p[0],prior)
    assert np.isfinite(a).all() and (p>=0).all() and not p[:,:,[1,5]].any()
    np.testing.assert_allclose(p.sum(2),1)
    gain=(z*delta).sum(2).mean(1)
    entry=1-p[:,:,0].mean(1)
    # Price the opening only. The original hero continuation and opponent fields stay frozen.
    payoff=np.einsum("iba,bfa->ibf",p[:,index][:,:,[0,2,3,4]],values)
    held=np.array([r["held"] for r in fits])
    base=schedule(meta["seed"],meta["k"],fits[0]["buffer"]["size"],0,0)
    base_hashes=sorted(digest(b) for b in base)
    rows=[]
    for i,(r,j,d) in enumerate(CASES):
        fit=fits[i]
        ids=schedule(meta["seed"],meta["k"],fit["buffer"]["size"],j,d)
        assert digest(ids)==fit["batches"]
        if not d:
            assert sorted(digest(b) for b in ids)==base_hashes
        if fit["buffer"]["size"]<1_000_000 and not d:
            assert fit["model"]==fits[j]["model"]
        assert dcfr.sha_file(folder/f"{r}-{j}-{d}.npnet")==fit["model"]
        rows.append(dict(**meta,reservoir=r,order=j,draw=d,size=fit["buffer"]["size"],
            gain=gain[i],entry=entry[i],tv_pilot=np.abs(p[i]-p[0]).sum(1).mean()/2,
            adv1375=payoff[i,:,0].mean(),net1=payoff[i,:,1].mean(),
            adv1375_se=payoff[i,:,0].std(ddof=1)/np.sqrt(len(index)),
            net1_se=payoff[i,:,1].std(ddof=1)/np.sqrt(len(index)),
            **dict(zip(METRICS[-4:],held[i])),sha256=fit["model"]))
    x=np.column_stack((gain,entry,np.zeros(19),payoff.mean(1),held))
    result=[]
    for source,comparisons in pairs():
        diffs=[]
        for i,j in comparisons:
            v=x[i]-x[j]
            v[2]=np.abs(p[i]-p[j]).sum(1).mean()/2
            diffs.append(v)
        result.append(dict(**meta,source=source,**dict(zip(METRICS,np.sqrt(np.mean(np.square(diffs),0))))))
    return rows,result


def main(root,prior,study):
    assert __debug__
    dest=root/"summary"
    dest.mkdir()
    allfits,details,aggregate=[],[],[]
    for seed,starts in zip(SEEDS,FIRST):
        raw=np.fromfile(study/"returns"/f"{seed}.bin",dtype="<i4").reshape(8192,323)
        np.testing.assert_array_equal(raw[:,0],np.arange(len(raw)))
        index=[INDEX[tuple(pair)] for pair in raw[:,1:3]]
        values=raw[:,3:11].reshape(-1,2,4)/100.
        assert not values[:,:,0].any()
        card=np.loadtxt(prior/"probe"/str(seed)/"cards.csv",delimiter=",")
        np.testing.assert_array_equal(card[:,:2],PAIRS)
        probs=card[:,2:].reshape(1326,80,6)
        for j,(arm,start) in enumerate(zip(ARMS,starts)):
            base=2+j*26
            low,high=sorted([start,start+3],key=lambda k: 1-probs[:,base+k,0].mean())
            delta=probs[:,base+high]-probs[:,base+low]
            for k in (low,high):
                meta=dict(arm=arm,seed=seed,k=k,endpoint="L" if k==low else "H")
                rows,result=endpoint(root/"data"/str(seed)/arm/str(k),meta,delta,index,values,probs[:,base+k])
                allfits.extend(rows)
                details.extend(result)
    for arm in ARMS:
        for seed in (*SEEDS,"pooled"):
            for name,_ in pairs():
                subset=[r for r in details if r["source"]==name and r["arm"]==arm
                        and (seed=="pooled" or seed==r["seed"])]
                assert len(subset)==(6 if seed=="pooled" else 2)
                aggregate.append(dict(arm=arm,seed=seed,source=name,**{
                    m:np.sqrt(np.mean([r[m]**2 for r in subset])) for m in METRICS}))
    assert len(allfits)==342
    save(dest/"fits.csv",allfits)
    save(dest/"endpoints.csv",details)
    save(dest/"sensitivity.csv",aggregate)
    ranking={}
    for seed in (*SEEDS,"pooled"):
        ranking[seed]=sorted([(r["gain"],r["source"]) for r in aggregate
                             if r["arm"]=="band" and r["seed"]==seed and r["source"] in TYPES],reverse=True)
        print(seed,ranking[seed])
    (top,name),(second,_),_=ranking["pooled"]
    if top<LIMIT:
        print("accumulated drift")
    elif top>=1.5*second and all(ranking[s][0][1]==name for s in SEEDS):
        print(name)
    else:
        print("joint" if second>=LIMIT else "unresolved")


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
