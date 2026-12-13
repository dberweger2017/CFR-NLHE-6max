"""PR504. Compare replaying fixed historical streams with generating new ones."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import time

import numpy as np
import torch

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"replay-sensitivity"))
from experiment import (ARMS, CASES, CAP, FIRST, SEEDS, Slots, dcfr, digest, export,
                        fit, generate, guard, restore, schedule)

NAMES = ["control"]+[f"{s}{j}" for s in ("order","retention") for j in (1,2,3)]
PATHS = ["fixed","self"]


def fresh(ctx,source,pin,seed,t,arm):
    result=subprocess.run([ctx.binary/"pilot",ctx.tables,source,pin,str(seed),str(t),arm,str(CAP)],
                          stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=600)
    if result.returncode:
        raise RuntimeError(result.stderr.decode())
    receipt=json.loads(result.stderr)
    receipt["stream"]=digest(result.stdout)
    assert receipt["nodes"]>=CAP>receipt["nodes"]-receipt["last"]
    raw=np.frombuffer(result.stdout,dtype=dcfr.dtype(612))
    assert len(raw)==receipt["advantage"]+receipt["strategy"]
    assert (raw["kind"]<2).all() and (raw["iteration"]==t).all() and (raw["street"]<4).all()
    assert arm=="original" or (raw["players"]==6).all()
    legal=dcfr.legal_mask(raw["legal"])
    assert legal.any(1).all() and (raw["targets"][~legal]==0).all()
    assert np.isfinite(raw["targets"]).all()
    strategy=raw["targets"][raw["kind"]==1]
    assert (strategy>=0).all()
    np.testing.assert_allclose(strategy.sum(1),1.,atol=1e-6)
    rows=raw[raw["kind"]==0]
    assert len(rows)==receipt["advantage"]
    return rows,receipt


def append(slot,rows,seed,receipt):
    start=slot.state["seen"]
    slot.add(np.arange(start,start+len(rows),dtype="<u4"),
             rows["iteration"].astype("<f4"),seed,receipt)
    return start


def update(rows,seed,t,order,source,pin,dest):
    assert dcfr.sha_file(source)==pin
    model=restore(source)
    batches=schedule(seed,t,len(rows),order,0)
    losses=fit(model,rows,batches)
    new_pin=export(model,dest)
    return dict(model=new_pin,source=pin,size=len(rows),buffer=digest(rows),
                batches=digest(batches),losses=losses)


def continue_path(ctx,folder,seed,arm,k,name,mode,initial,prior,slot,rows,suffix,unchanged):
    path=folder/f"{name}-{mode}"
    path.mkdir()
    # Fork the exact survivor IDs, sampling state and data at the first checkpoint.
    clone=Slots(path/"slots")
    clone.state=deepcopy(slot.state)
    ids,weights=slot.view()
    clone.rows[:len(ids)]=ids
    clone.weights[:len(ids)]=weights
    data=np.empty(CAP,dtype=rows.dtype)
    data[:len(rows)]=rows
    log=[]
    source,pin=initial,prior["model"]
    for step,(historical,receipt) in enumerate(suffix,1):
        guard(ctx.root,ctx.start)
        t=k+step
        bank,info=(historical,receipt) if mode=="fixed" else fresh(ctx,source,pin,seed,t,arm)
        start=append(clone,bank,seed,info)
        current,w=clone.view()
        changed=np.flatnonzero(current>=start)
        data[changed]=bank[current[changed]-start]
        active=data[:len(current)]
        np.testing.assert_array_equal(active["iteration"],w)
        dest=path/f"adv-{t}.npnet"
        run=update(active,seed,t,0,source,pin,dest)
        run.update(t=t,stream=info["stream"],nodes=info["nodes"],starts=info["starts"],
                   advantage=len(bank),new=len(changed),ids=digest(current))
        if unchanged:
            assert info==receipt and run["model"]==ctx.meta[t]["adv"]
        if mode=="fixed" and name.startswith("order"):
            assert run["buffer"]==ctx.control[step-1]["buffer"]
        log.append(run)
        source,pin=dest,run["model"]
    return log


def lineage(ctx,seed,arm,k):
    folder=ctx.root/str(seed)/arm
    folder.mkdir(parents=True)
    pilot=ctx.pilot/"train"/str(seed)/arm
    ctx.meta={t:json.loads((pilot/f"{t}.json").read_text()) for t in range(1,k+4)}
    prev=ctx.study/"data"/str(seed)/arm/str(k)
    receipt=json.loads((prev/"receipt.json").read_text())
    old=np.fromfile(prev/"panel.bin",dtype="<f8").reshape(19,1326,12)
    slots=[Slots(folder/f"prefix{r}") for r in range(4)]
    banks=[]
    suffix=[]
    for t in range(1,k+4):
        guard(ctx.root,ctx.start)
        bank,info=generate(ctx.binary/"pilot",ctx.tables,pilot,seed,t,arm)
        if t<=k:
            banks.append(bank)
            for r,slot in enumerate(slots):
                append(slot,bank,seed if not r else seed+3000000+r,info)
        else:
            suffix.append((bank,info))
    pool=np.concatenate(banks)
    del banks
    log={}
    command=[ctx.binary/"panel"]
    for i,name in enumerate(NAMES):
        r,j=max(i-3,0),i if i<=3 else 0
        slot=slots[r]
        ids,w=slot.view()
        rows=pool[ids]
        np.testing.assert_array_equal(rows["iteration"],w)
        ref=receipt["fits"][CASES.index((r,j,0))]
        first=folder/f"{name}.npnet"
        run=update(rows,seed,k,j,pilot/f"adv-{k-1}.npnet",ctx.meta[k]["source"],first)
        assert run["model"]==ref["model"] and run["buffer"]==ref["buffer"]["rows"]
        assert run["batches"]==ref["batches"] and digest(ids)==ref["buffer"]["ids"]
        command.extend((first,run["model"]))
        entry={"initial":run}
        for mode in (PATHS if i else ["fixed"]):
            unchanged=not i or (r>0 and len(rows)<CAP)
            branch=continue_path(ctx,folder,seed,arm,k,name,mode,first,run,slot,rows,suffix,unchanged)
            entry[mode]=branch
            if not i:
                ctx.control=branch
            for record in branch:
                command.extend((folder/f"{name}-{mode}"/("adv-%s.npnet"%record["t"]),record["model"]))
        log[name]=entry
        print(round(time.monotonic()-ctx.start),seed,arm,name,flush=True)
    panel=subprocess.check_output(command,timeout=300)
    values=np.frombuffer(panel,dtype="<f8").reshape(46,1326,12)
    for i in range(7):
        r,j=max(i-3,0),i if i<=3 else 0
        np.testing.assert_array_equal(values[0 if not i else 4+7*(i-1)],old[CASES.index((r,j,0))])
    (folder/"panel.bin").write_bytes(panel)
    (folder/"branches.json").write_text(json.dumps(dict(k=k,branches=log),allow_nan=False)+"\n")
    print("verified",seed,arm,flush=True)


if __name__=="__main__":
    from argparse import Namespace
    assert __debug__ and sys.argv[6] in ("full","repeat")
    ctx=Namespace(**dict(zip(("binary","tables","pilot","study","root"),map(Path,sys.argv[1:6]))),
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
