"""Train a single shared learner and an independent preflop/postflop pair."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import time

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"run4"))
from run4 import CHECKS, advantage, dcfr, guard, pilot

SEEDS = tuple(range(20261214514001, 20261214514006))


def split_fit(models, buffer, seed, steps):
    rows, weights = buffer.view()
    opts = [torch.optim.AdamW(net.parameters(), lr=.001, weight_decay=.0001) for net in models]
    schedules = [torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps) for opt in opts]
    losses = [[], []]
    draws = [0, 0]
    for idx in dcfr.batch_indices(rows, len(rows), 1024, steps, np.random.default_rng(seed)):
        assert len(idx) == 1024
        # Partition every draw (including duplicates) without changing replay exposure.
        later = rows["street"][idx] != 0
        for k, net in enumerate(models):
            part = idx[later == k]
            if not len(part):
                continue
            draws[k] += len(part)
            x, y, legal, w = map(torch.from_numpy, dcfr.gather_batch(rows, weights, part))
            value = dcfr.loss(torch, "advantage", net(x), y, legal, w)
            assert torch.isfinite(value)
            losses[k].append(value.item())
            opts[k].zero_grad(set_to_none=True)
            value.backward()
            opts[k].step()
            schedules[k].step()
    assert sum(draws) == steps*1024 and all(draws)
    return dict(pre_draws=draws[0], draws=sum(draws), updates=list(map(len, losses)),
                loss=[float(np.mean(x)) for x in losses])


def pair(binary, tables, dest, seed, smoke):
    assert seed in SEEDS
    for arm in ("A", "B"):
        start = time.monotonic()
        folder = dest/str(seed)/arm
        folder.mkdir(parents=True)
        shared = pilot.network(seed)
        with torch.no_grad():
            shared[-1].weight.zero_()
            shared[-1].bias.fill_(1)
        models = [shared]
        names = ["adv"]
        if arm == "B":
            models.append(deepcopy(shared))
            names.append("post")
            assert all(x.data_ptr() != y.data_ptr() for x,y in zip(*[m.parameters() for m in models]))
        pins = [pilot.export(m, folder/f"{name}-0.npnet") for name,m in zip(names, models)]
        assert len(set(pins)) == 1
        buffers = {k:dcfr.Reservoir(folder/k, 612, 5000 if smoke else 1_000_000)
                   for k in ("advantage", "strategy")}
        steps = 8 if smoke else 256
        for t in range(1, 3 if smoke else 129):
            guard(dest.parent)
            cmd = [binary, tables]
            for name,pin in zip(names,pins):
                cmd.extend((folder/f"{name}-{t-1}.npnet", pin))
            info = pilot.collect(cmd, seed, t, "band", 50000 if smoke else 1_000_000, buffers)
            info.update(seed=seed, arm=arm, t=t, source=pins[0])
            if t == 1:
                if arm == "A":
                    first = pins[0], info["stream"]
                else:
                    assert first == (pins[0], info["stream"])
            if arm == "A":
                if smoke:
                    reference = deepcopy(shared)
                    pilot.fit(reference, buffers["advantage"], seed+t, steps, "advantage")
                info.update(advantage(shared, buffers["advantage"], seed+t, None, steps))
                info["updates"] = [steps]
                if smoke:
                    assert all(torch.equal(x,y) for x,y in zip(reference.parameters(), shared.parameters()))
            else:
                info["post_source"] = pins[1]
                info.update(split_fit(models, buffers["advantage"], seed+t, steps))
            if t == 1:
                if arm == "A":
                    pre = info["pre_draws"]
                else:
                    assert pre == info["pre_draws"]
            pins = [pilot.export(m, folder/f"{name}-{t}.npnet") for name,m in zip(names, models)]
            info.update(zip(names,pins))
            if smoke or t in CHECKS:
                s = seed+200000+t
                avg = pilot.network(s)
                info["ce"] = pilot.fit(avg, buffers["strategy"], s, 8 if smoke else 768, "strategy")
                info["avg"] = pilot.export(avg, folder/f"avg-{t}.npnet", True)
            (folder/f"{t}.json").write_text(json.dumps(info, allow_nan=False)+"\n")
            print(round(time.monotonic()-start), seed, arm, t, info["nodes"], info["pre_draws"],
                  sum(info["updates"]), flush=True)
    guard(dest.parent)


if __name__ == "__main__":
    assert __debug__ and sys.argv[5] in ("smoke", "full")
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    pair(*map(Path,sys.argv[1:4]), int(sys.argv[4]), sys.argv[5]=="smoke")
