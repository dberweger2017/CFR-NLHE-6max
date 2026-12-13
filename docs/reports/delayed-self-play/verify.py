"""Recompute the primary comparisons from raw files with the standard library."""
from collections import defaultdict
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
from struct import iter_unpack
import sys


def spread(folder, indices):
    panel = [row[6:] for row in iter_unpack("<12d", (folder/"panel.bin").read_bytes())]
    a,b,c = [panel[i*1326:(i+1)*1326] for i in indices]
    # Sum of the three absolute differences per action equals twice the range.
    return sum(max(triple)-min(triple) for hand in zip(a,b,c)
               for triple in zip(*hand)) / (3*1326)


def check(actual, recorded):
    assert abs(actual-float(recorded)) < 1e-8, (actual, recorded)


def verify(root, previous):
    with (root/"summary/trajectories.csv").open() as f:
        tv = {(r["seed"], r["source"]):r for r in csv.DictReader(f) if r["step"]=="3"}
    with (root/"summary/returns.csv").open() as f:
        game = {r["field"]:r for r in csv.DictReader(f)
                if r["policy"]=="both_delayed" and r["ref"]=="both_immediate"}
    assert len(tv)==6 and len(game)==2
    for s in (1,2,3):
        seed = f"2026121304950{s}"
        for source, old, new in (("order",(10,17,24),(5,8,11)), ("retention",(31,38,45),(14,17,20))):
            a = spread(previous/"data"/seed/"band", old)
            b = spread(root/"data"/seed, new)
            check(a, tv[seed,source]["immediate"])
            check(b, tv[seed,source]["delayed"])
            check(a-b, tv[seed,source]["reduction"])
        scores = defaultdict(int)
        with (root/"arena"/f"{seed}.csv").open() as f:
            for row in csv.reader(f):
                block, field, seat = map(int,row[:3])
                chips = list(map(int,row[3::3]))
                assert len(chips)==22 and 0<=seat<6
                scores[field,block] += sum(chips[6::3])-sum(chips[5::3])
        assert len(scores)==2*8192
        for field, name in enumerate(("adv1375","net1")):
            d = [scores[field,i]/36 for i in range(8192)]
            check(mean(d), game[name][f"seed{s}"])
            check(stdev(d)/sqrt(8192), game[name][f"se{s}"])
    print("Verified six final spread contrasts and six paired payoffs with errors")


if __name__=="__main__":
    assert __debug__
    verify(*map(Path,sys.argv[1:]))
