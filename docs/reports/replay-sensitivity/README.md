# How much can one update change an opening strategy?

December 13, 2026 · [Protocol](protocol.md) · [Methods and reproduction](reproduction.md) · [Previous test](../advantage-values/README.md)

**What the replay buffer kept had the largest average effect in the narrow-band runs. We cannot name a single dominant cause.** Changing only the order of identical batches also moved opening frequency by 13 percentage points RMS. Repeating the final update under new conditions left large differences in two histories and erased the difference in a third. The next experiment should follow the same starting model across several updates.

## What we held fixed

[PR #500](https://github.com/dberweger2017/CFR-NLHE-6max/pull/500) found large swings in the predicted value of playing more hands. On identical cards, simulated returns moved much less. We went back to the exact updates where those swings occurred, using the three narrow-band histories as the primary case and six other histories as controls.

We regenerated 136 historical streams of training examples. Every digest matched. For each of the 18 selected updates, we restored the immediately preceding weights and ran 19 separate fits. The original settings reproduced the archived model, losses and complete opening panel exactly in all 18 cases. No new model generated another update's data.

Three comparisons isolate different sources of variation.

- **Order.** Keep every example in each of 256 minibatches. Shuffle the batches. The same examples now reach the optimizer at different steps of the learning-rate schedule.
- **Retention.** Feed the same stream into the same one-million-row reservoir algorithm with a different seed. Read the same slot numbers in the same order. Only slots whose contents changed supply different examples.
- **Draw.** Leave the historical reservoir untouched. Draw a new sequence of minibatches from it, allowing different examples and repeat counts.

## How large were the effects?

For each fit we measured how much its scores favored the previously looser opening strategy over the tighter one, using all 1,326 starting hands at six seats and 100 BB. Each number below is a root-mean-square difference between pairs of new fits under one change. It measures the size of the change in either direction. Scores use big blinds per first-to-act opportunity. Entry measures the change in the model's own probability of calling or raising. The historical fit is excluded from these pairs.

| Change | Seed 1 | Seed 2 | Seed 3 | Pooled score difference | Pooled entry difference |
|---|---:|---:|---:|---:|---:|
| Retention | 1.331 | 0.587 | 0.516 | **0.891 BB** | 13.8 points |
| Order | 0.812 | 0.314 | 0.379 | 0.548 BB | 13.2 points |
| Draw | 0.258 | 0.426 | 0.519 | 0.415 BB | 9.5 points |

The [frozen rule](protocol.md#direction) required at least 0.825 BB, a 1.5× lead and first place in every seed. Retention reached the threshold and led order by 1.63×. But the third seed put fresh draws ahead by 0.003 BB. That small difference does not establish that fresh draws are worse. It leaves dominance unresolved under the rule. Only three independent histories inform this screen.

**Even the same examples can produce different strategies.** In band seed 1 at update 16, changing order alone moved entry by 21.8 percentage points RMS. At update 13 it moved by 2.7 points. Sensitivity depends on where training starts. The full four-by-four comparison, averaging matched pairs across all settings including the historical ones, gives 0.803 BB for retention and 0.595 for order. This narrower lead is another reason to avoid a single-cause conclusion.

### Controls

| Sampler | Retention | Order | Draw |
|---|---:|---:|---:|
| Original | 0.545 | 0.478 | 0.529 |
| Fixed | 0.506 | 0.453 | 0.650 |
| Band | 0.891 | 0.548 | 0.415 |

Fixed seeds 1 and 2 at update 6 had only 934,923 and 862,952 records. With capacity left, the reservoir kept everything. Changing its seed produced exactly the same network for every matched order, a useful negative control. These two zero effects also lower the fixed pooled result. The selected endpoints differ across samplers. This table does not rank training recipes. [Individual endpoints](endpoints.csv) · [Seed and pooled estimates](sensitivity.csv)

## Would the earlier swings happen again?

This additional check asks a different question. Take the two endpoints selected in each history. At **each** endpoint use all nine combinations of new reservoir and new batch order. Compare the mean scores of the refits at the historically loose endpoint H with those at the tight endpoint L. Preserve the original H and L labels even if the refits reverse their order.

| Band seed | Original H minus L score | Mean after refitting | Original entry gap | Mean entry gap after refitting |
|---|---:|---:|---:|---:|
| 1 | +5.43 BB | +2.45 BB | +83.9 points | +52.7 points |
| 2 | +1.33 BB | −0.01 BB | +40.4 points | −0.8 points |
| 3 | +3.15 BB | +2.96 BB | +57.0 points | +46.4 points |

In seeds 1 and 3, every H refit still scored the original loose strategy higher than every L refit did. Seed 2 had nearly equal mean scores. Its two refitted opening strategies also earned nearly identical mean returns under the previous study's fixed continuations. Across all three seeds the score gap fell from 3.30 to 1.80 BB.

The original endpoints were chosen for large swings. Some shrinkage is expected on repetition. The 81 combinations per seed share fits, and each endpoint retains its own entering weights and historical data. These figures cannot assign a fraction of the original swing to replay. They show why repeating only the last update leaves part of the question open. [Exploratory persistence check](persistence.csv)

## Do these differences matter beyond the score?

- On the fixed deals from #500, retention changed opening returns by 0.152 BB RMS against adv1375 and 0.148 against net1. Order changed them by 0.175 and 0.115. Changing the score most did not always change the payoff most. These are differences on reused deals with strategy800 continuing play. They imply no gain or whole-hand strength claim.
- The [342 fits](fits.csv) also faced fresh traversal records on all streets. In the band runs, retention produced RMS differences of 124, 111, 108 and 67 BB² in the mean summed squared error from preflop through river. For scale, average errors were about 10,655, 7,010, 5,479 and 3,935 BB². Modest relative changes in this noisy aggregate can coexist with large shifts in opening play. The held-out labels follow each endpoint's entering policy, so comparisons belong within endpoints.

## Next experiment

Start each fork **before** the three-update swing. Hold the historical incoming streams fixed and compare runs with shared versus independent replay retention and batch order over the whole interval. Then let a matched fork generate its own self-play data to measure additional feedback. Keep the two unsaturated controls and check whether differences persist on fresh opening returns and later streets. Specify new seeds, budget and decision rules before launch.

This M4 study needed no rented compute. It changes no production training code, game rules or release models.
