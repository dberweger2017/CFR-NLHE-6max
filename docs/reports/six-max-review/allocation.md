# D. Does repeating a deal beat drawing a new one?

Follow-up to C, written after seeing A–C and before running D. Exploratory label allocation on M4, no training or change to play. Up to four hours, six workers, no paid resources, same stop conditions as [A–C](protocol.md).

At six seats and 100 BB, force the traverser to be first to act in an unopened pot. Freeze the same run 1 late advantage network for all actions below the decision. For each of 169 preflop classes, sample concrete hole combinations uniformly and shuffle the remaining deck independently for each new deal. Use seed 20261213049403 and independent streams for deal and action draws. Evaluate every legal opening action with the existing 3/8 traversal. No opponent cards enter a policy.

- Four independent construction blocks per class. Compare 32 fresh deals with one continuation each to four fresh deals with eight independent continuations per deal. Share the first four deals and their first continuations across arms. Both use 32 traversals, not necessarily equal node counts.
- Apply regret matching to each class's mean sampled regrets. Test both choices on the same 128 additional independent deals per class. No test deals in construction. Weight classes by their number of concrete combinations out of 1,326.
- Primary diagnostic is the fresh-deal arm minus the repeat arm in expected held-out regret (BB per opening decision). Report each block, the mean and total node cost per arm. Prefer more deals for the next pilot if all four signs favor them and cost differs by under 20%. Reverse if all favor repeats under the same condition. Otherwise keep current one-draw sampling and label unresolved. Do not treat four blocks sharing a test set as independent tests.
- Decompose per-label variance into between-deal and within-deal components using the repeated arm. Estimate the within component by mean unbiased within-deal variance, between by variance of the 16 deal means less within/8. Sum across labels before averaging across classes. Include negative sampling estimates. Report descriptively.

This is a capped conditional probe of one decision. It does not evaluate network fitting, later decisions, natural player ranges beyond this position or whole-game strength.
