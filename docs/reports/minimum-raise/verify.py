"""Recompute paired gains directly from menu labels and chip returns."""
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def check(value, recorded):
    assert abs(value-float(recorded)) < 1e-8, (value, recorded)


def verify(root):
    assert __debug__
    with (root/"summary/returns.csv").open() as f:
        rows = {(r["field"],r["policy"],r["action"]):r for r in csv.DictReader(f)
                if r["ref"]=="original"}
    assert len(rows)==30
    policies = ("primary","untouched","current24","average24","strategy800")
    for s in (1,2,3):
        scores = {key:[0.]*32768 for key in rows}
        with (root/"arena"/f"2026121304950{s}.csv").open() as f:
            for i, row in enumerate(csv.reader(f)):
                b, field, pos = map(int,row[:3])
                assert 12*b + 6*field + pos == i
                if row[3]=="walk":
                    continue
                assert len(row)==136
                menu = int(row[5])
                if not menu & 8:
                    continue
                free = pos==2 and row[3]=="limped"
                labels = (1 if free else 0, 1 if free else 2, 4 if menu & 16 else 3)
                for k in range(10):
                    off = 6+13*k
                    q = float(row[off+4])
                    if q==0:
                        continue
                    policy = policies[max(0,k-5)]
                    denom = 36 if k<6 else 6
                    cost = int(row[off+10])
                    for j, action in zip(labels, ("passive","call","pot")):
                        assert menu & (1<<j)
                        value = int(row[off+7+j])
                        if j==0:
                            assert value == (0,-50,-100,0,0,0)[pos]
                        scores[("adv1375","net1")[field], policy, action][b] += q*(value-cost)/denom
            assert i+1 == 393216
        for key, values in scores.items():
            check(mean(values),rows[key][f"seed{s}"])
            check(stdev(values)/sqrt(32768),rows[key][f"se{s}"])
    for row in rows.values():
        check(mean(float(row[f"seed{s}"]) for s in (1,2,3)),row["mean"])
        check(sqrt(sum(float(row[f"se{s}"])**2 for s in (1,2,3)))/3,row["conditional_se"])
    print("90 paired history effects and errors verified, plus 30 pooled comparisons")


if __name__=="__main__":
    verify(Path(sys.argv[1]))
