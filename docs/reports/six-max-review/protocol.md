# M4 diagnostics before the next allocation

December 13, 2026. Laptop exploration requested by the owner. No model selection, training or release decision. The retrospective predates this protocol. The new data can prioritize the next experiment but cannot establish playing strength.

## A. Starting positions versus learning opportunities

Reproduce the 30M initial stack draws, checking a subsample against the production root function. For a fresh diagnostic, freeze run 1's advantage network at 1,375 and use its iteration number, seed 20261213049401, original bounds (3 per street, 8 total) and menu. Run 4,096 starts per arm in 8 consecutive blocks of 512, with no peeking or extension.

- Original 3–6 player wide grid, six only on the same grid, six at 100 BB, six at 5 BB and six with independent draws from 80, 100, 125 BB. Preserve the six-seat shuffle, button, traverser and initial continuation RNG by consuming the original stack draws before substitution. Branches may diverge. Check the original arm against unmodified traversal output before measuring.
- Compare generated advantage and strategy records by street, effective chips behind (hero capped by deepest live opponent, quantized 50 BB threshold), traversal node tails and decisions past the exploration bound. Count a decision once per generated record. These are potential training examples before reservoir sampling, not naturally played hands.
- Primary diagnostic is six-seat advantage rows with at least about 50 BB effective per million nodes, fixed 100 versus original mixed. If fixed delivers more than twice the density in every block, prioritize a matched-node specialist pilot. Otherwise inspect the street mix before prioritizing it. Report cost even if favorable. Check whether a narrow band retains 80% of fixed density overall. This threshold is for planning only.

## B. Behavior on identical opportunities

Compare the local net1 imitation model, run 1's iteration-800 strategy (4,000 fit steps) and iteration-1,375 advantage policy. These are different objects. No run 3 final model is available on the M4. Use 4,096 fresh six-player deals, seed 20261213049402, iteration 1,375, rotating positions by the random button. At 5 and 100 BB compare the first player to act in an unopened pot and the next player facing a forced pot-size open. Use the actual legal menu. Record mean fold/call/raise probability, top-label frequency, and probability mass moved between the two strategy models. Report descriptive contrasts only. No hand results can be inferred.

## C. Decision noise versus numerical error

Use the saved #490 3/8 probe if reproducible against its report. Split its 32 independent continuations into even and odd halves. Compare first-sample and eight-sample strategies against a disjoint 16-sample reference. Report TV distance and the held-out value change from averaging eight instead of one, scored by the other half's mean sampled regrets. Average both directions and cluster by deal. Report separately for initial and late policies and streets. Same-deal continuation estimates condition on hidden cards. They are diagnostics, never inputs to a player. No policy ranking or attribution to run 3.

## Limits

Local M4, no paid resources, up to 6 workers. Budget up to 4 hours per diagnostic, ending when the specified work finishes. Stop on invalid actions, nonfinite values, accounting mismatch, input mismatch or resource exhaustion. Preserve any failure and address implementation errors before proceeding. Recheck deterministic summaries. Keep uncompressed outputs in an isolated M4 working directory. Only code and concise aggregate results enter Git. The owner has authorized the investigation, not a subsequent full training campaign.
