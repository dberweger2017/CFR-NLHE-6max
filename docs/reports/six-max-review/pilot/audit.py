"""Descriptive in-sample check of final strategy reservoirs. No new hands."""
import json
from pathlib import Path
import sys

import numpy as np
import torch

from report import write
from train import ARMS, SEEDS, dcfr, network
from scripts.neural_target_noise import regret_match


@torch.no_grad()
def restore(folder, kind):
    path = folder / f"{kind}-24.npnet"
    assert dcfr.sha_file(path) == json.loads((folder/"24.json").read_text())[kind]
    raw = path.read_bytes()
    assert raw[:8] == dcfr.NET_MAGIC
    offset = 16 + int.from_bytes(raw[8:16], "little")
    model = network(0)
    for p in model.parameters():
        values = np.frombuffer(raw, dtype="<f4", count=p.numel(), offset=offset)
        p.copy_(torch.from_numpy(values.copy()).reshape(p.shape))
        offset += 4*p.numel()
    assert offset == len(raw)
    return model.eval()


@torch.no_grad()
def inspect(folder, seed, arm):
    avg, adv = (restore(folder, k) for k in ("avg", "adv"))
    r = np.memmap(folder/"strategy/rows.u1", dtype=dcfr.dtype(612), mode="r")
    assert len(r) == 1000000 and (r["kind"] == 1).all()
    predictions, current = [], []
    for i in range(0, len(r), 4096):
        part = r[i:i+4096]
        x = torch.from_numpy(part["features"].astype(np.float32)/255.)
        m = dcfr.legal_mask(part["legal"])
        predictions.append(avg(x).masked_fill(~torch.from_numpy(m), -torch.inf).softmax(1).numpy())
        current.append(regret_match(adv(x).numpy(), m))
    pred, now = map(np.concatenate, (predictions, current))
    target = r["targets"]
    for a in (pred, now, target):
        np.testing.assert_allclose(a.sum(1), 1., atol=1e-6)
    # policy_features v1. The first history.valid bit starts the last 16 x 17 fields.
    x = r["features"]
    opening = (r["players"] == 6) & (r["street"] == 0) & (x[:, -16*17] == 0)
    assert (x[opening, 13] == 255).all() and (r["legal"][opening] & 1).all()
    # High rank starts at 31 + two 52-card planes. High and low use 13 ranks each.
    hi = x[:,135:148].argmax(1)
    lo = x[:,148:161].argmax(1)
    assert (hi >= lo).all() and ((hi == lo) == (x[:,161] == 255)).all()
    premium = ((hi == lo) & (hi >= 10)) | ((hi == 12) & (lo == 11))
    groups = {name: r["street"] == j for j, name in enumerate(("pre", "flop", "turn", "river"))}
    groups.update(first=opening, premium=opening & premium, other=opening & ~premium)
    for name, mask in groups.items():
        w = r["iteration"][mask].astype(float)
        assert len(w)
        row = dict(seed=seed, arm=arm, group=name, rows=len(w), weight=w.sum(),
                   last6_weight=w[w > 18].sum()/w.sum())
        for label, p in (("target", target), ("fit", pred), ("current", now)):
            means = np.average(p[mask], weights=w, axis=0)
            row.update({label+"_"+k: v for k,v in zip(("fold","check","call","min","pot","jam"),means)})
        row["tv"] = np.average(abs(pred[mask]-target[mask]).sum(1)/2, weights=w)
        yield row


if __name__ == "__main__":
    assert __debug__
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    root = Path(sys.argv[1])
    write(root/"report/replay.csv", [row for s in SEEDS for a in ARMS
                                    for row in inspect(root/"train"/str(s)/a, s, a)])
