# Reproduce Run 5

The M4 used Python 3.12.13 with assertions enabled, NumPy 2.5.4, CPU PyTorch 2.15.0 and Rust 1.89.0 with the repository lock file. Use the [pilot environment, K50 tables and three frozen opponents](../six-max-review/reproduction.md#inputs). The trainer starts from uniform play. No prior training output is required. From the repository root with a fresh destination and 70 GiB free, run

```sh
mkdir -p results
d=docs/reports/run5
bash "$d/reproduce.sh" results/run5 "$HOME/six-max-pr494/models" \
    "$HOME/deep-cfr-2m-timing-20261110/nets"
```

This assembles the steps used on the M4. Keep partial attempts separately. The runner compares the resulting aggregate tables with this directory. The working tree includes source and private builds, paired smoke runs, replay reservoirs, per-update receipts and exports, and complete seat outcomes. Exact replay can depend on hardware, library versions and threading.

## What is separate?

A uses the [ordinary Run 4A fit](../run4/run4.py). For B, start with two identical independent copies of the same network. At any decision, including opponents' decisions and actions sampled after exploration stops, the native traversal uses the preflop network at street zero and the postflop network on the flop, turn and river. `Traversal::with_postflop` enables that routing. Ordinary callers keep using the single network throughout. No private information is used to route an observation.

Each learner generates its own new self-play records. Retain one million uniformly sampled rows per record kind per arm. Sample 256 batches of 1,024 advantage slots with replacement using the same random seed schedule. The contents of corresponding slots may differ once training changes play. For B, partition the sampled indices by street, preserving duplicates. Each nonempty part makes a step on its corresponding network. Each computes the weighted squared error over legal labels divided by its own sum of iteration weights. This gives each part a full optimizer step even if it is small. The comparison includes this change in gradient normalization and optimizer work alongside the added capacity.

AdamW starts fresh on every update at 0.001 with weight decay 0.0001 and a 256-step cosine schedule. Carry the learned parameters forward. At each checkpoint fit a fresh single average network for 768 steps on ordinary strategy batches in both arms. The average learns pre-update policies and still represents all streets together. See the [frozen protocol](protocol.md).

## Exports and replay

Under `train/<seed>/<arm>/`, use the corresponding update JSON for SHA256s. [Checkpoint pins](checkpoints.csv) list all measured networks.

| Export | Arm A | Arm B |
|---|---|---|
| `adv-<t>.npnet` | All current decisions | Current preflop decisions only |
| `post-<t>.npnet` | Absent | Current postflop decisions only |
| `avg-<t>.npnet` | Fitted average, all streets | Fitted average, all streets |

To replay a final evaluation from the saved exports with the example built by `arena.sh`, run

```sh
out=results/run5
"$out/build/hu20-trainer/target/release/examples/run5" \
    "$HOME/six-max-pr494/models" "$HOME/deep-cfr-2m-timing-20261110/nets" \
    "$out/train" 20261214514001 128 16384 > "$out/replay-1.csv"
cmp "$out/replay-1.csv" "$out/arena/20261214514001-128.csv"
```

This uses an existing bank. No single model has been chosen for release.

## Reading the results

[Training](training.csv) records actual node counts, starts, drawn examples and optimizer steps. [12](update-12.csv), [24](update-24.csv), [48](update-48.csv), [80](update-80.csv) and [128](update-128.csv) report returns in BB/100. Seeds are 20261214514001 through 20261214514005 in ascending order. The [Run 4 scorer](../run4/report.py) and [independent verifier](../run4/verify.py) take the new seed list. Compare only within the Run 5 banks.

Each raw row is one complete focal hand. Within a deal, average over the six focal positions. One chip per hand equals one BB/100 at 100 chips per blind. A zero reference gives the level. Other rows are policy minus reference on paired deals. Take block errors separately per seed, then combine the five errors in quadrature divided by five. The conditional SE describes deal variation. The seed SD is the sample deviation of realized means. Fields share the same deals.

Passive checks or folds throughout. In each arm `adv` uses current play, `avg` the fitted average. At update 128, `pre` and `post` use the fitted average only on the indicated side of the flop, otherwise strategy800. These substitutions are descriptive and need not add. VPIP and PFR cover the preflop round. First entry and minimum-raise frequencies use the initial focal action, counting walks in the denominator. The minimum-raise contribution sums signed differences from check-fold only on hands where that action was taken, divided by all dealt hands. It depends on which cards the learner chose and all later decisions.

## Verification

The native tests use K50 and distinguish the two networks on all four streets. The Python isolation test changes preflop or postflop labels separately and checks that only the corresponding parameters move. Two paired smoke runs must reproduce byte for byte, and the baseline must match the pilot fitter. The first traversal stream and first preflop draw count must match within each pair. The arena checks conservation, symmetry and agreement with the earlier single-policy simulator on the first four blocks per bank. Analysis verifies export chains, seat order and counts. Final average comparisons are also recomputed directly from chips with the standard library.
