# Do first responses to an opening raise explain the loss to check-fold?

After #506, use the same six immediate final learners per narrow-band history. Measure where the losses occur before choosing another training change. No policy changes, tuning or release decision.

## Population and comparisons

- Six seats, 100 BB. For histories 20261213049501, 20261213049502 and 20261213049503 load all three order and three retention endpoints from #504. Play against five adv1375 opponents (primary), then five net1 opponents (comparison). Generate 8,192 fresh blocks per history with seed + 9000000 using the pilot streams. Share cards, button and seat streams across policies and fields. Rotate through all six positions.
- At the focal seat's first preflop decision, a clean open means exactly one raise with only folds otherwise. No earlier limp or intervening caller. Separately record one raise with callers or limpers, multiple raises, unopened, limped and no decision. The prefix precedes any focal action. Policies see only their own observation.
- Branch on every legal first action, consume the same action draw and complete the hand using that learner and the frozen field. Weight by the learner's probabilities. Compare to check-fold from the same prefix. For a clean open that means folding and losing only posted chips. Report contribution by action and position. Also score the sampled action on those streams. Use a single continuation per action per deal. No claim about optimal responses.
- Primary quantity is check-fold minus learner in clean opens, **per 100 dealt hands**, zero elsewhere. Positive means avoidable loss against this field with this continuation. Report opportunity frequency, cost per opportunity, all other categories and total. Average six learners and six positions within each block before estimating errors. Combine seed estimates equally. Report conditional SE (norm of three block SEs divided by three), seed SD and individual effects. Keep net1 separate.

## Decision and budget

Prioritize a follow-up on clean responses if the adv1375 loss is at least 8 BB/100 (about a quarter of the #506 immediate deficit), positive in every history and above zero after subtracting twice conditional SE. Otherwise use the breakdown to propose a diagnostic, with independent confirmation before any policy intervention. Do not select or validate a patch on these deals.

M4 CPU, up to six workers, no rental, 12 hours total, 8 GiB outputs, keep 40 GiB free. Verify the input manifest and model pins. Stop on legality, information, numerical, conservation, resource or parity failure. Check sampled paths against the prior single-policy simulator, independently recompute primary estimates from raw records and repeat the first history from a clean build. Preserve attempts. Analyze once after all histories, no extension for weak results.
