# H. What survived 24 updates of self-play?

December 13, 2026 · [Frozen protocol](protocol.md) · [Reproduce](reproduction.md) · [Earlier diagnostics](../m4.md)

**Neither sampler qualifies for a larger run.** Training with a band of stacks improved on broad sampling in both fields and every seed. It still lost 92 and 69 BB/100 more than simply checking or folding. Fixed stacks also lost to passive play and fell behind original in one imitation-field seed. Keep the existing references. The next useful question is why the action probabilities produced during self-play move so much, and how much the averaging step costs.

## Final scorecard

Realized BB/100 at six seats and 100 BB. Higher is better. Each column uses five copies of the named field network. The first three rows decide the pilot. Only fixed and band were candidates.

| Focal policy | Run 1 adv1375 | Imitation net1 | VPIP % by field | Preflop raise % by field |
|---|---:|---:|---:|---:|
| Original average | −218.4 | −153.6 | 44 / 40 | 32 / 27 |
| Fixed average | −153.2 | −129.4 | 65 / 63 | 47 / 45 |
| Band average | −116.3 | −90.8 | 47 / 41 | 36 / 30 |
| Check-fold | −24.5 | −21.6 | 0 / 0 | 0 / 0 |
| Run 1 strategy800-s4000 | −9.9 | +12.3 | 36 / 41 | 25 / 26 |
| Original current | −110.7 | −89.0 | 34 / 33 | 31 / 28 |
| Fixed current | −97.9 | −85.1 | 64 / 70 | 31 / 34 |
| Band current | −69.8 | −52.6 | 46 / 50 | 32 / 31 |

The [one-update diagnosis](../m4.md) needs revising. In G, fixed entered only 6–7% of hands after learning from a frozen late player. Here it entered nearly two thirds. The new runs started from uniform, generated their own targets and fitted an average. These designs cannot isolate the effect of update count. **The advantage of specialization can survive without tighter play.** Against imitation the band entered almost exactly as often as strategy800 and still lost 103 BB/100 relative to it.

### The predeclared test

Paired gains of the final average, in BB/100. Parentheses give conditional SE. Each cell needed three positive seeds and a mean above twice its SE. Every cell against check-fold was negative in all three seeds.

| Candidate and field | Versus original | Versus check-fold | Signs vs original |
|---|---:|---:|---|
| Fixed vs adv1375 | +65.2 (11.1) | −128.7 (9.3) | + + + |
| Fixed vs net1 | +24.2 (11.3) | −107.8 (10.4) | + + − |
| Band vs adv1375 | +102.1 (10.6) | −91.8 (8.7) | + + + |
| Band vs net1 | +62.8 (10.2) | −69.2 (9.0) | + + + |

Fixed against imitation illustrates why we required seed agreement. Its gains over original were +30, +56 and −14. Across-seed SD was 35 BB/100 despite only 11 BB/100 conditional SE. The band is a useful diagnostic case. The experiment did not set a selection test between fixed and band.

## Where the losses arise

We held strategy800 on one side of the flop and replaced the other with the final average. These are **changes from strategy800** in BB/100 with paired SE. Negative means the substitution hurt.

| Replacement | Preflop only vs adv1375 | Postflop only vs adv1375 | Preflop only vs net1 | Postflop only vs net1 |
|---|---:|---:|---:|---:|
| Original | −69 (9) | −132 (7) | −101 (10) | −97 (6) |
| Fixed | −58 (9) | −68 (6) | −81 (10) | −52 (6) |
| Band | −46 (8) | −53 (6) | −64 (9) | −57 (6) |

All 36 seed-level changes were negative. Keeping historical preflop play reproduces its exact entry, raise and preflop fold flags, yet both specialist continuations lose heavily. Conversely, historical postflop play cannot rescue their entry decisions. The two effects need not add because changing preflop changes the situations reached later. A hybrid can also suffer from incompatible policies.

The band average lost from every position in both fields. The two blinds contributed −59 of −116 against adv1375 and −48 of −91 against net1. The button alone contributed −17 in each field, versus +4 and +13 for strategy800. Against net1, band entered and then folded preflop on 7.3% of all hands and folded later on 8.8%. Strategy800 did so on 4.8% and 9.6%. Free wins contributed under 1 BB/100 to both. The payoff gap extends beyond blind defense and simple fold counts. These are selected hands, so they cannot tell us whether calling a particular bet would have been better.

## Why investigate the training targets next?

The averages improved substantially from near-uniform play. Early readings use just 512 blocks per seed and field and different deals at each checkpoint. Values below are BB/100 against adv1375 / net1.

| Update | Original average | Fixed average | Band average |
|---|---:|---:|---:|
| 1 | −626 / −636 | −626 / −635 | −626 / −635 |
| 4 | −722 / −762 | −511 / −509 | −635 / −549 |
| 12 | −329 / −261 | −181 / −139 | −170 / −73 |
| 24 | −218 / −154 | −153 / −129 | −116 / −91 |

