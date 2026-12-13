"""One skipped generator refresh. Reuse the exact starting states from #504."""
import json
from pathlib import Path
import subprocess
import sys
import time

import numpy as np
import torch

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"multi-update-forks"))
from forks import (FIRST, NAMES, SEEDS, Slots, append, dcfr, digest, fresh,
                   generate, guard, update)


def train(ctx,seed,k):
    folder=ctx.root/str(seed)
    folder.mkdir()
    prior=ctx.previous/"data"/str(seed)/"band"
    old=json.loads((prior/"branches.json").read_text())
    assert old["k"]==k and list(old["branches"])==NAMES
    pilot=ctx.pilot/"train"/str(seed)/"band"
    banks=[]
    streams=[]
    for t in range(1,k+1):
        guard(ctx.root,ctx.start)
        rows,info=generate(ctx.binary/"pilot",ctx.tables,pilot,seed,t,"band")
        banks.append(rows)
        streams.append(info["stream"])
    pool=np.concatenate(banks)
    del banks
    command=[ctx.binary/"panel"]
    branches={}
    for i,name in enumerate(NAMES):
        ref=old["branches"][name]
        immediate=ref["self" if i else "fixed"]
        prefix=prior/f"prefix{max(0,i-3)}"
        out=folder/name
        out.mkdir()
        # Clone survivor IDs, RNG batch counter and row contents without writing
        # through a mapping to the predecessor's files.
        slot=Slots(out/"slots")
        slot.state=json.loads((prefix/"state.json").read_text())
        assert slot.state["batches"]==k and slot.state["seen"]==len(pool)
        assert [x["source"]["stream"] for x in slot.state["sources"]]==streams
        slot.rows[:]=np.fromfile(prefix/"ids.u4",dtype="<u4")
        slot.weights[:]=np.fromfile(prefix/"weights.f4",dtype="<f4")
        ids,w=slot.view()
        assert len(ids)==1_000_000 and len(np.unique(ids))==len(ids)
        data=pool[ids]
        np.testing.assert_array_equal(data["iteration"],w)
        assert digest(data)==ref["initial"]["buffer"]
        initial=prior/f"{name}.npnet"
        learner=initial
        pin=ref["initial"]["model"]
        teacher,teacher_pin=learner,pin
        runs=[]
        for step in (1,2,3):
            guard(ctx.root,ctx.start)
            t=k+step
            # At step 2 train from k+1 while generating with k. At step 3
            # publish the learner from step 2, restoring immediate feedback.
            if step==3:
                teacher,teacher_pin=learner,pin
            bank,info=fresh(ctx,teacher,teacher_pin,seed,t,"band")
            start=append(slot,bank,seed,info)
            current,weights=slot.view()
            changed=np.flatnonzero(current>=start)
            data[changed]=bank[current[changed]-start]
            np.testing.assert_array_equal(data["iteration"],weights)
            dest=out/f"adv-{t}.npnet"
            result=update(data,seed,t,0,learner,pin,dest)
            result.update(t=t,stream=info["stream"],nodes=info["nodes"],starts=info["starts"],
                          advantage=len(bank),new=len(changed),ids=digest(current))
            assert result["batches"]==immediate[step-1]["batches"]
            if step==1:
                assert result==immediate[0]
            if step==2:
                assert result["stream"]!=runs[0]["stream"]
            result.update(teacher=teacher_pin,teacher_k=k if step<3 else k+2)
            runs.append(result)
            learner,pin=dest,result["model"]
            command.extend((dest,pin))
        branches[name]=runs
        print(round(time.monotonic()-ctx.start),seed,name,flush=True)
    raw=subprocess.check_output(command,timeout=300)
    p=np.frombuffer(raw,dtype="<f8").reshape(7,3,1326,12)
    prev=np.fromfile(prior/"panel.bin",dtype="<f8").reshape(46,1326,12)
    np.testing.assert_array_equal(p[:,0],prev[[1]+[8+7*j for j in range(6)]])
    (folder/"panel.bin").write_bytes(raw)
    (folder/"runs.json").write_text(json.dumps(dict(k=k,branches=branches),allow_nan=False)+"\n")
    print("verified",seed,flush=True)


if __name__=="__main__":
    from argparse import Namespace
    assert __debug__ and sys.argv[6] in ("full","repeat")
    ctx=Namespace(**dict(zip(("binary","tables","pilot","previous","root"),map(Path,sys.argv[1:6]))),
                  start=time.monotonic())
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    ctx.root.mkdir()
    for seed,starts in zip(SEEDS,FIRST):
        train(ctx,seed,starts[2])
        if sys.argv[6]=="repeat":
            break
    guard(ctx.root,ctx.start)
