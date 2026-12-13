"""Refit isolated historical updates from hash-verified pilot record streams."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"six-max-review/pilot"))
from train import ARMS, SEEDS, dcfr, export, network

FIRST = ((18,6,13),(19,6,12),(10,17,8))
CASES = [(r,j,0) for r in range(4) for j in range(4)] + [(0,0,i) for i in range(1,4)]
CAP = 1_000_000


def guard(root, start):
    assert time.monotonic()-start < 86400
    assert shutil.disk_usage(root).free >= 40*2**30
    assert sum(p.stat().st_size for p in root.rglob("*")) < 12*2**30


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


class Slots(dcfr.Reservoir):
    """Use production add() on monotonic row IDs. Only the storage dtype differs."""
    def __init__(self, path):
        path.mkdir()
        self.folder = path
        self.state = dict(capacity=CAP,filled=0,seen=0,batches=0,sources=[],format="pilot-row-ids-v1")
        self.rows = np.memmap(path/"ids.u4",mode="w+",shape=(CAP,),dtype="<u4")
        self.weights = np.memmap(path/"weights.f4",mode="w+",shape=(CAP,),dtype="<f4")


def generate(binary,tables,folder,seed,k,arm,test=False):
    meta=json.loads((folder/f"{k}.json").read_text())
    assert (meta["seed"],meta["arm"],meta["t"])==(seed,arm,k)
    cmd=[binary,tables,folder/f"adv-{k-1}.npnet",meta["source"],
         str(seed+6000000 if test else seed),str(k),arm,str(100000 if test else CAP)]
    run=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=600)
    if run.returncode:
        raise RuntimeError(run.stderr.decode())
    receipt=json.loads(run.stderr)
    receipt["stream"]=digest(run.stdout)
    if not test:
        assert all(meta[key]==value for key,value in receipt.items())
    else:
        assert receipt["nodes"]>=100000>receipt["nodes"]-receipt["last"]
    raw=np.frombuffer(run.stdout,dtype=dcfr.dtype(612))
    rows=raw[raw["kind"]==0]
    assert len(rows)==receipt["advantage"] and len(raw)==len(rows)+receipt["strategy"]
    mask=dcfr.legal_mask(rows["legal"])
    assert mask.any(1).all() and (rows["targets"][~mask]==0).all()
    assert np.isfinite(rows["targets"]).all() and (rows["iteration"]==k).all()
    assert (rows["street"]<4).all()
    return rows,receipt


@torch.no_grad()
def restore(path):
    model=network(0)
    raw=path.read_bytes()
    assert raw[:8]==dcfr.NET_MAGIC
    offset=16+int.from_bytes(raw[8:16],"little")
    for p in model.parameters():
        data=np.frombuffer(raw,offset=offset,count=p.numel(),dtype="<f4")
        p.copy_(torch.from_numpy(data.copy()).reshape(p.shape))
        offset+=4*p.numel()
    assert offset==len(raw)
    return model


def schedule(seed,k,size,order,draw):
    rng=np.random.default_rng(seed+k if not draw else seed+5000000+10*k+draw)
    ids=np.sort(rng.integers(0,size,(256,min(size,1024))),axis=1)
    if order:
        perm=np.random.default_rng(seed+4000000+10*k+order).permutation(256)
        assert sorted(perm)==list(range(256))
        ids=ids[perm]
    return ids


def fit(model,rows,ids):
    opt=torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.0001)
    schedule_lr=torch.optim.lr_scheduler.CosineAnnealingLR(opt,256)
    losses=[]
    for take in ids:
        b=rows[take]
        x=torch.from_numpy(b["features"].astype(np.float32)/255.)
        y=torch.from_numpy(b["targets"].copy())
        mask=torch.from_numpy(dcfr.legal_mask(b["legal"]))
        weights=torch.from_numpy(b["iteration"].astype(np.float32))
        loss=dcfr.loss(torch,"advantage",model(x),y,mask,weights)
        assert torch.isfinite(loss)
        losses.append(loss.item())
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        schedule_lr.step()
    return [float(np.mean(x)) for x in np.array_split(losses,4)]


@torch.no_grad()
def evaluate(model,test):
    err=[]
    for i in range(0,len(test),4096):
        b=test[i:i+4096]
        z=model(torch.from_numpy(b["features"].astype(np.float32)/255.)).numpy()
        err.append(np.where(dcfr.legal_mask(b["legal"]),(z.astype(float)-b["targets"])**2,0).sum(1))
    v=np.concatenate(err)
    assert np.isfinite(v).all()
    return [v[test["street"]==i].mean().item() for i in range(4)]


def endpoint(ctx,folder,root,seed,arm,k,slots,banks):
    dest=root/str(k)
    dest.mkdir()
    test,hold=generate(ctx.bin/"pilot",ctx.tables,folder,seed,k,arm,True)
    assert np.bincount(test["street"],minlength=4).min()>0
    hold["by_street"]=np.bincount(test["street"],minlength=4).tolist()
    meta=json.loads((folder/f"{k}.json").read_text())
    assert hold["stream"]!=meta["stream"]
    source=folder/f"adv-{k-1}.npnet"
    assert dcfr.sha_file(source)==meta["source"]
    pool=np.concatenate(banks)
    records=[]
    command=[ctx.bin/"panel"]
    for r,slot in enumerate(slots):
        indices,weights=slot.view()
        assert len(indices)==meta["advantage_retained"]
        assert len(np.unique(indices))==len(indices)
        rows=pool[indices]
        np.testing.assert_array_equal(rows["iteration"],weights)
        if not r:
            assert int((weights==k).sum())==meta["advantage_new"]
        info=dict(size=len(indices),ids=digest(indices),rows=digest(rows))
        for reservoir,order,draw in CASES:
            if r!=reservoir:
                continue
            guard(ctx.root,ctx.start)
            ids=schedule(seed,k,len(indices),order,draw)
            model=restore(source)
            losses=fit(model,rows,ids)
            path=dest/f"{r}-{order}-{draw}.npnet"
            pin=export(model,path)
            if r==order==draw==0:
                assert pin==meta["adv"],(seed,arm,k,pin,meta["adv"])
                assert losses==meta["loss"]
            records.append(dict(r=r,order=order,draw=draw,model=pin,batches=digest(ids),
                                loss=losses,held=evaluate(model,test),buffer=info))
    # Group computation by buffer, but store the crossed grid before the fresh draws.
    records.sort(key=lambda x: CASES.index((x["r"],x["order"],x["draw"])))
    for (r,order,draw),record in zip(CASES,records):
        command.extend((dest/f"{r}-{order}-{draw}.npnet",record["model"]))
    assert [(x["r"],x["order"],x["draw"]) for x in records]==CASES
    result=subprocess.run(command,stdout=subprocess.PIPE,check=True,timeout=300)
    panel=np.frombuffer(result.stdout,dtype="<f8").reshape(19,1326,12)
    old=ctx.prior/"probe"/str(seed)
    j=ARMS.index(arm)
    expected=np.fromfile(old/"scores.bin",dtype="<f4").reshape(1326,3,25,6)
    probs=np.loadtxt(old/"cards.csv",delimiter=",")[:,2:].reshape(1326,80,6)
    np.testing.assert_array_equal(panel[0,:,:6],expected[:,j,k])
    np.testing.assert_array_equal(panel[0,:,6:],probs[:,2+26*j+k])
    (dest/"panel.bin").write_bytes(result.stdout)
    receipt=dict(source=meta["source"],seed=seed,arm=arm,k=k,hold=hold,fits=records)
    (dest/"receipt.json").write_text(json.dumps(receipt,allow_nan=False)+"\n")
    print(round(time.monotonic()-ctx.start),seed,arm,k,"19 verified",flush=True)


def lineage(ctx,seed,arm,first):
    folder=ctx.pilot/"train"/str(seed)/arm
    root=ctx.root/str(seed)/arm
    root.mkdir(parents=True)
    slots=[Slots(root/f"slots{r}") for r in range(4)]
    banks=[]
    seen=0
    for k in range(1,first+4):
        guard(ctx.root,ctx.start)
        rows,receipt=generate(ctx.bin/"pilot",ctx.tables,folder,seed,k,arm)
        banks.append(rows)
        ids=np.arange(seen,seen+len(rows),dtype="<u4")
        seen+=len(rows)
        for r,slot in enumerate(slots):
            slot.add(ids,rows["iteration"].astype("<f4"),seed if r==0 else seed+3000000+r,receipt)
        if k in (first,first+3):
            endpoint(ctx,folder,root,seed,arm,k,slots,banks)


if __name__=="__main__":
    from argparse import Namespace
    assert __debug__ and sys.argv[6] in ("full","repeat")
    ctx=Namespace(**dict(zip(("bin","tables","pilot","prior","root"),map(Path,sys.argv[1:6]))),
                  start=time.monotonic())
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    ctx.root.mkdir()
    for seed,starts in zip(SEEDS,FIRST):
        for arm,k in reversed(list(zip(ARMS,starts))):
            lineage(ctx,seed,arm,k)
            if sys.argv[6]=="repeat":
                sys.exit(0)
    guard(ctx.root,ctx.start)