1. **The current policy is ahead of the average.** For band the gap is 47 (10) and 38 (10) BB/100. For fixed it is 55 (11) and 44 (12). Both gaps have the same direction in every seed. Even band current trailed passive by 45 and 31 on average. Its first seed beat passive in both fields, the other two lost in both. Choosing that seed would reverse the story.
2. **The opening targets themselves swing.** In the [per-update trace](opening.csv), band seed 1 entered 22% at update 6, nearly 100% at 12 and 13% at 17. Across the final six generating iterations, weighted opening frequencies were 22%, 63% and 39% for band and 55%, 93% and 79% for fixed by seed. These are separate samples of hands, with changing stack mixes for band. They suggest unstable behavior, without proving a specific optimizer failure.
3. **The average broadly reproduces those opening frequencies.** On retained first-to-act six-seat examples, fixed targets entered 74.1% and the fit 73.2%. Band targets entered 46.9% and the fit 47.0%. The historical reference entered 22.2% on fresh 100 BB games. In aggregate, fixed's loose openings are already present in the records. But the weighted mean action-distribution distance per row is 37% for fixed and 31% for band. Matching an overall rate can conceal very different actions by hand.

**Next experiment to propose before more training.** Freeze these nine histories. On a new common bank of observations, compare the fitted policy to a direct mixture of the saved pre-update policies with weights matched to visitation. Start at first-to-act fixed 100 BB where every deal reaches the decision, and explicitly account for reach before extending to later actions. Measure disagreement by hand class and sizing, then compare whole-hand payoffs against both fields and passive on fresh blocks. If the mixture recovers the gap, test the average learner. If both trail recent play, investigate stale or oscillating targets. If recent play also fails, inspect the value of individual calls and raises with a common continuation on both sides of the flop. Predeclare seeds, cost and thresholds separately.

This is a short, small-network pilot. It cannot explain the late regression of run 3, rank full-budget samplers, establish a winning player or justify a release. No defaults changed.

## What the M4 trained

The 16 GiB M4 completed nine training runs in 937 seconds in sequence. Three seeds were paired across three root samplers. Each run started at uniform play. Each new regret network generated the next iteration's records. We trained the smaller network throughout, keeping one million examples per kind in each run. The fitted average learns the opponent action distributions recorded **before** each update, weighted by iteration. At update 24 the current policy includes one more update than the last contributor to the average.

| Sampler | Nodes | Deals | Nodes/deal | Preflop advantage rows | River advantage rows |
|---|---:|---:|---:|---:|---:|
| Original, 3–6 seats and wide stacks | 72,013,393 | 528,399 | 136 | 1,663,206 | 4,423,963 |
| Fixed, six at 100 BB | 72,027,724 | 253,618 | 284 | 1,392,745 | 4,804,524 |
| Band, six at 80/100/125 BB | 72,027,378 | 243,508 | 296 | 1,289,558 | 4,836,253 |

**A matched node budget buys different experience.** In all three seeds, both specialists saw fewer independent roots and fewer preflop advantage rows than original. Their rows are more relevant to the test stacks. A single deal can supply many correlated decisions as the traverser explores different actions. The [earlier 7.76× density gain](../m4.md) counted deep six-seat rows under a frozen policy. It never guaranteed that many independent examples or profitable actions. Seat count, stacks and the evolving policies all affect these totals.

The final arena used 12,288 blocks per field, 14 focal variants and six seats. All 2,064,384 final payouts and action flags replayed byte for byte. An independent calculation from the seat records reproduced all eight primary gains, standard errors and decisions. Both short pipeline runs matched. We verified all 552 primary evidence files on M4.

## Reading the evidence

- [Training](training.csv) covers all 216 updates. [Policy results](policies.csv) include each seed and the equal-seed mean. [Positions](positions.csv) are conditional on playing that position. Divide by six for contributions to the overall rate. [Paired comparisons](contrasts.csv) give differences in BB/100, per-seed estimates and block standard errors, between-seed sample standard deviation and conditional SE. The `positive` flag applies the numerical screen to a row. Only the eight declared final comparisons enter the decision.
- All games start six-handed at 100 BB. A block fixes cards, button and seat streams, then rotates the focal policy through all seats. Average the six signed chip rewards per block. With 100 chips per blind this is numerically BB/100. Compare on shared blocks, then average the three estimates. Conditional SE combines the three block errors in quadrature divided by three. It excludes training variation. Three paired seeds and two correlated fields leave population uncertainty.
- VPIP counts at least one voluntary preflop call or raise. PFR counts at least one preflop raise. Fold rates count hands with preflop investment followed by a fold on that street or later, over **all** hands. A free win is positive net reward with no voluntary call or raise on any street, including walks and checked pots. Forced blinds are excluded from investment and included in rewards. The `entered_bb` and `other_bb` columns sum to the total. Fold and free-win contributions are subsets. The columns count realized outcomes under the policy's own selection of hands.
- The [replay audit](replay.csv) is an exploratory in-sample diagnostic added during training. We read the final strategy reservoirs without generating more deals. Compare linearly weighted target and fitted probabilities and the final current policy on those same observations. TV is mean total variation distance from the stored target to the fit. Changing teachers can disagree at the same state, so this includes variation the average cannot reproduce. The opening subset uses six players, preflop and empty public history, with UTG verified. Premium here means QQ+ or AK. Rows in original and band can have different stacks. This diagnostic cannot establish playing strength.
