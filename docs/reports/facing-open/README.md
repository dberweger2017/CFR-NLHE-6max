# Where do the six-max learners lose chips?

[Protocol](protocol.md) · [Methods and reproduction](reproduction.md) · [Previous study](../delayed-self-play/README.md)

**A lone opening raise explains about 14% of the deficit against adv1375.** The learners gave up 5.32 BB per 100 dealt hands in that situation. Our threshold for prioritizing it was 8. The more promising lead spans several situations. Hands where the learner chose a minimum raise accounted for 29.87 BB/100 of loss relative to check-fold. This second finding is exploratory.

## The planned test

We took the 18 immediate self-play learners from #506 and played against five copies of each frozen opponent at six seats and 100 BB. For each of three training histories, we used 8,192 new deals, all six positions and all six learner variants. At the first decision we played out every legal action, then weighted the results by the learner's probabilities. Cards and seat randomness were paired. Later decisions followed the learner. The reference checks when free and folds otherwise.

Positive numbers are losses relative to that reference per 100 **dealt** hands. Negative numbers favor the learner. Each row includes how often that situation occurred. Parentheses give conditional standard errors.

| Before our first decision | adv1375 frequency | adv1375 loss | net1 frequency | net1 loss |
|---|---:|---:|---:|---:|
| One raise, only folds otherwise | 21.94% | 5.32 (1.86) | 21.22% | 1.47 (2.44) |
| One raise plus callers or limpers | 16.31% | 9.56 (2.17) | 2.60% | 2.24 (1.46) |
| Multiple raises | 8.64% | 4.48 (1.58) | 2.33% | −0.12 (1.82) |
| Unopened | 31.15% | 6.96 (1.94) | 55.54% | −2.66 (3.02) |
| Limped without a raise | 21.60% | 12.82 (2.18) | 16.76% | 4.05 (2.49) |
| Big blind walk | 0.36% | 0 | 1.55% | 0 |
| **All hands** | **100%** | **39.14 (3.54)** | **100%** | **4.98 (4.14)** |

Against adv1375 a clean raise cost 0.243 BB per opportunity. Its contributions across the three histories were 2.68, 3.24 and 10.05 BB/100. All were positive, and the mean minus twice its SE was 1.60. The mean missed the 8 BB/100 requirement. The small blind accounted for 2.35 of the 5.32, followed by the button at 1.74. Against net1 the first two histories favored the learner in these spots.

The 39.14 deficit is from this fresh bank. #506 measured 32.75 with sampled actions on different deals. Sampling the first action on the new deals gave 38.40. These are the same learners. Across histories the new total ranged from 19.56 to 65.66. The errors in the table cover deal noise given these policies, excluding variation across training runs.

[Situation and seed estimates](groups.csv) · [Position contributions](positions.csv)

## An exploratory lead across situations

Minimum raises had a negative return relative to check-fold in every decision category on average against both fields. Against adv1375 the biggest contributions came from limped pots (8.43 BB/100) and one raise with callers or limpers (7.23). We pooled by first action after seeing that pattern.

| First action | adv1375 frequency | adv1375 loss | net1 frequency | net1 loss |
|---|---:|---:|---:|---:|
| Call | 17.21% | 22.11 | 15.41% | 8.12 |
| Minimum raise | 20.84% | 29.87 | 21.11% | 17.76 |
| Pot raise | 10.52% | −13.32 | 8.83% | −21.33 |

The minimum-raise losses were 18.18, 34.73 and 36.70 against adv1375 and 14.91, 23.50 and 14.86 against net1. The conditional SEs of the means were 1.60 and 1.89. The three rows overlap the situation breakdown above. Do not add the two tables together. [All actions](actions.csv) · [Pooled results](pooled.csv)

**This does not show that raising larger would recover those chips.** The model may already choose larger raises with stronger hands. The estimates include everything that happens after the first decision, including later mistakes. In the big blind, checking can lead to different later play than check-fold.

## Next experiment

Test a single first-decision change on fresh deals. Move only the minimum-raise probability to fold when facing a bet or check when checking is free. Keep all later decisions unchanged. Compare complete hands with the untouched learner against both fields. Separately measure the value of the pot raise on those same minimum-raise opportunities, weighted by the original minimum-raise probability. This would test the sizing hypothesis on comparable hands. Freeze seeds, margins and decision rules before the run. No policy change has been tested or adopted here.
