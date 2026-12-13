# Did the value of entering really swing that far?

December 13, 2026 · [Protocol](protocol.md) · [Methods and reproduction](reproduction.md) · [Earlier finding](../policy-mixtures/README.md)

**Investigate how the advantage network fits replay before buying more training.** On the three narrow-band runs, the networks changed their assessment of a loose versus tight opening strategy by **+3.30 big blinds per opportunity**. The corresponding change in simulated self-play returns was **−0.056 BB**. The saved training labels gave a similar answer, −0.044 BB. The discrepancy persisted when we fed the networks the exact observations stored in replay.

This is evidence about the largest swings in short pilot runs. The test does not identify a specific optimizer defect or establish what caused the late regression in run 3.

## What moved?

In [#498](https://github.com/dberweger2017/CFR-NLHE-6max/pull/498), one network went from entering 99% of hands to 15% three updates later. That could be rational if opponents or the player's own later decisions changed enough. So we kept the cards and the two opening strategies fixed, and changed who played the rest of each hand.

For each run, call the more active opener **H** and the tighter opener **L**. Compare their scores by asking how much more H would earn than L if they differed only at the first decision. A positive number favors H. Evaluate that same comparison under two networks, then under their two simulated training histories. **Shift** means the H checkpoint's assessment minus the L checkpoint's assessment, even when H came first. All numbers are BB per first-to-act opportunity. These are deliberately selected extreme changes, not typical play or whole-table BB/100.

| Band seed | H / L checkpoint | Entry H / L | Predicted shift | Simulated shift (SE) | Retained label shift |
|---|---|---|---:|---:|---:|
| 1 | 13 / 16 | 99% / 15% | +5.43 | −0.440 (0.110) | −0.288 |
| 2 | 12 / 15 | 62% / 22% | +1.33 | −0.040 (0.039) | −0.160 |
| 3 | 11 / 8 | 80% / 23% | +3.15 | +0.312 (0.070) | +0.317 |
| Equal-seed mean | | | **+3.30** | **−0.056 (0.045)** | **−0.044** |

The looser network favored H by 1.44 BB on average. The tighter network favored L by 1.86. In the simulated histories **both** favored L, by 2.25 and 2.19 BB respectively. Even the third seed, where the simulated preference moved in the predicted direction, recovered only about a tenth of the predicted change.

The [predeclared screen](protocol.md#direction) required half the mean predicted shift, 1.65 BB. The observed mean plus twice its conditional SE was just 0.035 BB. That selects replay and fitting for further investigation. The simulated shifts had a between-seed SD of 0.38 BB. The conditional SE describes fresh-deal noise given these three histories and does not include that variability. The selected policies derive from the same scores being compared, making a positive predicted shift unsurprising. The independent evidence comes from actual returns.

## Did other continuations make loose opening worthwhile?

| Continuation after the opening decision | H minus L (conditional SE) |
|---|---:|
| Strategy800 against five adv1375 | −0.83 (0.08) |
| Strategy800 against five net1 | −0.53 (0.10) |
| Self-play history through H | −2.25 (0.23) |
| Self-play history through L | −2.19 (0.22) |
| Last generating profile before H | −1.21 (0.15) |
| Last generating profile before L | −0.93 (0.10) |

The two fixed fields favored the tighter opener in each seed. This also held for the fixed-stack and original sampling controls. It does not imply folding more is universally good. The comparison includes which hands are played and how often the player calls, raises small or raises pot.

**Sensitivity to the training history.** Each historical estimate weights self-play profiles by iteration times retained opening advantage count. Using iteration alone produced a shift of +0.12 (0.06) BB. Using only the latest generating profile gave −0.28 (0.14). Crossing the two latest profiles attributed −0.23 (0.11) to changing opponents and −0.05 (0.08) to changing the focal continuation, splitting interactions equally. The latter varied in sign. Changing the continuation matters, but these shifts do not approach +3.30 BB.

| Sampler | Predicted shift | Historical shift (SE) | Retained label shift |
|---|---:|---:|---:|
| Original | +2.07 | +0.044 (0.051) | +0.20 |
| Fixed | +2.44 | +0.539 (0.069) | +0.80 |
| Band | +3.30 | −0.056 (0.045) | −0.04 |

The fixed control shows why feedback is still worth measuring. Its historical shift was positive in every seed. The original control has the largest distribution mismatch because it includes short stacks and fewer seats in training. The retained-label comparison uses only six-seat observations with the same four legal labels. See the [paired estimates](paired.csv), [action values by profile](profiles.csv) and [teacher breakdown](teachers.csv).

## A closer look at the training rows

Perhaps the difference arose because we tested at 100 BB while band trained on 80, 100 and 125 BB stacks. We checked the network outputs again on the saved byte inputs. We held the direction of comparison fixed using the same H and L opening probabilities by hole cards from the 100 BB panel.

- **Each checkpoint's own history.** Using retained rows through each update, the mean network shift was +3.33 BB, compared with −0.044 for their actual labels. All three H networks favored the looser opener on this measure. All three sets of H labels favored the tighter opener.
- **Identical inputs.** Using only rows shared through the earlier endpoint, the network shift was again +3.33 BB. In seed 1 it was +5.51 BB on exactly the same 2,192 rows.
- **Where the score changed.** In the network's raw output coordinates, the fold term contributed +2.01 BB of the common-input shift. Call contributed +0.43, minimum raise +0.52 and pot raise +0.37. The fold score is a regret relative to the policy's baseline. Folding itself always pays zero here. A common offset can redistribute these terms while leaving their sum unchanged. This breakdown is a clue, not proof of a faulty fold label.

The [retained rows](retained.csv) are survivors of the final reservoir. They do not reconstruct every earlier minibatch, and the same-input check is an exploratory follow-up. The band reservoirs contain only 2,902–3,988 six-seat first-action advantage rows per million retained rows. A network trained across every street may fit other states well while moving an entire opening range. [Same-input diagnostics](replay.csv).

## Next decision

**Separate target noise from fitting instability on a frozen buffer.** Fix the replay contents, weights and initial network. Vary only the minibatch order across independent fits and track the same opening scores and held-out action returns. Then keep the fitting recipe fixed and vary the replay draw. Check the opening slice alongside later streets so a gain on a rare state cannot hide a larger regression elsewhere. Predeclare seeds, controls and thresholds before training. If the swings appear with identical labels, focus on the fit. If changing replay is necessary, investigate sample coverage and target variance.

The existing M4 can run that diagnostic. No production model, rules, regret formula or default changed in this study.
