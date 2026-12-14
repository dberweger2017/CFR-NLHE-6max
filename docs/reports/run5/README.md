# Run 5 — separate advantage networks improved play but still lost to check-fold

[Protocol](protocol.md) · [Reproduction and model loading](reproduction.md) · [Checkpoint hashes](checkpoints.csv) · [Final results](update-128.csv)

**Keep the split learner as a research candidate.** It passed the predefined improvement test against the shared network in both fields. It failed the playing-strength floor in every seed. Do not promote it to a default or scale this recipe yet.

## What changed

[Run 4](../run4/README.md) put more preflop examples in every advantage batch. That helped the preflop comparisons on average but hurt postflop results. This time both arms used ordinary uniform sampling. We trained five fresh pairs from uniform play for 128 updates, six-handed, with stacks independently drawn from 80, 100 and 125 BB.

A used the Run 4A shared advantage learner. B started with two identical independent copies. The first learned preflop decisions. The second learned flop, turn and river decisions. Both arms fitted a single average network across all streets. All policies could still take every legal action. Each pair began with identical weights and traversal records.

## The decision

Final fitted average returns in BB/100. Higher is better. Each field is five copies of the named opponent. We rotated through all six positions on 16,384 paired deals per seed and field at 100 BB.

| Player | adv1375 | net1 |
|---|---:|---:|
| A shared average | −96.73 | −69.02 |
| B split learner's average | −80.33 | −42.50 |
| Check-fold | −24.46 | −21.61 |
| Historical strategy800 | −11.50 | +8.83 |

The final fitted average for B gained at least 10 in both fields, won four of five paired comparisons in each and exceeded twice the conditional SE in each. It still trailed check-fold by 55.88 and 20.89 BB/100 and strategy800 by 68.83 and 51.33. Neither player met the minimum, competitive or strong milestones.

| Paired B minus A | Seed 1 | Seed 2 | Seed 3 | Seed 4 | Seed 5 | Mean | Conditional SE | Seed SD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| adv1375 | −22.00 | +13.57 | +34.69 | +23.43 | +32.29 | +16.40 | 2.97 | 23.02 |
| net1 | −10.48 | +6.01 | +31.61 | +37.01 | +68.45 | +26.52 | 3.11 | 30.35 |

The same first seed regressed in both fields. Median gains were 23.43 and 31.61. Conditional SE measures deal uncertainty given these five pairs. The much larger seed SD shows how much training outcomes varied, and both fields share deals. Run 4 and Run 5 used different seeds and banks. The valid comparison here is against A trained alongside B.

## Learning curves

Mean BB/100 shown as A / B. Each intermediate checkpoint used 2,048 deals per seed and field on separate banks. Current policies use the advantage networks directly. The fitted averages alone decided the outcome.

| Update | Average vs adv1375 | Average vs net1 | Current vs adv1375 | Current vs net1 |
|---|---:|---:|---:|---:|
| [12](update-12.csv) | −193.5 / −97.9 | −130.6 / −71.0 | −162.8 / −99.1 | −97.4 / −62.1 |
| [24](update-24.csv) | −121.8 / −107.1 | −101.4 / −61.7 | −111.7 / −93.7 | −103.5 / −44.3 |
| [48](update-48.csv) | −113.2 / −90.0 | −77.5 / −51.2 | −102.7 / −58.5 | −100.8 / −49.9 |
| [80](update-80.csv) | −121.0 / −90.3 | −100.4 / −53.7 | −47.1 / −48.7 | −53.5 / −28.4 |
| [128](update-128.csv) | −96.7 / −80.3 | −69.0 / −42.5 | −88.5 / −78.0 | −56.9 / −34.5 |

The split learner's average led at every measured checkpoint in both fields. Current play was less consistent. Against adv1375 the current split policy lost 85.70 relative to A in seed four at the final checkpoint despite an average gain of 10.44 across seeds. Selecting a single promising current model would conceal that risk.

## Where strength changed

We replaced only the indicated part of strategy800 with a fitted average and held the rest fixed. Parentheses are conditional SEs. These comparisons are diagnostic. Each change in preflop play also changes the hands seen later, so the two rows cannot be added.

| Learner controls | B minus A vs adv1375 | B minus A vs net1 | B minus strategy800 vs adv1375 | B minus strategy800 vs net1 |
|---|---:|---:|---:|---:|
| Preflop only | +9.66 (2.45) | +14.41 (2.79) | −18.27 | −18.90 |
| Postflop only | −6.33 (1.76) | −3.63 (1.71) | −57.86 | −51.19 |

The preflop substitution gained in four seeds per field. The postflop substitution gained in one and two. The latter uses identical strategy800 preflop play, making the cost of the later decisions especially visible. Incompatible hybrid policies may contribute. This experiment cannot isolate how much comes from the postflop advantage network versus the shared average fit.

B's fitted average entered fewer hands voluntarily (35.5% vs 47.9% against adv1375 and 32.2% vs 47.0% against net1). Its first-action minimum raises still contributed −31.43 and −10.53 BB/100 relative to check-fold, compared with A's −31.36 and −21.62. Different hands receive those actions, so these figures do not price a sizing change.

## Cost and verification

| Across five seeds | A | B |
|---|---:|---:|
| Advantage parameters per player | 478,854 | 957,708 |
| Nodes | 640,335,380 | 640,364,106 |
| Advantage draws | 167,772,160 | 167,772,160 |
| Preflop share | 8.91% | 6.44% |
| Advantage optimizer steps | 163,840 | 327,680 |
| Training seconds | 2,426 | 2,535 |

B added 4.5% training time on the M4. Each model sees only its portion of the batch and only one runs at a given decision. B's smaller preflop share emerged in all five pairs despite uniform sampling in both arms. Equal traversal and draw budgets leave differences in capacity, gradient normalization, optimizer work and self-generated data. [Training totals](training.csv).

The arena took 639 seconds for 12,779,520 focal seat outcomes. The six native traversal tests, independent optimizer checks and paired smoke repeats passed. Independent calculations verified all 50 final seed comparisons and ten pooled estimates. Reloading the first pair reproduced all 1,966,080 final seat outcomes byte for byte. All 3,357 primary files passed the [manifest check](../../../RESULTS_INDEX.md).

## Next training decision

Keep B as the experimental comparison for a postflop change. One economical candidate is to train separate preflop and postflop **average** networks using the same final strategy reservoirs and aggregate row budget. Compare those exports to the existing shared average on fresh complete hands before paying for another self-play campaign. This isolates an improvement we can make without generating more training records. Even the current split player trails check-fold, so average fitting alone may not close the gap.
