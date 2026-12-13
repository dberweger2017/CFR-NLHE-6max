"""Matched returns for the nine preselected swings."""
import csv
from pathlib import Path
import shutil
import subprocess
import sys
import time

ARMS = ("original","fixed","band")
SEEDS = (20261213049501,20261213049502,20261213049503)
FIRST = ((18,6,13),(19,6,12),(10,17,8))
N = 8192


def check_selection():
    with (Path(__file__).parent.parent/"policy-mixtures/scores.csv").open() as f:
        rows = list(csv.DictReader(f))
    for seed, starts in zip(SEEDS,FIRST):
        for arm,k in zip(ARMS,starts):
            enter = {int(r["checkpoint"]):float(r["enter"]) for r in rows
                     if r["arm"]==arm and int(r["seed"])==seed}
            assert k == max(range(6,22),key=lambda j: abs(enter[j+3]-enter[j]))


def main(binary, tables, nets, pilot, root):
    assert __debug__
    check_selection()
    start = time.monotonic()
    root.mkdir()
    for name in ("a","b",*SEEDS):
        seed,n = (name,N) if name in SEEDS else (SEEDS[0],8)
        out = root/f"{name}.bin"
        assert shutil.disk_usage(root).free > 40*2**30
        assert sum(p.stat().st_size for p in root.iterdir()) + n*323*4 < 12*2**30
        args = [seed,n,out,*FIRST[SEEDS.index(seed)]]
        subprocess.run([binary,tables,nets,pilot/"train",*map(str,args)],
                       check=True,timeout=86400-(time.monotonic()-start))
        assert out.stat().st_size == n*323*4
        if name=="b":
            assert out.read_bytes()==(root/"a.bin").read_bytes()
        print(name,round(time.monotonic()-start),flush=True)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
