# Reproduce the first-decision study

Use the [pilot environment and assets](../six-max-review/reproduction.md#inputs) and [indexed #504 files](../../../RESULTS_INDEX.md). The M4 used Rust 1.89.0 with the repository lock file, Python 3.12.13 with assertions enabled and NumPy 2.5.4. From the repository root with a fresh destination and 48 GiB free, run

```sh
mkdir -p results
d=docs/reports/facing-open
bash "$d/reproduce.sh" "$HOME/six-max-pr504" "$HOME/six-max-pr494/models" \
    "$HOME/deep-cfr-2m-timing-20261110/nets" results/facing
```

The runner assembles the steps used on the M4. It checks all 898 files of the pinned predecessor manifest and builds a private Rust example. The example verifies the frozen opponents, K50 tables and all 18 immediate learner exports at load. It uses the same three narrow-band histories and six perturbations per history as [#506](../delayed-self-play/README.md). Historical and delayed policies are excluded. No retraining.

## Decision and continuation

For each of 8,192 shuffled decks per history, rotate the learner through all positions against each field. Use [the frozen offsets](protocol.md) for the pilot's deck and six seat streams. Play up to the focal player's first action using the opponents' own observations. Count raises and calls from menu labels. A limp counts as a call. Every learner shares this prefix. A walk ends before the big blind acts.

For every decision, evaluate the learner's probabilities from its own observation. Reserve its next uniform random draw to select a sampled action. Apply each legal menu choice separately, then give every continuation the same remaining seat streams. Each branch plays to settlement with the same learner making all later focal decisions. Independently play check-fold from the initial deal. For the first 32 blocks per history, replay every sampled decision path from the initial deal in the #494 single-policy simulator and require exact chip agreement. Every settlement checks conservation. Every fold branch must equal check-fold. When checking is free, the learner can act differently on later streets, so the check branch can differ from check-fold.

## Records and estimates

Under `arena/`, each seed CSV contains one row per block, field (0 adv1375, 1 net1) and position from button (BTN, SB, BB, UTG, HJ, CO). The next two entries are the prefix category and signed check-fold chips. Walk rows end there. Otherwise each learner contributes the sampled label, six action probabilities and six signed chip outcomes in label order. Learners are order 1–3 then retention 1–3. Labels are fold, check, call, minimum raise, pot raise and maximum raise. Menu sizing and deduplication follow the existing game. Unavailable labels have zero probability and a placeholder zero return.

For each action, multiply its probability by check-fold chips minus continuation chips. Sum over actions. For any category or position contribution, use zero outside that subset. Average over six learners and six positions within the deal. At 100 chips per blind a chip per hand equals one BB/100. Estimate each seed's SE from its 8,192 block means. Combine the three means equally and their errors in quadrature divided by three. Conditional SE measures deal noise given these policies. Seed SD measures observed differences among the three estimates. The two fields share deals.

- [Groups](groups.csv) includes the sampled-action cross-check, contribution of each prefix to both policies' total returns, and loss in BB per reached opportunity. The total includes walks.
- [Actions](actions.csv) reports action probability conditional on the prefix and contribution per hundred dealt hands. A zero-share label has no contribution. A large cost may reflect high frequency.
- [Positions](positions.csv) reports reach conditional on holding that position. Each contribution includes its one-sixth seat weight. Missing conditional values indicate no opportunity.
- `verify.py` recomputes the primary clean-open differences and standard errors using posted blinds and only call and raise outcomes, with the Python standard library. The main analysis checks that prefix, position and action totals reconcile.

To check determinism, unpack the same revision into a fresh source directory. Use `build.sh` with a fresh target and repeat just the first seed of the runner's arena loop. Compare both first-history CSVs with `cmp`. Keep any partial attempts separately.

## Exploratory pooling

After reading the grouped results, we added [pooled action contributions](pooled.csv). For each deal, sum a label's contributions over all situations before calculating block errors. This retains the dependence among seats. Frequency is per dealt hand, so walks have no action mass. No new deals or replacement policies were evaluated. All three original aggregate tables matched byte for byte after this addition.

A clean M4 rebuild from `71529125` reproduced the first 98,304 rows byte for byte. The independent verification also matched the pooled minimum-raise effects and errors in all six field-history pairs. All seven files in the [final manifest](../../../RESULTS_INDEX.md) verified.
