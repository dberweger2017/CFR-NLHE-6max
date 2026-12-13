# What should the learner do on its minimum-raise hands?

[Protocol](protocol.md) · [Methods and reproduction](reproduction.md) · [Previous diagnosis](../facing-open/README.md)

**Folding or checking gained 27.80 BB/100 against adv1375 and 15.78 against net1.** The effect appeared in all three training histories against both fields. Calling helped less. Raising pot on those same hands made the losses worse. The stronger historical player was hurt by removing its minimum raises. Keep the action available and investigate which hands the learner chooses and how it plays them afterward.

## A matched test of the sizing hypothesis

In #508 the agent made money relative to check-fold on hands where it chose a pot raise. It lost heavily on hands where it chose a minimum raise. Those two sets of hands could differ in strength. Here we took exactly the probability the agent gave to a minimum raise on each hand and reassigned it to one other legal action. We changed only the first focal decision. Later decisions followed the same learner, including any later raises.

We used the same six immediate learners in each of three narrow-band histories, with **98,304 fresh paired deals per field**, each played from all six positions at 100 BB. Opponents were five copies of the named network. All values below are big blinds per 100 dealt hands. Higher is better. Changes are paired against the original learner. Parentheses give conditional standard errors of the changes.

| First minimum raise becomes | Return vs adv1375 | Change | Return vs net1 | Change |
|---|---:|---:|---:|---:|
| Unchanged | −67.33 | — | −26.68 | — |
| Fold or free check | −39.53 | +27.80 (0.82) | −10.89 | +15.78 (0.97) |
| Call or free check | −62.11 | +5.22 (0.81) | −17.30 | +9.38 (0.92) |
| Pot raise where available | −78.73 | −11.40 (0.92) | −36.52 | −9.84 (0.83) |
| Check-fold throughout, separate benchmark | −24.49 | — | −21.53 | — |

The passive replacement closed 65% of the fresh deficit against adv1375 but still trailed check-fold by 15.04 BB/100. Against net1 it beat check-fold by 10.63. The original deficits on these new deals were 42.84 and 5.15. The corresponding #508 estimates were 39.14 and 4.98 on different deals.

Calling trailed the passive replacement by 22.58 and 6.40 BB/100. Raising pot trailed it by 39.20 and 25.62. Neither alternative met the [entry-preserving criterion](protocol.md#decision-and-budget). Pot was available for 100% and 99.999% of the relevant probability mass to the displayed precision. Increasing size indiscriminately would have been costly.

## Did the primary result replicate?

| Field | History 1 | History 2 | History 3 | Mean gain | Mean − 2 SE | Seed SD |
|---|---:|---:|---:|---:|---:|---:|
| adv1375 | +19.10 | +28.51 | +35.78 | +27.80 | +26.16 | 8.37 |
| net1 | +15.88 | +19.90 | +11.57 | +15.78 | +13.83 | 4.16 |

Both fields passed all three conditions. Every history gained, the mean exceeded 10 and the mean less twice its conditional SE exceeded zero. The errors measure deal variation for these trained policies. There are only three selected histories, and the fields share deals. The effect size varies substantially with training.

The learners assigned 20.82% and 21.07% of all dealt hands to minimum raises. When facing a bet, moving that mass to folding contributed **+27.89 and +14.54**. Where checking was free, the changes were −0.09 and +1.25. A free check still leaves the learner responsible for later play. The comparison with folding is especially informative because folding fixes the final cost at the chips already committed.

| Situation before acting | Gain vs adv1375 | Gain vs net1 |
|---|---:|---:|
| Unopened | +6.73 | +3.99 |
| Limped without a raise | +6.93 | +4.36 |
| Lone opening raise | +4.49 | +4.91 |
| One raise plus callers or limpers | +6.08 | +0.87 |
| Multiple raises | +3.56 | +1.66 |

These contributions include reach frequency. Each field also showed a positive mean gain at every position. The most costly position against adv1375 was the small blind (+7.02). Against net1 it was the big blind (+3.90). The position and situation breakdowns describe the same gains.

## Does this hold for other policies?

Change from folding or checking instead of the first minimum raise, with each model continuing its own hands.

| Policy | vs adv1375 | vs net1 | Direction across both fields |
|---|---:|---:|---|
| Unperturbed at the same checkpoints | +24.29 | +11.21 | Gains in all histories |
| Update 24 current | +12.10 | +12.32 | Loss in history 1, gains in 2 and 3 |
| Update 24 fitted average | +33.64 | +25.10 | Gains in all histories |
| Historical strategy800-s4000 | −3.41 | −8.00 | Losses in all three deal banks |

The unperturbed result rules out an explanation confined to the order and retention perturbations. The first update-24 current learner lost 3.75 and 3.71 BB/100 with the change. The historical reference also lost in every bank. Its minimum-raise frequencies were 12.26% and 13.57%, and its cards and subsequent play can both differ. These controls argue against removing the action from the game.

[All paired returns and errors](returns.csv) · [Situation, position and menu contributions](details.csv) · [Replacement coverage](coverage.csv)

## Next decision

Use fresh deals to test the continuation on the **learner's own minimum-raise opportunities**. Keep the first-action probabilities and opponent field fixed. Price both minimum and passive choices first with the learner playing later decisions, then with strategy800 taking over after the choice. Compare the minimum-minus-passive difference across continuations. Run the reverse comparison on strategy800's chosen hands as a control.

If a stronger continuation recovers most of the loss, separate later preflop and postflop mistakes. If the loss persists, inspect the predicted advantage of raising over folding and the corresponding replay targets on those same observations. A hybrid can also fail through incompatible decisions. This diagnostic cannot establish optimal play or explain the late run 3 decline. No production policy or training rule changed.
