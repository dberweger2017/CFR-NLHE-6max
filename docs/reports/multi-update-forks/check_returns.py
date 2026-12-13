"""Recompute the paired feedback-versus-fixed whole-hand contrasts from chip triples."""
from collections import defaultdict
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import sys


def main(root):
    assert __debug__
    with (root/"summary/returns.csv").open() as f:
        summary={(r["arm"],r["field"],r["policy"]):r for r in csv.DictReader(f)
                 if r["policy"].endswith("_self") and r["ref"].endswith("_fixed")}
    assert len(summary)==12
    paths=sorted((root/"arena").glob("*.csv"))
    assert len(paths)==3
    for s,path in enumerate(paths,1):
        block=defaultdict(int)
        with path.open() as f:
            for row in csv.reader(f):
                b,field,pos=map(int,row[:3])
                chips=list(map(int,row[3::3]))
                assert len(chips)==41 and 0<=pos<6
                for j,arm in enumerate(("original","fixed","band")):
                    for m,source in enumerate(("order_self","retention_self")):
                        start=3+13*j+6*m
                        key=(arm,("adv1375","net1")[field],source)
                        block[key,b]+=sum(chips[i+1]-chips[i] for i in range(start,start+6,2))
        assert len(block)==12*2048
        for key,row in summary.items():
            d=[block[key,b]/18 for b in range(2048)]
            assert abs(float(row[f"seed{s}"])-mean(d))<1e-8
            assert abs(float(row[f"se{s}"])-stdev(d)/sqrt(2048))<1e-8
    print("Verified 36 paired game estimates and errors")


if __name__=="__main__":
    main(Path(sys.argv[1]))
