# Reproduce the multi-update study

Use the [pilot environment](../six-max-review/reproduction.md#inputs), its pinned K50 and opponent inputs, and the complete [indexed evidence](../../../RESULTS_INDEX.md) for #494, #498, #500 and #502. The M4 runs used Python 3.12.13 with assertions on, PyTorch 2.15.0 on CPU, NumPy 2.5.4 and Rust 1.89.0 with the repository lock file. From the repository root with a new destination and 52 GiB free, run

```sh
mkdir -p results
d=docs/reports/multi-update-forks
bash "$d/reproduce.sh" "$HOME/six-max-pr494/pilot" "$HOME/six-max-pr498" \
    "$HOME/six-max-pr500" "$HOME/six-max-pr502/main" "$HOME/six-max-pr494/models" \
    "$HOME/deep-cfr-2m-timing-20261110/nets" results/forks
```

The runner assembles the steps used on M4. For a replication of the first band seed, build again in a separate directory and run `forks.py` with that build, a fresh data directory and `repeat` instead of `full`. Compare the two `data/20261213049501/band` directories with `diff -qr`. Retain partial attempts separately if checks fail.

## What is identical within a pair?

- `inputs.sh` verifies the four prior manifest pins and file hashes. The native examples build under the output directory using the private pilot traversal hook, the #502 opening panel with variable model count, and #498's shared-prefix arena with the pilot's independent single-policy parity check. No production source changes.
- Rebuild every mixed record stream through the last selected update, including unmodified later records for the fixed paths. Its hash and counts must match #494. All seven starts at update k use the same adv-(k−1) weights and the pilot training recipe. Check the first buffer, schedule, model and panel against #502. The order variants use its cases (0,j,0), the retention variants (r,0,0), for j or r from 1 to 3. The historical control uses (0,0,0).
- Clone each fork's sampled row IDs, weights, contents, sampling counters and starting network for each path. The historical control continues on the original streams, checking every resulting network hash. All three order forks on fixed streams must see identical buffers to that control. Each retention fork carries its own survivors forward. From k+1 both paths use the original reservoir seed and batch schedule generator with no extra perturbation. Each fit resets AdamW, retaining the previous weights.
- Self-play regenerates each update using its own previous network for every seat. Same seed and iteration give the same ordered initial deals up to the shorter run's stopping point. End at the first whole traversal crossing one million nodes. Changes to branching, random action paths, number of starts, new examples and replacement slots are all part of this intervention. Matching RNG seeds cannot guarantee identical later observations. In the two unsaturated fixed-stack controls the retention seeds have no initial effect, so all later streams and networks on both paths must match history.
- The streaming code saves slot IDs and weights, stream digests, model files and receipts. It holds record contents in RAM. Each later slot ID refers to the concatenation of the prefix and that path's own streams. Recreate transient data with the corresponding saved model, seed, sampler and traversal budget.

## Read the results

[Model checks](models.csv) give index, lineage, hashes, replay size, action statistics and the later updates' traversal counts. Each `data/<seed>/<arm>/panel.bin` contains 46 × 1,326 × 12 little-endian float64 values. The control occupies indices 0–3. Each of three order forks then three retention forks occupies seven entries, initial, three fixed-stream updates, then three self-play updates. Each card pair in lexicographic order has six raw scores and six action probabilities. We use only the immutable first actor's observation at a 100 BB six-seat table.

[Trajectories](trajectories.csv) report each seed. [Means](means.csv) average the three seeds equally. Step 0 is the first perturbed fit. For each pair, compute total variation as one half the sum of absolute action-probability differences on each hand, then average the 1,326 distances. Average all three distinct pairs within a perturbation. The feedback contrast subtracts fixed-stream spread from self-play spread. A positive value means the variants are further apart under self-play. Matched TV instead compares each fork with its own twin on the other path. It can be large even if the variants all move in the same direction. Control TV compares each variant with the historical model at that update. Fractions use the 0–1 scale.

Entry and gain spreads are mean absolute pairwise differences. Entry is voluntary opening frequency. Gain is the [#500 comparison](../advantage-values/README.md) between the original loose and tight strategies using each new model's scores, in BB per opening opportunity. These are exhaustive panel diagnostics. Seed SD describes the three feedback contrasts. Hole pairs and pairwise distances are not independent training replicates. `verify.py` independently reads raw probabilities using only the Python standard library and recomputes both primary contrasts by seed and pooled.

## Complete hands

[Returns](returns.csv) use the predeclared fresh streams. Each `arena/<seed>.csv` row starts with block, field and position from button, then triples of signed chips, voluntary preflop entry and preflop raise. The order is check-fold, strategy800-s4000, then original, fixed and band training samplers. Each sampler contributes its historical control followed by each fork's fixed and self pair in panel order. The inherited arena also computes the four opening branches internally. They are excluded from this study. Legal play, conservation, all-opponent symmetry and agreement with individual-policy simulations are checked in the native arena.

Average the six focal positions within a deal, then average the three variants of the same kind on that deal. At 100 chips per blind this mean is numerically BB/100. Compare on matched blocks before calculating each seed's standard error over 2,048 deals. The three seed means receive equal weight. Conditional SE combines the three errors in quadrature divided by three, excluding training variation. The seed SD is reported separately. A zero reference gives the level. VPIP and PFR are levels for the named policy even on contrast rows. The two opponent fields are correlated and the game tests are secondary.

## Verification

The full M4 fitting run took 1,213 seconds excluding private builds, input checks, aggregation and game evaluation. All 136 historical streams matched. The 162 self-play continuations generated 162,080,353 additional nodes. All 63 initial models and panels matched the prior isolated-update study. The 27 additional historical control networks matched the pilot. A clean private build reproduced all 99 files of the first band lineage byte for byte, including 46 networks.

The final arena scored 3,022,848 focal seats on 6,144 paired blocks per field. In addition to the independent TV calculation, `check_returns.py` recomputed all 36 seed-level self-play minus fixed-stream game contrasts and their errors from chip triples. All 898 primary files verified against the [indexed manifest](../../../RESULTS_INDEX.md).
