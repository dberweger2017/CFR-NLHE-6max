"""Recompute the clean-open contrast directly from chip outcomes and action weights."""
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def check(value, recorded):
    assert abs(value - float(recorded)) < 1e-8, (value, recorded)


def verify(root):
    assert __debug__
    with (root/"summary/groups.csv").open() as f:
        rows = {r["field"]:r for r in csv.DictReader(f) if r["group"]=="clean"}
    with (root/"summary/pooled.csv").open() as f:
        minimum = {r["field"]:r for r in csv.DictReader(f) if r["action"]=="minimum"}
    for seed in range(1,4):
        pooled = [[0.0]*8192 for _ in range(2)]
        scores = [[0.0]*8192 for _ in range(2)]
        with (root/"arena"/f"2026121304950{seed}.csv").open() as f:
            for row in csv.reader(f):
                if row[3] == "walk":
                    continue
                block, field, pos = map(int,row[:3])
                pooled[field][block] += sum(float(row[j])*(int(row[4])-int(row[j+6]))
                                            for j in range(9,83,13))/36
                if row[3] != "clean":
                    continue
                assert pos != 3 and len(row)==83
                fold = (0,-50,-100,0,0,0)[pos]
                assert int(row[4]) == fold
                for off in range(5,83,13):
                    assert int(row[off+7]) == fold and float(row[off+2])==0
                    # Folds contribute zero. Only calls and raises change the payoff.
                    for a in range(2,6):
                        q = float(row[off+1+a])
                        chips = int(row[off+7+a])
                        scores[field][block] += q*(fold-chips)/36
        for field, name in enumerate(("adv1375","net1")):
            check(mean(pooled[field]), minimum[name][f"seed{seed}"])
            check(stdev(pooled[field])/sqrt(8192), minimum[name][f"se{seed}"])
            check(mean(scores[field]), rows[name][f"seed{seed}"])
            check(stdev(scores[field])/sqrt(8192), rows[name][f"se{seed}"])
    for row in (*rows.values(), *minimum.values()):
        check(mean(float(row[f"seed{i}"]) for i in (1,2,3)), row["loss"])
        check(sqrt(sum(float(row[f"se{i}"])**2 for i in (1,2,3)))/3,row["conditional_se"])
    print("Both fields, all three clean-open and minimum-raise means and errors verified")


if __name__=="__main__":
    verify(Path(sys.argv[1]))
