# Does delaying self-play updates help?

December 13, 2026 · [Protocol](protocol.md) · [Reproduction](reproduction.md)

**Keep immediate updates.** Holding the generator for one extra round increased sensitivity to minibatch order in all three histories. Sensitivity to replay retention fell in two histories. Both opponent fields passed the payoff safeguards, but the apparent gains were smaller than one standard error. The [decision rule](protocol.md#direction) required both stability and play to pass.

## How much did it change play?

We scored final learners at six seats and 100 BB on 24,576 fresh paired deals per field. Each deal was played from all six positions for all 22 policies, giving 6,488,064 focal outcomes. The primary comparison averages the six perturbed learners within each deal. A positive change favors delay. All numbers are BB/100.

| Opponents | Immediate | Delayed | Change | Conditional SE | Seed SD | Change by history |
|---|---:|---:|---:|---:|---:|---|
| adv1375 | −57.20 | −56.49 | +0.72 | 1.88 | 1.47 | +0.53, +2.27, −0.65 |
| net1 | −23.41 | −22.48 | +0.93 | 1.86 | 5.00 | +0.51, +6.12, −3.84 |

Both means were positive. Subtracting twice the conditional SE gives −3.05 and −2.80, above the −10 limit. No history lost 20 BB/100 from the change. These errors measure deal noise for these trained policies. The third history lost ground against both fields. Three selected histories give little information about new training runs.

The averages conceal differences. Delay cost the order variants 1.51 and 1.80 BB/100 and gained the retention variants 2.94 and 3.66. On the untouched starts, delay scored 5.38 and 2.37 lower. All four subgroup changes and both natural comparisons are uncertain. See [all paired estimates and errors](returns.csv).

| Reference | adv1375 | net1 |
|---|---:|---:|
| Check-fold | −24.46 | −21.50 |
| Historical streams, six variants | −54.83 | −17.81 |
| strategy800-s4000 | −8.26 | +18.85 |

Against adv1375 the delayed learners still trailed check-fold by 32.03 BB/100 (SE 4.08). Against net1 the gap was 0.98 (SE 4.68). Lower disagreement alone would be a poor reason to scale up.

## What changed when we held the generator back?

In [#504](../multi-update-forks/README.md), generating new data with each learner amplified differences between nearby starts in the narrow-band runs. We took exactly those three histories. In each, we followed the unmodified learner, three variants differing in minibatch order at the starting fit, and three differing in which replay rows survived. The [protocol](protocol.md) was committed before measurement.

The learner still trained every round. Immediate generation used models k, k+1, k+2. Delayed generation used k, k, k+2 with fresh deals each round and its own newest learner at the last refresh. Fixed paths reused the historical streams. All 21 shared first updates reproduced their receipts and opening panels exactly. Delayed and immediate used 63,034,009 and 63,037,769 traversal nodes respectively, including whole-traversal overshoot.

Spread is the average pairwise total variation of the three variants' opening action probabilities over all 1,326 hole pairs. Lower means closer policies. Only the last step after refresh counts toward the decision.

| Starting change | Step | Historical streams | Immediate | Delayed | Reduction |
|---|---|---:|---:|---:|---:|
| Order | Shared update | .0838 | .1318 | .1318 | .0000 |
| Order | Held teacher | .0849 | .1435 | .1686 | −.0251 |
| Order | Refreshed | .0944 | .1694 | .2081 | −.0387 |
| Retention | Shared update | .1474 | .1363 | .1363 | .0000 |
| Retention | Held teacher | .1595 | .2262 | .1820 | +.0443 |
| Retention | Refreshed | .2006 | .2543 | .2081 | +.0462 |

The retention improvement survived refresh on average. Its three final reductions were +.0426, +.0998 and −.0039. The last history missed the requirement that every history improve. Order failed both that requirement and the .03 mean reduction threshold. Its reductions were −.0202, −.0103 and −.0856. In the third history, order looked better by .0290 just before refresh, then produced the largest reversal.

A teacher held constant over time still differs across variants. With historical streams the order variants all saw the same new rows. With delayed generation they continued to collect data under their own initially different models. So the historical advantage for order gives no guarantee that a slower refresh will help. We did not isolate which changed rows or targets drove the effect.

See [per-history trajectories](trajectories.csv), [means and training-seed deviations](means.csv) and [learner hashes, entry rates and matched distances](models.csv).

## Where to look next

I would investigate the adv1375 loss directly on the M4. Use the existing immediate learners and measure decisions facing an opening raise across positions. At each sampled decision, compare folding with the learner's action mix on matched continuations against the frozen field. Weight by how often the spot occurs per hundred hands. Use net1 as a comparison and confirm any proposed change on independent complete hands. This could distinguish an expensive, frequent mistake from a striking change in opening frequencies that costs few chips.

This is a proposed diagnostic. The present test covers a single delay, three updates and selected narrow-band histories. It leaves the late run 3 decline unexplained. No rules, training defaults or releases changed.
