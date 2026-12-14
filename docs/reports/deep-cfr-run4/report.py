"""Run 4's report (protocol.md: Decision rule). Standard library only.

Reads W/final/arena.csv and W/monitor/it*/; prints JSON. A block is one deck and button: the six
positions of a policy are averaged, then policies are paired within the block. Chips per hand with a
100-chip big blind equal BB/100.
"""
import csv, json, math, statistics, struct, sys
from collections import defaultdict
from pathlib import Path

FIELDS = {"0": "adv1375", "1": "net1"}
Z95, Z_BONF = 1.959964, 2.241403  # two-sided 95%, and 97.5% for two fields


def blocks(path):
    """{field: {policy: {block: mean chips over six positions}}} and behavior rates."""
    sums = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    rates = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    with open(path) as f:
        for r in csv.DictReader(f):
            sums[r["field"]][r["policy"]][r["block"]].append(int(r["chips"]))
            k = rates[r["field"]][r["policy"]]
            k["hands"] += 1
            for c in ("vpip", "pfr", "fold_pre", "fold_post", "free_win"):
                k[c] += int(r[c])
    out = {}
    for f, pol in sums.items():
        out[f] = {}
        for p, b in pol.items():
            assert all(len(v) == 6 for v in b.values()), "six positions per block"
            out[f][p] = {k: sum(v) / 6 for k, v in b.items()}
    return out, rates


def contrast(a, b, z):
    keys = sorted(a, key=int)
    assert keys == sorted(b, key=int)
    d = [a[k] - b[k] for k in keys]
    m, se = statistics.fmean(d), statistics.stdev(d) / math.sqrt(len(d))
    return {"mean": round(m, 3), "se": round(se, 3), "low": round(m - z * se, 3), "high": round(m + z * se, 3), "blocks": len(d)}


def panel(path):
    raw = Path(path).read_bytes()
    assert len(raw) == 1326 * 6 * 8
    v = struct.unpack(f"<{1326 * 6}d", raw)
    return [v[i * 6:(i + 1) * 6] for i in range(1326)]


def tv(p, q):
    return statistics.fmean(0.5 * sum(abs(x - y) for x, y in zip(a, b)) for a, b in zip(p, q))


def main(w):
    w = Path(w)
    final, rates = blocks(w / "final" / "arena.csv")
    primary = {FIELDS[f]: contrast(final[f]["candidate"], final[f]["passive"], Z_BONF) for f in sorted(final)}
    passed = all(c["low"] > 0 for c in primary.values())
    report = {
        "final_iteration": json.loads((w / "final.json").read_text())["iteration"],
        "decision": "pass" if passed else "fail",
        "primary_candidate_minus_check_fold_bonferroni": primary,
        "secondary": {
            FIELDS[f]: {ref: contrast(final[f]["candidate"], final[f][ref], Z95) for ref in ("strategy800", "strategy1375") if ref in final[f]}
            for f in sorted(final)
        },
        "absolute": {FIELDS[f]: {p: round(statistics.fmean(v.values()), 3) for p, v in final[f].items()} for f in sorted(final)},
        "behavior": {FIELDS[f]: {p: {c: round(n / k["hands"], 4) for c, n in k.items() if c != "hands"} for p, k in rates[f].items()}
                     for f in sorted(rates)},
        "monitoring": [],
    }
    checkpoints = sorted((int(d.name[2:]), d) for d in (w / "monitor").glob("it*") if (d / "arena.csv").exists())
    previous = None
    for t, d in checkpoints:
        m, _ = blocks(d / "arena.csv")
        row = {"iteration": t}
        for f in sorted(m):
            row[FIELDS[f]] = {ref: contrast(m[f]["candidate"], m[f][ref], Z95) for ref in ("passive", "strategy800")}
        p = panel(d / "panel.f8")
        row["opening_entry"] = round(statistics.fmean(1 - x[0] for x in p), 4)
        if previous is not None:
            row["opening_spread_from_previous"] = round(tv(p, previous), 4)
        previous = p
        report["monitoring"].append(row)
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
