# Deep CFR run 4: does a full-length six-seat run beat check-fold?

Status: **draft for owner approval.** This protocol is fixed before any training iteration. Any change after launch is reported as a deviation.

## Question

Can six-player Deep CFR, trained for a full run on six-seat deals near 100 BB, play better than folding at a six-handed 100 BB table?

## Why this run

- **Every study since #494 rests on 24-update histories.** The [#494 pilot](../six-max-review/pilot/protocol.md) trained nine runs in 937 seconds on the M4. Each was 24 updates from uniform play, with about 1M nodes per update and 256 advantage steps per update. #498, #500, #502, #504, #506 and #508 diagnosed those histories. All trail check-fold by 32–40 BB/100 against adv1375.
- **Run 1 needed hundreds of iterations.** [Run 1](../neural-deep-cfr-scratch/results.md) ran 1,375 iterations of 20,000 traversals and 1,000 advantage steps each. Its strategy800 checkpoint is the only network in #494 near or above check-fold (−9.9 and +12.3 BB/100). Deep CFR's current policy is expected to be noisy early; the averaged policy is what converges. The 24-update histories can't tell us where a full run ends up.
- **#494's one robust positive is the root sampler.** Six-seat deals at 80/100/125 BB kept 97% of the deep six-seat advantage rows per node that fixed 100 BB gives, 7.8 times the original sampler's. In the 24-update pilot, band beat original in both fields and all seeds, and beat fixed in both fields.
- **This settles a recurring question.** The project has moved to and from Deep CFR several times because each run ended "promising, with caveats". This run has one primary contrast and a fixed decision.

## What changes from run 1

