# Reproduce Run 4

Use the [pilot environment and inputs](../six-max-review/reproduction.md#inputs). The 16 GiB M4 used Python 3.12.13 with assertions enabled, NumPy 2.5.4, CPU PyTorch 2.15.0 and Rust 1.89.0 with the repository lock file. From the repository root with a fresh destination and 70 GiB free, run

```sh
python -m pytest -q tests/test_neural_deep_cfr.py
mkdir -p results
d=docs/reports/run4
bash "$d/reproduce.sh" results/run4 "$HOME/six-max-pr494/models" \
    "$HOME/deep-cfr-2m-timing-20261110/nets"
```

This assembles the steps used on M4. Keep partial attempts separately. The runner compares aggregate CSVs with this directory. CPU, library versions and threading matter for exact replay. The native loader checks K50 and all network hashes. The output directory holds both reservoirs, per-update receipts and exports, plus complete seat results. No training histories from earlier PRs are needed.

## Using the new sampler

The reusable trainer option is `--preflop-rows 256` with `--batch 1024` on `python -m scripts.neural_deep_cfr train --kind advantage`. Omitting the option preserves ordinary sampling. The quota must be positive and smaller than the batch. Both strata must have data. Street zero is preflop. Streets one through three form a single postflop pool. Each draw is uniform with replacement within its stratum. Indices are sorted for gathering. Rows keep their iteration weights. The masked squared error is still normalized by the sum of weights within each batch. A 25% share of draws need not mean a 25% share of loss or gradient.

The research runner uses the same sampler and logs how many preflop draws actually entered each fit. Two paired smoke runs must match byte for byte. It compares all baseline parameters against the pilot's fit in both short updates. At full size each pair must start from identical weights and first traversal bytes. Both arms use the pilot's unchanged strategy fit. For the [frozen settings](protocol.md) the optimizer is reset on each fit with the previous advantage network retained. The average is trained from scratch at each checkpoint on retained strategies through that update.

## Loading the candidates

Read `train/<seed>/<arm>/<t>.json` for hashes and use `adv-<t>.npnet` for regret matching or `avg-<t>.npnet` for the fitted average. A is ordinary replay and B is the quota. Both are native policy-network exports, not optimizer snapshots. [Checkpoint pins](checkpoints.csv) list current and average SHA256s for all 50 measured endpoints. Use the runner's Rust arena from a build containing `arena.sh`'s example to play both arms against both fields. For example, from a completed reproduction

```sh
out=results/run4
"$out/build/hu20-trainer/target/release/examples/run4" \
    "$HOME/six-max-pr494/models" "$HOME/deep-cfr-2m-timing-20261110/nets" \
    "$out/train" 20261213512001 128 16384 > "$out/replay-1.csv"
cmp "$out/replay-1.csv" "$out/arena/20261213512001-128.csv"
```

This replays an existing evaluation bank. It is not a new held-out evaluation. All ten final models remain research candidates. No one seed was selected for release.

## Reading the evidence

[Training](training.csv) records actual node counts, starts, generated rows and draws. [12](update-12.csv), [24](update-24.csv), [48](update-48.csv), [80](update-80.csv) and [128](update-128.csv) report returns in BB/100. The seed columns run from 20261213512001 to 20261213512005 in order. A zero reference gives an absolute level. Otherwise the value is policy minus reference on the same deals. Passive checks when free and folds otherwise. The historical reference is strategy800-s4000. The `adv` player uses the current advantage network and `avg` uses the fitted average. At 128, `pre` and `post` use the fitted average only on the indicated side of the flop, with strategy800 on the other side. Those hybrid effects are not additive.

Each arena row is a complete focal hand, in block, field, policy and position order. The private patch adds the first focal action label to #494's outcomes. A walk or the passive control has sentinel −1. Voluntary entry (VPIP) and preflop raise (PFR) cover the full preflop round. First entry and first minimum raise count only the initial focal decision, with walks in the denominator. The minimum contribution is the signed learner minus check-fold chip difference on hands where the learner actually selected a minimum raise, zero elsewhere, per 100 dealt hands. It includes all subsequent play. Different learners choose different hands, so this measure cannot compare alternative sizes on identical hands. See [#510](../minimum-raise/README.md) for a matched sizing comparison.

Average the six focal positions within a deal. One chip per hand equals one BB/100 at 100 chips per blind. Compute paired differences within the deal before estimating block errors for each seed. The conditional SE combines those five errors in quadrature divided by five. The seed SD is the sample deviation of the five realized means. The fields share deals. Intermediate checkpoints use separate banks, so changes over time are descriptive.

The native evaluator checks legality, conservation and all-opponent symmetry, and compares the first four blocks of each bank with the unmodified pilot simulator. `report.py` checks the model chain, draws, seat order and totals. `verify.py` independently recomputes 50 primary and benchmark contrasts with their errors from raw chip outcomes using the Python standard library.
