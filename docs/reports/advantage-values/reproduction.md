# Reproduce the opening-value test

Use the [pilot environment and input pins](../six-max-review/reproduction.md#inputs) and the [indexed evidence](../../../RESULTS_INDEX.md) for #494 and #498. The original runs used the M4, Rust 1.89.0 with locked dependencies, Python 3.12.13 with assertions on and NumPy 2.5.4. No training or PyTorch required. From the repository root with a fresh output directory and 52 GiB free, run

```sh
mkdir -p results
bash docs/reports/advantage-values/reproduce.sh \
    "$HOME/six-max-pr494/pilot" "$HOME/six-max-pr498" \
    "$HOME/six-max-pr494/models" "$HOME/deep-cfr-2m-timing-20261110/nets" \
    results/advantage-values
```

The runner assembles the steps used on M4. It checks both input manifests, builds a private trainer copy and runs the pilot's single-hand simulator with its function and pair type made visible in that copy. The staged Rust library, game behavior and observation contract are unchanged. Keep partial runs separate and investigate any platform or digest mismatch before interpreting results.

## Endpoint selection and simulation

1. Check the [prior opening table](../policy-mixtures/scores.csv) against the frozen endpoint indices. Maximize the absolute change from checkpoint k to k+3 for k=6…21 in each seed and arm. All card-level network scores and action probabilities at 100 BB come from the verified #498 panel in `probe/<seed>/`. The probabilities use the engine's regret matching.
2. Run two eight-block smoke tests with byte comparison. The main run uses 8,192 new blocks per seed, each a shuffled deck, a uniform button and independent seat streams. Within a block share them across every branch. UTG is three seats after the button. The first draw is consumed even for a forced action to preserve later draws. The frozen reference must exactly reproduce its unforced payout on the matching branch for every block. Check all self-play and crossed profiles the same way on the first eight blocks. Enforce legal menus, zero fold reward and chip conservation.
3. `returns/<seed>.bin` has 323 little-endian signed 32-bit integers per block. First are index and two sorted hole cards. Next come 80 groups of four chip rewards for fold, call, minimum raise and pot raise. Divide by 100 for BB. Groups 0–1 use strategy800 continuing against adv1375 and net1. Groups beginning at 2, 28 and 54 use original, fixed and band. Each set contains adv-0 through adv-23 at every seat followed by two crosses of the last generating policies. First use the earlier checkpoint's teacher for the focal seat and the later teacher for the field, then reverse. The uniform teacher must give identical returns across arms.
4. `analyze.py` compares the raw returns and predictions. Let D be the four opening probabilities under H minus those under L for that card pair. For a vector V of action values, the comparison is the sum of D times V across actions. Subtracting the fold score from every output converts sampled regrets into differences against folding since the policy baseline cancels. For predicted comparisons, average over the full 1,326-pair panel. For simulated comparisons apply D to the realized branch returns on the actual cards of each block, then take paired differences before averaging. A shift compares those gains at H and L. It is not necessarily a change forward in time.
5. The self-play proxy for checkpoint k uses pre-update networks adv-0 through adv-(k−1). At update t multiply the number of six-seat UTG advantage records from t surviving in the final reservoir by t, then normalize within the prefix. This accounts for iteration weighting and varying exposure. It cannot exactly reconstruct past minibatches, stack distributions, traversal noise or feature sharing. The fixed 100 BB simulations use ordinary sampled play after forcing the opening. The retained labels come from the pilot's bounded traversal, which explores multiple actions. The estimators differ.
6. `verify.py` independently reads the original binary records, card panel and forced payouts with the Python standard library. It reconstructs the primary prediction, measured shift and block SE in each seed and checks the pooled calculation. `replay.py` and `rescore.rs` are an exploratory same-input audit. They feed the retained quantized observations to each endpoint network, without exposing other players' cards. The runner compares all five summaries with Git.

## Files and uncertainty

- `profiles.csv` gives per-seed scores, gains, entry frequencies and values relative to folding. For predictions H_value and L_value are model estimates. For simulations they are realized payoffs integrated over the first-action probabilities. A column named for an action averages its relative value across **all** starting cards, regardless of how often the policy would choose it.
- `paired.csv` gives seed estimates and conditional SEs from paired blocks. Combine seed errors in quadrature divided by three. Seed SD is the sample SD of three estimates. Exact panel predictions have zero simulation error, with uncertainty about model quality still present. The hero and field effects average both orders of changing the latest teacher at the focal seat and the five opponents. They sum to last_shift.
- `teachers.csv` shows each generating network's measured gain and retained opening count. `retained.csv` compares the opening labels through each endpoint on their original observations. Match the four-action menu for label comparisons. Keep all six-seat UTG counts for the prespecified exposure proxy. The original sampler can have different stacks and menus, so only its label subset shrinks.
- `replay.csv` records raw scores and each action's contribution to the projected gain. The comparison direction always comes from 100 BB strategies on the same cards. The through_k subset uses retained examples up to each checkpoint. The common subset uses retained examples through the earlier checkpoint for both networks. These in-sample descriptive comparisons weight rows by iteration. They do not measure independent generalization.

## Verification

The M4 run checked all 552 pilot files and 22 prior-study files before evaluation. The 24,576 independent blocks produced 7,864,320 paired branch payouts, including zero-return folds. The independent computation reproduced all band prediction shifts and simulated shifts and SEs. A second full run from a clean private build matched all ten output files against the [indexed SHA256 manifest](../../../RESULTS_INDEX.md), including the five aggregate tables.