One change: **the root sampler.** Run 1 drew 3–6 players and a wide stack grid. Here every traversal starts a six-seat hand with each stack drawn independently from 80, 100 and 125 BB, using the [band rule from #494](../six-max-review/review.rs) (`fn start`, arm `band`). This is one change to which deals train the network, matched to the evaluation table. Seat count and stack range move together because that is the sampler #494 tested.

Everything else is run 1's recipe ([protocol](../../neural-deep-cfr-scratch.md), [run.sh](../neural-deep-cfr-scratch/run.sh)):

| Setting | Value |
|---|---|
| Start | Uniform play over legal labels at iteration 1 |
| Traversals per iteration | 20,000 |
| Exploration bound | 3 traverser decisions per street, 8 per path |
| Advantage network | 612→512→256→128→6 (0.5M parameters), continuing from the previous iteration, 1,000 steps, batch 8,192, AdamW lr 1e-3 cosine, fp16 on the GPU |
| Strategy network | 612→1024→1024→512→6, fresh initialization for every fit |
| Reservoirs | 30M rows per kind, linear iteration weighting |
| Encoding and menu | 612 features, six-label menu, K50 tables from v0.5.3 |
| Code | `main` at launch, which includes #484's byte-identical speedups |
| Training seed | `20261214040001` |

Not changed, deliberately: network size (run 3 showed 2M fits better and plays worse), fit length, continuation of advantage weights and reservoir rules. #502–#506 point at fitting and replay noise. Changing those alongside the sampler would make the result unreadable. A stabilizer is the next run if this one passes.

## Code change before launch

The production trainer gets a root-sampler option, `--roots band`, that reproduces #494's `band` arm exactly. The default stays run 1's sampler. Tests:

- **Default unchanged:** with no option, traversals are byte-identical to `main` on 3,000 uniform traversals.
- **Parity with #494:** the first 32 band starts of an iteration match the private #494 build's stacks, seats and records byte for byte.
- **Thread independence:** 16 and 7 threads give identical records on bounded uniform traversals, as in run 1's qualification.

Checked before launch on the M1 (December 13): the band tests pass; 3,000 bounded wide traversals with `adv1375` give byte-identical sample files from `main` and from this branch (`477c8c7a…`); `--roots band` with players other than 6 is refused. The qualification on the rented machine also reproduces run 1's iteration-1 records (`16090fbb…`).

## Length

- **Target:** 1,375 iterations, run 1's final count. This gives an equal-iteration comparison with run 1.
- **Wall cap:** 48 hours from iteration 1. If the cap arrives first, the last completed iteration is final, chosen by time, not score.
- **Expected time:** band traversals are much larger than run 1's mix. Measured before launch on 3,000 bounded traversals with run 1's `adv1375` (a late strategy): 752 nodes per traversal against run 1's 187–240, and 480 records per traversal, about 6.2 GB of samples per 20,000-traversal iteration against run 1's 2.3 GB. On the 8-core Apple M1 those 3,000 traversals took 5.1 s, so an iteration's traversal is about 35 s there. With `add` and the fit, expect roughly 50–90 s per iteration on a 16-core machine, so 20–35 hours for 1,375 iterations. The qualification bench measures the actual rate before launch, and the cap does not change after it.

## Evaluation

All evaluation uses [#494's native six-seat 100 BB arena](../six-max-review/pilot/arena494.rs) and scoring, so results compare directly with #494–#508.

- **Fields:** five copies of run 1's `adv1375` and five of imitation `net1`.
- **References scored on the same deals:** check-fold, and run 1's `strategy800-s4000`.
- **Seating:** the focal policy rotates through all six seats on each deck and button with identical seat streams. The six seats of a deal are averaged to one block.
- **Roots:** fresh, derived from `20261214500000`. None overlap #494–#508's evaluation seeds.

### Monitoring (diagnostic only)

At iterations 25, 50, 100, 200, 400, 800 and 1,200: a fresh 4,000-step strategy fit, 512 blocks per field. These show the learning curve. No checkpoint is selected from them and they don't stop the run.

At the same checkpoints, also report the opening spread: total variation between consecutive checkpoints' first-to-act policies over all 1,326 starting hands at 100 BB. It uses #504's measure, to show whether the early opening instability shrinks over a full run. Descriptive only.

### Final

A fresh 20,000-step strategy fit at the final iteration, then **12,288 blocks per field.** That matches #494's total per field across its three seeds.

## Decision rule

**Primary contrast:** final strategy network minus check-fold, realized BB/100, paired on the same blocks, in each field.

- **Pass:** the contrast is positive in **both** fields and each lower bound of a Bonferroni-adjusted 95% interval (two fields, so 97.5% each) is above zero.
  - Then Deep CFR stays the six-player track. The next run is the same recipe on two more seeds for confirmation, followed by one fitting stabilizer chosen from #502–#506.
- **Fail:** either field's lower bound is at or below zero.
  - Then six-player Deep CFR is parked. Six-player work moves to the table blueprint with the neural fallback. Neural networks keep only the fallback role and, later, value estimates for search.

**Secondary, reported but not decisive:**

- Final minus run 1's `strategy800-s4000` in each field: did training on the target table help?
- Final minus run 1's `strategy1375-s20000` (pin `b3f67d45…`), at equal iterations and equal fit length.
- The monitoring curve and opening spread.
- VPIP, raise frequency and losses after minimum raises, as #508 reports them.

One seed, so a pass is a direction, not a strength claim. No release, default or live-play change follows from this run alone.

## Pinned inputs

| Input | SHA-256 | Source |
|---|---|---|
| `adv1375.npnet` | `d57c79d81cf5656ce5a7c45912e2047817cb1dd715b8c50666accd90df87d9db` | [Run 1](../neural-deep-cfr-scratch/networks.sha256) |
| `strategy800-s4000.npnet` | `2012022d2c170932b61a7ae7bdfe12de867ebea9c131ce4d7c577be0f0135835` | Run 1 |
| `strategy1375-s20000.npnet` | `b3f67d45e6fcb468fbab4a4a3248fbd02c404beacd4d8f948d165dbe3fc4c606` | Run 1 |
| `net1.npnet` | `5e276263f7bbd3700a2ce652cbf6d1558072fb839628c7ea9b67ba2af442a1b5` | [Imitation](../neural-policy-fallback/networks.json) |
| `{flop,turn,river}-k50.bin` | As pinned by the loader | [v0.5.3 release](https://github.com/dberweger2017/CFR-NLHE-6max/releases/tag/v0.5.3) |

The networks are on the M4 and in the project's Drive archive. They are copied to the rented machine and checked by SHA-256 before qualification.

## Machine

bb128 now has 32 GB of RAM and the M4 has 16 GB. Run 1's reservoirs took 37 GB, so this run uses a rented machine.

| | Requirement | Reason |
|---|---|---|
| RAM | 64 GB or more, allocated to the instance | Reservoirs of about 37 GB plus traversal and fit |
| CPU | 16 or more allocated cores of a recent, high-clock chip | Traversal is about 70% of an iteration |
| GPU | Any CUDA card with 8 GB or more | Fits only, about 30% of an iteration |
| Disk | 200 GB or more of NVMe | Reservoir snapshots, checkpoints, evaluation output |
| Type | On-demand, verified host, reliability 99% or higher | An interrupted instance loses up to 100 iterations |

The machine differs from bb128, so outputs are not byte-identical to run 1's. Qualification records the CPU, GPU, driver and library versions.

**Costs and shutdown:**
- The owner creates the instance and holds the API key.
- A watchdog on the instance destroys it 72 hours after setup, whatever the state. Before that, it destroys it 15 minutes after the last run, build or evaluation process ends, once the evidence has been copied off and verified. Without that copy receipt it waits up to 12 hours idle, so a missed copy-off costs hours, not the evidence.

## Schedule

1. **Setup:** build `main` with `target-cpu=native`, fetch and verify all pinned inputs.
2. **Qualification:** native tests with K50, the new root-sampler tests, Python tests, GPU check, thread independence and a 30-second traversal bench.
3. **Smoke:** three toy iterations from uniform play, a strategy fit and a smoke evaluation.
4. **Training:** iteration 1 to the target or the wall cap, with monitoring as above. Reservoir snapshots every 100 iterations, written beside the previous copy, checked, then renamed.
5. **Final fit and evaluation.**
6. **Copy-off, verify, destroy.**

## Stops

- **Plumbing:** below 4 GB of available memory or 20 GB of free disk, a GPU above 87 °C, a traversal over the 50M-node limit, nonfinite losses or targets, illegal play, or chip conservation failures in the arena.
- **No retries or retuning on a research failure.** A weak result is reported as is.
- **Plumbing failures** (instance lost, disk full, copy failed) go in the PR as plumbing, never as a research result. A lost instance resumes from the latest snapshot on a new instance, reported as a deviation.

## Where the results go

- **In the PR:** this protocol, the report, per-iteration history, stage log, resource log, qualification receipts, evaluation summaries and every network's SHA-256, under `docs/reports/deep-cfr-run4/`.
- **Off the instance before destruction:** the full evidence tree (all networks, the final reservoir snapshot, evaluation traces, receipts) is pulled to the owner's Mac with `rsync` and checked by SHA-256 manifest before the receipt is written, then uploaded to the project's Drive archive. Models and reservoirs stay off Git.
