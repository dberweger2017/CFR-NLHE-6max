"""PR494 H. Generate records directly into bounded on-disk reservoirs."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

import numpy as np
import torch

from scripts import neural_deep_cfr as dcfr

SEEDS = (20261213049501, 20261213049502, 20261213049503)
ARMS = ("original", "fixed", "band")
CHECKS = (1, 4, 12, 24)
WIDTHS = [612, 512, 256, 128, 6]


def export(model, path, average=False):
    header = dict(format="nplayer-policy-network-v1", activation="relu",
                  output="masked-softmax-6" if average else "advantage-6",
                  layout_sha256="33d180c77adfd1d322afa313949cb5b7bade2469a92b86022458635d650adb8b",
                  features=612, layers=[{"in": a, "out": b} for a, b in zip(WIDTHS, WIDTHS[1:])])
    meta = json.dumps(header).encode()
    assert all(torch.isfinite(p).all() for p in model.parameters())
    body = b"".join(p.detach().numpy().astype("<f4").tobytes() for p in model.parameters())
    path.write_bytes(dcfr.NET_MAGIC + len(meta).to_bytes(8, "little") + meta + body)
    return dcfr.sha_file(path)


def network(seed):
    torch.manual_seed(seed)
    return dcfr.network(torch, 612, WIDTHS[1:-1])


def fit(model, buffer, seed, steps, kind):
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=.0001)
    schedule = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    rows, weights = buffer.view()
    losses = []
    for batch in dcfr.batches(rows, weights, len(rows), 1024, steps, np.random.default_rng(seed)):
        x, y, legal, w = map(torch.from_numpy, batch)
        value = dcfr.loss(torch, kind, model(x), y, legal, w)
        assert torch.isfinite(value)
        losses.append(value.item())
        opt.zero_grad(set_to_none=True)
        value.backward()
        opt.step()
        schedule.step()
    return [float(np.mean(x)) for x in np.array_split(losses, 4)]


def collect(cmd, seed, t, arm, limit, buffers):
    run = subprocess.run([*cmd, str(seed), str(t), arm, str(limit)], stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE)
    if run.returncode:
        raise RuntimeError(run.stderr.decode())
    info = json.loads(run.stderr)
    assert info["nodes"] >= limit > info["nodes"] - info["last"]
    info["stream"] = hashlib.sha256(run.stdout).hexdigest()
    rows = np.frombuffer(run.stdout, dtype=dcfr.dtype(612))
    assert (rows["iteration"] == t).all() and (rows["street"] < 4).all()
    assert (rows["kind"] < 2).all() and np.isfinite(rows["targets"]).all()
    assert arm == "original" or (rows["players"] == 6).all()
    for k, (kind, buf) in enumerate(buffers.items()):
        r = rows[rows["kind"] == k]
        assert len(r) == info[kind] > 0
        mask = dcfr.legal_mask(r["legal"])
        y = r["targets"]
        assert mask.any(1).all() and (y[~mask] == 0).all()
        if k:
            assert (y >= 0).all()
            np.testing.assert_allclose(y.sum(1), 1., atol=1e-6)
            if t == 1:
                np.testing.assert_allclose(y, mask / mask.sum(1, keepdims=True))
        buf.add(r, r["iteration"].astype("<f4"), seed, dict(t=t, stream=info["stream"]))
        info[kind+"_streets"] = np.bincount(r["street"], minlength=4).tolist()
        retained = buf.view()[0]
        info[kind+"_retained"] = len(retained)
        info[kind+"_new"] = int((retained["iteration"] == t).sum())
        assert len(retained) == min(buf.state["capacity"], buf.state["seen"])
    return info


def guard(root, start):
    assert time.monotonic() - start < 86400
    assert shutil.disk_usage(root).free >= 40 * 2**30
    assert sum(p.stat().st_size for p in root.rglob("*")) < 30 * 2**30


def main(binary, tables, dest, mode):
    assert __debug__ and mode in ("smoke", "full")
    smoke = mode == "smoke"
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    start = time.monotonic()
    root = Path(dest)
    root.mkdir()
    for seed in SEEDS[:1] if smoke else SEEDS:
        for arm in ARMS:
            folder = root / str(seed) / arm
            folder.mkdir(parents=True)
            model = network(seed)
            with torch.no_grad():
                model[-1].weight.zero_()
                model[-1].bias.fill_(1)
            pin = export(model, folder/"adv-0.npnet")
            buffers = {k: dcfr.Reservoir(folder/k, 612, 5000 if smoke else 1000000)
                       for k in ("advantage", "strategy")}
            for t in range(1, 3 if smoke else 25):
                guard(root, start)
                cmd = [binary, tables, folder/f"adv-{t-1}.npnet", pin]
                info = collect(cmd, seed, t, arm, 10000 if smoke else 1000000, buffers)
                info.update(seed=seed, arm=arm, t=t, source=pin)
                info["loss"] = fit(model, buffers["advantage"], seed+t, 8 if smoke else 256, "advantage")
                pin = export(model, folder/f"adv-{t}.npnet")
                info["adv"] = pin
                if t in CHECKS:
                    s = seed+200000+t
                    avg = network(s)
                    info["ce"] = fit(avg, buffers["strategy"], s, 8 if smoke else 768, "strategy")
                    info["avg"] = export(avg, folder/f"avg-{t}.npnet", True)
                (folder/f"{t}.json").write_text(json.dumps(info)+"\n")
                print(round(time.monotonic()-start), seed, arm, t, info["starts"], info["nodes"], flush=True)
    guard(root, start)


if __name__ == "__main__":
    main(*sys.argv[1:])
