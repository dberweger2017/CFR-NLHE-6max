"""Recompute the primary decision directly from seat payouts using the standard library."""
from collections import defaultdict
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def check(root):
    with (root/"report/contrasts.csv").open() as f:
        summary = {(r["field"], r["policy"], r["ref"]): r for r in csv.DictReader(f) if r["t"] == "24"}
    estimates = defaultdict(list)
    paths = sorted((root/"arena").glob("*-24.csv"))
    assert len(paths) == 3
    for path in paths:
        payouts = defaultdict(dict)
        with path.open() as f:
            for r in csv.DictReader(f):
                key = (int(r["field"]), r["policy"], int(r["block"]))
                seat = (int(r["pos"])+int(r["button"])) % 6
                assert seat not in payouts[key]
                payouts[key][seat] = int(r["chips"])
        assert len(payouts) == 4096*2*14 and all(len(v) == 6 for v in payouts.values())
        for field, name in enumerate(("adv1375", "net1")):
            for policy in ("fixed-avg", "band-avg"):
                for ref in ("passive", "original-avg"):
                    d = [(sum(payouts[field,policy,i].values())-sum(payouts[field,ref,i].values()))/6
                         for i in range(4096)]
                    estimates[name,policy,ref].append((mean(d), stdev(d)/64))
    for k, values in estimates.items():
        row = summary[k]
        gains, errors = zip(*values)
        delta, se = mean(gains), sqrt(sum(e*e for e in errors))/3
        assert abs(delta-float(row["delta"])) < 1e-6 and abs(se-float(row["se"])) < 1e-6
        assert int(row["positive"]) == int(min(gains) > 0 and delta > 2*se)
        print(*k, round(delta, 2), round(se, 2), row["positive"])


if __name__ == "__main__":
    assert __debug__
    check(Path(sys.argv[1]))
