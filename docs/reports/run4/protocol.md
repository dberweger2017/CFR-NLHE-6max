# Run 4 — does a preflop quota improve the trained player?

Test a change to the advantage fit suggested by #494 and #510. Deliver ten playable training runs, including their fitted averages. No release changes. Decisions below are fixed before training.

## Matched training

- Five new seed pairs, 20261213512001 through 20261213512005. Start from the same uniform policies and seeded hidden weights within a pair. Follow the [M4 pilot](../six-max-review/pilot/protocol.md) using only its six-seat band distribution (independent 80/100/125 BB stacks). Keep K50, the legal menu, information, traversal bounds (3 per street, 8 total), exploration, target math and immediate self-play unchanged.
- Per run, 128 updates of 1,000,000 nodes plus whole-traversal overshoot. Two uniform reservoirs of one million rows each. Each update continues the 612–512–256–128–6 ReLU advantage learner for 256 steps. A samples 1,024 rows uniformly with replacement. B samples exactly 256 preflop and 768 postflop rows uniformly with replacement within strata, preserving iteration weights. No inverse-probability correction. This deliberately changes the relative weight of preflop errors. No filtering by action or reward.
- Keep the pilot's CPU float32, fresh AdamW (0.001, weight decay 0.0001, cosine decay), masked objectives and seeding. Both arms fit a fresh same-width strategy network for 768 steps with ordinary 1,024-row draws at updates 12, 24, 48, 80 and 128. Strategy targets come from policies before the update. Export every current learner and all ten final averages. No run selection, tuning or extra updates.

## Evaluation and decision

At each checkpoint play complete six-seat hands at 100 BB against five copies of adv1375 and separately five net1. Rotate all six seats. Use the same decks, buttons and seat streams for both arms, current and average, check-fold and strategy800-s4000. Pilot streams with seed + 100000000 + 1000 × update. Per training seed use 2,048 new blocks per field at intermediate checkpoints and 16,384 at the final checkpoint. Track entry, raising, first-action minimum raises and their selected whole-hand contribution relative to check-fold. At 128 also substitute each average into strategy800 preflop only and postflop only. Diagnostics cannot promote a checkpoint.

Primary comparison is **B minus A at update 128, fitted averages only**, BB/100. Average positions within each deal before differencing and computing block errors. Weight all five histories equally. Report conditional SE (norm of paired errors divided by five), seed SD and individual effects. The two fields share deals.

- Advance the sampling change only with at least +10 BB/100 in each field, at least four of five positive paired histories per field and both means above twice conditional SE.
- Report distinct playing milestones for each arm on equal-seed means in both fields. Minimum viability requires beating check-fold. Competitive means at most 10 BB/100 behind strategy800. Strong means beating strategy800 in at least four histories per field and clearing twice conditional SE in each field.
- If the quota improves and beats passive, recommend longer confirmation. If both improve similarly, retain ordinary sampling. Investigate separate street models if preflop improves at a postflop cost. If both remain substantially below passive, prioritize architecture or target estimation. No automatic scale-up or deployment.

## Resources and verification

M4 CPU only, up to six native workers or four Torch threads. No paid compute or deadline. Fixed budget of 1.28 billion training nodes plus overshoot and the evaluation above. Keep working output below 30 GB and free disk above 40 GiB. Verify the sampler, baseline parity, first shared traversal stream, deterministic smoke repeats, model hashes, legal outputs, numerical stability, seat counts and conservation. Independently recompute the primary paired estimates and errors. Stop on correctness, information or resource failures and keep failed attempts. Preserve models and raw evidence on the M4 outside Git.
