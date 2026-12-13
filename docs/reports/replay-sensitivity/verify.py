"""Recompute the three primary RMS comparisons directly from panel bytes."""
from itertools import combinations
import csv
from math import sqrt
from pathlib import Path
import struct
import sys


def main(root,prior):
    assert __debug__
    with (root/"summary/sensitivity.csv").open() as f:
        report={(r["seed"],r["source"]):r for r in csv.DictReader(f) if r["arm"]=="band"}
    cases={"order":[1,2,3],"retention":[4,8,12],"draw":[16,17,18]}
    sums={key:[] for key in cases}
    for seed,(h,l) in zip(range(20261213049501,20261213049504),[(13,16),(12,15),(11,8)]):
        with (prior/"probe"/str(seed)/"cards.csv").open() as f:
            delta=[[float(row[2+6*(54+h)+i])-float(row[2+6*(54+l)+i]) for i in range(6)]
                   for row in csv.reader(f)]
        assert len(delta)==1326
        current={key:[] for key in cases}
        for k in (h,l):
            raw=(root/"data"/str(seed)/"band"/str(k)/"panel.bin").read_bytes()
            assert len(raw)==19*1326*96
            for key,positions in cases.items():
                scores=[]
                for pos in positions:
                    score=0.
                    for i,d in enumerate(delta):
                        z=struct.unpack_from("<6d",raw,(pos*1326+i)*96)
                        score+=sum(x*(v-z[0]) for x,v in zip(d,z))
                    scores.append(score/1326)
                current[key].extend((a-b)**2 for a,b in combinations(scores,2))
        for key in cases:
            assert len(current[key])==6
            assert abs(sqrt(sum(current[key])/6)-float(report[str(seed),key]["gain"]))<1e-8
            sums[key].extend(current[key])
    for key in cases:
        rms=sqrt(sum(sums[key])/18)
        assert abs(rms-float(report["pooled",key]["gain"]))<1e-8
        print(key,rms)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
