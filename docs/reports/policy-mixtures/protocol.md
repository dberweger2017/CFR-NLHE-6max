# Does learning the average throw away progress?

Follow-up to #494, requested by the owner. The final current policy outscored the fitted average in both specialist arms, yet even current play generally trailed check-fold. Separate averaging over weak early policies, variable exposure per update, and discrepancies between the fitted policy and its historical mixture. No new training or changed defaults.

## Frozen design

Use all nine #494 pilot histories in place. Verify the 552-file manifest and pins. For each training seed 20261213049501 through 503 and each original, fixed and band sampler, evaluate every pre-update network (adv-0 through adv-23), adv-24 and avg-24. Build these hand-level mixtures from the same outcomes.

- Primary historical mixture weights for update t = 1…24 are t times retained six-seat first-to-act strategy count for that update. This matches the empirical total root mass, not the conditional distribution at every later observation.
- Also measure linear weights t alone, t times starts, and the last six generating policies with the primary weights renormalized. Contrast the last generating policy (adv-23) with current (adv-24) to expose the extra update.
- Select a checkpoint once per focal hand. Integrate over every possible selection using its weight. This preserves own-action reach through all later decisions, including folds. A fresh independent choice per action would change this policy. The replay learner additionally inherits opponent and traversal visitation. A mixture gap alone cannot identify pure fitting error.

At six seats and 100 BB use the pilot rules, five adv1375 or five net1 opponents, check-fold and strategy800-s4000 controls. Evaluation seed = training seed + 1000000. For each seed use 4,096 new deck/button blocks with all six focal positions and matched seat streams across variants. Average within block, report paired means, block SEs, equal-seed means, conditional SE (quadrature divided by three) and between-seed SD. No interim selection or extension.

Assess opening behavior separately on every one of the 1,326 possible UTG hole pairs at 100 BB. Compare the same policies, hand classes, action frequencies, total variation and change across updates on identical inputs. For a diagnostic of individual actions, force each legal UTG opening on the same fresh blocks, play strategy800 thereafter against each field and integrate those returns under each opening policy. Report contributions by action and hand group. This prices the first decision under one continuation, not a best response.

## Decisions and budget

Primary case is band, the consistent specialist in #494. In each field require positive mixture minus fitted in all three seeds, equal-seed gain above twice conditional SE and recovery of at least half the positive current minus fitted gap. Both fields must pass to prioritize replacing the average learner. If that fails, apply the same sign and two-SE screen to recent minus historical in both fields to prioritize a time-weighting experiment. Otherwise diagnose action values and feedback before scaling. Report all controls including passive gaps. Other contrasts are exploratory, including fixed and original. No strength or release claim.

M4 CPU only, six native workers, no paid resources, 24-hour runaway limit, 12 GiB output ceiling, keep 40 GiB free. Stop on pin, legality, information, symmetry, accounting, numerical or resource failure. Test deterministic small runs and arena parity before main. Preserve failures, verify outputs and independently recompute primary estimates. Keep raw records off Git.
