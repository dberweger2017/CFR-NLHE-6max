# What did we learn about six-player poker?

December 13, 2026 · Retrospective at `3395c7b8` · Research only

**Keep the live-order table as the fixed-stack reference, the hybrid as the variable-stack reference and the smaller Deep CFR network as the neural baseline.** The next question is how much of the gap comes from the games we train on. A generalist and a six-player specialist answer different questions.

## December M4 update

**Training more often at 100 BB made the small experimental fits lose less. Checking or folding still did better.** Against five imitation opponents a broad one-update fit lost 329 BB/100, the fixed fit lost 51 and check-fold lost 22. Voluntary preflop entry fell from 70% to 6%. These figures describe short diagnostic fits, not the historical Deep CFR players.

- [Read the evidence](m4.md) from 30 million reconstructed starts through 24 controlled fits, 12,288 paired whole-hand blocks and the [passive control](m4.md#would-we-have-done-better-by-simply-checking-or-folding).
- [Review the proposed next experiment](m4.md#what-changes-in-the-next-study). Keep the fixed and narrow-band samplers for a small multi-iteration test. Require improvement over passive play and separate entry decisions from postflop performance.
- [Reproduce the diagnostics](reproduction.md). The [first commit](https://github.com/dberweger2017/CFR-NLHE-6max/commit/39dc8fd2) records the analysis before the new M4 data. The questions below reflect that starting point.

## From releases to research

The [released games](../../../readme.md#install-and-play) reach three seats at 200 big blinds (BB). At heads-up 200 BB the blend [lost 19.67 BB/100 to Slumbot](../hu200-v055-blend-confirmation.md) over 30,000 hands. The two three-player releases passed their scripted, ancestor and cross-seed checks. At 100 BB, [four](../nplayer-four-player-candidate/results.md) and [five](../nplayer-five-player-candidate/results.md) seats improved by 53.85 and 74.05 BB/100 against copies of their own earlier checkpoints. Other safeguards remained unresolved. These comparisons establish neither an external multiplayer ranking nor a six-seat release.

## What moved the needle

- **Share information across histories.** The [live-order summary](../../nplayer-live-order-keys.md) retains position among live players, price, aggression and approximate pot and stack information. At 10B nodes, [#431](../nplayer-live-order-screen/results.md) took 250M entries down to 38.6M, missing training decisions from 66.7% to 0.66% and preflop updates per row from 2 to 66. The two [independent confirmations](../nplayer-live-order-seeds/results.md) gained 110.4 and 113.2 BB/100 over history keys against the trained field. Check-call regressed on two of three seeds. In the first screen it still earned +180.2.
- **Name the opponent.** On one lineage [10B to 30B to 50B](../nplayer-live-order-nodes/results.md) lost 25.4 then 10.0 against five old 3B agents. Yet [50B beat 10B](../nplayer-live-order-variants/results.md) by 19.1 against five 10B copies and 14.0 against five 50B copies. Training longer changed whom we could beat. We have no equilibrium certificate.
- **Separate coverage from strength.** [More capacity](../nplayer-six-player-capacity/results.md) improved coverage without a clear paired gain. [Check-fold](../nplayer-six-player-loss-diagnosis/results.md) failed to rescue the earlier pressure leak. Big losing pots are more likely to reach unfamiliar states. In contrast, the [check-call probe](../six-player-counterfactual-m4/results.md) found seven conditional improvements, all at missing keys. Test the response at the decision and then its effect across entire hands.
- **Use the neural model where it adds value.** The [hybrid](../neural-policy-fallback/results.md) gained 15–34 BB/100 on deep six-seat mixed-stack tests versus uniform fallback. [Full substitution](../neural-policy-everywhere/results.md) lost 27–29 at six seats and 100 BB against trained peers. [Matched imitation](../neural-six-imitation/results.md) came closer, but −6.36 [−11.99, −0.72] missed the −10 lower-bound requirement. Positive replications cannot change that decision. Both the teacher and distribution changed between studies.

## Re-read the neural results

[Run 1 E1](../neural-deep-cfr-scratch/evaluation/e1/fields.csv) and [run 3 E1](../neural-deep-cfr-run3/evaluation/e1/fields.csv) use the same imitation reference. Absolute all-in-adjusted BB/100, six players at 100 BB, rounded. The last column is the separate paired [E4 comparison](../neural-deep-cfr-run3/evaluation/e4/fields.csv) at 1,375 iterations and equal 20,000-step strategy fits, with nominal 95% intervals.

| Field | Imitation | Run 1 final | Run 3 final | E4 larger minus smaller |
|---|---:|---:|---:|---:|
| Foreign trained peers | −37 | −26 | −113 | −52 [−73, −32] |
| Pot pressure | +23 | +27 | −43 | −70 [−90, −51] |
| Tight aggressive | +36 | +41 | +6 | −33 [−49, −17] |
| Check-call | +172 | +1071 | +704 | −227 [−294, −161] |
| Random | +627 | +398 | +522 | +43 [+6, +81] |
| Mixed | +130 | +462 | +373 | −146 [−189, −103] |

Run 1 gave up 229 BB/100 of profit against random players. It still won. Mixed includes two check-call opponents. A high mixed return can coexist with poor peer play. Use the [original adjusted decisions](../neural-deep-cfr-run3/results.md) for promotion, particularly for random where the adjusted interval crosses zero.

## New retrospective calculations

I replayed just the [root generator](../../../native/hu20-trainer/src/deep_cfr.rs) through the stack draws using rand 0.8.8 and seed 20261110000001. Both runs share their first 1,375 iterations of roots. Player count is uniform over 3–6. Seats independently draw from the [20-depth wide grid](../../../native/hu20-trainer/src/multi_stacks.rs). Each iteration starts 20,000 traversals.

| Cumulative starts | Run 1 (1,375) | Run 3 (1,500) |
|---|---:|---:|
| All | 27,500,000 | 30,000,000 |
| Six seats | 6,871,377 | 7,496,799 |
| Six, all ≥10 BB | 518,359 | 565,720 |
| Six, all ≥50 BB | 28,115 | 30,764 |
| Six, all 80–125 BB | 102 | 106 |
| Six, all 100 BB | 0 | 0 |
| Six, all 5 BB | 0 | 0 |

Only 0.41% of six-seat starts had everyone at least 50 BB deep. Exactly 100 BB has expected count 7.5M / 20⁶ ≈ 0.117. Zero is unsurprising. The same applies to 5 BB, where the bigger model improved. Starting stacks alone cannot establish what effective depths the network encountered or how well it transfers.

From [run 1](../neural-deep-cfr-scratch/iterations.csv) and [run 3](../neural-deep-cfr-run3/iterations.csv), means over iterations 1,276–1,375:

| Per iteration except where stated | Smaller | Larger |
|---|---:|---:|
| Nodes per traversal | 252 | 157 |
| Advantage records | 814,300 | 503,438 |
| Decisions sampled beyond exploration bounds | 71,960 | 23,326 |
| Final training minibatch loss | 2,149 | 1,646 |

The larger model generated 38% fewer advantage rows in that window. Both networks changed the data on which they learned. Comparing losses across these different buffers cannot tell us whether the larger network overfit. The [noise probe](../advantage-target-noise/results.md) measured the small network and uniform initialization. Neither measures run 3's late noise. The reported peak near 1,200 is exploratory and varies by field. Monitoring used shorter strategy fits than final evaluation.

## Questions in order

1. How different are the training situations from the benchmark after taking actions and effective depths into account? Measure costs and state overlap before choosing a specialist budget.
2. On identical legal observations, does lower regret error preserve action rankings, strategy probabilities and action value? Small sign changes near zero can change [regret matching](../../../native/hu20-trainer/src/policy_network.rs) completely. Large errors on dominated actions can leave play unchanged.
3. How much does fitting the average policy lose? Compare strategy fits from the same buffer against a reach-weighted historical reference. A plain mean of network outputs would answer a different question.
4. Evaluate fixed 100 BB and a mixed curriculum against the original sampler with the small network. Hold architecture, menu, cards and exploration fixed. Match compute and report rows and nodes too. Replicate any promising direction on independent training seeds before changing defaults.
5. Freeze a tournament with foreign live-order seeds, both 10B and 50B, the hybrid, neural baselines and scripts. Report absolute returns, paired changes and uncertainty by opponent, plus heterogeneous lineups. Keep exploitability probes separate.

These are proposed investigations. No new training budget, strength claim, release or change of game is implied.
