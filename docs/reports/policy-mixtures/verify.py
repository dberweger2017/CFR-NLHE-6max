"""Recalculate the primary case from seat rows without the array analysis."""
from collections import defaultdict
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def check(root):
    with (root/"summary/contrasts.csv").open() as f:
        summary = {(r["field"],r["policy"],r["ref"]):r for r in csv.DictReader(f)
                   if r["metric"]=="whole" and r["arm"]=="band"}
    with (Path(__file__).parent.parent/"six-max-review/pilot/opening.csv").open() as f:
        source = [r for r in csv.DictReader(f) if r["arm"]=="band"]
    paths = sorted(root.glob("20*/games.csv"))
    assert len(paths)==3
    stats = defaultdict(list)
    for path in paths:
        mass = {int(r["update"])-1:int(r["rows"])*int(r["update"])
                for r in source if r["seed"]==path.parent.name}
        assert sorted(mass)==list(range(24))
        by_block = defaultdict(list)
        with path.open() as f:
            for r in csv.reader(f):
                if r[2]=="6":
                    continue
                assert len(r)==243
                payouts = [int(x) for x in r[3::3]]
                def mix(start):
                    return sum(payouts[i+54]*mass[i] for i in range(start,24))/sum(mass[i] for i in range(start,24))
                hist = mix(0)
                by_block[int(r[1]),int(r[0])].append((hist-payouts[79],payouts[78]-payouts[79],
                                                        mix(18)-hist,hist-payouts[0]))
        assert len(by_block)==8192 and all(len(x)==6 for x in by_block.values())
        for field,name in enumerate(("adv1375","net1")):
            for j,(policy,ref) in enumerate((("history","fit"),("current","fit"),
                                              ("recent","history"),("history","passive"))):
                d = [mean(a[j] for a in by_block[field,b]) for b in range(4096)]
                stats[name,policy,ref].append((mean(d),stdev(d)/64))
    for k,data in stats.items():
        gains,errors = zip(*data)
        delta,se = mean(gains),sqrt(sum(x*x for x in errors))/3
        r = summary[k]
        for col,x in zip(("mean","se","sd","seed1","seed2","seed3","se1","se2","se3"),
                         (delta,se,stdev(gains),*gains,*errors)):
            assert abs(float(r[col])-x)<1e-6
        assert int(r["screen"]) == int(min(gains)>0 and delta>2*se)
        print(*k,round(delta,3),round(se,3))


if __name__=="__main__":
    assert __debug__
    check(Path(sys.argv[1]))
