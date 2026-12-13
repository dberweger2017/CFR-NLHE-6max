# Do the opening predictions track the value of entering?

Follow-up to #498 requested by the owner. The first actor sometimes goes from playing nearly every hand to folding nearly every hand. Use the existing nine pilot histories. No training, changes to production, paid resources or strength claim.

## Frozen comparison

At six seats and 100 BB, force UTG to fold, call, min-raise or pot-raise. Play to settlement. Evaluate every action with the same cards, button and seat streams. For each pilot seed 20261213049501, 20261213049502, 20261213049503 use 8,192 fresh blocks with seed plus 2000000. Share draws across arms, profiles and forced branches. Every reported difference is paired within a block. Report per-seed estimates and block standard errors, equal-seed means, conditional SE in quadrature divided by three and training-seed SD.

Use each lineage's largest absolute three-update change in exhaustive opening frequency from #498, with starting checkpoint at least 6. This is deliberate selection on prior behavior. Band is primary with checkpoint pairs (13,16), (12,15), (8,11). Controls are fixed (6,9), (6,9), (17,20) and original (18,21), (19,22), (10,13). Label the more active policy H, the other L, irrespective of chronology. Weight actions by H minus L probabilities on the actual cards. Positive means the looser opener earns more for the specified continuation. No choice based on the fresh outcomes.

- Compare predicted action score minus fold score with observed action returns in BB. The policy-weighted projection is the gain from H over L. Measure how much that gain changes between H and L predictions, and between their simulated targets. Fold is zero. The predicted quantity is an estimate learned across past updates, not a forecast of the next single profile.
- Fixed reference uses strategy800-s4000 after UTG opens against five adv1375 and separately five net1. Simulate all 24 pre-update self-play profiles per lineage, with all seats using adv-(t−1) after the first action. At checkpoint k use teachers t=1…k weighted by t times the number of six-seat first-action advantage rows from t in the final pilot replay. This is a proxy for training exposure. Report sensitivity to t alone and the latest teacher. Also cross the two latest teachers at the selected endpoints, varying focal continuation and opponents separately.
- Contrast the observed H minus L gain under the H-history and L-history targets. A positive shift supports changing self-play values in the direction of the policy swing. Compare this shift to the same difference in the two network projections. Check actual retained opening labels separately for replay and stack-distribution effects. Keep all signs, controls and null results.

## Direction

For band require a positive mean predicted shift. Prioritize feedback if the measured historical shift is positive for every seed, exceeds twice its conditional SE on average and recovers at least half the mean predicted shift. Prioritize replay and fitting if the mean predicted shift is positive and the upper two-SE bound on the measured shift falls below half of it. Otherwise report unresolved. This screen conditions on selected histories. It cannot prove a cause or justify adopting a policy.

Use the M4 with at most six native workers, a 24-hour runaway guard, 12 GiB output ceiling and 40 GiB free reserve. Validate source manifests and frozen pins, deterministic small replay, legal actions, zero-sum settlement, reference branch reproduction and all accounting. Stop on failure or nonfinite values. No additional deals for weak results. Keep evidence in place off Git. Independently recompute the primary projections and verify reproduction.
