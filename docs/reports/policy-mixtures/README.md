# Does learning the average throw away progress?

December 13, 2026 · [Proposal #497](https://github.com/dberweger2017/CFR-NLHE-6max/issues/497) · [Frozen protocol](protocol.md) · [Reproduction and data guide](reproduction.md) · [Prior pilot](../six-max-review/pilot/results.md)

**Keep the average learner for now. Investigate how self-play generates action values.** For the narrow stack band, replacing the fitted average with an explicit mixture of its historical policies gained 0.4 BB/100 against one field and lost 33 against the other. Recent policies improved the mean in both fields but failed the required seed agreement. Even their mixture lost to check-fold in every seed.

Two findings change the diagnosis. First, the early policies in specialist runs receive disproportionate weight because the same node budget buys more starting deals early on. Second, the opening swings survive an exhaustive comparison on identical cards. They already exist in the advantage networks that supply the average learner's targets.

## 1. Replay the history without fitting another network

[PR #494](https://github.com/dberweger2017/CFR-NLHE-6max/pull/494) found that current play beat the fitted averages. That comparison changed two things at once. The historical policies include earlier, weaker play, and a neural network approximates their average. We kept the same nine training histories and evaluated each checkpoint on fresh deals, using all three seeds. The band was the predeclared primary case.

Imagine drawing one historical policy at the start of each hand and playing it through settlement. We evaluated **every possible draw** and combined the returns with its probability. This keeps the connection between entering with a hand and playing it later. The primary draw weights each update by its number of retained six-seat opening records times its iteration. That matches the opening sample mass. It cannot exactly reproduce which later states the training sampler visited or the cards seen there.

| Band policy or control | Five adv1375 | Five net1 |
|---|---:|---:|
| Fitted average | −117.3 | −75.4 |
| Historical mixture, opening mass | −116.9 | −108.4 |
| Historical mixture, starts × iteration | −117.2 | −108.8 |
| Historical mixture, iteration only | −93.9 | −76.4 |
| Recent six, renormalized opening mass | −64.6 | −63.2 |
| Last policy used to generate targets, adv-23 | −79.2 | −67.5 |
| Current policy, adv-24 | −76.4 | −65.8 |
| Check-fold | −24.5 | −21.5 |
| Run 1 strategy800-s4000 | −14.9 | +12.1 |

All cells are realized BB/100 at six seats and 100 BB, averaged equally across training seeds. Each column uses five copies of a frozen opponent. The 12,288 blocks per field rotate the focal policy through all six positions. These deals are independent of the pilot. Seed variation remains substantial.

### The two decisions

| Paired change | Field | Seed 1 | Seed 2 | Seed 3 | Mean (conditional SE) | Seed SD |
|---|---|---:|---:|---:|---:|---:|
| History minus fit | adv1375 | −23.3 | +30.8 | −6.3 | +0.4 (7.5) | 27.7 |
| History minus fit | net1 | −36.6 | −35.4 | −26.9 | −33.0 (8.0) | 5.3 |
| Recent minus history | adv1375 | +86.6 | +16.5 | +53.9 | +52.3 (3.3) | 35.1 |
| Recent minus history | net1 | +82.3 | −3.9 | +57.2 | +45.2 (3.5) | 44.3 |

- **Replacing the learner fails.** The current-minus-fit gap was +40.9 (10.0) and +9.6 (10.2). The explicit history recovered less than half of either gap and failed the sign rule. The second gap itself is uncertain. One extra update from adv-23 to adv-24 accounted for only +2.8 (7.7) and +1.6 (7.3) on average. This does not isolate a pure approximation error.
- **Favoring recent policies also fails the screen.** The −3.9 estimate in the second seed against net1 has SE 6.0. Its sign is uncertain but the protocol required three positive estimates in each field. Recent still trailed passive by 40 and 42 BB/100. Testing more hands until a sign changes would defeat the screen.

See [all paired estimates](contrasts.csv) and [per-seed behavior](policies.csv). Conditional SE measures deal uncertainty given these policies. It excludes training variation. None of the following exploratory contrasts changes the decision.

## 2. Equal compute changes the effective weights

In the band runs, the first six updates covered **111,358 starts** across seeds. The next three groups of six covered 40,017, 45,063 and 47,070. Each group consumed about 18 million nodes. More starts give more opportunities to supply an opening record. Uniform reservoir sampling followed by iteration weighting preserves that difference in exposure.

| Generating checkpoints | Mean weight from opening records | Iteration only | Contribution to change vs adv1375 | vs net1 |
|---|---:|---:|---:|---:|
| 0–5 | 16.3% | 7% | +32.8 | +36.3 |
| 6–11 | 14.5% | 19% | −4.8 | −1.2 |
| 12–17 | 28.7% | 31% | −2.9 | −1.2 |
| 18–23 | 40.5% | 43% | −2.1 | −2.0 |

The first six checkpoints account for more than the net improvement after offsets. Simply using starts times iteration reproduced the opening-mass mixture within 0.5 BB/100 in both fields. This is consistent with the number of roots driving the effect. The [exposure breakdown](exposure.csv) uses the already measured returns, with no retraining.

| Gain from iteration-only over opening-mass mixture | adv1375 | net1 |
|---|---:|---:|
| Original | −21.7 | −23.1 |
| Fixed | +20.9 | +33.4 |
| Band | +23.0 | +32.0 |

Each direction held across all three seeds. Original includes fewer seats and variable stacks, so six-seat opening counts there also depend on how often six seats were drawn. Changing weights globally is risky. For band, iteration-only still scored 0.9 below the fitted average against net1. This measurement compares mixtures. It does not tell us how a network trained with different weights would play.

## 3. Opening instability is already present in self-play

We fixed the public observation at first to act, six players and 100 BB, then evaluated all 1,326 private card combinations at every checkpoint. The band sampler's changing stacks and the random composition of replay samples cannot explain the following movement on this panel.

| Band seed 1 checkpoint | Voluntary entry | Positive fold score | No positive legal score |
|---|---:|---:|---:|
| 13 | 99.2% | 6.5% | 0% |
| 14 | 65.9% | 80.1% | 0% |
| 15 | 20.5% | 90.4% | 0% |
| 16 | 15.4% | 92.2% | 0% |

A positive fold score gives folding probability under regret matching. Between checkpoints 13 and 14, 80% of card pairs entered less often and none entered more often within the stated tolerance. At the next update, 89% entered less often. Entire ranges move together. We have located the swings upstream of fitting the average. Why the score shifts so broadly remains open.

The fallback to the best legal score when none are positive occurred on 1.4% of band opening observations over checkpoints 1–24. Only 6.7% of the total change in action probabilities involved fallback at either endpoint. Fixed was different, with 15.2% fallback and 34.3% of movement touching it. A fallback change alone would leave most band instability unexplained. [Raw-score diagnostics](scores.csv) and [checkpoint returns](changes.csv).

## 4. Which opening actions cost money?

The fitted band policy and the historical mixture both entered **46.7%** of starting hands on the exhaustive panel. Their mean action-distribution distance was 8.7%. Strategy800 entered 22.4%. For each evaluation deal we forced all four legal openings and let strategy800 play the rest. We multiplied these branch payoffs by each policy's probabilities on the actual cards.

| Contribution per 100 first-to-act opportunities | adv1375 | net1 |
|---|---:|---:|
| Fitted band, all opening actions | −12.8 | +8.3 |
| Historical band, all opening actions | −12.3 | +8.5 |
| Strategy800, all opening actions | +15.9 | +23.2 |
| Fitted minus strategy800, offsuit nonpairs except AK | −23.9 | −11.6 |

The final row counts only offsuit unpaired hands other than AK, divided by all opportunities. The fit played 40.4% of that group versus 14.8% for strategy800. Against adv1375, fitted calls in this group contributed −9.5 and minimum raises −15.9, compared with −0.7 and −3.7 for the reference. These are selected hands. The figures do not imply that every call or raise was wrong.

With a shared continuation, history minus fit at the opening was only +0.5 (2.3) and +0.1 (2.5) BB/100 opportunities. The current policy actually did worse than the fit at this decision despite its higher whole-hand mean. One seat and one continuation cannot explain the whole-hand gap. [Card groups](openings.csv) and [action contributions](actions.csv).

## What to do next

**Diagnose the advantage targets before spending on scale.** Start with the band checkpoints around the large fold-score swings. On new paired deals, hold the opposing field and continuation fixed while comparing predicted call and raise advantages to measured returns over folding. Then change only the continuation to the contemporary self-play profile. If the measured ordering moves with the profile, investigate feedback between updates. If predictions flip against stable measured targets, inspect replay composition and fitting. Include fixed and original as controls, predeclare the sample size and stop conditions, and test any change on fresh complete hands before adoption.

This is a diagnostic of nine short histories. It establishes no general ranking, no explanation of the late run 3 regression and no new player. There is no reason yet to rent hardware for this next diagnostic.
