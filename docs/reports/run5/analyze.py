"""Verify the two model chains and apply Run 4's paired scoring to the new seeds."""
import json
from pathlib import Path
import sys

from run5 import CHECKS, SEEDS, dcfr, guard
# The older pilot also ships a report.py. Select the paired Run 4 scorer.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"run4"))
from report import checkpoint, save
from verify import verify


def audit(root):
    totals, pins = [], []
    for seed in SEEDS:
        for arm in ("A","B"):
            folder = root/"train"/str(seed)/arm
            split = arm == "B"
            current = dcfr.sha_file(folder/"adv-0.npnet")
            post = dcfr.sha_file(folder/"post-0.npnet") if split else ""
            assert not split or post == current
            fields = ("nodes","starts","advantage","strategy","draws","pre_draws")
            values = dict.fromkeys(fields,0)
            steps = [0,0]
            for t in range(1,129):
                info = json.loads((folder/f"{t}.json").read_text())
                assert (info["seed"],info["arm"],info["t"]) == (seed,arm,t)
                assert info["source"] == current and info.get("post_source","") == post
                if t == 1:
                    opening = (current,info["stream"],info["pre_draws"])
                    if split:
                        assert opening == first
                    else:
                        first = opening
                assert info["nodes"] >= 1000000 > info["nodes"]-info["last"]
                assert info["draws"] == 256*1024 and 0 < info["pre_draws"] < info["draws"]
                assert len(info["updates"]) == 1+split
                for j,count in enumerate(info["updates"]):
                    assert 0 < count <= 256
                    steps[j] += count
                for key in fields:
                    values[key] += info[key]
                for kind in ("strategy","advantage"):
                    assert sum(info[kind+"_streets"]) == info[kind]
                    assert info[kind+"_retained"] == min(values[kind],1000000)
                current = dcfr.sha_file(folder/f"adv-{t}.npnet")
                post = dcfr.sha_file(folder/f"post-{t}.npnet") if split else ""
                assert current == info["adv"] and post == info.get("post","")
                if t in CHECKS:
                    assert dcfr.sha_file(folder/f"avg-{t}.npnet") == info["avg"]
                    pins.append(dict(seed=seed,arm=arm,update=t,current=current,
                                     postflop=post,average=info["avg"]))
            totals.append(dict(seed=seed,arm=arm,**values,preflop=values["pre_draws"]/values["draws"],
                               shared_or_pre_steps=steps[0],post_steps=steps[1]))
    return totals,pins


if __name__=="__main__":
    assert __debug__
    root = Path(sys.argv[1])
    guard(root)
    totals,pins = audit(root)
    out = root/"summary"
    out.mkdir()
    save(out/"training.csv",totals)
    save(out/"checkpoints.csv",pins)
    for t in CHECKS:
        rows = checkpoint(root,t,SEEDS)
        save(out/f"update-{t}.csv",rows)
        for r in rows:
            if r["policy"]=="B-avg" and r["ref"]=="A-avg":
                print(t,r["field"],round(float(r["mean"]),2),r["positive"],flush=True)
    verify(root,SEEDS)
