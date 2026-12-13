# Run 4 — training with more preflop examples

[Protocol](protocol.md) · [Reproduction and model loading](reproduction.md) · [Model hashes](checkpoints.csv) · [Final results](update-128.csv)

**Keep ordinary sampling as the default.** The 25% preflop quota improved average returns against both opponent fields, but only three of five seeds improved against adv1375. Four were required. Both fitted averages lost to check-fold in every seed against both fields. Neither qualifies for a longer campaign.

## What we trained

After [#510](../minimum-raise/README.md) found large losses on minimum-raise hands, we changed what the learner practices without taking any action away. We trained five pairs of players from uniform play for 128 updates on the M4. Each pair began with identical weights and first traversal records. Both trained six-handed with each stack drawn from 80, 100 and 125 BB. Each learner generated its own subsequent data.

A drew uniformly from a million-row advantage reservoir. B drew 256 preflop and 768 postflop examples per batch. Both kept the pilot's 512/256/128 hidden layers, iteration weighting, 256 optimizer steps per update and ordinary average-policy fits. Each arm saw 167,772,160 advantage draws across its five runs. A drew 16,001,066 preflop rows (9.54%, ranging from 7.73% to 14.37% by seed). B drew 41,943,040 (25%). These include repeat draws. [Training totals](training.csv).

## Final scorecard

BB/100 at six seats and 100 BB. Higher is better. Each field consists of five copies of the named opponent. We used 16,384 fresh deals per seed and field, playing every policy from all six positions. Only the fitted averages at update 128 decide advancement.

| Policy | adv1375 | net1 |
|---|---:|---:|
| A uniform average | −106.41 | −71.53 |
| B quota average | −78.97 | −57.53 |
| A current policy | −77.36 | −48.51 |
| B current policy | −60.62 | −40.22 |
| Check-fold | −24.47 | −21.56 |
| Historical strategy800 | −12.17 | +7.30 |

B trailed check-fold by 54.49 and 35.97 BB/100. It trailed strategy800 by 66.80 and 64.83. Even B's current policy fell short of check-fold on average. Neither arm reached the minimum, competitive or strong milestones.

### One seed drove most of the gain

Paired change in final average, B minus A. The five seeds are in ascending order.

| Field | Seed 1 | Seed 2 | Seed 3 | Seed 4 | Seed 5 | Mean | Conditional SE | Seed SD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| adv1375 | +34.10 | +6.65 | −11.53 | +117.01 | −9.03 | +27.44 | 3.18 | 53.26 |
| net1 | +16.35 | +2.85 | −1.62 | +48.42 | +4.01 | +14.00 | 3.23 | 20.36 |

Both means exceeded 10 and twice their conditional SE. The sign requirement passed against net1 alone. Conditional SE measures deal noise given these players. It cannot resolve the spread among training seeds.

In seed four, A trailed check-fold by 162.12 against adv1375 and 97.20 against net1. B still trailed by 45.11 and 48.78 on those same deals. As a sensitivity check, the median gains across all five seeds were only 6.65 and 4.01. Leaving out seed four would give means of 5.05 and 5.40. The decision uses all five seeds.

## Learning curves

Mean BB/100. Each cell gives A / B. Intermediate checkpoints have 2,048 deals per seed and field and use different deals from the final test.

| Update | Average vs adv1375 | Average vs net1 | Current vs adv1375 | Current vs net1 |
|---|---:|---:|---:|---:|
| [12](update-12.csv) | −223.3 / −157.7 | −178.4 / −113.8 | −124.3 / −138.7 | −126.1 / −89.8 |
| [24](update-24.csv) | −142.6 / −139.1 | −89.1 / −87.6 | −107.8 / −90.9 | −67.4 / −63.6 |
| [48](update-48.csv) | −150.5 / −118.1 | −99.5 / −107.8 | −122.5 / −56.5 | −115.3 / −79.4 |
| [80](update-80.csv) | −103.4 / −75.3 | −86.3 / −82.0 | −70.1 / −36.7 | −54.2 / −43.4 |
| [128](update-128.csv) | −106.4 / −79.0 | −71.5 / −57.5 | −77.4 / −60.6 | −48.5 / −40.2 |

The early advantage shrank sharply by update 24. From 80 to 128 both averages improved against net1 and slipped slightly against adv1375. These checkpoints do not establish a plateau or justify selecting a different endpoint.

## Where did play change?

The fitted quota player voluntarily invested in 34.1% and 34.6% of hands, down from 51.1% and 51.8%. Its first-decision minimum-raise frequency fell from 14.9% to 9.7% against adv1375 and from 14.5% to 10.3% against net1. The contribution from those hands relative to check-fold improved from −23.84 to −17.75 and from −19.23 to −11.45 BB/100. Different hands entered that category, and later decisions also changed.

We also replaced one part of strategy800 with a fitted average and kept strategy800 on the other side of the flop. Changes are B minus A with conditional SE in parentheses.

| Learner controls | vs adv1375 | vs net1 |
|---|---:|---:|
| Preflop only | +15.73 (2.67) | +3.74 (2.95) |
| Postflop only | −4.79 (1.78) | −6.15 (1.72) |

The postflop comparison uses identical strategy800 preflop play. B lost ground in three of five seeds in each field. Using B after the flop instead of strategy800 cost 59.94 and 51.00 BB/100 on average. Hybrid strategies can be incompatible. The street effects need not add, and this test cannot distinguish representation interference from a change in which training states were reached.

## What to build next

Try separate preflop and postflop advantage networks, routed by the public street. Keep the action menu intact. Compare against uniform training with matched traversal budgets, explicitly account for parameter and optimizer costs, and retain the same whole-hand benchmarks. The reason to try this is that B changed preflop behavior substantially while postflop performance dropped under a common preflop policy. Further scaling of the shared network is hard to justify from these returns.

## Verification

The five pairs took 4,826 seconds of training and the arena took 646 seconds. Training generated 1,280,657,269 nodes including whole-traversal overshoot. The arena recorded 12,779,520 focal seat outcomes. The two smoke runs matched byte for byte. All 23 trainer tests passed on M4. Every model hash in the training chain verified. Independent chip calculations reproduced 50 final history comparisons and ten pooled comparisons. All 2,712 primary files passed the [manifest check](../../../RESULTS_INDEX.md).
