"""Measure dispersion across three forks and distances within each matched path."""
import csv
from itertools import combinations
import json
from pathlib import Path
import sys

import numpy as np

from forks import ARMS, FIRST, NAMES, PATHS, SEEDS, dcfr

SOURCES=("order","retention")
FIELDS=("adv1375","net1")


def save(path,rows):
    with path.open("x") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:round(float(v),9) if isinstance(v,float) else v for k,v in row.items()})


def tv(a,b):
    return abs(a-b).sum(-1).mean()/2


def trajectory(root,prior,seed,arm,k):
    folder=root/"data"/str(seed)/arm
    rec=json.loads((folder/"branches.json").read_text())
    assert k==rec["k"] and list(rec["branches"])==NAMES
    panel=np.fromfile(folder/"panel.bin",dtype="<f8").reshape(46,1326,12)
    assert np.isfinite(panel).all()
    p=panel[:,:,6:]
    np.testing.assert_allclose(p.sum(-1),1)
    assert (p>=0).all() and not p[:,:,[1,5]].any()
    old=np.loadtxt(prior/"probe"/str(seed)/"cards.csv",delimiter=",")[:,2:].reshape(1326,80,6)
    base=2+26*ARMS.index(arm)
    np.testing.assert_array_equal(p[:4],old[:,base+k:base+k+4].transpose(1,0,2))
    h,l=sorted([k,k+3],key=lambda t: old[:,base+t,0].mean())
    delta=old[:,base+h]-old[:,base+l]
    gains=(panel[:,:,:6]*delta).sum((1,2))/1326
    entry=1-p[:,:,0].mean(1)
    meta=dict(arm=arm,seed=seed)
    fits=[]
    splits=[]
    def record(name,path,t,i,info,file):
        assert dcfr.sha_file(file)==info["model"]
        fits.append(dict(**meta,name=name,path=path,t=t,index=i,entry=entry[i],gain=gains[i],
            tv_control=tv(p[i],p[t-k]),size=info["size"],nodes=info.get("nodes",""),
            starts=info.get("starts",""),advantage=info.get("advantage",""),new=info.get("new",""),
            stream=info.get("stream",""),sha256=info["model"]))
    for n,name in enumerate(NAMES):
        branch=rec["branches"][name]
        i=0 if not n else 4+7*(n-1)
        record(name,"shared",k,i,branch["initial"],folder/f"{name}.npnet")
        for m,path in enumerate(PATHS if n else ["fixed"]):
            pin=branch["initial"]["model"]
            for j,item in enumerate(branch[path],1):
                assert item["source"]==pin and item["t"]==k+j
                if path=="fixed":
                    assert item["stream"]==rec["branches"]["control"]["fixed"][j-1]["stream"]
                pin=item["model"]
                record(name,path,k+j,i+m*3+j,item,folder/f"{name}-{path}"/f"adv-{k+j}.npnet")
    assert len(fits)==46
    for s,source in enumerate(SOURCES):
        initial=np.array([4+7*(3*s+r) for r in range(3)])
        for step in range(4):
            a=initial+step
            b=a+(3 if step else 0)
            row=dict(**meta,source=source,t=k+step,step=step)
            for path,ids in zip(PATHS,(a,b)):
                pairs=list(combinations(ids,2))
                row[path+"_tv"]=np.mean([tv(p[i],p[j]) for i,j in pairs])
                row[path+"_entry"]=np.mean([abs(entry[i]-entry[j]) for i,j in pairs])
                row[path+"_gain"]=np.mean([abs(gains[i]-gains[j]) for i,j in pairs])
                row[path+"_control"]=np.mean([tv(p[i],p[step]) for i in ids])
            row["matched_tv"]=np.mean([tv(p[i],p[j]) for i,j in zip(a,b)])
            row["feedback"]=row["self_tv"]-row["fixed_tv"]
            if arm=="fixed" and k==6 and source=="retention":
                assert row["self_control"]==row["fixed_control"]==0
            splits.append(row)
    return fits,splits


