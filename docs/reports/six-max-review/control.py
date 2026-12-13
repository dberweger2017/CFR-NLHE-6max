"""Descriptive control on G's same deals. Each original seat result must replay."""
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import torch

from hands import ARMS, BANKS, D, FIELDS, dcfr, recreate, stats


def audit(folder, expected):
    original = folder/"hands.csv"
    assert dcfr.sha_file(original) == expected["sha256"]
    path = folder/"control.csv"
    rows = np.loadtxt(path, skiprows=1, delimiter=",", dtype=np.int64)
    np.testing.assert_array_equal(rows[:, :3], np.indices((4096, 2, 5)).reshape(3, -1).T)
    shaped = rows.reshape(4096, 2, 5, 21)
    np.testing.assert_array_equal(shaped[:, :, :4, :9].reshape(-1, 9),
                                  np.loadtxt(original, skiprows=1, delimiter=",", dtype=np.int64))
    out = dict(sha256=dcfr.sha_file(path))
    for j, field in enumerate(FIELDS):
        rewards, vpip, raise_ = np.split(shaped[:, j, :, 3:], 3, axis=-1)
        assert not vpip[:, 4].any() and (raise_ <= vpip).all()
        assert (rewards[:, 4] >= -100).all()
        summary = out[field] = dict(passive=stats(rewards[:, 4].mean(1)))
        for i, arm in enumerate(ARMS):
            delta = rewards[:, i]-rewards[:, 4]
            summary[arm] = dict(vpip=vpip[:, i].mean(), pfr=raise_[:, i].mean(),
                                vs_passive=stats(delta.mean(1)),
                                entered_contribution=(delta*vpip[:, i]).mean(),
                                other_contribution=(delta*(1-vpip[:, i])).mean())
    return out


if __name__ == "__main__":
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    root, nets, tables = map(Path, sys.argv[1:])
    binary = root/"native/hu20-trainer/target/release/examples/hands"
    banks = []
    reach = json.loads((D/"reach.json").read_text())["banks"]
    hands = json.loads((D/"hands.json").read_text())["banks"]
    for b, fit, result in zip(BANKS, reach, hands, strict=True):
        folder = root/str(b)
        packets = recreate(folder, fit)
        with (folder/"control.csv").open("xb") as f:
            subprocess.run([binary, nets, tables, str(b+10), "control"], input=packets,
                           stdout=f, check=True)
        banks.append(audit(folder, result))
    print(json.dumps(banks, indent=2, allow_nan=False))
