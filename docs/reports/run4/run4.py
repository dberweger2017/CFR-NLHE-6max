"""One paired Run 4 training job. The only arm-specific input is the batch quota."""
from copy import deepcopy
import json
from pathlib import Path
import shutil
import sys
import time

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"six-max-review"/"pilot"))
import train as pilot
from scripts import neural_deep_cfr as dcfr

SEEDS = tuple(range(20261213512001, 20261213512006))
CHECKS = (12, 24, 48, 80, 128)


def guard(root):
    assert shutil.disk_usage(root).free >= 40*2**30
    assert sum(p.stat().st_size for p in root.rglob("*")) < 30_000_000_000


def advantage(model, buffer, seed, quota, steps):
    rows, weights = buffer.view()
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=.0001)
    schedule = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    pre, total = 0, 0
    losses = []
    rng = np.random.default_rng(seed)
    for idx in dcfr.batch_indices(rows, len(rows), 1024, steps, rng, preflop_rows=quota):
        count = int((rows["street"][idx] == 0).sum())
        assert len(idx) == 1024 and (quota is None or count == quota)
        pre += count
        total += len(idx)
        x, y, legal, w = map(torch.from_numpy, dcfr.gather_batch(rows, weights, idx))
        value = dcfr.loss(torch, "advantage", model(x), y, legal, w)
        assert torch.isfinite(value)
        losses.append(value.item())
        opt.zero_grad(set_to_none=True)
        value.backward()
        opt.step()
        schedule.step()
    return dict(pre_draws=pre, draws=total, loss=[float(np.mean(x)) for x in np.array_split(losses, 4)])


def pair(binary, tables, dest, seed, smoke):
    start = time.monotonic()
    assert seed in SEEDS
    for arm, quota in (("A", None), ("B", 256)):
        folder = dest/str(seed)/arm
        folder.mkdir(parents=True)
        model = pilot.network(seed)
        with torch.no_grad():
            model[-1].weight.zero_()
            model[-1].bias.fill_(1)
        pin = pilot.export(model, folder/"adv-0.npnet")
        buffers = {k:dcfr.Reservoir(folder/k, 612, 5000 if smoke else 1_000_000)
                   for k in ("advantage", "strategy")}
        for t in range(1, 3 if smoke else 129):
            guard(dest.parent)
            cmd = [binary, tables, folder/f"adv-{t-1}.npnet", pin]
            info = pilot.collect(cmd, seed, t, "band", 50000 if smoke else 1_000_000, buffers)
            info.update(seed=seed, arm=arm, t=t, source=pin)
            if t == 1:
                if arm == "A":
                    first = (pin, info["stream"])
                else:
                    assert first == (pin, info["stream"])
            if smoke and arm == "A":
                reference = deepcopy(model)
                pilot.fit(reference, buffers["advantage"], seed+t, 8, "advantage")
            info.update(advantage(model, buffers["advantage"], seed+t, quota, 8 if smoke else 256))
            if smoke and arm == "A":
                assert all(torch.equal(x, y) for x,y in zip(reference.parameters(), model.parameters()))
            pin = pilot.export(model, folder/f"adv-{t}.npnet")
            info["adv"] = pin
            if smoke or t in CHECKS:
                s = seed+200000+t
                avg = pilot.network(s)
                info["ce"] = pilot.fit(avg, buffers["strategy"], s, 8 if smoke else 768, "strategy")
                info["avg"] = pilot.export(avg, folder/f"avg-{t}.npnet", True)
            (folder/f"{t}.json").write_text(json.dumps(info, allow_nan=False)+"\n")
            print(round(time.monotonic()-start), seed, arm, t, info["nodes"], info["pre_draws"], flush=True)
    guard(dest.parent)


if __name__ == "__main__":
    assert __debug__ and sys.argv[5] in ("smoke", "full")
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    pair(*map(Path,sys.argv[1:4]), int(sys.argv[4]), sys.argv[5]=="smoke")