def games(path):
    raw=np.loadtxt(path,delimiter=",",dtype=np.int32).reshape(2048,2,6,126)
    assert (raw[...,0]==np.arange(2048)[:,None,None]).all()
    assert (raw[...,1]==np.arange(2)[None,:,None]).all()
    assert (raw[...,2]==np.arange(6)).all()
    x=raw[...,3:].reshape(2048,2,6,41,3)
    assert (x[...,0]>=-10000).all() and (x[...,0]<=50000).all()
    assert (x[...,1]>=x[...,2]).all() and not x[:,:,:,0,1:].any()
    np.testing.assert_array_equal(x[:,0,3,:,1],x[:,1,3,:,1])
    return x.mean(2)


def arena(root):
    # First average focal seats within a deal, then average the three replicate
    # returns on that same deal. Neither is an independent replication.
    bank=np.stack([games(root/"arena"/f"{seed}.csv") for seed in SEEDS])
    rows=[]
    for f,field in enumerate(FIELDS):
        for j,arm in enumerate(ARMS):
            base=2+j*13
            policies=dict(passive=bank[:,:,f,0],reference=bank[:,:,f,1],control=bank[:,:,f,base])
            for s,source in enumerate(SOURCES):
                for m,mode in enumerate(PATHS):
                    ids=[base+1+6*s+2*r+m for r in range(3)]
                    if arm=="fixed" and s==1:
                        for idx in ids:
                            np.testing.assert_array_equal(bank[:2,:,f,idx],policies["control"][:2])
                    policies[source+"_"+mode]=bank[:,:,f,ids].mean(2)
            for name,x in policies.items():
                refs=["zero","control","passive","reference"]
                if name.endswith("_self"):
                    refs.append(name.replace("_self","_fixed"))
                for ref in refs:
                    if ref==name:
                        continue
                    d=x[:,:,0]-(0 if ref=="zero" else policies[ref][:,:,0])
                    means=d.mean(1)
                    se=d.std(1,ddof=1)/np.sqrt(2048)
                    rows.append(dict(arm=arm,field=field,policy=name,ref=ref,mean=means.mean(),
                        conditional_se=np.linalg.norm(se)/3,seed_sd=means.std(ddof=1),
                        **{f"seed{i+1}":v for i,v in enumerate(means)},
                        **{f"se{i+1}":v for i,v in enumerate(se)},vpip=x[:,:,1].mean(),pfr=x[:,:,2].mean()))
    return rows


def main(root,prior):
    assert __debug__
    dest=root/"summary"
    dest.mkdir()
    fits,details,means=[],[],[]
    for seed,starts in zip(SEEDS,FIRST):
        for arm,k in zip(ARMS,starts):
            f,d=trajectory(root,prior,seed,arm,k)
            fits.extend(f)
            details.extend(d)
    for arm in ARMS:
        for source in SOURCES:
            for step in range(4):
                group=[r for r in details if (r["arm"],r["source"],r["step"])==(arm,source,step)]
                assert len(group)==3
                values={key:np.mean([r[key] for r in group]) for key in group[0]
                        if key not in ("arm","seed","source","t","step")}
                diffs=[r["feedback"] for r in group]
                means.append(dict(arm=arm,source=source,step=step,**values,seed_sd=np.std(diffs,ddof=1)))
                if arm=="band" and step==3:
                    verdict="unresolved"
                    if min(diffs)>0 and values["feedback"]>=.03:
                        verdict="amplification"
                    if max(diffs)<0 and values["feedback"]<=-.03:
                        verdict="damping"
                    print(source,diffs,values["feedback"],verdict)
    save(dest/"models.csv",fits)
    save(dest/"trajectories.csv",details)
    save(dest/"means.csv",means)
    save(dest/"returns.csv",arena(root))


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
