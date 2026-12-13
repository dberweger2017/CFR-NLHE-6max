"""Run from the repository root with the verified pilot, K50, opponents and a new path."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import time

SEEDS = (20261213049501, 20261213049502, 20261213049503)
PIN = "53d365fbbec3da35d8e3cadca7b121198f8ba2e63f22392f409cf233d129e1dc"


def check(root):
    assert shutil.disk_usage(root).free >= 40*2**30
    assert sum(p.stat().st_size for p in root.rglob("*")) < 12*2**30


def main(binary, pilot, tables, nets, dest):
    assert __debug__
    start = time.monotonic()
    dest.mkdir()
    check(dest)
    assert hashlib.sha256((pilot/"complete.sha256").read_bytes()).hexdigest() == PIN
    with (dest/"inputs.log").open("x") as f:
        subprocess.run(["shasum", "-a", "256", "-c", "complete.sha256"], cwd=pilot,
                       stdout=f, check=True, timeout=3600)
    assert len((dest/"inputs.log").read_text().splitlines()) == 552
    for name in ("a", "b", *SEEDS):
        check(dest)
        folder = dest/str(name)
        folder.mkdir()
        seed, size = (name, 4096) if name in SEEDS else (SEEDS[0], 8)
        subprocess.run([binary, tables, nets, pilot/"train", str(seed), str(size), folder],
                       check=True, timeout=86400-(time.monotonic()-start))
        assert sum(1 for _ in (folder/"games.csv").open()) == size*14
        assert sum(1 for _ in (folder/"cards.csv").open()) == 1326
        if name == "b":
            subprocess.run(["diff", "-qr", dest/"a", dest/"b"], check=True)
        print(name, round(time.monotonic()-start), flush=True)
    check(dest)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
