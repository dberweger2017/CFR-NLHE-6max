"""Independent chip-level check of final average comparisons using the standard library."""
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def check(value, recorded):
    assert abs(value - float(recorded)) < 1e-8, (value,recorded)


def verify(root, seeds=range(20261213512001, 20261213512006)):
    with (root/"summary/update-128.csv").open() as f:
        rows = {(r["field"],r["policy"],r["ref"]):r for r in csv.DictReader(f)
                if r["policy"] in ("A-avg","B-avg") and r["ref"]!="zero"}
    assert len(rows)==10
    for s,seed in enumerate(seeds,1):
        paths = {(field,p):[0]*16384 for field in ("adv1375","net1")
                 for p in ("A-avg","B-avg","passive","strategy800")}
        with (root/"arena"/f"{seed}-128.csv").open() as f:
            reader = csv.reader(f)
            next(reader)
            for i, row in enumerate(reader):
                if row[3] in ("A-avg","B-avg","passive","strategy800"):
                    paths[("adv1375","net1")[int(row[2])],row[3]][int(row[0])] += int(row[5])
            assert i+1 == 16384*120
        for (field,policy,ref),row in rows.items():
            gains = [(a-b)/6 for a,b in zip(paths[field,policy],paths[field,ref])]
            check(mean(gains),row[f"seed{s}"])
            check(stdev(gains)/128,row[f"se{s}"])
    for row in rows.values():
        values = [float(row[f"seed{s}"]) for s in range(1,6)]
        check(mean(values),row["mean"])
        check(stdev(values),row["seed_sd"])
        check(sqrt(sum(float(row[f"se{s}"])**2 for s in range(1,6)))/5,row["conditional_se"])
        assert sum(v>0 for v in values)==int(row["positive"])
    print("Verified 50 final history comparisons and 10 pooled estimates")


if __name__=="__main__":
    assert __debug__
    verify(Path(sys.argv[1]))
