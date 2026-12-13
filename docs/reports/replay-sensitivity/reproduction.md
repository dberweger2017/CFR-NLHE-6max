# Reproduce the isolated updates

Use the [pilot environment](../six-max-review/reproduction.md#inputs) and the [indexed evidence](../../../RESULTS_INDEX.md) for #494, #498 and #500. We used the 16 GiB M4 with Python 3.12.13, NumPy 2.5.4, PyTorch 2.15.0 on CPU and Rust 1.89.0 with the repository lock file. Leave assertions on. From the repository root, use a fresh destination with at least 52 GiB free.

```sh
mkdir -p results
d=docs/reports/replay-sensitivity
bash "$d/reproduce.sh" "$HOME/six-max-pr494/pilot" "$HOME/six-max-pr498" \
    "$HOME/six-max-pr500" "$HOME/six-max-pr494/models" results/replay-study
```

The runner assembles the steps used on M4. The three prior manifests are pinned. The builder uses the [pilot hook](../six-max-review/pilot/build.sh) only in a private trainer copy. No historical input is modified. A separate clean build can run `experiment.py` with `repeat` instead of `full` and a new output directory to reproduce only the first band lineage. Compare its entire `20261213049501/band` directory with the corresponding main run using `diff -qr`.

## How we fixed the inputs

For each historical lineage and each update t through the later of its two selected endpoints, reload the saved adv-(t−1) model and generate the same complete bounded traversals through the million-node crossing. Require the exact ordered SHA256 of the entire mixed record stream and matching counts from the original pilot receipt. The synthetic held-out bank uses a separate seed and a tenth of the traversal budget. No comparison model generates training or held-out labels.

The four reservoirs use the existing sampler on increasing advantage row IDs. The records themselves stay in RAM for one lineage. A slot therefore identifies exactly the features, legal mask, targets and iteration that storing a full row would have selected. The four final ID arrays and weights, source digests and generation seeds allow reconstruction without duplicating large buffers. At every endpoint the natural order and original draw on the historical buffer must reproduce the archived model SHA256 and all four training loss summaries. All variants start from the exact previous model. Later selected updates use historical weights again, never the experimental fits.

Each fit resets AdamW and uses the pilot's cosine schedule, loss and iteration weights. Every schedule contains 256 batches of 1,024 indices sampled with replacement. Sorting within each batch follows the pilot. Order permutations move **whole batches** while holding their contents fixed. They change which gradients see the largest learning rates. Fresh draws change batch contents and groupings on a fixed reservoir. Retention changes the reservoir seed while keeping the same slot index sequence. Before saturation, all retention variants must yield identical models at matching orders.

## Files and calculations

- Each `data/<seed>/<arm>/<k>/` contains 19 private networks, a receipt with buffer, schedule, holdout and model hashes, and a binary panel. The panel is 19 × 1,326 × 12 little-endian float64 values in case order, then lexicographic hole-card pairs, then six raw scores and six action probabilities. The native kernel operates on the standard quantized observation. The natural historical panel must match the [prior scores and probabilities](../policy-mixtures/reproduction.md) exactly.
- [Fits](fits.csv) identifies cases by reservoir, order and draw. Zero means the historical setting in that dimension. Gain is the mean over the 1,326 hands of the dot product between the new scores and the **fixed** H minus L action probabilities from [#500](../advantage-values/README.md). Subtracting the fold score from all actions leaves this contrast unchanged. A higher number favors the previously looser strategy. Entry is the model's own probability of calling or raising. TV is half the sum of absolute differences in probabilities per hand, averaged over hands.
- The two opponent columns integrate the new opening probabilities over #500's 8,192 fixed-branch returns per seed with strategy800 playing the rest of the hand. Units are BB per first-to-act opportunity. SEs describe variation over those blocks for one fit. These reused outcomes cannot confirm a strength improvement. The four street columns give mean summed squared error over legal labels per advantage record (BB squared) on the same fresh bank within an endpoint. This is noisy prediction error against the entering self-play profile. It is not a return or an estimate of exploitable loss.
- [Endpoint results](endpoints.csv) compare three pairs per primary source and 24 matched pairs per crossed source. For each pair compute differences in the scalar columns and direct mean TV between the two policies. Report the square root of the mean of squared differences. The crossed summaries include the historical settings. They compare every pair of orders at a common reservoir or every pair of reservoirs at a common order.
- [Sensitivity](sensitivity.csv) pools squared endpoint results equally over endpoints per seed, then equally over seeds. Square roots come last. For a primary source that gives 18 pair comparisons per arm. These overlap heavily and share histories. Use the individual seed results to judge stability. The screen selects a research direction, not a significance test.
- `verify.py` reads raw binary panels and the earlier policy CSV using only the Python standard library. It subtracts fold scores, builds the three band contrasts independently and checks each per-seed and pooled primary result.

## Execution note

The first attempt stopped on a case-order assertion at the first endpoint. Training grouped fits by reservoir, while the panel expected the 16 crossed cases followed by the three fresh draws. We preserved the attempt, ordered metadata and network paths together and restarted from scratch without changing the protocol. No partial result entered the summaries.

## Exploratory persistence calculation

After the primary readout, `persistence.py` compares the two selected endpoints in each lineage using only existing fits. For each source it forms all H minus L differences. The `cross_new` group uses the three new orders on each of the three new reservoirs, nine models per endpoint. Both endpoints still use the same fixed direction from #500 for the gain metric. The means equal differences of group means. Counts and extremes are descriptive because each model appears in multiple combinations.

## Verification

The full M4 run took 684 seconds excluding build, prior manifest verification and aggregation. All 136 streams and all 18 historical fits matched. A fresh private build reproduced the two endpoints of band seed 1, including all 38 fits. All 54 files in that lineage were byte-identical. The independent computation matched the primary seed and pooled results within 1e-8 BB. The [evidence index](../../../RESULTS_INDEX.md) records the verified 490-file manifest.
