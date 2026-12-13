"""Recompute both primary measures independently, using raw doubles and no NumPy."""
import csv
from itertools import combinations
from pathlib import Path
from statistics import mean
import struct
import sys


def main(root):
    assert __debug__
    with (root/"summary/trajectories.csv").open() as f:
        rows={(r["source"],int(r["seed"])):r for r in csv.DictReader(f)
              if r["arm"]=="band" and r["step"]=="3"}
    with (root/"summary/means.csv").open() as f:
        pooled={r["source"]:r for r in csv.DictReader(f) if r["arm"]=="band" and r["step"]=="3"}
    for source,offset in (("order",4),("retention",25)):
        changes=[]
        for seed in range(20261213049501,20261213049504):
            raw=(root/"data"/str(seed)/"band/panel.bin").read_bytes()
            assert len(raw)==46*1326*96
            def spread(step):
                starts=[(offset+7*i+step)*1326*96 for i in range(3)]
                distance=0.
                for a,b in combinations(starts,2):
                    for hand in range(1326):
                        ix=96*hand+48
                        p=struct.unpack_from("<6d",raw,a+ix)
                        q=struct.unpack_from("<6d",raw,b+ix)
                        distance+=sum(abs(x-y) for x,y in zip(p,q))
                return distance/(2*1326*3)
            frozen,live=spread(3),spread(6)
            for key,x in (("fixed_tv",frozen),("self_tv",live),("feedback",live-frozen)):
                assert abs(float(rows[source,seed][key])-x)<1e-8
            changes.append(live-frozen)
        assert abs(float(pooled[source]["feedback"])-mean(changes))<1e-8
        print(source,changes,mean(changes))


if __name__=="__main__":
    main(Path(sys.argv[1]))
