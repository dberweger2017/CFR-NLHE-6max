"""Recreate F in memory and pipe weights to the existing native player."""
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
import torch

from reach import BANKS, STARTS
from transfer import ARMS, dcfr, fit, measure, read

FIELDS = ("late", "net1")
D = Path(__file__).parent


def payload(model):
    widths = [612, 512, 256, 128, 6]
    header = dict(format="nplayer-policy-network-v1", activation="relu", output="advantage-6",
                  layout_sha256="33d180c77adfd1d322afa313949cb5b7bade2469a92b86022458635d650adb8b",
                  features=612, layers=[{"in": a, "out": b} for a, b in zip(widths, widths[1:])])
    meta = json.dumps(header).encode()
    body = b"".join(p.detach().numpy().astype("<f4").tobytes() for p in model.parameters())
    packet = dcfr.NET_MAGIC + len(meta).to_bytes(8, "little") + meta + body
    return len(packet).to_bytes(8, "little") + packet


def recreate(folder, expected):
    test, _, info = read(folder, "test", "fixed", STARTS)
    assert info == expected["test"]
    packets = []
    for arm in ARMS:
        train, _, info = read(folder, "train", arm)
        assert info == expected["training"][arm]
        model = fit(train, expected["fit_seed"])
        _, stats = measure(model, test)
        if stats != expected["fits"][arm]:
            raise ValueError(f"{folder} {arm} differs from F")
        packets.append(payload(model))
    return b"".join(packets)


def stats(blocks):
    return [blocks.mean(), blocks.std(ddof=1)/np.sqrt(len(blocks))]


def summarize(path):
    rows = np.loadtxt(path, skiprows=1, delimiter=",", dtype=np.int64)
    expected = np.indices((4096, 2, 4)).reshape(3, -1).T
    np.testing.assert_array_equal(rows[:, :3], expected)
    # Chips per hand equal BB per 100 hands at a 100-chip big blind.
    blocks = rows[:, 3:].mean(1).reshape(4096, 2, 4)
    result = {"sha256": dcfr.sha_file(path)}
    for j, field in enumerate(FIELDS):
        result[field] = {arm: dict(absolute=stats(blocks[:, j, i]),
                                  delta=stats(blocks[:, j, i]-blocks[:, j, 0]))
                         for i, arm in enumerate(ARMS)}
    return result


def combine(banks):
    summary = {}
    for field in FIELDS:
        summary[field] = {}
        for arm in ARMS:
            result = {}
            for metric in ("absolute", "delta"):
                means, errors = np.array([b[field][arm][metric] for b in banks]).T
                result[metric] = [means.mean(), np.linalg.norm(errors)/len(errors)]
                if metric == "delta" and arm == "fixed":
                    result["passes"] = bool((means > 0).all() and means.mean() > 2*result[metric][1])
            summary[field][arm] = result
    return summary


if __name__ == "__main__":
    torch.set_num_threads(4)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    root, nets, tables = map(Path, sys.argv[1:])
    binary = root/"native/hu20-trainer/target/release/examples/hands"
    banks = []
    for b, expected in zip(BANKS, json.loads((D/"reach.json").read_text())["banks"], strict=True):
        folder = root/str(b)
        path = folder/"hands.csv"
        packets = recreate(folder, expected)
        with path.open("xb") as f:
            subprocess.run([binary, nets, tables, str(b+10)], input=packets, stdout=f, check=True)
        banks.append(summarize(path))
    print(json.dumps(dict(banks=banks, summary=combine(banks)), allow_nan=False, indent=2))
