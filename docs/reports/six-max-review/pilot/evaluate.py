"""Replay the same decks and seat streams for each focal policy and both fields."""
from pathlib import Path
import subprocess
import sys
import time

from train import CHECKS, SEEDS, dcfr, guard


def main(binary, tables, nets, folder):
    assert __debug__
    root = Path(folder)
    log = (root/"train.log").stat()
    start = time.monotonic() - (time.time() - getattr(log, "st_birthtime", log.st_mtime))
    out = root/"arena"
    out.mkdir()
    for replay in (False, True):
        for seed in SEEDS:
            for t in ((24,) if replay else CHECKS):
                guard(root, start)
                size = 4096 if t == 24 else 512
                path = out/f"{seed}-{t}.csv"
                dest = path.with_suffix(".replay") if replay else path
                with dest.open("xb") as f:
                    subprocess.run([binary, tables, nets, root/"train", str(seed), str(t), str(size)],
                                   stdout=f, check=True, timeout=86400-(time.monotonic()-start))
                assert dcfr.sha_file(dest) == dcfr.sha_file(path)
                print(dest.name, dcfr.sha_file(dest), flush=True)
    guard(root, start)


if __name__ == "__main__":
    main(*sys.argv[1:])
