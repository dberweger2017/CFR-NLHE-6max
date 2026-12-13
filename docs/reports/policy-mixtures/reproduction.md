# Reproduce the historical-policy comparison

Use the [pilot environment and network pins](../six-max-review/reproduction.md#inputs) with Python assertions enabled. We used the M4, Rust 1.89.0, Python 3.12.13 and NumPy 2.5.4. No training or PyTorch required. The [pilot index](../../../RESULTS_INDEX.md) identifies the required prior evidence. Keep the whole pilot in place for manifest verification.

From the repository root in the matching environment with a fresh destination and 52 GiB or more free, run

```sh
d=docs/reports/policy-mixtures
mkdir -p results
bash "$d/reproduce.sh" "$HOME/six-max-pr494/pilot" "$HOME/six-max-pr494/models" \
    "$HOME/deep-cfr-2m-timing-20261110/nets" results/mixtures
```

The runner assembles the steps executed on M4. The only modified source during the private build is a copy of the pilot example with its play function and type made visible for parity checks. The production library stays untouched. The manifest pin covers all pilot receipts and checkpoints. The two tiny runs repeat the first eight blocks and the complete opening panel. No extra deals enter the estimates.

## Raw records

The controls at indices 0 and 1 are check-fold and strategy800. Next come original, fixed and band in that order. Each has 26 indices for adv-0 through adv-24 and avg-24. Each field uses identical deals, buttons and per-seat streams, with separate deterministic streams for each block. One RNG draw per seat decision fixes the same quantile across variants. The simulator shares identical action prefixes, copying the hand and seat streams only when policies choose different actions. Running each policy separately through #494's simulator must match payouts, preflop entry and raises on the first two blocks of every seed. All-opponent rotations must net zero on the first 32 blocks. Every settlement checks conservation.

- `data/<seed>/games.csv` contains 14 lines per block, two groups of seven for adv1375 and net1. Each line starts with zero-based block, field and position. Positions 0–5 from the button contain 80 triples of net chips, voluntary preflop entry and preflop raise. The seventh line carries the first actor's two sorted cards and four label/reward pairs for fold, call, minimum raise and pot raise. The forced action consumes the first draw. Strategy800 uses the remaining stream. One of these branches must reproduce the unforced reference in both fields with the same initial label.
- `cards.csv` lists the two card IDs followed by six action probabilities per network, including zeros for check and jam. All 1,326 pairs use the same public configuration and UTG seat. Only the acting seat's observation is encoded.
- `analyze.py` reads the [opening counts](../six-max-review/pilot/opening.csv) and [training starts](../six-max-review/pilot/training.csv). The history draw has 24 outcomes per lineage. A checkpoint's contribution to a later decision depends on how often its earlier play reaches that decision. Integrating full trajectories preserves this dependence. There is no independent remix at later nodes.
- `verify.py` separately reads the raw rows, reconstructs the primary weights from counts and checks seed estimates, SEs, SDs and screens without NumPy. The runner compares all summaries byte for byte with Git. Investigate platform or hash differences before drawing conclusions.

### Interpreting the tables

[Policies](policies.csv) reports individual seeds. [Contrasts](contrasts.csv) uses policy minus reference. Whole-hand estimates average six seats within a block. UTG estimates use that block's opening cards, multiplying each action probability by its corresponding forced payoff. UTG units are BB/100 **first-to-act opportunities**. One chip per hand equals one BB/100 because the big blind is 100 chips. Each seed SE uses 4,096 blocks. Conditional SE combines the three SEs in quadrature divided by three, excluding between-seed variation. The screen column tests all positive signs and mean over twice conditional SE before applying any recovery requirement.

[Changes](changes.csv) reports individual checkpoint returns and exhaustive opening frequencies. Checkpoint zero has no prior comparison. [Openings](openings.csv) gives card-weighted frequencies and mean total variation, half the sum of absolute differences in probabilities per pair. Premium is QQ+ or AK, then remaining pairs, suited and offsuit hands. [Actions](actions.csv) records the contributions of each opening action by group divided by **all** blocks, so the four groups sum to the all-hands row. Frequencies are fractions. Group splits and individual moves are descriptive. A payoff contribution reflects both how often the move is chosen and which cards it is chosen with.

### Exploratory analysis after the primary readout

[Exposure](exposure.csv) groups the existing checkpoints in consecutive six-update windows. For a window B, its contribution to linear minus history is the sum over B of (linear weight minus history weight) times the complete-hand score at each checkpoint. The four contributions add to the paired mean up to rounding.

[Scores](scores.csv) traces the raw advantage outputs on the same 1,326 pairs. The zero-game pass of `probe.sh` must reproduce the opening files exactly. `mechanism.py` reconstructs each policy using positive legal scores or the largest legal score if none are positive, then checks it against native output. The column `tv_touching_fallback` averages distance with zero assigned to pairs using positive scores at both endpoints. Its sum divided by total distance measures how much change even involved a fallback. It does not assign causality. Fractions entering more or less use a 0.000001 probability tolerance.

During smoke analysis we removed an incorrect assumption that both opponent fields must have identical UTG preflop raise flags. An opener can call first and raise after different responses. We check shared voluntary entry and reference branch consistency instead. No simulations, endpoints or thresholds changed.

## Verification

The M4 run produced 11,796,480 focal seat results and 98,304 forced opening branches across 12,288 paired blocks per field. Shared deals and common prefixes mean these are correlated results. The primary run including pilot validation and the two small checks took 175 seconds before aggregation. All 552 inputs verified. A separate clean build and full rerun matched all 22 files in the [evidence manifest](../../../RESULTS_INDEX.md), including the seven aggregate tables. The independent standard-library calculation matched both fields' primary estimates and block errors.
