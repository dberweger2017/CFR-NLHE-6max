# Reproduce the minimum-raise comparison

Use the [pilot environment and assets](../six-max-review/reproduction.md#inputs) and [indexed #494 and #504 evidence](../../../RESULTS_INDEX.md). The M4 used CPU Rust 1.89.0 with the repository lock file and Python 3.12.13 with assertions enabled and NumPy 2.5.4. The Python scripts require the research environment. From the repository root with a fresh destination and 52 GiB free, run

```sh
mkdir -p results
d=docs/reports/minimum-raise
bash "$d/reproduce.sh" "$HOME/six-max-pr494/pilot" "$HOME/six-max-pr504" \
    "$HOME/six-max-pr494/models" "$HOME/deep-cfr-2m-timing-20261110/nets" results/minimum
```

The runner assembles the steps used on M4. Keep partial attempts separately. The input check verifies the pinned manifests and 1,450 files. The private Rust build reuses the [#508 first-decision simulator](../facing-open/facing.rs) and #494 single-policy continuation. It adds a legal menu bitmask to each decision record and loads four more policies before running the new block schedule. The #504 natural control hash must match the corresponding pilot model. The loader verifies all learner, opponent and K50 pins.

## What changes on a hand?

We use pilot streams with training seed plus 10,000,000. Each block contains a deck, button and six seat streams. Within each field, play to the first decision of the focal seat. Each opponent sees only its own observation. Rotate through all six focal positions. All learners see the same prefix at a given position and field. Walks end before the big blind makes a decision.

Each legal action receives one complete continuation. Consume the focal action draw once so that each branch starts with the same remaining random streams. Play every later decision normally, including later raises. The dealer and opponents may respond differently to different actions. Check chip conservation and verify the sampled learner payout against an independent replay from the beginning of each hand on the first 32 blocks of each history.

If the learner minimum-raises with probability q, moving that probability to alternative A changes its expected payout on this block by

```text
q × (chips after A − chips after minimum raise)
```

This applies to the actual minimum-raise probability for these cards. It compares alternatives without conditioning on a lucky or unlucky sampled action. The standard menu labels are fold, check, call, minimum raise, pot raise and maximum raise. Pot uses the game's clamped target, retaining minimum if no distinct label 4 exists. Passive takes label 0 or 1. Call takes 2 or 1. Checking leaves later decisions to the learner. The separate check-fold benchmark checks or folds for the entire hand.

## Records and estimates

Under `arena/`, each seed CSV contains 393,216 rows. Each row begins with block, field (0 adv1375, 1 net1), position from button (BTN, SB, BB, UTG, HJ, CO), [prefix category](../facing-open/README.md) and signed check-fold chips. Walk rows end there. Otherwise the mask is followed by ten sets of 13 entries. Each set has the sampled label, six action probabilities and six signed branch payouts. Unavailable labels have placeholder zero payouts. The mask distinguishes them from real zero returns.

Policy order is the six perturbations (order 1–3 then retention 1–3), untouched current learner at the same endpoint (16, 15 or 11 by history), update-24 current learner, update-24 fitted average and strategy800-s4000. The latter policy is the same across all histories. All trainees use the narrow-band sampler. The three histories are 20261213049501, 20261213049502 and 20261213049503 in that order.

- [Returns](returns.csv) gives levels against zero and paired differences of action minus reference. Positive favors the named action. Sampled gives the unmodified learner using its sampled first action. Original integrates over all first actions.
- [Coverage](coverage.csv) gives minimum-raise probability per hand and the portion of total hands assigned to minimum where pot is unavailable. Pot coverage is the fraction of minimum mass for which a distinct pot action exists.
- [Primary contributions](details.csv) split the effect versus original separately by situation, seat and whether checking was free. Mass is unconditional. Each split sums to the overall effect. Do not combine different splits.

Average the six primary policies and all six focal positions within a deal. Score each control separately. One chip per hand equals one BB/100. Compute differences within each block before estimating standard errors from the 32,768 blocks. Each history has equal weight. Conditional SE combines the three errors in quadrature divided by three. Seed SD is the sample deviation of three observed means. Neither the six variants nor the six rotations count as independent training runs. Opponent fields share deals.

## Checks

`check_price.py` compares the effect formula with direct edits to synthetic action distributions, including a free check, an unavailable pot label and a walk. `verify.py` uses only the Python standard library to recompute each replacement against original from raw records. It identifies free checks from seat and public action history, checks the fold amount against the posted blind and independently estimates paired errors.

To repeat the first history, use a fresh checkout, build with `bash "$d/build.sh" results/repeat/build` under a new `results/repeat` directory and run the same `arena.sh` command as the runner with that new output root and `repeat` in place of `full`. Compare the first CSVs using `cmp`.

The primary M4 evaluation took 1,463 seconds excluding builds and aggregation. All three 393,216-row files passed the native checks. Independent calculations matched 90 history-specific gains and their paired standard errors, plus 30 pooled comparisons. The [manifest](../../../RESULTS_INDEX.md) covers the six primary files. A separate clean build uses the simulator at `4e6896de` for the first-history repeat.
