"""Recompute the primary two projections without NumPy or analysis helpers."""
from collections import Counter
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev
import struct
import sys


def check(root,pilot,prior):
    assert __debug__
    with (root/"summary/paired.csv").open() as f:
        summary={r["measure"]:r for r in csv.DictReader(f) if r["arm"]=="band"}
    estimates=[]
    for j,(h,l) in enumerate(((13,16),(12,15),(11,8))):
        seed=str(20261213049501+j)
        counts=Counter()
        with (pilot/"train"/seed/"band/advantage/rows.u1").open("rb") as f:
            while record:=f.read(644):
                if record[:3]==bytes([0,6,0]) and record[372]==0:
                    assert record[3]==29
                    counts[int.from_bytes(record[4:8],"little")]+=1
        def weight(k):
            den=sum(counts[t]*t for t in range(1,k+1))
            return [(t*counts[t]/den if t<=k else 0) for t in range(1,25)]
        change=[a-b for a,b in zip(weight(h),weight(l))]
        differences={}
        predictions=[]
        folder=prior/"probe"/seed
        with (folder/"scores.bin").open("rb") as f,(folder/"cards.csv").open() as cards:
            for row in csv.reader(cards):
                s=struct.unpack("<450f",f.read(1800))
                def prob(k,a):
                    return float(row[2+6*(54+k)+a])
                d=[prob(h,a)-prob(l,a) for a in (0,2,3,4)]
                differences[int(row[0]),int(row[1])]=d
                # Both policies sum to one, so the common baseline cancels.
                predictions.append(sum(v*(s[6*(50+h)+a]-s[6*(50+l)+a]) for v,a in zip(d,(0,2,3,4))))
        assert len(differences)==1326
        results=[]
        data=(root/"returns"/f"{seed}.bin").read_bytes()
        for row in struct.iter_unpack("<323i",data):
            d=differences[row[1],row[2]]
            results.append(sum(w*sum(d[a]*row[3+4*(54+t)+a] for a in range(4))
                               for t,w in enumerate(change))/100)
        assert len(results)==8192
        pred,observed,se=mean(predictions),mean(results),stdev(results)/sqrt(len(results))
        estimates.append((pred,observed,se))
        for name,key,value in [("pred_shift","seed",pred),("hist_shift","seed",observed),("hist_shift","se",se)]:
            assert abs(float(summary[name][key+str(j+1)])-value)<1e-7
        print(seed,pred,observed,se)
    pred,obs,err=zip(*estimates)
    assert abs(float(summary["hist_shift"]["conditional_se"])-sqrt(sum(x*x for x in err))/3)<1e-7
    assert abs(float(summary["pred_shift"]["mean"])-mean(pred))<1e-7
    assert abs(float(summary["hist_shift"]["mean"])-mean(obs))<1e-7


if __name__=="__main__":
    check(*map(Path,sys.argv[1:]))
