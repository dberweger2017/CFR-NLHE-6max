# Reproduce the M4 review

Use the source in this PR. No deployed service is needed. The scripts build a private copy of the Rust trainer under the specified output path to expose the existing bounded traversal for a supplied starting hand. They do not patch the working trainer. All Python scripts use the existing encoder layout, simulator outputs or existing loss and inference rules. No hidden hand values enter the network input. Derived model weights travel through an anonymous pipe and are never published.

## Inputs

- The M4 environment was Apple silicon, macOS 26.6, Rust 1.89.0 with the repository lock file, Python 3.12.13, NumPy 2.5.4 and PyTorch 2.15.0. CPU, six Rust workers and four PyTorch threads. Use Python with assertions enabled. Exact reproduction of floating-point results requires a matching environment.
- Set `NETS` to a directory with `adv1375.npnet` and `strategy800-s4000.npnet` from [run 1](../neural-deep-cfr-scratch/networks.sha256) and `net1.npnet` from [imitation](../neural-policy-fallback/networks.json). SHA256 is checked at load. Existing M4 location is `~/deep-cfr-2m-timing-20261110/nets`.
- Set `K50` to the three pinned `{flop,turn,river}-k50.bin` files from [v0.5.3](https://github.com/dberweger2017/CFR-NLHE-6max/releases/tag/v0.5.3). The native loader checks SHA256, street and bucket count. M4 uses `~/six-max-pr494/models`.
- Set `NOISE_RUNS` to [#490's saved draws](../advantage-target-noise/results.md), M4 `~/m4-queue-20261110/a-target-noise/runs`. Only the eight 3/8 files are used. [Their checksums](continuation-summary.json) identify the exact compressed inputs.
- The full run depends on these research inputs. A checkout alone suffices to inspect the aggregate evidence. No run 3 checkpoint was available locally and bb128 was unreachable. The analysis of run 3 relies on committed records.

## Commands

From the repository root in the matching Python environment, choose a **new** output directory under ignored results. Allow 5 GiB free in addition to inputs and the compiler cache.

```sh
D=docs/reports/six-max-review
mkdir -p results
PYTHONPATH=. python "$D/check.py"
bash "$D/reproduce.sh" results/review "$NETS" "$K50" "$NOISE_RUNS"
```

The runner compares seven aggregate outputs byte for byte with this PR, including raw data digests. If a check fails, keep the output for diagnosis. Do not mix incomplete runs with new measurements. The original science inputs and outputs stay in place.

## How to read the files

- [Protocol A–C](protocol.md) led to [counts and behaviors](measures.json) and [continuation estimates](continuation-summary.json).
- [D](allocation.md) led to [the equal-draw comparison](allocation.json). Each test deal is disjoint from construction. Standard errors condition on the constructions.
- [E](transfer.md) led to [matched-node fits](fits.json). A record represents a generated opportunity. Test deals are the uncertainty units. Parallel work past the stopping point is discarded before writing a buffer.
- [F](reach.md) led to [fresh-bank contrasts](reach.json). A record here is only the first focal decision reached per street. Openings with different legal sets are masked before matching regrets.
- [G](hands.md) led to [whole-hand results](hands.json) and a [passive control](control.json). Each pair of numbers under absolute, delta, passive and vs_passive gives a mean followed by its conditional standard error. Per-seat chip payouts are converted to BB/100 using the 100-chip big blind. The arithmetic mean of six seats is one independent test block. The subsequent passive control replays the original seats exactly. Its hands add no independent deals.

The seven summaries contain all aggregate numbers used for the follow-ups. For F and G, fitting is paired across arms within a bank. All estimates condition on the available source networks. Neither additional fits nor duplicate seats supply independent replications of historical self-play.
