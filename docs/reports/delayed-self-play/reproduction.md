# Reproduce the delayed self-play test

Use the [pilot environment](../six-max-review/reproduction.md#inputs), K50 tables, frozen opponents and the [indexed evidence](../../../RESULTS_INDEX.md) through #504. The M4 used Python 3.12.13 with assertions enabled, NumPy 2.5.4, CPU PyTorch 2.15.0 and Rust 1.89.0 with the repository lock file. From the repository root with a fresh destination and 52 GiB free, run

```sh
mkdir -p results
d=docs/reports/delayed-self-play
bash "$d/reproduce.sh" "$HOME/six-max-pr494/pilot" "$HOME/six-max-pr498" \
    "$HOME/six-max-pr500" "$HOME/six-max-pr502/main" "$HOME/six-max-pr504" \
    "$HOME/six-max-pr494/models" "$HOME/deep-cfr-2m-timing-20261110/nets" results/delay
```

The runner assembles the steps used on the M4. Keep any partial attempts separately. It checks all five predecessor manifests, builds private examples and compares the resulting aggregate tables with this directory. The [preceding experiment](../multi-update-forks/reproduction.md) documents how the perturbations and historical streams were made.

## Training and policy records

For each history, regenerate the historical streams through k and check their hashes. Reconstruct the surviving reservoir in slot order from #504's IDs, weights and counters. Check the full training rows against the original receipt. Start from that variant's exported learner. Fit with the existing optimizer resets, sampling schedule and retention rules. Verify identical batch indices against the immediate continuation at each step. The entire first receipt and opening panel must match. In the second step only the generator lags. The last stream comes from the delayed path's own k+2 model.

Under `data/<seed>/`, `runs.json` identifies the generating teacher and learning source by SHA256. The seven branches are control, order 1–3 and retention 1–3. Each has three learner exports and its own slot files. Read `panel.bin` as little-endian doubles shaped (7, 3, 1326, 12) in branch, step, card-pair order. The last six columns are action probabilities. Entry is one minus fold probability at this first decision. Step zero in [trajectories](trajectories.csv) comes from #504. Each spread averages total variation over all three unordered variant pairs and all hole pairs. Matched distance pairs the same variant under immediate and delayed generation.

## Whole hands

Each line of `arena/<seed>.csv` gives block, field (0 adv1375, 1 net1), position from button, then triples of signed chips, voluntary preflop entry and preflop raise. The order is check-fold, strategy800-s4000, natural immediate, natural delayed, then the six perturbed branches in panel order with fixed, immediate and delayed for each. The natural fixed and immediate paths coincide. The inherited #498 arena checks conservation, all-opponent symmetry and agreement with single-policy simulations. Only complete hands enter the analysis.

Average the six positions and relevant variants within each deal. A chip per hand equals one BB/100 at 100 chips per blind. Subtract on the same deals before taking standard errors across 8,192 blocks per seed. The two fields share deals. In [returns](returns.csv) a zero reference gives the level and passive denotes check-fold. Seed columns follow ascending seed order. The mean weights the three histories equally. Conditional SE is the Euclidean norm of three block errors divided by three. Seed SD separately measures observed variation among the three estimates.

## Independent checks

`verify.py` reads raw doubles and chip triples using only the standard library. For three probabilities the three absolute differences sum to twice their range. This gives an independent final spread calculation. For payoffs, sum the six paired chip differences at all six seats before dividing by 36 per deal.

To repeat the first seed, unpack the same source revision into a fresh checkout. Run both build commands from `reproduce.sh` with a fresh output directory. Run the same training command with `repeat` in place of `full`, then just the first seed of the arena loop in `evaluate.sh`. Compare the two `data/20261213049501` trees with `diff -qr` and the matching arena CSVs with `cmp`.

On the M4 the primary fits took about 331 seconds, excluding builds and evaluation. A clean private build from `2c0bfaa3` reproduced all 44 first-history training files byte for byte, including 21 network exports, and the complete 98,304-row first-history arena CSV. Both independent endpoint calculations passed. All 139 primary files passed the [manifest check](../../../RESULTS_INDEX.md).
