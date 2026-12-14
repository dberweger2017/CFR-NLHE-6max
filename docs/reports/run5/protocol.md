# Run 5 — separate preflop and postflop advantage networks

[Run 4](../run4/README.md) suggested that giving preflop decisions more weight may cost postflop strength. Test independent advantage networks against the Run 4A recipe. Keep the action menu intact. No release or default changes.

## Matched design

- Train five fresh pairs, seeds 20261214514001 through 20261214514005. Use [Run 4's settings](../run4/protocol.md) for both arms. Start from uniform play at six seats with stacks drawn independently from 80, 100 and 125 BB. Keep the same table inputs, exploration bounds, targets, iteration weighting and immediate self-play. Train 128 updates per arm with one million nodes plus whole-traversal overshoot apiece.
- A uses one shared 612–512–256–128–6 advantage network. B starts two independent copies of the same initial weights. At each decision for any player use the first on preflop and the second on flop, turn and river, routed only by the public street. Keep one uniform million-row advantage reservoir in each arm. Draw 256 uniform batches of 1,024 rows per update. A trains on each batch intact. B partitions exactly those sampled slots by street and trains each network on its own nonempty part, with separately normalized iteration weights, AdamW optimizers and cosine schedules reset at each update. No quotas. Record optimizer steps, parameters and time. Node counts and row budgets match, parameter counts and optimizer work differ.
- Both arms retain a single strategy reservoir and fit a fresh, shared average network at 12, 24, 48, 80 and 128 using the unchanged 768-step recipe. This tests the effect of splitting the advantage learner only. Save both current and fitted policies. Do not select an earlier checkpoint.

## Evaluation and criteria

Use the [Run 4 arena](../run4/reproduction.md) with fresh seed + 100000000 + 1000 × update. Play six-handed at 100 BB against five adv1375 and separately five net1. Rotate all positions on the same deals and seat streams, including strategy800 and check-fold. Use 2,048 new blocks per field and seed at intermediate checkpoints and 16,384 at 128. At 128 measure fitted averages substituted into strategy800 preflop only and postflop only. Track voluntary entry, raising and minimum-raise contributions. Compute within-deal paired returns, equal-seed means, conditional SE in quadrature divided by five and between-seed SD.

Primary endpoint is B minus A for **final fitted averages** in BB/100. Require at least +10 in each field, positive gains in at least four of five histories per field and both means above twice conditional SE. Minimum viability separately requires beating check-fold on average in both fields. Competitive requires coming within 10 of strategy800 or better in both. Strong requires beating strategy800 in at least four histories per field and by more than twice conditional SE on both means. Only recommend scaling if improvement and viability both pass. Otherwise retain the baseline and use current versus average and street results to decide the next change.

## Cost and safeguards

M4 CPU only, up to six native workers or four Torch threads. No rental. Fixed budget of 1.28 billion training nodes plus overshoot and the scheduled evaluation. No owner deadline. Allow 24 hours per full attempt for runaway protection, 30 GB working output and at least 40 GiB free disk. Check routing, uniform start, identical first streams, baseline fit parity, independent storage, repeatable smoke runs, model hashes, numerical behavior, legality and chip conservation. Verify final paired results independently. Stop on correctness, information or resource failures. Retain attempts. No tuning or extensions.
