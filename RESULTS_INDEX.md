## PR514 — Run 5 separate advantage networks

[Results](docs/reports/run5/README.md) · [Protocol](docs/reports/run5/protocol.md) · [Reproduction](docs/reports/run5/reproduction.md) · [Export hashes](docs/reports/run5/checkpoints.csv).
Based on main `2e82c804`. Retain M4 `~/six-max-pr514/`, #494's K50
tables and the three frozen networks listed in the reproduction guide.
The SHA256 of `~/six-max-pr514/complete.sha256` is
`0d741fb57c0fa4692e7a110ed359de6d70ad6197ab9f3a0940294bf8d4943faf`.
Verify in place with `cd ~/six-max-pr514 && shasum -a 256 -c complete.sha256`.
The 3,357 files cover ten training trees in `train/<seed>/<A|B>/` including
1,985 network exports, final reservoirs and update receipts, 25 seat files
in `arena/` and seven tables in `summary/`. Use `avg-128.npnet` for the
final average. B's current policy requires both `adv-128.npnet` and
`post-128.npnet`. Source, private builds, logs and smoke tests remain
alongside. No Drive archive yet. No released defaults changed.

## PR512 — Run 4 preflop-aware advantage training

[Results](docs/reports/run4/README.md) · [Protocol](docs/reports/run4/protocol.md) · [Reproduction](docs/reports/run4/reproduction.md) · [Export hashes](docs/reports/run4/checkpoints.csv).
Based on main `2cbe2caa`. Retain M4 `~/six-max-pr512/`, #494's K50
tables and the three frozen networks listed in the reproduction guide.
The SHA256 of `~/six-max-pr512/complete.sha256` is
`8d6875151795536cd54f9edfb42cd7c05b8f78d390815c6f6c90b97ad98e443a`.
Verify in place with `cd ~/six-max-pr512 && shasum -a 256 -c complete.sha256`.
The 2,712 files cover ten training trees in `train/<seed>/<A|B>/` including
1,340 network exports, final reservoirs and update receipts, 25 seat files
in `arena/` and seven tables in `summary/`. Final fitted players are
`avg-128.npnet` in each tree. Source, private build, logs and smoke tests
remain alongside. No Drive archive yet. No released defaults changed.

## PR510 — minimum-raise counterfactuals

[Study](docs/reports/minimum-raise/README.md) · [Protocol](docs/reports/minimum-raise/protocol.md) · [Reproduction](docs/reports/minimum-raise/reproduction.md).
Based on main `9c8ef6b3`. Retain M4 `~/six-max-pr510/`, the #494 pilot and
K50 tables, #504 evidence and frozen adv1375, net1 and strategy800-s4000.
The SHA256 of `~/six-max-pr510/complete.sha256` is
`be3b12368fa8058015b4760022380a1994f5f63ff60e8071b961c229e2332f6f`.
Use `cd ~/six-max-pr510 && shasum -a 256 -c complete.sha256` to verify the
three history CSVs in `arena/` and three tables under `summary/`. Source,
private builds, logs and first-history repeat remain alongside. No new
models or Drive archive.

## PR508 — first decisions facing an opening raise

[Study](docs/reports/facing-open/README.md) · [Protocol](docs/reports/facing-open/protocol.md) · [Reproduction](docs/reports/facing-open/reproduction.md).
Based on main `87ff5e08`. Retain M4 `~/six-max-pr508/`, #504's indexed
evidence, the #494 K50 tables and the frozen adv1375 and net1 opponents.
The SHA256 of `~/six-max-pr508/final.sha256` is
`03fc54e3a3e68e9d2ee7028203809eeced7e3aa4593b67bf6b48878b6ad1d8da`.
Run `cd ~/six-max-pr508 && shasum -a 256 -c final.sha256` to verify three
per-deal CSVs under `arena/` and four final tables under `pooled/summary/`.
The original three tables under `summary/` match their final copies.
The initial manifest, source, builds, logs and first-history repeat remain
alongside. No new models or Drive archive.

## PR506 — delayed self-play updates

[Study](docs/reports/delayed-self-play/README.md) · [Protocol](docs/reports/delayed-self-play/protocol.md) · [Reproduction](docs/reports/delayed-self-play/reproduction.md).
Based on main `0068fd3f`. Retain M4 `~/six-max-pr506/`, all five predecessor
studies through #504, K50 tables and frozen opponents. Primary manifest
`~/six-max-pr506/complete.sha256` has SHA256
`819b47fea6e1c47adcf13f37a7ee60cadddb170f7b2b103cc78d471e3eb302e0`.
Verify in place with `cd ~/six-max-pr506 && shasum -a 256 -c complete.sha256`.
It covers 139 files including 63 model exports, replay slots, receipts and
panels in `data/`, seat outcomes in `arena/` and four tables in `summary/`.
Streams are regenerated from pinned inputs. Source, private builds, logs
and first-seed repeat remain alongside. No Drive archive yet.

## PR504 — matched multi-update forks

[Study](docs/reports/multi-update-forks/README.md) · [Protocol](docs/reports/multi-update-forks/protocol.md) · [Reproduction](docs/reports/multi-update-forks/reproduction.md).
Based on main `a07db2fb`. Retain M4 `~/six-max-pr504/`, the complete study
inputs from #494, #498, #500 and #502 below, K50 assets and frozen opponents.
Primary manifest `~/six-max-pr504/complete.sha256` has SHA256
`9473f9eb0c7d311e98afc464125f18c43d25bdb9185f1444c5af984c0fd14761`.
Verify in place with `cd ~/six-max-pr504 && shasum -a 256 -c complete.sha256`.
It covers 898 files including 414 model exports, slot IDs, weights, receipts
and panels under `data/`, seat outcomes in `arena/` and four tables under
`summary/`. Traversal streams are transient and reproducible. Source, private
build, logs and clean repeat remain alongside these files. No Drive archive yet.

## PR502 — isolated replay and batch-order sensitivity

[Report](docs/reports/replay-sensitivity/README.md) · [Protocol](docs/reports/replay-sensitivity/protocol.md) · [Reproduction](docs/reports/replay-sensitivity/reproduction.md).
Based on main `958906eb`. Retain M4 `~/six-max-pr502/` plus the complete #494
pilot, #498 and #500 inputs below and #494 K50 assets. Primary manifest
`~/six-max-pr502/main/complete.sha256` has SHA256
`677e6959f9b4cf30b25b529342911905c58c03a39249a6ee7c72b51c4cce2d12`.
Verify in place with `cd ~/six-max-pr502/main && shasum -a 256 -c complete.sha256`.
It covers 490 files under `main/data/` and `main/summary/`, including model
exports, panels, receipts, final slot IDs and weights, and aggregate tables.
Raw traversal streams were transient and are reproducible from the pilot.
Keep the first interrupted attempt under `~/six-max-pr502/data/`, clean repeat,
source, build and logs alongside the primary results. No Drive archive yet.

## PR500 — opening advantage predictions against paired returns

[Results](docs/reports/advantage-values/README.md) · [Protocol](docs/reports/advantage-values/protocol.md) · [Reproduction](docs/reports/advantage-values/reproduction.md).
Based on main `00746eba`. Keep M4 `~/six-max-pr500/`, both complete input
sets for #494 and #498 below and the same frozen networks and K50 tables.
No new training. The primary M4 manifest `~/six-max-pr500/complete.sha256`
has SHA256 `ad327b156f2e64afd06aa56c02ba0238b79acb441b183f3542dbe7e5d3094e53`.
Verify in place with `cd ~/six-max-pr500 && shasum -a 256 -c complete.sha256`.
It covers five binary payout files under `returns/` (two smoke runs and three
seeds) and five CSVs in `summary/`. Logs, source, private build and independent
rerun stay alongside these files. No Drive archive yet.

## PR498 — six-seat historical mixtures and opening actions

[Study](docs/reports/policy-mixtures/README.md) · [Protocol](docs/reports/policy-mixtures/protocol.md) · [Reproduction](docs/reports/policy-mixtures/reproduction.md).
Based on main `21d354b8`. Retain M4 `~/six-max-pr498/` and the complete
PR494 pilot below, including all nine histories. Also depends on the same
historical opponents under `~/deep-cfr-2m-timing-20261110/nets/` and
`~/six-max-pr494/models/` K50 tables. No new training.

Primary M4 manifest `~/six-max-pr498/complete.sha256` has SHA256
`81bb22cbde0d935738fce549fe0c24a7731f362c7cf8cfb618683c5074ad42b6`.
Verify in place with `cd ~/six-max-pr498 && shasum -a 256 -c complete.sha256`.
It covers 22 files in `data/<seed>/`, `data/summary/` and `probe/<seed>/`
including the empty games files for the opening-only audit. The build,
working sources, logs, smoke tests and repeated run stay alongside these
primary files. No Drive archive yet.

## PR494 — six-player retrospective and M4 sampler diagnostics

[Review](docs/reports/six-max-review/README.md) · [Evidence](docs/reports/six-max-review/m4.md) · [Inputs and reproduction](docs/reports/six-max-review/reproduction.md).
Based on main `3395c7b8`. PR494 uses historical net1, run 1 and #490 inputs
in place and three pinned v0.5.3 K50 release assets. No new deployable model.
Primary outputs are on M4 at `~/six-max-pr494/results/p1/`. The 36-file
manifest `~/six-max-pr494/results/p1.sha256` has SHA256
`abb4e4678ed4d509de2288a86ca1384f0a4de4a84e5c6efdc6760b91de4960ee`.
Check in place with `cd ~/six-max-pr494/results/p1 && shasum -a 256 -c ../p1.sha256`.
Retain the complete `~/six-max-pr494/` working root while the PR is open.
The manifest covers primary data, excluding the native build subtree.
Logs, replays and working sources remain beside it. Aggregate reports include
the input digests. No PR494 Drive archive or upload acceptance claimed.

[H, multi-iteration pilot](docs/reports/six-max-review/pilot/results.md)
uses the same network and K50 inputs. M4 `~/six-max-pr494/pilot/` holds
`train/` (checkpoints, receipts and final reservoirs), `arena/` (seat records
and final replays) and `report/` (six aggregate CSVs). The 552-file manifest
`complete.sha256` has SHA256
`53d365fbbec3da35d8e3cadca7b121198f8ba2e63f22392f409cf233d129e1dc`.
Verify in place with `cd ~/six-max-pr494/pilot && shasum -a 256 -c complete.sha256`.
Keep the source, logs, private build and smoke checks alongside these primary
files. [Reproduction](docs/reports/six-max-review/pilot/reproduction.md)
describes the run. No Drive archive yet.

## PR485 — learned CFR action-baseline qualification on M4

[Protocol](docs/deep-cfr-variance-qualification.md),
[results](docs/reports/deep-cfr-variance-qualification/results.md),
[all root/panel aggregates](docs/reports/deep-cfr-variance-qualification/results.json),
[complete measured-file manifest](docs/reports/deep-cfr-variance-qualification/verification/files.sha256.json),
[source/input/binary pins](docs/reports/deep-cfr-variance-qualification/verification/config.json).
Source `89b6f308075bc7a27316dae76d5ecbd3435e0111`; one frozen run-1 advantage
network, one 43,334-parameter training-only critic and two fixed estimator batches.
The corrected estimates pass mathematical/implementation checks, but the recipe
is rejected: pooled cost-adjusted ratio 2.358 [1.527, 3.574], with flop regression.
No training or playing-strength claim, bb128 allocation, adoption or extension.

Ordinary unarchived evidence remains on M4 at
`/Users/dberweger/deep-cfr-variance-20261110/`, with measured files under `run/`.
The auxiliary critic is `run/fit/critic.json`, SHA256
`29b85ac50b075d7de40dcd8487732c6960f3958803d847e9269b93161e266335`;
it cannot be loaded as a playing policy. Training rows `run/data/train.bin`:
`7921543cdc6bc1fad6c992561f2897f998b1ca0448903551404a022895dfdd3b`.
Repeated estimates `run/evaluation/estimates.jsonl`:
`237be5fb818849e219a313e3b4b135d81c2b0283f36ac2b0b3e434aa683ee99d`.
All 44 measured files have stable size/mtime during manifest hashing. Source,
executable and operator/queue receipts are retained alongside the measured tree.
No packaging, removal, Drive URL/ID or archive acceptance exists yet; cleaner
archival is separate. Retrieve into a fresh ignored directory, for example
`rsync -a m4:/Users/dberweger/deep-cfr-variance-20261110/run/ results/pr485/`,
then verify each relative path's SHA256/size against the linked manifest before use.
The M1 worktree also retains the ignored `results/pr485-reproduction/` readout
copy; its repeated-estimate hash equals the M4 original. The compact
[offline reproduction receipt](docs/reports/deep-cfr-variance-qualification/verification/reproduction.json)
records agreement without new samples or timing.

## PR474 — matched-teacher six-player 100 BB imitation

[Protocol](docs/neural-six-imitation.md),
[results](docs/reports/neural-six-imitation/results.md),
[decision](docs/reports/neural-six-imitation/decision.json),
[input pins](docs/reports/neural-six-imitation/input-members.json),
[network pins](docs/reports/neural-six-imitation/networks.json),
[retrieval/billing receipt](docs/reports/neural-six-imitation/retrieval.json).
Scientific source `3316037990e6edbe282e67664ee9d22a8135f0a2`; unchanged three-seed
imitation recipe, sole teacher `six`, 2.4M train /120k held-out hands. Gate D
does not pass: deciding -6.36 [-11.99,-0.72] BB/100, replications +4.41/+3.83,
no harm flags. 193 native/19 host/17 pod Python tests; all three network parity
checks pass; 72 main receipts have no fallback violations and 884,736 bank-0
hands independently replay. No live route/default change or scientific retry.

Complete generated evidence is locally retrieved and SHA256/zstd/tar verified:
M1 task worktree `results/neural-six-imitation/pr474-evidence.tar.zst`,
2,662,575,176 bytes, SHA256
`a00a2307b035f1e1b32bf68ce65c2448107e1e535f2f898852e21cf8e59bda5f`.
Tar root `experiment/`: datasets `data/`, weights `models/seed*/weights.pt`,
networks `networks/net*.npnet`, traces/receipts/results `main/run*/out/`,
provenance `provenance/`, exact native executables `tool-binaries/`.
The rebuildable array cache is excluded; all fourteen original sample datasets
are retained. Teacher inputs remain in their existing bb128 roots and pinned
local copies. The pod was stopped after retrieval; compute/storage show
Not running and total $0/hr. Estimated rental cost $0.63, not a final invoice.

Long-term archive is complete: [compact receipt](docs/reports/neural-six-imitation/archival.json),
[Drive ZIP](https://drive.google.com/file/d/1qk3WYkE4VmJ6ajrP36Pg4rs80eSqyLrS/view).
Drive path `gdrive:PR-474-neural-six-imitation/evidence.zip`, ID
`1qk3WYkE4VmJ6ajrP36Pg4rs80eSqyLrS`, MD5 `1a400492de5d37da624a6d4a5cec187e`.
ZIP: 6,538,600,123 bytes, SHA256
`0c054eaec84f3cd6181f6787745d1a99fc692b7c85f9216c4b7dfdf8ad6b3077`.
Embedded `ARCHIVE-MANIFEST.json` SHA256
`34156df0b0d89fda7bd729d5d4d9b3be1ef12020dca5d4f76135353a9a9e20fd`.
All 839 members pass local CRC/SHA256 manifest readback; deployed uploader
accepts remote size/MD5 and covers all 840 cache files. Exact receipt path/size/mtime
coverage was checked. No remote SHA256/member audit is claimed.
Restore fast from `/research/PR-474-neural-six-imitation/experiment/` on bb128,
or `rclone copy 'gdrive:PR-474-neural-six-imitation/' '/research/PR-474-neural-six-imitation/'`,
verify indexed ZIP/manifest hashes, extract into a fresh directory and check
linked model/input SHA256 pins. KEEP protects this cache; all Mac originals,
inputs and backups remain retained. No science retry, eviction or other job changes.

## PR457 — target-policy exploration preparation and cost qualification

[Protocol](docs/nplayer-passive-learning-qualification.md),
[preparation](docs/reports/nplayer-passive-learning-qualification/preparation.md),
[cost/proof readback](docs/reports/nplayer-passive-learning-qualification/cost-qualification.json),
[remaining-main quote](docs/reports/nplayer-passive-learning-qualification/main-quote.json),
[ex-ante reach scenarios](docs/reports/nplayer-passive-learning-qualification/ex-ante-reach.json).
Source d977d9f3, manifest865febf7… /918files, native2968a771…; immutable complete
pins are in the linked readback.173librarytests/all-examplebuild/8native/8guard/
7controllerfixtures pass; named independent source/math/information review clears
the fixed cost calibration. It runs once,7.92s guarded wall/1.42GiBsampledpeak,
all nominal thermals and unchanged sampled swap. Main has NOT started; no player
effect is reported. Proposed15-minute M4 allocation follows2m26s/8m20s remaining
quote;5+1GiBRAM/4+4GiBdisk scenario requires fresh admission and explicit acceptance.
No mature model load/export, arena/liveplay, defaults, extension or merge.
M4 `/Users/dberweger/Local/nplayer-passive-learning-20261028/` retains source-v1/v2,
source/archive/executable/review/config pins,target-fixtures-v1/v2 and calibration-v1;
source-v2 alone performed cost calibration, ordinary files preserved. Both locks
free afterward. No bb128 staging/ZIP/Drive acceptance or deletion; cleaner archive
pending. Current restoration uses retained M4 paths plus source commit and pins.

## PR444 — bucketed variable-stack key qualification and fixed M4 pilot

[Protocol](docs/nplayer-stack-buckets.md),
[complete report](docs/reports/nplayer-stack-buckets/results.md),
[agent handoff](docs/reports/nplayer-stack-buckets/AGENT_HANDOFF.md),
[all support cells](docs/reports/nplayer-stack-buckets/panel-cells.csv),
[learning](docs/reports/nplayer-stack-buckets/learning-cells.csv),
[costs](docs/reports/nplayer-stack-buckets/costs.json),
[source/model/trace pins](docs/reports/nplayer-stack-buckets/provenance.json).
Source8425ecbd, one same-seed 5M/25M/100M candidate, two workers, 10M threshold.
All seven main stages pass, all rows audit, 243 initial +243 repeated hands
independently replay with identical traces. 141.82s main wall, 2.82 GiB sampled
peak; original positive support unchanged and held-out +29/3,091 at 100M. No
observed fixed-panel reference-key merges; adverse cells and sparse rivers remain.
No strength/adoption/automatic continuation. M4 ordinary tree
`/Users/dberweger/Local/nplayer-stack-buckets-20261026` retains source-v1 unused
preparation, source-v2/qualification-v1 compile failure before training,
source-v3/qualification-v2 passed proofs, main-v1 complete and published-readout-v1
raw inputs/helpers/reports. Reference PR441 inputs unchanged; research locks free.
No bb128 transfer, archive ZIP or Drive acceptance: cleaner archival pending,
originals/models/traces/watch records retained; restoration currently uses these
retained M4 paths and indexed SHA256s, no claimed cloud fallback yet.

## PR344 integration closeout — compact history encodings remain opt-in

[Integration/review report](docs/reports/nplayer-compact-keys/integration-20261026.md),
[historical pilot](docs/reports/nplayer-compact-keys/pilot.md).
Current history/live-order dispatch, binary loaders, training options and arena
caches retained. Fixed-byte key and history checkpoint/export pins, compact
schema self-test bindings, sparse/empty-file support and 1/2/4-thread/resume
logical-row checks address the external review. Old unbound compact prototypes
fail closed; original files/readers are retained without migration. No default
change, live-order speed claim or new mature benchmark; the original larger
comparison remains refused. New integration validation is recorded in the PR.

## PR436 — M4 model-backed second-to-act river engineering completes

[Protocol](docs/river-model-panel-m4.md), [analysis](docs/reports/river-model-panel-m4/results.md),
[agent handoff](docs/reports/river-model-panel-m4/AGENT_HANDOFF.md),
[all48 roots](docs/reports/river-model-panel-m4/roots.csv),
[original readout](docs/reports/river-model-panel-m4/results.json),
[verified accounting](docs/reports/river-model-panel-m4/verified-readback.json).
One25M-node/1M-threshold history fixture;34/36 second-to-act profiles install,
two zero-reach blueprint fallbacks retained. All46 installed profiles meet the
fixed capped-game target; all48 roots reproduce, all12 first-actor profiles match
pre429 bitwise.145 native/6 example/23 Python checks pass. Exactly144 root begins;
one preserved malformed preflight follow-up/release remains incomplete, fixed
repeat and full main have no exception. Installed median278.5ms/p951008.2ms/max
1349.9ms, sampled peak1.446GiB, nominal thermals. All setup failures retained;
accounted active309.98s, elapsed dispatch-to-completion24m07s including repair
gaps, publication excluded. Normal/study locks free;2.486GiB owned M4 originals
retained, cleaner archive pending. No bb128, new arena hands, mature speed,
strength/adoption/default or automatic follow-up claim.

## PR433 — M4 river fixtures pass; learned-model panel unrun

[Report](docs/reports/river-second-to-act-m4/results.md),
[verified costs and proof](docs/reports/river-second-to-act-m4/results.json),
[all48 roots](docs/reports/river-second-to-act-m4/panel.csv),
[historical admission receipts](docs/reports/river-second-to-act-m4/admission.json),
[fixed protocol](docs/river-second-to-act-m4-qualification.md).
141 native library +2 generator +12 Python tests pass on M4,48-root manifest
reproduces byte for byte. Source `86504259bfde570ed663e2841520250032ac4b53`,
66.98s guarded wall,186.46s child CPU,0.892GiB sampled family peak, nominal thermal
state and1MiB max swap. Prior admission refusals and prospective evidence-based
fixture forecast amendment retained. All12 cataloged policies have4–6players;
model panel, pre429 parity and learned-policy latency remain unrun. All5,990
source files rehashed; locks released. Ordinary M4 evidence retained; no bb128
work, scientific continuation or archive/upload claim.

## PR425 — warmed estimator qualification complete; no mature continuation

[Results](docs/reports/nplayer-warm-estimator-qualification/results.md),
[compact proofs/costs](docs/reports/nplayer-warm-estimator-qualification/results.json),
[independent estimator review](docs/reports/nplayer-warm-estimator-qualification/independent-review.json),
[all missing coefficients](docs/reports/nplayer-warm-estimator-qualification/missing-coefficients.csv),
[watch groups](docs/reports/nplayer-warm-estimator-qualification/watch-keys.csv).
October25 00:01:57–00:20:06UTC,18m09.21s; all3mainstagesRC0. Both1,024root
modes reproduce byte for byte, no omissions or scientific retries. Passive
admits105,635 shadow rows,87,393 zero-update at end; ordinary90,089/59.
No admitted targeted turn/river row or watched potential row meets the fixed
replicated-learning proxy.434/436saved missing prefixes have zero target reach;
never-hit keys and hidden-state limitations preserved. No training/new hands.

Execution source `cc28e45d0d842ec68721d14b9224ce232bcad0dc`,703source pins;
binary `0286d5ec5ceb7466c68e001cc03cfa3aa19600eb35eb42cc8001cd313e902d23`,
config `094dce6bf86409bd026af020d2e372ab6dcce1e4583292e30f40da31ede06a25`,
verified receipt `d3d864033e3159376acd3c25aaa26d9a225bfc0d85f1e1c1f5e702dfa573d639`.
Ordinary evidence/source/config/review/inputs/first build PATH failure retained
at `bb128:/home/dberweger/nplayer-warm-estimator-qualification-20261025/`.
Initial artifact manifest `8a85d599bd4cb17aaacb03f2749303856b2fa399492a3b0399b5a8d4a64f1e3e`
pins eight files1,098,614,179B; no duplicate raw repeat tree. PR413 checkpoint,
borrowed traces/K50/runtime remain protected; cleaner received natural completion.
Future cache `/research/PR-425-nplayer-warm-estimator-qualification/` and Drive
`gdrive:PR-425-nplayer-warm-estimator-qualification/` are **prospective**, not
populated/accepted claims. No archive/member/upload receipt or deletion. Use
protected originals until cleaner publishes the complete archive-set receipts.

## PR423 — missing-row composition complete; primary gain, 5/8 gates

[Verified report](docs/reports/nplayer-missing-row-composition/results.md),
[all eight panels](docs/reports/nplayer-missing-row-composition/strength.csv),
[coverage](docs/reports/nplayer-missing-row-composition/coverage.csv),
[selectors by street](docs/reports/nplayer-missing-row-composition/selection.csv),
[seat/position contrasts](docs/reports/nplayer-missing-row-composition/seats.csv),
[compact source/model/proof/tail/cost evidence](docs/reports/nplayer-missing-row-composition/results.json),
[backup cost context](docs/reports/nplayer-missing-row-composition/backup-cost-context.json).

MainOctober24 15:52:55–16:27:51UTC /17:52–18:27Madrid,34m55.67s;
all35stagesRC0. 786,432initial hands independently replay and reproduce exactly,
all8fields/4,096blocks/12seatings, no exclusions or scientific retries.
Primary+10.78BB/100,ordinary95%[+2.80,+18.76],family lower+0.60 passes;
5/8total. Random/check-call/call-pressure safeguards unresolved, not established
losses. Keep250M/10B control; no composed promotion or automatic extension.

Exact execution sourcec8b257e635e042ae2742268be2fc095e9d46ab15/1,403pins,
config88208456262562a3ef4b1d56338dab1b5fa6445986922d38ba90f0e4da7d195b,
raw resulta1ad792aa415cc33cd7008b24dc091855bca9adb11e9c3cb2cafa5a8e81d29e2.
Both host small qualifications pass28stages. Peak54.05GiB/CPU63/Thermistor15 66;
32traces10,895,414,514B. No new training/exports/search/default change.

Ordinary evidence, full block vectors/source/owner/config/failures/partials and
qualifications remain protected at
`bb128:/home/dberweger/nplayer-missing-row-composition-20261024/` and
`m4:/Users/dberweger/Local/nplayer-missing-row-composition-20261024/`.
All417/419/K50/runtime dependencies retained. Cleaner notified natural completion;
normal/study mutexes released. Later archive destinations are prospective
`/research/PR-423-nplayer-missing-row-composition/` and matching Drive folder;
**no payload archive/member/upload acceptance exists yet**. Both future retrieval
paths require exact ZIP-set/member receipts; use protected originals meanwhile.
No research deletion or upload performed here.

## PR419 — six-player capacity completed; 0/8 strength gates passed

[Verified report](docs/reports/nplayer-six-player-capacity/results.md),
[compact source/model/proof/cost receipt](docs/reports/nplayer-six-player-capacity/results.json),
[all eight strength panels](docs/reports/nplayer-six-player-capacity/strength.csv),
[shared-observation coverage](docs/reports/nplayer-six-player-capacity/shared-coverage.csv),
[concurrent backup cost context](docs/reports/nplayer-six-player-capacity/backup-cost-context.json).
Main October 24 11:18:41–13:27:33 UTC /13:18–15:27 Madrid, 2h08m52s; all40RC0.
786,432 initial hands replay independently and reproduce byte-for-byte.
1,358,468 focal observations, both source arms, are queried against both models.
Source `2ccf21ac608d9729fecea80583ad3f9ee5f34b64` /884 pins; config
`2fff4245900b851bedb2625cdf6a2d274e3500e525b39d83291d369374ca1801`;
raw result `c12ec77d688db05cbdcb1ce64c603d1914169a3cb4ce992e2748e7710057684a`.
500M/10B versus protected 250M/10B: trained +5.26 ordinary95[−33.70,+44.22],
all eight prospective gates unpassed. Call-pressure −65.44[−111.97,−18.91].
Support improves in several fields, but all44,274 shared check-call river
observations miss for both. No promotion, release acceptance or follow-up.

Retain all originals at `bb128:/home/dberweger/nplayer-six-player-capacity-20261024/`,
including failed build-v1, successful source/build/qualification-v2, main-v1,
models, traces and proofs; prior417/shared paths remain protected. Main allocated
67.26GiB at readout. Owner-managed archive-set packaging/Drive acceptance pending;
no cache relocation, deletion or research-payload acceptance claimed. Existing
[qualification](docs/reports/nplayer-six-player-capacity/qualification.md) and
[launch](docs/reports/nplayer-six-player-capacity/launch.json) preserve prior gates.

## PR317 — HU200 river search complete; cloud closeout owner-managed

**October22:** the fixed primary run completed October21 at09:14:52Madrid.
All145,408blocks/319,488hands passed the global barrier; direct gain is
+32.05[27.32,36.78]BB/100. The predeclared20 losing contexts and five direct
conditioning audits complete on guarded M4 with unchanged pinned requests;
independent validation passes. M4 science was released October22 at10:01:58Madrid;
final BB/ZIP/Drive work is handed to the owner under the explicit October22
instruction approving completion of the PR without its cloud step.
[Final primary summary](docs/reports/hu200-river-search-artifacts/final-primary-summary.json),
[barrier](docs/reports/hu200-river-search-artifacts/final-all-hands-verified.json),
[interpretation and timing limitation](docs/reports/hu200-river-search.md).
[Owner handoff, exact storage paths and outstanding acceptance criteria](docs/artifacts/pr317-owner-handoff-20261022.md).
Scientific review is ready under that scope change; final Drive acceptance is
not claimed. All open-PR inputs and remaining originals stay protected; cleanup
authorization and verification requirements are unchanged.

The chronological records below retain the earlier incomplete states; the
completed scientific report and owner handoff above supersede their forecasts.

**October18 recorded-state recovery:** the16GiB disk guard stopped the original
attempt at05:09:16Madrid after26,842 retired blocks. The interrupted hand was
preserved and its seven persisted actions and pending scientific request
validated exactly before continuation; no completed ancestor solve or hand was
repeated. Independent replay and fresh-player reproduction pass. The original
launcher resumed at05:17:59Madrid with unchanged source/counts/roots/guards and
October22 21:52:03Madrid deadline. One interrupted primary timing is unknown;
final latency reporting must identify its continuation-only decision measurement.
[Recovery, preservation and offload receipt](docs/reports/hu200-river-search-artifacts/disk-recovery-receipt.json).
Owner-authorized early offload removed only410 verified inactive pilot files
under `~/Local/hu200-river-search/results/hu200-river-search/pilot-02/`,
freeing9,695,325,845bytes. Restore with
`rsync -a bb128-lan:/research/PR-317-HU200-river-search/research/pilot-02/ FRESH_RESTORE_ROOT/`;
the410-file size/SHA256 manifest and durable receipts are under the cache's
`in-progress-offload-20261018/`. The existing accepted cost-gate ZIP/Drive ID
`15Qv-9-hp-DH3P3Yr5cGBb6TYWe5hPkEq` remains the fallback.
The original interrupted-hand bytes are separately retained under
`bb128:/research/PR-317-HU200-river-search/recovery-20261018/preserved-hand/`;
the28-file administration package, including the recovery helper, stopped guard
and consistent SQLite backup, passes every-file size/SHA256 verification under
`recovery-20261018/current-administration/`, manifest SHA256
`1e2751455ec17b4516dfc7fb08a5c80f5419bad97e979a05d6a2dc1d3f475f1b`.
These new files are **IN_PROGRESS**, with final ZIP/Drive coverage pending.
No active input, live SQLite copy, other PR or synced folder was removed.
End-of-PR cleanup remains unchanged. Research and diagnostics subsequently
completed as recorded above; cloud work is owner-managed.

Latest: evidence-retention source `5b6b2f6c` passes the same24 parity and amended
10 s gate at p95 **9.834 s**, with two/three-worker parity/memory measurements.
The owner-approved fixed calibration, source `d0849fca`, completes **352 blocks /
1,152 primary hands**, all replayed and reproduced, in **604.32 s from the
original clock**, including launch repair. **202 searched decisions, 67 changed
actions, zero fallbacks/timeouts/missing EVs.** The M4 was released **October17
at08:49:03Madrid** after calibration, then reacquired for the owner-approved
finals: **131,072 direct +2,048 paired blocks per script**, up to three searches.
[Final protocol](docs/hu200-river-final-protocol.md) and
[execution declaration](docs/reports/hu200-river-search-artifacts/final-execution-declaration.json)
fix counts, fresh roots, analysis, source and resource limits before any final
hand. Frozen evaluation source is `5c5fb990`; search stays `d0849fca`.
Declaration commit `fc5ddce1` precedes launch **October17 at09:52:03Madrid**.
[Launch receipt](docs/reports/hu200-river-search-artifacts/final-launch-receipt.json)
records the first 21 verified/transferred/retired blocks, without effect readout.
[ETA posted on the PR](https://github.com/dberweger2017/CFR-NLHE-6max/pull/317#issuecomment-6231418082):
The initial M4-release/review windows are **superseded**: October17 at11:42Madrid,
1,512 blocks are closed, but disk admission now permits one search. At the recent
rate the direct match alone projects to October26–27, beyond the unchanged
October22 21:52Madrid safety cap. Restoring about2GB safe scratch headroom is
recommended; a full completion/review ETA is pending. No effects were inspected.
[Live resource finding](docs/reports/hu200-river-search.md).
**Headroom restored October17:** the owner freed space and the dispatcher again
admits three searches. The owner then explicitly authorized early offload of
inactive PR317 files while this PR remains open, marked **in progress**, with
end-of-PR cleanup unchanged. After matching current local/remote size and SHA256,
the inactive M4 copy of `hu200-river-search-cost-gate-M4-20261016.zip` was removed,
freeing **6,510,687,952 bytes**; free M4 disk was31.51GB afterward. Raw evidence,
active inputs and the live final run stay local. The archive remains at
`bb128:/research/PR-317-HU200-river-search/hu200-river-search-cost-gate-M4-20261016.zip`
and on [Drive](https://drive.google.com/file/d/15Qv-9-hp-DH3P3Yr5cGBb6TYWe5hPkEq/view).
[Exact removed path, hash and restoration command](docs/reports/hu200-river-search-artifacts/early-offload-receipt.json).
Uncompressed control/receipts are in the cache's `in-progress-offload-20261017/`;
`IN_PROGRESS-20261017.json` marks the continuing study. New administrative-file
Drive coverage remains pending final closeout; this is no final-review claim.
All 96 focused M4 checks and 448 existing paired-rotation prefix audits pass.
The 352-block copied-evidence qualification verifies every file before retiring
only those new copies; calibration originals remain unchanged. Including
qualified transport, the forecast is **100.37 h**, upper cost **115.16 h**,
fixed safety cap **132 h**. These replace the compute-only ETA, not the counts.

The owner specifically authorizes completed final-block cable transfers to
`bb128:/research/PR-317-HU200-river-search/final-20261017/blocks/PANEL/INDEX/`
and exact verified M4-block retirement. Each destination retains the complete
`transfer-manifest.json` and durable `arrival-receipt.json`. Full transfer and
retirement receipts remain in the M4 run's `receipts.sqlite`; only manifest
members are removed after matching arrival size/SHA256 checks. Restore an exact
block with `rsync -a bb128-lan:/research/PR-317-HU200-river-search/final-20261017/blocks/PANEL/INDEX/ FRESH_RESTORE_ROOT/`,
then verify every member against its transfer manifest. Final ZIP/Drive
coverage remains pending; the seven earlier accepted archives do not cover
these new qualification/final files. Original inputs, previous research and
unverified files stay protected. No Slumbot play.

**Earlier cost-gate record:** [Draft PR317](https://github.com/dberweger2017/CFR-NLHE-6max/pull/317), scientific
source `11fa4fa424ec577cf8492338fd61c60ed7f3c97c`.
[Report](docs/reports/hu200-river-search.md),
[prospective protocol](docs/hu200-river-search.md). All correctness, search,
cache verification and cost evaluation run on the 16 GiB M4. The fixed 24-spot
pilot completes with zero fallback/timeouts; p50 15.03 s, p95 36.79 s, max
39.94 s, peak family RSS 4.41 GB. The original 3-second gate fails; final strength remains
undeclared and unrun. The owner selected lossless adapter engineering with
full same 24 parity, then an amended 10-second gate and a count proposal before
any strength hands. First parity passes; first amended cost still fails at
p95 10.766536 s. Exact-source parser continuation now passes all24 parity and
the amended cost gate: p95 9.648689 s, peak search-family RSS2.91 GB, minimum
host available5.32 GB, zero fallback/missing actual EV. Original failures remain.
At that earlier stage no concurrency or calibration hands had run. [Historical count/runtime/storage proposal](docs/hu200-river-search-strength-proposal.md). No Slumbot play.

**Original local preservation; Drive acceptance now recorded below:**
`hu200-river-search-cost-gate-M4-20261016.zip`, **6,510,687,952 bytes**, SHA256
`d76736d9050babc6a40a7b419793641bc035d2ab7045663763b0a7c963a211e8`.
Embedded `ARCHIVE-MANIFEST.json`, SHA256
`6f41214ac6acfceeb29d29536da1c85c2dac026a39ad394b643d1cd378fd584c`;
833 payload members /19,486,271,362 uncompressed bytes all pass local size/SHA256
readback. [Local receipt](docs/reports/hu200-river-search-artifacts/cost-archive-local-receipt.json).
Archive retains complete pilot outputs and native profiles, both pilot attempts,
earlier failures, reference/replay evidence, raw resource traces, frozen real
input journals, verified play cache, external solver source/binaries and source
provenance. The immutable #306 blueprint and K50 tables are dependencies indexed
below, not duplicated here; [input hashes](docs/reports/hu200-river-search-artifacts/inputs.json).

The verified ZIP is copied over the private cable to
`bb128:/research/PR-317-HU200-river-search/`; all 833 payload members are
uncompressed at identical member paths and pass independent disk size/SHA256
readback. [Retention receipt](docs/reports/hu200-river-search-artifacts/cost-uncompressed-retention.json).
Drive upload was initially deferred during Slumbot play. All seven archives
are now accepted with IDs, MD5/size and complete local coverage in the
[closeout receipt](docs/reports/hu200-river-search-artifacts/cloud-closeout-receipt.json). Remote path is
`gdrive:PR-317-HU200-river-search/hu200-river-search-cost-gate-M4-20261016.zip`;
it is now an accepted restoration source.

Closed archival guard streams and the cost report snapshot are additionally
preserved in `hu200-river-search-cost-administration-20261016.zip`, 32,359 bytes,
SHA256 `8464d1ec8bfa5cfb68d62d4696e622656bcef43e124a09ef6fa3f2d4bf6edb24`.
Its embedded `administration/ARCHIVE-MANIFEST.json` has SHA256
`1dc5cf5319a8e6ed3d8d277e4f17741557849373cf6dbe4bd0510002be34f918`.
All 12 payload members pass local readback and the copied uncompressed bb128
administrative files match. [Compact receipt](docs/reports/hu200-river-search-artifacts/cost-administration-local-receipt.json).
This supplemental ZIP is also accepted in the closeout receipt; no science was
run to prepare it.

Retrieve the verified ZIP with
`rsync bb128-lan:/research/PR-317-HU200-river-search/hu200-river-search-cost-gate-M4-20261016.zip RESTORE_ROOT/`
from the M4/private cable, or use `bb128:` for the administrative host. Verify
the whole SHA256 above, extract the named member into a fresh ignored directory,
then verify its size/SHA256 from the embedded manifest before use. Drive fallback is `rclone copy 'gdrive:PR-317-HU200-river-search/' '/research/PR-317-HU200-river-search/'`
with acceptance recorded in the closeout receipt. M4 originals remain protected under
`~/Local/hu200-river-search/`, including its ignored research and preservation
directories, and the clean pilot worktree `~/Local/hu200-river-search-pilot/`.
The optimization worktree `~/Local/hu200-river-search-optimized/` and all
`results/hu200-river-search/optimization-*` roots are also protected. Raw
optimization parity, failed amended cost, builds, tests and current validation
remain on M4. Incremental preservation is recorded below. The ZIP
above covers the original `11fa4fa4` cost study, not this later optimization.
Keep #306's model/tables, both runtime environments and all shared Git intact.
No cleanup or additional scientific run is authorized by this receipt.

**Incremental engineering preservation, October 17:** source `214695a3`,
including both completed optimization cost attempts, full same-24 parity,
external compact exporter/binary, build/test failures and guards, the restart
continuity audit and prospective count arithmetic. **1,507 payload files /
19,478,922,634 bytes** are sealed and copied uncompressed to
`bb128:/research/PR-317-HU200-river-search/optimization-20261017/`.
Every payload member passes independent bb128 disk size/SHA256 readback.
Manifest `optimization-20261017/ARCHIVE-MANIFEST.json`, SHA256
`fba42a1a74289a5db54a992f00651491ff5f5d61d46bd0cc145826dbbe6be1a4`.
ZIP **`hu200-river-search-optimization-M4-20261017.zip`**, **2,359,632,223 bytes**,
SHA256 `d4688e3feabc1998f812911204242995fa62a6e1e2c3af4b1a30729a69349021`,
passes every member's size/SHA256 readback on bb128.
[Archive and uncompressed receipt](docs/reports/hu200-river-search-artifacts/optimization-archive-local-receipt.json).

Closed archival/readout/continuity guards, the full audit, M4 release receipt,
all 24 timing/EV rows and the prospective count proposal are additionally retained
in **`hu200-river-search-optimization-administration-20261017.zip`**, **110,492 bytes**,
SHA256 `8e7419281681b3c2bad14e4a886d0e139849b6dfee850282856551879ac7f16b`.
Its embedded `optimization-administration-20261017/ARCHIVE-MANIFEST.json` has
SHA256 `37f8e6a30672db5cea16e5ef11847af11ca01470b1e4673db4b353657e6ba0f8`.
All 43 payload members /485,341 bytes pass ZIP and independent uncompressed
bb128 disk readback at the same member paths.
[Local receipt](docs/reports/hu200-river-search-artifacts/optimization-administration-local-receipt.json),
[uncompressed receipt](docs/reports/hu200-river-search-artifacts/optimization-administration-retention.json).

Both new ZIPs remain under the same bb128 PR root. Restore either with
`rsync bb128-lan:/research/PR-317-HU200-river-search/ZIP_NAME RESTORE_ROOT/`,
verify its whole SHA256, extract into a fresh ignored directory, and verify
member sizes/SHA256s from its embedded manifest. Drive acceptance is complete under the shared-uplink rule: the
`gdrive:PR-317-HU200-river-search/ZIP_NAME` destinations have accepted IDs/MD5 in the linked closeout receipt and are
available restore sources. Drive fallback is `rclone copy 'gdrive:PR-317-HU200-river-search/' RESTORE_ROOT/`.
Restore through the private cable with
`rsync -a bb128-lan:/research/PR-317-HU200-river-search/optimization-20261017/ RESTORE_ROOT/`
and verify the relative payload paths/sizes/SHA256s from that manifest.
The original cost-gate ZIP supplies the original external upstream dependency;
#306 supplies model/K50 inputs. Original M4 roots and the hard-linked incremental
preservation staging root remain protected; no original has been removed.

The preservation guard completed successfully; a nonblocking common-lock check
confirmed availability at **20:58:47 UTC /22:58 Madrid, October 16**. The M4
reservation is released. [Guard receipt](docs/reports/hu200-river-search-artifacts/cost-preservation-guard.json).


**Evidence-I/O/calibration preservation, October17:**
`bb128:/research/PR-317-HU200-river-search/calibration-20261017/` contains
**13,496 payload members /1,642,132,532 bytes**, with full ledgers/telemetry,
outcome-independent selected bodies and all failures, every intermediate stop,
fixed24 parity/cost/concurrency, all352 calibration blocks, verification barrier,
frozen source/control/input provenance. All unpacked files and all ZIP members
pass SHA256 readback. Archive **`hu200-river-search-calibration-M4-20261017.zip`**,
**633,416,285 bytes**, SHA256
`efa83610c98cbb4d8f93245d7472673fe5bb56f051eb310768ad08102733ad64`;
embedded `calibration-20261017/ARCHIVE-MANIFEST.json`, SHA256
`5a48332e0d228b50a6674868668863b76949fe6aaa387410f99a90148e426d85`.
[Local readback receipt](docs/reports/hu200-river-search-artifacts/calibration-archive-receipt.json),
[summary](docs/reports/hu200-river-search-artifacts/calibration-summary.json),
[global verification barrier](docs/reports/hu200-river-search-artifacts/calibration-all-hands-verified.json),
[release](docs/reports/hu200-river-search-artifacts/calibration-m4-release.json).

The sealed source pins compact native binary SHA256
`9e1efe275c2eab216e3af9da20d55dea9436e88aacb057a41b86b32c171cf914`,
restorable from the prior optimization ZIP member
`optimization-20261017/research/optimization-01/external/harness/target/release/hu20-exact-flop-tool`.
The original cost ZIP supplies the verified play cache and original upstream;
#306 supplies the immutable blend SHA256
`ce3ecc2cb8ebffa1fb3e0a7f11c79d0900b74008b55d85093e1915ff4dde6485`
and pinned K50 tables. Calibration members are rooted at
`calibration-20261017/research/calibration-02/`; exact paths/hashes are in the
embedded manifest. Selected native bodies/requests are already losslessly gzip
encoded research files, with original-byte SHA256 in each native receipt.

Retrieve the ZIP via
`rsync bb128-lan:/research/PR-317-HU200-river-search/hu200-river-search-calibration-M4-20261017.zip RESTORE_ROOT/`
or `bb128:` for the administrative host; verify archive SHA256, extract to a
fresh ignored directory, then verify required member hashes before use. The
Drive destination is
`gdrive:PR-317-HU200-river-search/hu200-river-search-calibration-M4-20261017.zip`;
acceptance is complete in the deployed-tool closeout receipt. Drive
fallback is `rclone copy 'gdrive:PR-317-HU200-river-search/' RESTORE_ROOT/`.
All seven archives transferred serially from bb128 after Slumbot became idle;
Drive MD5/size acceptance covers all 16,029 current local files. No Mac synced
folder is written.
M4 originals, hard-linked staging, shared inputs and open roots remain intact.
Supplemental **`hu200-river-search-calibration-administration-20261017.zip`**
retains the closed preservation/proposal guards, M4 release, final-count
arithmetic and administrative/report source: **112 payload members /1,121,565
bytes**, ZIP **466,679 bytes**, SHA256
`6a2bf2fa3968d2be8cc3635dd167af7a729b7d3ea67aeded8aab7b3ac25f7f43`.
Embedded `calibration-administration-20261017/ARCHIVE-MANIFEST.json`, SHA256
`ae7416c78c9450fb8e01a815dd1853b46b219392601a3f35d648ca1560764a04`.
Both ZIP and uncompressed bb128 files pass all SHA256 readback;
[receipt](docs/reports/hu200-river-search-artifacts/calibration-administration-archive-receipt.json).
Retrieve this ZIP by the same bb128/private-cable command and verify the above
hash/manifest before extraction; its Drive fallback is the same PR317 folder
with this ZIP name after upload acceptance. A storage-only symlink-path receipt
failure and resolved-path recovery are additionally preserved and indexed at
closeout; no deployed tool or research result changes.


**Drive closeout accepted October 17:** [all seven objects, IDs/URLs, MD5s and
local coverage](docs/reports/hu200-river-search-artifacts/cloud-closeout-receipt.json).
All **16,029 current local files** have unchanged size/mtime receipt coverage;
no uncovered/changed files. Acceptance is remote MD5/size plus local ZIP-member
CRC32/size, complementing the separately verified SHA256 manifests; it is not a
remote SHA256/member audit. No original has been removed.

Latest [calibration ZIP](https://drive.google.com/file/d/1U2JH2J65ulvrg5YmyidWEh2VgwQ1D-Fm/view) has Drive MD5
`8de72cd0ca01157d0712a7d79fd60959`. The [storage closeout ZIP](https://drive.google.com/file/d/1uUh-urUYsDfHjYUhkaw4RXs9pZenqZMR/view)
retains the failed symlink-path receipt, unchanged-tool resolved-path recovery,
closed logs/control and the pre-closeout acceptance snapshot: **13 payload
members /4,050,673 bytes**, ZIP **343,720 bytes**, SHA256
`68b44362546cdf01600680c10bad89797a110b43e75918df57c7a4172d385a5f`.
Embedded `storage-closeout-20261017/ARCHIVE-MANIFEST.json`, SHA256
`88591d968f7076f8430d045bf37621d5e070d53ad0abcbff205a120d2adf7f90`;
all unpacked/ZIP SHA256 readback passes. Drive MD5
`54382b6a362d8568ee667b3f7463fb0c`. [Readback receipt](docs/reports/hu200-river-search-artifacts/storage-closeout-archive-receipt.json),
[path plumbing record](docs/reports/hu200-river-search-artifacts/storage-upload-path-plumbing.json).
Uncompressed copies remain under the same bb128 root at their exact ZIP member
paths. Restore any ZIP with the private-cable command above or
`rclone copy 'gdrive:PR-317-HU200-river-search/' RESTORE_ROOT/`, verify its recorded
whole SHA256, extract into a fresh ignored directory and verify needed member
hashes before research. This closeout authorizes no open-PR cleanup or final play.
## PR421 — saved six-player trajectory completed and exactly reproduced

[Results/interpretation](docs/reports/nplayer-six-player-trajectory/results.md),
[compact partitions/proofs/costs](docs/reports/nplayer-six-player-trajectory/results.json),
[16-panel CSV](docs/reports/nplayer-six-player-trajectory/panels.csv),
[all descriptive partitions](docs/reports/nplayer-six-player-trajectory/partitions.csv).
24 unique initial traces /7,989,712,885bytes; 1,179,648 physical instances,
786,432 paired comparisons across 3B→10B and10B→15B ×eight fields. All input
hashes/reference block means/SE/coverage reconcile; deterministic outputs match:
`f4a408f1c2ddc9d4af9d4d080eace57d4d184d6c649b6522a5811996644a2267`.
Inventory `dcdbda4b1b8ff93529b080df3d9721f0fb569409c05c61d2a6a76bc78bf5da8b`;
scanner source `ed5ac7804c97e12a6bd50f3aaa133703c637e55e`.

M4 waits12:18:46–13:27:33UTC on one kernel event, then active transfer/verify/two
scans complete13:34:54UTC /15:34:54Madrid in7m21s. Copy238.30s, destination SHA
2.92s, scans98.36/101.44s; no overlap with419main. >99.96% of first changes
are at positive-mass rows;87.93%/82.75% begin preflop. Descriptive only: no new
strength claim or causal attribution, prior417family decisions retained.

Ordinary working/final evidence remains at
`m4:/Users/dberweger/Local/cfr-six-player-trajectory-diagnosis-20261024/`;
source traces/proofs remain at
`bb128:/home/dberweger/nplayer-six-player-candidate-20261023/main-v1/`;
source operational gate/transfer receipts at
`bb128:/home/dberweger/nplayer-six-player-trajectory-20261024/`.
Failed qualification-v1 and completed qualification-v2 preserved. Owner cleaner
packages later as complete relative-path ZIP sets on bb128 HDD; research-payload
Drive acceptance pending, no original deletion or pre-ZIP/upload claimed.
[Qualification history](docs/reports/nplayer-six-player-trajectory/qualification.md),
[accepted launch](docs/reports/nplayer-six-player-trajectory/launch.json).

## PR396 — fresh frozen river screen is inconclusive on both panels

[PR396](https://github.com/dberweger2017/CFR-NLHE-6max/pull/396), proposal395;
[analysis](docs/reports/river-fresh-screen/results.md).
Frozen source `6145e4d4f774afb7e0af09d3098143547ed05808`, unchanged qualified
native binary/player, focal003/peer601. Fresh roots2026102239601/02,1,024
six-permutation blocks per lineup,24,576 initial hands independently replayed
plus24,576 byte-identical reproductions. All2,065 root values/profiles/work
reproduce, no exclusions/incomplete roots/extra solves/reconstructions/retry.

Trained peers−1.11[−6.30,+4.08], check-call/pressure+2.50[−6.98,+11.99]BB/100
(simultaneous two-panel family95), both inconclusive. The old scripted adverse
point estimate does not recur; no benefit or−5 non-inferiority is established.
Neither predeclared clear-unacceptable-harm flag fires. Largest peer block18.1%
of centered variation/top3 39.9%; scripted8.2%/20.5%. Variance ratios0.218/0.558,
with sampled means+7.39/−0.99 preserved, no favorable-estimator selection.

All five stages0;19 focused Python checks,73 unchanged native files/prior120
native tests, known-deal96+96 qualification passes. Fresh screen/readout1,668.46s;
all stages2,144.61s/3,222.34childCPU-s,27.70GiB sampled, CPU67/Thermistor15 66°C,
no swap growth. One quality fallback and two peer off-tree events retained.

[Unaltered readout/tail examples](docs/reports/river-fresh-screen/results.json) ·
[lineups](docs/reports/river-fresh-screen/lineups.csv) ·
[selected blocks](docs/reports/river-fresh-screen/tails.csv) ·
[quality/off-tree/work](docs/reports/river-fresh-screen/diagnostics.json) ·
[costs/resources](docs/reports/river-fresh-screen/costs.json) ·
[pins](docs/reports/river-fresh-screen/provenance.json).

[One prospective proposal](docs/reports/river-fresh-screen/followup-proposal.md):
three frozen lineages,2,048 peer/4,096 check-call-pressure blocks per lineage,
442,368 initial/reproduction instances, separate primary3/safeguard3 families,
proposed−5 margin.4.01h central/10.72h reserve in proposed12h budget; no80h-design
joint-power/broad-script/release guarantee and no automatic launch. Exact
[count/power/cost arithmetic](docs/reports/river-fresh-screen/followup-proposal.json).

All originals remain `bb128:/home/dberweger/river-fresh-screen-20261022/`,
including setup bundles/logs, native/source identities and every raw trace/value.
Protected external models/K50/env/Git stores stay read-only and uncopied.
[Accepted archive/restoration](docs/reports/river-fresh-screen/archive.json):
`/research/PR-396-river-fresh-screen/`,
[fresh-screen-evidence-20261022.zip](https://drive.google.com/file/d/1jc1IVetp3cFzm8vSbOk10BCJOndyWOTZ/view),
17,691,383bytes, SHA256`0fa30a928c46e18f517aad994a398deb7adbea9ede1e605a5545e70337ecda74`,
manifestSHA256`d63cebffeb581ed07296cad2477df95d67e248a28d53ef0b483b526053181cb1`.
All130 payload members plus manifest read back locally; deployed-tool receipt
accepts Drive MD5`25e0882eb93f29079b57dfbc7994bb51`/size and covers132 unchanged
local files. Updated04:51:54UTC. No remote SHA256/member audit claimed. Raw
qualification/screen traces/values, partial/setup logs, both source bundles,
qualified owned binary and offline summary input preserved. External models/
K50/env/Git stores referenced only; KEEP/all originals retained, zero deletion.
No cleanup, other jobs, new machine or timer.

## PR394 — full inline expectations pass, evaluation engineering complete

[PR394](https://github.com/dberweger2017/CFR-NLHE-6max/pull/394), proposal392;
[report](docs/reports/river-arena-expectation/measurement.md).
Owner-accepted unchanged source `dc58d5192ebae768a14ead940a05ff86220128af`;
`bb128:/home/dberweger/river-arena-expectation-20261022/measurement-v1` completes
October22,03:04:52UTC. Both passes match all384 original float64/profile/work
records with zero new solves/reconstructions;381 enumerations and3 identical-policy
quality cancellations each.9,216 initial hands independently replay/match PR388;
9,216 fresh reproductions identical. No exclusions, failure, retry or new deal.

Complete720.26s wall/901.42childCPU-s; loading465.81s, play/write251.20s including
0.634s expectations, proof2.20s. Sampled27.70GiB, CPU65/Thermistor15 63°C,
zero swap growth. Old separate workflow1,627.97s→720.26s,2.26× speedup;
sampled-only728.23s difference is ordinary one-job variation. Preserve PR391
variance/adverse means; primary variance × wall ratio0.409 cold/0.408 amortized.
No strength verdict. [Proof/costs/resources/work](docs/reports/river-arena-expectation/measurement-results.json) ·
[lineups](docs/reports/river-arena-expectation/measurement-lineups.csv) ·
[pins/admission](docs/reports/river-arena-expectation/measurement-provenance.json).

Engineering complete; [one concrete fresh strength proposal](docs/reports/river-arena-expectation/strength-study-proposal.md)
awaits owner choice: fixed three lineages, proposed+5 primary effect/−5 safeguard
margin, separate primary3/safeguard12 families,3,437,568 total hand instances,
26.16h central/76.99h reserve, proposed80h budget. Normal-model nominal80% joint
power is conditional on zero safeguard harm, not an empirical pass prediction;
old check-call/pressure−14.81 remains adverse. No campaign/other engineering
authorized. [Exact sizing/cost metadata](docs/reports/river-arena-expectation/strength-proposal.json).
All originals/partial logs/protected inputs retained. [Accepted archive and restoration](docs/reports/river-arena-expectation/archive.json):
`/research/PR-394-river-arena-expectation/`,
[main ZIP](https://drive.google.com/file/d/1kQPBCsiOBTBcFColNfB9JLrbwn5F8ziU/view)
6,635,240bytes, SHA256`f3dfb5ed4b08478aa891c65aa884d0c9e4a8d18845a641d2a0f915842fdc134c`,
manifestSHA256`558077cf0c22d0865ff7be493c5188ffe47c63aa60578e0ec19dc1ca9a0b396c`;
[closeout retrieval/administrative receipts](https://drive.google.com/file/d/1LRs38uRGTEVY-flwPYApH4tcB50TzCIv/view)
9,995bytes, SHA256`f446514aabfd62b6f21cd6ea2b97bd6cf363ad0215481c9f06959ed40ec3b4e5`,
manifestSHA256`39c6dfd6c4ae08c09708e635712d4596d294fdf597fc61480a38bd1598507045`.
All payload/member SHA256 readback passes; deployed tool accepts Drive MD5/size
and covers266 local files with no missing/changed entry. Receipt updated
03:19:43UTC; no remote SHA256/member audit claimed. Raw qualification/calibration/
full traces/sidecars and local partials, source bundle, qualified binary and
offline reporting input preserved. Models/K50/env/Git dependencies external
and uncopied; KEEP/all originals retained, zero deletion.

## PR393 — inline arena expectations: small calibration passes, subsequent full measurement admitted above

[PR393](https://github.com/dberweger2017/CFR-NLHE-6max/pull/393), proposal392;
[report](docs/reports/river-arena-expectation/calibration.md).
Frozen source `dc58d5192ebae768a14ead940a05ff86220128af`; all120 optimized native
library tests and14 focused Python checks pass. Fixed first4 original blocks
across12 on/off cases:288 initial hands independently replay and match PR388
bytes;288 fresh reproductions match byte-for-byte. Both passes'12 encountered
roots match PR391 expected float64 values, original profile hashes and work,
with no new solver advances/profile reconstruction, exclusions or new deals.

Supervised calibration470.05s/476.23childCPU-s; driver468.63s, model/K50 loading
462.24s, play/write6.11s including inline expectations16.42ms. Sampled27.70GiB,
CPU60/Thermistor15 59.5°C, no swap growth. Full384-root cost/parity is not yet
measured; fixed128-block quote11m03s central/35m11s reserve requires explicit
acceptance and has not started. This is engineering qualification, not strength.

[Verification](docs/reports/river-arena-expectation/calibration-verification.json) ·
[costs/resources/work](docs/reports/river-arena-expectation/calibration-costs.json) ·
[CSV](docs/reports/river-arena-expectation/calibration-costs.csv) ·
[quote](docs/reports/river-arena-expectation/full-measurement-quote.json) ·
[source/input/binary pins](docs/reports/river-arena-expectation/provenance.json).

Raw original traces/sidecars/logs/source/binary retained at
`bb128:/home/dberweger/river-arena-expectation-20261022/`; local test partials and
retrieved compact receipts retained in ignored `planning/arena-expectation/`.
Archive/Drive acceptance pending. PR388/391 traces, original models/K50 and
Git/environment dependencies remain read-only, uncopied and protected.
No cleanup, new timer, strength launch or default change.

## PR391 — complete river action-expectation assessment: variance falls, primary wall efficiency is marginal

[PR391](https://github.com/dberweger2017/CFR-NLHE-6max/pull/391), proposal389;
[analysis](docs/reports/river-conditional-evaluation/assessment.md). Assessment
source `aff3228b79268a8b0766874f7fa60c51e6fa148a`, qualified native9998501a;
all384 original profile/float64 strategic records reproduce in a fresh pass,
with381 complete enumerated profiles and3 symbolic identical-policy quality
fallbacks. No incomplete root, exclusion, new deal, scientific retry or player change.

- Trained primary variance ratio0.414; full-supervised variance × wall-cost ratio
  0.925 cold /1.104 amortized. Its CPU-cost ratio0.822 is a separate metric.
- Trained-pressure0.050 /0.112 /0.134; pressure0.028 /0.063 /0.075;
  check-call/pressure0.453 /1.012 /1.209; random/TAG0.059 /0.131 /0.157
  (variance /cold-wall /amortized-wall). Check-call/check-call has no intervention,
  so ratios are undefined. Preserve all descriptive means and adverse panels.
- Main899.75s wall/898.22childCPU-s; loading468.66s, reconstruction414.68s,
  enumeration0.587s/446,036states, max3,891states/arm versus200K limit.
  Sampled27.68GiB peak, CPU59/Thermistor15 58.5°C, no swap growth or guard crossing.
  All stages return0;11 preflight focused tests pass on host.
- One block contributes80.5% of primary residual centered squared variation.
  Pressure's bootstrap has61 undefined zero-denominator resamples; finite
  percentiles condition on9,939 defined replicates. One focal lineage and saved
  development deals do not establish fresh strength or a shorter campaign.

The cost calculation keeps the whole measured PR388 generate/play/replay cost as
a conservative future-prefix allowance, plus this assessment. Cold/amortized
views use a common whole-panel cost basis, not marginal per-lineup timing or an
implemented fresh pipeline. Raw precomputed ratios and separately derived full
supervision/CPU accounting are both retained. No automatic strength campaign;
direct arena reuse of loaded models/captured profiles is a proposed bounded
engineering task, not a measured gain. Keep the player frozen.

[Accepted allocation](docs/reports/river-conditional-evaluation/assessment-admission.md) ·
[unaltered readout](docs/reports/river-conditional-evaluation/assessment-results.json) ·
[derived analysis](docs/reports/river-conditional-evaluation/assessment-analysis.json) ·
[lineups](docs/reports/river-conditional-evaluation/assessment-lineups.csv) ·
[verification](docs/reports/river-conditional-evaluation/assessment-verification.json) ·
[costs/resources/work](docs/reports/river-conditional-evaluation/assessment-costs.json) ·
[pins](docs/reports/river-conditional-evaluation/assessment-provenance.json) ·
[archive receipt/restoration](docs/reports/river-conditional-evaluation/assessment-archive.json).

**Accepted archive:** cache `/research/PR-391-river-conditional-efficiency/`,
[river-conditional-assessment-20261022.zip](https://drive.google.com/file/d/1wSdmfm9U3V2FfYvgPIKD0YMaCKMKDR-b/view),
1,880,831bytes, SHA256`379c09a81eae8e1edc87e1ef56a83b88de40e686dd1ca859c6efe5f06979c27c`,
manifestSHA256`c3d568c6fbc020e7c788c8cc7f9e86a1cf6106a94477ac4e0b930f2808801753`.
All77 payload members plus embedded manifest locally read back; deployed receipt
accepts Drive MD5`a5c6cc673e186691cb3b7acb619d2cf4`/size and covers79 local files.
Includes original PR390 qualification/calibration and PR391 raw expected-value
records/proofs, logs/resources, source bundles and qualified binary. External
PR388 traces/models/K50/environments/Git stores are referenced only. Both fast
cache retrieval and Drive fallback are in the receipt. Remote bytes not downloaded;
no remote SHA256/member audit. KEEP and all originals at
`bb128:/home/dberweger/river-conditional-evaluation-20261022/` remain. No deletion,
other-job/environment change, schedule or additional experiment.

## PR390 — river action-expectation fixtures and cost calibration pass

[PR390](https://github.com/dberweger2017/CFR-NLHE-6max/pull/390), proposal389.
Runtime `9998501a4a6794d7c682d39e4edb436b69e04d29`; source bundle SHA256
`1beceaf020a3a997191f426fd12ad3d0eed60a0d5631d6bd9f6b9fbc13422142`.
All116 native library tests, one native script-law test and seven focused Python
tests pass. Qualification60.58s; calibration250.17s wall/249.01childCPU-s.
All13 predeclared calibration root/profile identities match: ten installed
profiles enumerate20 continuations,9,652 states in0.01155s; three original quality
fallbacks cancel identical policies symbolically. Model/K50 startup234.20s,
profile reconstruction14.07s, sampled peak27.67GiB, CPU58/Thermistor15 56.5°C,
zero swap growth. No failure, extra convergence, policy/default change or new deal.

The frozen full inventory is384 roots,381 installations,3 quality fallbacks,
including unchanged sampled actions and all original six-permutation blocks.
The published all384 plus reproduction quote is21.67min centrally,3h42m59s
conservative reserve, **not admitted or started**. All-root verification/readout
code is prepared, with11 focused local tests passing; original runtime unchanged.
No variance-reduction, compute-efficiency or strength verdict yet.

[Report](docs/reports/river-conditional-evaluation/results.md) ·
[inventory/quote/work metadata](docs/reports/river-conditional-evaluation/calibration.json) ·
[root work table](docs/reports/river-conditional-evaluation/calibration.csv) ·
[costs/resources](docs/reports/river-conditional-evaluation/costs.json) ·
[provenance](docs/reports/river-conditional-evaluation/provenance.json) ·
[protocol](docs/river-conditional-evaluation.md).

Originals remain `bb128:/home/dberweger/river-conditional-evaluation-20261022/`,
including privileged inventory/values, source/build and raw logs/receipts.
PR388 traces, PR367/361 models, K50 and Git/environment dependencies are read-only
and retained. Archive/Drive acceptance pending; no deletion or external input copy.

## PR388 — whole-hand river integration qualifies; strength remains inconclusive

[PR388](https://github.com/dberweger2017/CFR-NLHE-6max/pull/388), proposal387.
Frozen runtime `46caeceb88d24733f393f567c2b1e2fd6300cc4d`; focal 10B seed 2026101935003,
fixed peer 10B seed 202610200601. Six declared pairs ×128 six-permutation blocks ×two arms;
all 9,216 initial hand instances independently replay and all 9,216 fresh reproductions
match byte-for-byte. No model, menu, default, training or confirmatory strength change.

- Search attempts 384/4,608 search-on hands; 381 install (8.27%). Three declared-game quality misses
  remain blueprint; 97 retained decisions use zero new solves, one continuation repeats a quality
  fallback and one encounters an omitted 3,700-chip raise (neither all-in nor cap boundary).
  Saved cap/all-in cases 21/91 separately qualify as public-path controls. Check-call/check-call
  has no intervention, so its zero sample variance is uninformative.
- Root mean0.559s/median0.430s/p951.367s/p993.057s/max3.094s. Main728.23s/12.14min,
  910.42childCPU-s; two batches load shared models/K50 for470.06s and play/write for251.48s.
  Sampled27.70GiB peak, CPU65/Thermistor15 64°C, zero swap growth. Four workers selected only
  from measured1/2/4worker cost and strategic parity. All main stage return codes 0.
- Trained-pair contrast+2.90BB/100, exploratory95%[−24.68,+30.48]; all nonzero lineup intervals
  cross zero. Rare blocks dominate squared contrasts; no pooled strength verdict. Conditional
  three-lineage primary-only5BB/100 effect scenarios take4.8–14.0h,2BB/100 takes27.7–82.6h;
  unmeasured seed variance, safeguards and qualification excluded. No automatic continuation.
- 111 native + 4 Python tests pass; 144 fixture + 144 fresh reproductions and 12 ordinary-arena parity
  hands qualify. Retained original diagnostic-idempotence preflight failure, new-clone Git
  setup failure and archive setup/receipt plumbing findings; no final hand retried.

[Report](docs/reports/river-whole-hand-pilot/results.md) · [settled readout/proofs](docs/reports/river-whole-hand-pilot/results.json) · [lineups](docs/reports/river-whole-hand-pilot/lineups.csv) · [seat coverage](docs/reports/river-whole-hand-pilot/seat-coverage.csv) · [operational analysis](docs/reports/river-whole-hand-pilot/operational.json) · [costs/resources](docs/reports/river-whole-hand-pilot/costs.json) · [provenance](docs/reports/river-whole-hand-pilot/provenance.json) · [pre-main calibration](docs/reports/river-whole-hand-pilot/calibration.json) · [conditional next-study scenarios](docs/reports/river-whole-hand-pilot/future-cost-scenarios.json).

Originals retained at `bb128:/home/dberweger/river-whole-hand-pilot-20261021{,-v2}/`,
including all failures, traces, timings, sources/build/environment and dependency pins.
Only compact reports were retrieved locally. External PR367/361 models, K50 and other
PR Git/environment dependencies remain read-only, outside the archive. No deletion.
[Archive coverage, manifest/input pins and both retrieval routes](docs/reports/river-whole-hand-pilot/archive.json).

**Drive acceptance verified October22:** main ZIP10,009,536bytes, SHA256`b97d6ee5f0269a2eda0d86105f14eb1bd2cbd8d6292e1ad12c8e4fa024e0798a`, manifestSHA256`e8361a1780d40d03029194e4fe39d44b387c94c7be9569903659fcdbae07edc3`, DriveID`1dZU0DTq2tpV7Hg5eDShKyqbEUwh5zRhT`, MD5`5616038add90cf72b033a25c9baf66bd`. CloseoutZIP7,292bytes, SHA256`50d2b8ec57e67413d75aba17431e0e08d8ccd37dfae74605c5adbe6a8b75c16b`, DriveID`1RFrA8Rm7d7EkqoZMXIjBimRAl5IemSdL`, MD5`c421c4f3468e6c01f5c5273f83fa7883`. All 387 local files covered with matching size/mtime; no uncovered files. Local ZIP/member SHA256 readback and remote MD5/size acceptance are distinct. KEEP and originals retained; no deletion.

## PR386 — retaining the opponent's minimum raise after a root bet: retained

[PR386](https://github.com/dberweger2017/CFR-NLHE-6max/pull/386). It compares `pot-jam-cap3-root-check-min-v1` with `pot-jam-cap3-root-min-responses-v1`, a single added response, on PR380's frozen 200-root development panel.
- **Shared settings:** the frozen v0.6 seed 2026101935003 10B, DCFR, the raise cap and the blueprint fallback.
- **Phases:** projected and exact beliefs at the deployment target, projected beliefs at the strict target, and a response diagnosis.
- **Verification:** every phase was reproduced exactly; source `daf39a62`.

Frozen-rule verdict on projected deployment profiles, measured under the exact full-menu law:
- **Harms:** decisions worse than the blueprint fall from **23 to 10**.
- **Median paired worst-case change:** **+0.128 BB** (164 better / 34 worse).
- **Latency:** median 0.474 s and p95 1.751 s, within the gates.

The other views:
- **Strict (199 matched pairs):** harms 28 → 13, median +0.127 BB.
- **Exact beliefs:** they change neither harm count and cost about 10× the latency.
- **Diagnosis:** the minimum-raise exposure is gone, and the remaining exposure moves one level deeper, to the opponent's minimum re-raises. Case 21, at −7.7 BB, shows the mechanism.

[Report](docs/reports/river-root-min-responses/results.md) · [per-case table](docs/reports/river-root-min-responses/cases.csv) · [summary](docs/reports/river-root-min-responses/summary.json) · [protocol](docs/river-root-min-responses.md).
**Archive:** `bb128:/research/PR-386-river-root-min-responses/`. It holds all records, logs, calibration, quote, temperatures and a source bundle; the rebuildable `source/` and `target/` are not included. ZIP `PR-386-river-root-min-responses.zip` is 270,136,649 bytes (68 files), SHA256 `3e76500fc9762c6ecc549f72fc0a8a5f8984c86ce8b3f2dcb5bf4c1d7f86d2f8`, uploaded to Drive with a receipt.

## PR384 — saved-profile river harm diagnosis verified

[PR384](https://github.com/dberweger2017/CFR-NLHE-6max/pull/384), proposal383. Measured runtime `895f853f407f6f618fce396f1a5c36c17f778941`; later rebase onto mergedPR382 has a byte-identical tree. Frozen v0.6 seed2026101935003; eight selected prior development cases0/53/69/75/79/113/137/195, not fresh confirmation. All24 original profile digests, root/work/quality/statuses reconstruct exactly. Two saved-snapshot exact-law audit passes reproduce all strategic quantities and profile hashes with zero advances; all four stages return0.

- Minimum raises after hero's own opening bet dominate the identified omitted replies in all six installed selected cases. Expanded-exact leave-one-out WC effects:79's1→2BB +2.5119BB,113's8→16BB +4.5101BB. The same1→2BB response restriction on both profiles changes75's exact-minus-projected gap−1.3353→+0.0224BB and53's−1.1201→−0.2628BB. Effects overlap, cannot be summed, and do not predict menu-expansion or population gains.
- Off-tree entries already play blueprint; swapping BP again changes no rows. Blanket on-tree BP replacement loses12.2529BB in75 and10.6349BB in53 after check/pot-bet entries. Actual137/195 remain blueprint, separate from uninstalled solver profiles; no quality threshold or work extension.
- Main859.50s/14.32min,856.99childCPU-s,three119.9–120.0s starts; sampled14.81GiB, CPU60/Thermistor15 59.5°C, no swap growth. Calibration3.60min (107native/7focusedPython), local11focusedPython pass. Pre-main quote13.68–24.58min; all counts unchanged. Readout0.1045s; wrapper maxRSS is cumulative across earlier children, not isolated readout memory. No scientific/setup/resource failure.

[Results and recommendation](docs/reports/river-harm-diagnosis/results.md) · [compact full readout](docs/reports/river-harm-diagnosis/results.json) · [eight-case comparisons](docs/reports/river-harm-diagnosis/cases.csv) · [1,118 response counterfactuals](docs/reports/river-harm-diagnosis/responses.csv) · [24snapshot pins](docs/reports/river-harm-diagnosis/snapshot-pins.csv) · [verification](docs/reports/river-harm-diagnosis/verification.json) · [costs](docs/reports/river-harm-diagnosis/costs.json) · [source/inputs/provenance](docs/reports/river-harm-diagnosis/provenance.json) · [pre-main qualification/quote](docs/reports/river-harm-diagnosis/calibration.json).

Originals remain `bb128:/home/dberweger/river-harm-diagnosis-20261021/` (`main-v1`, `readout-v1`, `calibration-v1`, source/bundle/binary/logs); 24 float64 snapshots total 26,435,977 bytes and stay off Git. PR382/380 Git object stores, parent records, original model/K50 remain protected dependencies. Only compact derived files were retrieved locally; no originals or other jobs were modified or deleted. PR384 is merged. The model, historical harms and both convergence misses remain unchanged; this diagnosis launched no optimization, menu expansion, arena or defaults.

**Archive verified October 21:** cache `bb128:/research/PR-384-river-harm-diagnosis/`; ZIP `PR-384-river-harm-diagnosis.zip`, 9,467,380 bytes, 88 evidence files + 2 metadata members, SHA256 `252455dd7e415243a4e8474edcb7212ec89357899e37c955069a3ce774f1c551`. Current Drive ID/size/MD5 match the receipt; all local members and evidence SHA256s match, including all 24 main snapshots. [Drive, receipt hashes, coverage and retrieval](docs/artifacts/river-search-archive-receipts-20261021.md#pr384). Original source/build/environment and protected dependencies remain outside this archive.

## PR382 — exact modeled river beliefs verified; latency and every-root gates fail

[PR382](https://github.com/dberweger2017/CFR-NLHE-6max/pull/382), proposal381. Measured source `e2a91181f77d9c5b0a4de545bccbe498391875fe`, analysis-only `49f49fc3`; frozen v0.6 seed2026101935003 and PR380's reused200-root development panel, not fresh confirmation. All seven stages return0 and20controls/400projected/200exact records independently reproduce strategic fields. Leaf error1.64e-14BB, same-profile quality error3.80e-12BB; dense oracle also checks all600capped profiles. Original400projected outputs exactly match PR380.

- Actual deployment-profile/full-menu exact-law audit: menu change improves hero absolute worst-case value175/200, worsens23, ties2; paired median+0.1569BB, worst harm−2.6549BB. Blueprint regressions46→23, including two new ones. Different diagnostic/accuracy from prior strict counts.
- Exact solving improves capped exact-law qualification147→198/200, but median3.567s/p9513.229s fails speed and original137/195 still fail every-root quality. Exact versus projected expanded WC improves105/worsens93/ties2, mean+0.0225BB;23blueprint regressions remain. No strength/default claim. All1,482exact retained rows verify with zero new solves.
- Main39.21min/3.0748childCPUhours,22model startups, sampled74.80GiB, CPU71/Thermistor15 81.5°C, no swap growth.103native/6remote focused Python;9final local readout/driver tests pass. Fixed64-sweep controls show1.91×median paired dense/prefix cost ratio, not a projected-solver speedup or historical matched-convergence belief-gate pass.

[Report and conditional90–180min pilot quote](docs/reports/river-exact-beliefs/results.md) · [compact settled results](docs/reports/river-exact-beliefs/results.json) · [both-law/both-player case audits](docs/reports/river-exact-beliefs/cases.csv) · [original miss curves](docs/reports/river-exact-beliefs/convergence-misses.csv) · [verification](docs/reports/river-exact-beliefs/verification.json) · [costs](docs/reports/river-exact-beliefs/costs.json) · [provenance/retention](docs/reports/river-exact-beliefs/provenance.json) · [pre-main calibration/quote](docs/reports/river-exact-beliefs/calibration.json).

All originals remain `bb128:/home/dberweger/river-exact-beliefs-20261021/` (`main-v1/`, `readout-v3/`). Setup-v1 bundle-ref failure is retained. Post-success reporting wrapper exit127 (`/usr/bin/time` absent) is preserved; saved-data analysis recovered with Python accounting, with no measurement repeated. PR380 source Git object store, panel/deployment/proofs, original model and K50 remain protected read-only dependencies. Only compact reports were retrieved to the ignored local path in provenance. PR382 is merged; original roots/dependencies remain, with no deletion or archive restoration claimed. No pilot, training, arena or new default follows automatically.

**Archive verified October 21:** cache `bb128:/research/PR-382-river-exact-beliefs/`; ZIP `PR-382-river-exact-beliefs.zip`, 3,229,811 bytes, 100 evidence files + 2 metadata members, SHA256 `425c2152222167d486eedc5ef7c2fb61410690bd31b454473757cb8be15aad1f`. Current Drive ID/size/MD5 match the receipt; all local members and evidence SHA256s match. [Drive, receipt hashes, coverage and retrieval](docs/artifacts/river-search-archive-receipts-20261021.md#pr382). Original source/build/environment and protected dependencies remain outside this archive.

## PR380 — fresh river panel, exact retained continuation, belief gate failure

[PR380](https://github.com/dberweger2017/CFR-NLHE-6max/pull/380), proposal379. Measured source `0bb9c621cbf5f4d89bed9fc92d0419fb9825ea66`, readout-only `dfa8da42c4c6a0f40cc1d70c8a8280a529ddc00b`. Frozen v0.6 seed2026101935003; two fresh5,000-hand traces,200 sampled first-river roots,20 preselected pot-stratified controls. No arena, training or defaults.

- Strict199/200 matched pairs:181 improve/18 worsen; median opponent full-menu gain0.7433→0.3152BB, paired median reduction0.1755BB. Blueprint regressions56→32, including three new; worst paired harm2.1285BB. These are modeled engineering diagnostics, not whole-hand strength.
- Candidate allocation2,961/2,961 and retained installation198/200; deployment median0.360s/p951.345s passes, every-root quality198/200 fails. Retained1,482 exact profile rows, zero new solves.
- Both belief solves qualify on20/20 at0.01BB, but nine fail the unchanged0.05BB excess gate. Worst1.07138BB; large-pot stress strata fail most. Not a population failure-rate estimate.
- All16stages0; strategic results reproduce, traces byte-identical and every initial hand independently replayed. Main77.84min/11.4675CPUhours; sampled73.43GiB, CPU74/Thermistor15 95.5C, no swap growth. Preserve pre-science missing-cargo calibration failure. Native94/focused Python8 qualification pass; initial full CI legacy disk failures and hosted-runner space fix documented.

[Report and conditional pilot quote](docs/reports/river-continuation-qualification/results.md) · [compact verified results](docs/reports/river-continuation-qualification/results.json) · [200 cases](docs/reports/river-continuation-qualification/cases.csv) · [belief controls](docs/reports/river-continuation-qualification/belief-controls.csv) · [verification](docs/reports/river-continuation-qualification/verification.json) · [costs](docs/reports/river-continuation-qualification/costs.json) · [source/binary/input pins](docs/reports/river-continuation-qualification/provenance.json).

Originals `bb128:/home/dberweger/river-continuation-qualification-20261021/`: main-v1, readout-v1, both calibration attempts, frozen source/bundle/binaries/logs retained. Prior PR367 model/K50 inputs remain untouched. PR380 is merged; no originals were cleaned up or deleted. The original recommendation was bounded belief engineering before a longer strength study, with no automatic follow-up.

**Archive verified October 21:** cache `bb128:/research/PR-380-river-continuation-qualification/`; ZIP `PR-380-river-continuation-qualification.zip`, 6,911,055 bytes, 97 evidence files + 2 metadata members, SHA256 `4727ffe84d145d961c90b5be1461d880d8b18528c8bc86664de1eb85eb43cbf1`. Current Drive ID/size/MD5 match the receipt; all local members and evidence SHA256s match. [Drive, receipt hashes, coverage and retrieval](docs/artifacts/river-search-archive-receipts-20261021.md#pr380). Original source/build/environment and protected dependencies remain outside this archive.

## PR377 — one minimum opening bet reduces selected-case river vulnerability

[PR377](https://github.com/dberweger2017/CFR-NLHE-6max/pull/377), measured source `a8078b9d14addc721d1567ff15230cc47c7049cc`, frozen comparison SHA256 `efb768b8fc128ec9c41b3ef2e6a9b53c42ef7e6785e3f8f493faed596b88ee50`. Twenty selected diagnostic observations, unchanged v0.6 seed 2026101935003, cap3 versus only the opponent's minimum opening bet immediately after hero's root check. Same projected beliefs, DCFR, raise cap and blueprint fallback.

- Nineteen matched-accuracy pairs qualify; one remains inconclusive. Opponent full-menu gain improves on 14 and worsens on five; paired median reduction 0.4163 BB. Regressions versus blueprint-only fall 9→4 (six removed, one new). This is selected-case engineering evidence, not population benefit or strength.
- Deployment-target median latency 0.300→0.380 s, p95 1.951→2.692 s; each arm reaches that quality target on 18/20. Strict-target median latency 1.135→2.285 s. Maximum tree size 39→51 nodes. No arena, training or defaults.
- Successful run: 173.78 s wall including 129.82 s loading/startup, 14.09 child CPU-minutes, sampled family RSS 72.94 GiB, CPU/Thermistor15 peaks 71/73.5 C. All 40 strict and 40 deployment records verify; the baseline reproduces the prior diagnosis exactly. Native88/Python3 qualification and release build pass.
- Preserve the pre-solve 4,096-versus-8,192 validation refusal (131.34 s including load), its source/binary/logs, and the corrected successful attempt; no scientific outcome was retried or target extended.

[Report](docs/reports/river-search-round2/results.md) · [frozen settings](docs/reports/river-search-round2/comparison-config.json) · [20-row CSV](docs/reports/river-search-round2/comparison.csv) · [compact results](docs/reports/river-search-round2/comparison-summary.json) · [verification](docs/reports/river-search-round2/verification.json) · [cost/failure receipts](docs/reports/river-search-round2/costs.json).

Originals: `bb128:/home/dberweger/river-search-round2-20261021/`. Successful outputs `comparison-v2/`, supervision `comparison-run-v2/`, measured source `comparison-source-a8078b9d/`; failed pre-solve attempt `comparison-v1/`, `comparison-run/`, `comparison-source-1e3581cf/`, with both targets/qualification directories and source bundles retained. Retrieve compact evidence from those paths with `scp`; retain the original frozen PR367 model/K50 inputs at their existing paths. At-rest copy: `bb128:/research/PR-377-river-search-round2/`. Both archives are uploaded to Drive, each with a receipt:
  - **Diagnosis:** `PR-377-river-search-round2.zip`, 20,572 bytes, SHA256 `3662ee99792eb20c88d4e384aa4f87d8c5ba11f7d3d5e979e9ed1b1ac35eaa44`. It holds the diagnosis outputs, frozen set, launch script and logs.
  - **Comparison:** `PR-377-river-search-round2-comparison.zip`, 98,734 bytes, SHA256 `bc8e795ae2584d8077b24df13e5c6fa6ccbc4d3ea7ad79284b913e097f8488e9`. It holds both comparison attempts with their supervision, qualification, run scripts and source bundles.
  - **Rebuildable files stay in the originals folder only:** the full source checkouts, build targets and test environment (about 0.85 GB). Existing PR350/355/357/367 inputs and other jobs remain untouched.

## PR376 — v0.6 river search round 1: capped search solved fast; full menu and beliefs fail

[PR376](https://github.com/dberweger2017/CFR-NLHE-6max/pull/376). This is a partial engineering qualification; concurrency and retained-strategy reuse are deferred, and no strength match was run.

- **Setup:** frozen v0.6.0 seed 2026101935003 10B. Panels come from three fresh 10,000-hand self-play traces (one dev, two held-out).
- **Frozen configuration:** cap-3 search menu, DCFR (1.5, 0, 2) stopping at the quality target by 2,048 sweeps, committed before the held-out run.
- **Held-out coverage:** 5,580 / 5,580.
- **Latency:** median 0.278 s, p95 0.979 s.
- **Capped-game quality:** 598 / 600 (fail).
- **Beliefs:** 23 / 40 exact-joint controls within 0.05 BB (fail). The excess is about 0.6% of the pot.
- **Full menu, reported separately:** the deployed policy is more exploitable than the blueprint on 143 / 600 decisions.

[Report](docs/reports/river-search-round1/results.md) · [Frozen configuration](docs/reports/river-search-round1/frozen-config.json) · stage summaries in the same folder.
Originals and at-rest copy: `bb128:/research/PR-376-river-search-round1/` (traces, every per-decision record, launch scripts, logs, temperatures, the interrupted control file). ZIP `PR-376-river-search-round1.zip` is 8,673,018 bytes, SHA256 `8ae4a961e89c08849ff23d306b9af92c31a258bcb811134ebede3efa103e04ff`, uploaded to Drive with a receipt.

## PR375 — legal river pilot: numerical cause identified; complete decisions remain costly

[PR375](https://github.com/dberweger2017/CFR-NLHE-6max/pull/375), issue374.
Measured source `bc1bb630f64918483b23928b843bf2ce82dfa244`, frozen v0.6.0
seed2026101935003, six synthetic roots, 16/64/256 sweeps with three repetitions
and one1024-sweep reference per supported root. All stages return0; 331.54s
including260.91s model+K50 load. Sampled family peak14.81GiB; CPU64 C/Thermistor15
55.5 C maximum. Three roots supported; two allocation rejections and one zero
modeled own-reach state retained. The801-node full-menu tree costs1.92s at64
and7.45s at256; small near-all-in controls cost114–141ms at64. No arena/defaults.
The exact rational oracle proves the first divergent prepared regret row is a
tie; float64 reduction noise changes later regret-matched strategies. Original
PR37334/36 quality screen remains unchanged. Folded histories/removal enter an
explicit projected belief law; measured projection TV4.05–8.07% is not safety.

[Report/conditional quote](docs/reports/live-river-pilot/results.md) ·
[Measurements](docs/reports/live-river-pilot/measurements.csv) ·
[Compact data/code/model pins](docs/reports/live-river-pilot/results.json) ·
[Numerical review](docs/reports/live-river-pilot/numerical-review.json) ·
[Rational proof](docs/reports/live-river-pilot/rational-proof.json) ·
[Stage/resource proof](docs/reports/live-river-pilot/verification.json).
Originals: `bb128:/home/dberweger/live-river-pilot-20261020/`. Model/K50 inputs
remain read-only at their existing PR367/qualification paths. Setup/source
prerequisite refusals and the stale-module test import failure are retained;
no frozen-model science was retried. At-rest/archive coverage is recorded by
[retention receipt](docs/reports/live-river-pilot/retention.json). Verified at-rest
copy: `/mnt/data2tb/research-cloud/PR-375-live-river-pilot`; 50 files / 179,355,124 bytes.
ZIP `live-river-pilot-evidence.zip` is 178,276,486 bytes, SHA256
`6ba0de79aa8f33e0ac5f15c98a57e19f44efa267edb3348e942c2b55bfd535ea`; embedded manifest SHA256
`17efb51965b464708d8f1405866cf2a6c0490f0654a844c4e17be1a6b1c96504`. Every copied file and ZIP member passes
local SHA256 readback. Drive upload/acceptance is pending while the separate
v0.6.0 publication transfer continues; no cloud object ID or retrieval success
is claimed. Retrieve from the at-rest path or retained NVMe root until an actual
Drive receipt exists. No deletion or other job changes.

## PR373 — prepared native river prototype, numerical checks pass; quality screen34/36

[PR373](https://github.com/dberweger2017/CFR-NLHE-6max/pull/373), issue372.
Clean measured source `7e905da4be0c640e6518f2b68eaf330104e81788`: twelve cases,
16/64/256 sweeps, three native repetitions. Complete fixed grid72.48s;
full1,081-holding solving30.89–36.11× faster than the dense Python reference,
43.00MiB native-child high-water RSS. Maximum leaf absolute error1.63e-13BB.
All identical-profile value/gradient/average/best-response checks pass;75native
library tests and58focused Python tests pass. Full-range quality18/18; overall
quality agreement34/36 and `quality-threshold-not-met` remain explicit. The two
small-range discrepancies are one worse and one better at fixed work.

[Report](docs/reports/native-river-prototype/results.md) ·
[Compact JSON/source pins](docs/reports/native-river-prototype/results.json) ·
[All36 measurements](docs/reports/native-river-prototype/measurements.csv) ·
[Retained evidence/test proof](docs/reports/native-river-prototype/verification.json).
NVMe originals: `bb128:/home/dberweger/native-river-prototype-20261020/`;
verified at-rest copy: `/mnt/data2tb/research-cloud/PR-373-native-river-prototype/`.
All earlier qualification stops, smoke runs, source bundles, exact binary and
logs remain retained. ZIP/Drive acceptance is pending; no deletion or completed
cloud archive is claimed. The concurrent release upload and existing models,
environments, inputs and live search remain unchanged. No whole-decision latency,
15ms target, playing-strength or adoption claim follows.

## v0.6.0 publication authorization and source binding

The owner approved publication on October 20, 2026. PR369 merged
`1faacabf710dd6f1d73f368ee740831fec6e0878` after all five checks passed.
The documentation follow-up records that approval before tagging; model and
runtime source are unchanged. Fresh approved manifests must name the reviewed
release source rather than modify the retained prepared manifests in place.
The [release page](https://github.com/dberweger2017/CFR-NLHE-6max/releases/tag/v0.6.0)
will record actual per-asset upload/readback status. The dedicated public
[Drive release folder](https://drive.google.com/drive/folders/1H2MVAmOHHku1LhmZtxbkVYN3LyP8Xz0j)
was created and its public reader permission verified; at this source commit it
contains no models. This is not an upload or research-archive acceptance claim.
All payload operations originate on bb128; private journals and support artifacts
remain excluded. [Checklist](docs/releases/v0.6.0/READINESS.md).

## PR369 — v0.6.0 release preparation, exact model/runtime checks pass

[PR369](https://github.com/dberweger2017/CFR-NLHE-6max/pull/369), proposal368,
follows the owner-authorized PR367 merge `606bfc58`. Frozen implementation
`3b43d05c24b8ec661c416568679d661518a9bb8d` prepares all three qualified 100 BB
10B averages as exact float64 binaries in 42 parts. All three reconstruct to
their fixed PR361/367 SHA256s; 36 human/spectator integration hands replay before
and after journal restart, with one shared table per model, privacy, restricted
sizing and chip conservation. All 14 stages return0; 66.46min wall,
27.33 child CPU-minutes, sampled peak14.53GiB, CPU57°C/Thermistor15 57°C.
No new strength estimate, training, defaults, release tag or publication.

[Report](docs/releases/v0.6.0/verification/qualification.md) ·
[Compact receipt, complete model/part/source pins](docs/releases/v0.6.0/verification/qualification.json).
Working root `bb128:/home/dberweger/v060-release-20261020-pr369/qualification-v2`;
physical cache `/mnt/data2tb/research-cloud/PR-369-v060-release/qualification-v2/`:
81 unique files /89,046,108,651 bytes verified by copy/readback, with original
working paths accessible as symlinks (use physical paths for the strict bundle
verifier). Private journals, reconstructed models and parts stay off Git.
All old PR350/355/357/361/362/367 inputs are read-only and unchanged.

The first setup's successful12.2s native build and missing-pytest failure before
model work remain under `qualification-v1`; v2 reused the successful binary.
108 support files plus exact280,360,960-byte source TAR are verified under
`PR-369-v060-release/support-v1/`. Copy-manifest SHA256
`9861d1133b36bbb63fa035c6cf7f43e6f35ce69b533931e4ee22e7f2491efff5`;
source TAR SHA256 `8e89ed38576277ed1bef60c54671ce73b0c99ba9563764f09601a8a3f1603be7`.
All originals retained. ZIP/Drive archive acceptance and public release links
remain pending, with no eviction/deletion or remote-acceptance claim. Restore
from the physical cache while present; Drive fallback is pending a verified
archive/receipt, rather than an assumed folder. Planned public Drive whole-model
links will supplement GitHub split downloads with the same model hashes.

## PR367 — fresh v0.6 acceptance complete, all30 gates pass

[PR367](https://github.com/dberweger2017/CFR-NLHE-6max/pull/367),
[proposal366](https://github.com/dberweger2017/CFR-NLHE-6max/issues/366),
[prospective protocol](docs/nplayer-v06-acceptance.md),
[results and caveats](docs/reports/nplayer-v06-acceptance/results.md),
[compact proofs](docs/reports/nplayer-v06-acceptance/results.json),
[all30 gates](docs/reports/nplayer-v06-acceptance/gates.csv),
[58 stage costs](docs/reports/nplayer-v06-acceptance/costs.csv),
[seats/positions](docs/reports/nplayer-v06-acceptance/seats-and-positions.csv),
[lookup counts](docs/reports/nplayer-v06-acceptance/lookup-counts.csv),
[cross coverage](docs/reports/nplayer-v06-acceptance/cross-coverage.csv),
[launch/qualification](docs/reports/nplayer-v06-acceptance/launch.md).

Main-v1 completed October20 at14:31:12UTC /16:31Madrid, no failure/retry,
all58stagesRC0. All36 cases independently replay2,635,776 initial hands and
exactly reproduce the same count. All24absolute-profit,3own-checkpoint and
3cyclic lower-bound tests pass in the predeclared one-sided family30.
No training, release/default change or merge. PR357 relative adverse evidence
and its failed scripted safeguard remain unchanged beside fresh acceptance.

Frozen runtime7f36a93aae7d43d1912d9a93eddd78ca0d4430c5, source-v2/769pins;
config3c711be0c8d05e3750498a59bff8b80887594decf52f3295c010333894b898a9.
Source settled result200,999bytes/SHA256
15c573e88d9b3b3c9ab81f6f3150eff6b91d577b6aa26fdad0a2af3045f32453.
3.476h wall,2.237childCPUh; sampled peak27.69GiB, CPU69/Thermistor15 67°C.

Owned root `bb128:/home/dberweger/nplayer-v06-acceptance-20261020/main-v1/`;
all source/fixture snapshots, original inputs and partial locations retained.
224unique verified staged files/112,380,112,386bytes at
`bb128:/mnt/data2tb/research-cloud/PR-367-nplayer-v06-acceptance/main-v1/`,
with original paths accessible; metadata/mass/source also retained on NVMe.
Previous PR350/355/357/361/362 inputs untouched/read-only. Rawtrace/model files
stay offGit. Final ZIP/manifest/member readback/Drive acceptance **pending**;
`gdrive:PR-367-nplayer-v06-acceptance/` is a future fallback, not an accepted
restoration claim. No deletion/cleanup. Native river remains a separate follow-up.

## PR362 — matched-state diagnosis complete; aggregate cause unresolved

[PR362](https://github.com/dberweger2017/CFR-NLHE-6max/pull/362), proposal360,
[protocol](docs/nplayer-matched-regression.md),
[results and limits](docs/reports/nplayer-matched-regression/results.md),
[compact proofs/receipts](docs/reports/nplayer-matched-regression/results.json),
[all64 conditional contrasts](docs/reports/nplayer-matched-regression/contrasts.csv),
[street/position/visible-strength groups](docs/reports/nplayer-matched-regression/matched-groups.csv),
[20 stage costs](docs/reports/nplayer-matched-regression/costs.csv),
[dated launch](docs/reports/nplayer-matched-regression/launch.md).
Runtimeb7214c13 completedOct20,10:14:29UTC; rootsettled/nofailure/all20RC0.
1,970 matched states across two fixed lineages;32 selected decisions, each32
discovery+512heldout worlds, all reproduced. Two local10B root improvements
clear bounded family intervals under both continuations;30 inconclusive,
no conclusively negative root mixture. One selected alternative clears zero.
Heldout random/TAG betting/raising falls4.1–4.3pp;98.38% sampled states have
positive mass in both. No causal attribution of aggregate regression/Nash claim.
Thirty verified new-owned staging records/74.41GB retained under
`bb128:/mnt/data2tb/research-cloud/PR-362-nplayer-matched-regression/main-v1/`,
with accessible original NVMe paths. Previous inputs/source/partials/raw
evidence retained. ZIP/Drive acceptance and future fallback
`gdrive:PR-362-nplayer-matched-regression/` pending; no deletion/remote retrieval
claim or default/release adoption. PR ready for owner review, not auto-merged.

## PR361 — exact mature parity; 1.75–1.82× loads and 1.95× reusable job

[PR361](https://github.com/dberweger2017/CFR-NLHE-6max/pull/361),
[protocol](docs/nplayer-inference-validation.md),
[results and limits](docs/reports/nplayer-inference-validation/results.md),
[compact proofs/receipts](docs/reports/nplayer-inference-validation/results.json),
[all12 loads](docs/reports/nplayer-inference-validation/loads.csv),
[33 stage costs](docs/reports/nplayer-inference-validation/costs.csv),
[dated launch/provenance](docs/reports/nplayer-inference-validation/launch.md).
Runtimec06fc565 completedOct20,08:53:01UTC; all33stagesRC0/no failure.
Two250,001,069-row audits and884,736 cross-format initial hand rows exactly
match; reproduction/replay pass. Predeclared2× native-load gate fails;
whole-job gate passes (635.43→325.99s), peak evaluator65.94→27.65GiB.
Conversion+audit21.45min separate; binary pair28.30GB vs11.84GB gzip.
76 verified new-owned staging records/52.74GB retained under
`bb128:/mnt/data2tb/research-cloud/PR-361-nplayer-inference-validation/main-v1/`,
accessible at original NVMe paths. Protect active PR362 dependency and all old
inputs/partials. ZIP/Drive acceptance and fallback
`gdrive:PR-361-nplayer-inference-validation/` remain pending; no remote retrieval
claim, deletion, default or new strength result.

## PR359 — exact binary inference, local qualification only

[Merged PR359](https://github.com/dberweger2017/CFR-NLHE-6max/pull/359),
[proposal358](https://github.com/dberweger2017/CFR-NLHE-6max/issues/358),
[format/commands](docs/nplayer-binary-inference.md),
[report and mature quote](docs/reports/nplayer-binary-inference/local-qualification.md),
[compact execution/accounting receipt](docs/reports/nplayer-binary-inference/local-qualification.json),
[six alternating loads](docs/reports/nplayer-binary-inference/loads.csv).

October20 owner authorized implementation and small local qualification.
Final generated100k-row/380k-value fixture: 3.16× median validated load speedup,
about21% lower per-child peak RSS, 1.62× lookup-plus-digest time, 1.15× logical
file bytes. All stored float bits and probe digests match. 63 native library,
4 mass-helper and3 CLI tests pass; final reader changes recheck the4 binary test
groups. These local figures are not mature performance/strength/default claims.
The owner subsequently accepted the90–150min quote and new-output staging;
the completed mature result belongs to PR361 above. Old inputs stay unchanged.

Owned ignored Mac evidence:
`/Users/dberweger/Local/cfr-nplayer-binary-inference-20261020/results/nplayer-binary-inference-20261020-local-v4/`.
Contains generated source/binary fixtures, queries, per-child stdout/stderr and
receipt; all binary/source/derivative/execution-file SHA256 pins are in compact
JSON. Earlier development fixtures remain in adjacent local-v1/v2/v3 roots;
no failures are concealed or samples pooled. Source implementation is this PR;
no model, raw trace or binary enters Git.

Future owning cache namespace is `PR-359-nplayer-binary-inference` under
`bb128:/mnt/data2tb/research-cloud/` and `gdrive:`. Cache copy/ZIP/member-readback/
Drive acceptance are **pending**, so neither is claimed as a current retrieval
source. Retain local originals. After archival, a receipt will identify exact
members, hashes and both bb128-cache and Drive restoration paths. No deletion,
cleanup, other open PR root or existing PR350/355/357 input was modified.

## PR357 — completed independent 100 BB 3B→10B confirmations

[PR357](https://github.com/dberweger2017/CFR-NLHE-6max/pull/357),
[proposal356](https://github.com/dberweger2017/CFR-NLHE-6max/issues/356),
[protocol](docs/nplayer-bb100-seed-confirmation.md),
[launch/readiness](docs/reports/nplayer-bb100-confirmation/launch.md),
[compact source/proof/resource receipt](docs/reports/nplayer-bb100-confirmation/launch.json).
Owner-authorized launchOctober19,22:16:02UTC /October20,00:16:02Madrid, PID561159.
Root`bb128:/home/dberweger/nplayer-bb100-confirmation-20261020/main-v1/`;
frozen upstreamedd5bc767bdeea6bc41e695bbe2cc0f089042f62, independently committed
source-v3snapshot312a33b6f99977c618b19ba00fafe1ab015b4001 with700matching
controller/config file hashes. ConfigSHA256
`6d15cb8b9630eb0e22665d50cd35de68aa2f3dd7b3e0614d5093fa5372b523b0`.
SourcearchiveSHA256`05cb04fe18ca7e0db46134d9596dc759e5a0210d4899ab00929473b7e32b8f4c`.
Later evidence commits do not change the frozen snapshot.

Verified completion October20,02:35:55UTC /04:35:55Madrid: all18stages returned0,
all42cases verify2,064,384initial+2,064,384reproductionhands, fourfullaudits pass.
Fresh primary family95 gains+35.79[+25.68,+45.91] and+31.49[+20.33,+42.66]BB/100;
cyclic safeguards pass, script/mixed safeguards fail. No final retry/adoption/merge.
[Final report](docs/reports/nplayer-bb100-confirmation/results.md),
[compact proofs/endpoints/costs/relocation hashes](docs/reports/nplayer-bb100-confirmation/results.json),
[strength](docs/reports/nplayer-bb100-confirmation/strength.csv),
[training](docs/reports/nplayer-bb100-confirmation/training.csv),
[seats/positions](docs/reports/nplayer-bb100-confirmation/seats-and-positions.csv),
[lookup counts](docs/reports/nplayer-bb100-confirmation/lookup-counts.csv).
Compact retrieval evidence is ignored locally at
`/Users/dberweger/Local/cfr-nplayer-bb100-confirmation-20261019/results/pr357-completed-20261020T0449/`;
input SHA256s and exact remote source paths are in finalresults.json.
232new files/82,498,076,625bytes were verified-staged under the owned HDD namespace.
No Research-Cloud ZIP/Drive acceptance; all source/failure/model/trace roots retained.

Freshqualification-v2 and fullfixture-v2 pass47focusedtests, realK50 historical/
resumed checkpoint/export parity,216initial+repeat diagnostic hands,120legacy
trajectory matches, then504initial+504exact reproduction hands across42cases,
allinitial independently replayed,232verified staged files and9cross-policyloads.
Priorfixture-v1's readout-phase failure, partial-clone/import-path setup errors
and all source/fixture/cache roots are retained; no final training ran there.
The compact receipt pins exact qualification/fixture/control paths and hashes.

New-owned cache namespace`PR-357-nplayer-bb100-seed-confirmation` under
`bb128:/mnt/data2tb/research-cloud/`; approved staged main members retain
`main-v1/<original-relative-path>`. After each completed phase, per-file
`main-v1/relocations.jsonl` records SHA256/bytes/mtime and restoration destination
before atomically replacing an NVMe pathname with its verified destination
symlink. Owner explicitly authorized this open-PR relocation for NEWoutputs;
existingPR350/355 model/build/venv inputs are unchanged protected dependencies.
No Drive archive/upload acceptance or deletion is claimed.

Restore an exact selected member with
`rsync -a bb128:EXACT_RECORDED_HDD_DESTINATION FRESH_IGNORED_DIRECTORY/`
and verify its recorded SHA256. Controls and nonstaged outputs remain in the
NVMe main root; retrieve compact receipts with
`scp bb128:EXACT_CONTROL_FILE FRESH_IGNORED_DIRECTORY/`.
Research-Cloud ZIP/Drive archival pending. Keep all failures/partials and owned
cache files, live source/configs, models and raw traces while this PR is open.

## PR355 — completed fixed100BB3B→10B comparison

**Verified completion October19,21:21:05UTC:** all five measured stages returned0,
both250,000,475-row audits passed, all18cases passed exact reproduction and
independent replay:884,736initial plus884,736repeat hands. Primary mean-oriented
singleton gain+28.40[+18.98,+37.81]BB/100. Fixed3B+pot-pressure also clears zero
after eight-panel adjustment; random/random+TAG have adverse pointwise signals
with adjusted intervals crossing zero. One training seed/host; no automatic
adoption/release/merge or additional compute. [Final report](docs/reports/nplayer-bb100-10b/results.md),
[derived compact readout](docs/reports/nplayer-bb100-10b/results.json),
[completion/provenance/resources/source hashes](docs/reports/nplayer-bb100-10b/completion.json),
[strength](docs/reports/nplayer-bb100-10b/strength.csv),
[all positions](docs/reports/nplayer-bb100-10b/seats-and-positions.csv),
[lookup counts](docs/reports/nplayer-bb100-10b/lookup.csv),
[matched transitions](docs/reports/nplayer-bb100-10b/matched-transitions.csv),
[paths with replay references](docs/reports/nplayer-bb100-10b/paths.csv).

Raw owned root`bb128:/home/dberweger/nplayer-bb100-10b-20261019/main-v1/`
remains unchanged. Frozen controllerecb08ada/nativeb9882e7e and original
configSHA256`eb43aa2598151eb291441552e52b1e73915a9a218de8049f8d3645c846cee856`.
10Bcheckpoint`candidate/10000000000.gz`,11,009,014,184bytes,
SHA256`788e75acf8b98d88518faf3da683048ec05604ba001c8a59bb1ec5f740b52b80`;
full average`candidate/10000000000-average.gz`,6,230,067,388bytes,
SHA256`a85364b71c478be213e0356c5201911755228c864472427b64699346191facbd`.
Same membership SHA256 as immutablePR3503B input, with10,000,009,599nodes.
Original raw settled result925,548bytes, SHA256
`41cffb0c7b131358b7b3906bb540cb12116f22da5200dcb0b99edc1612e83bd3`.

Compact JSON/proofs only were retrieved into ignored
`results/pr355-final-20261019T2125/compact/`; every source file matches its
indexed SHA256. Regenerate all report tables with
`python3.11 docs/reports/nplayer-bb100-10b/summarize.py FRESH_COMPACT_SOURCE FRESH_OUTPUT`.
Exact source-relative paths/hashes are in the completion receipt. Retrieve
selected files with`rsync -a bb128:EXACT_REMOTE_FILE FRESH_IGNORED_DIRECTORY/`,
preserving relative paths and verifying their indexed SHA256 before use.
This does not retrain, re-evaluate or duplicate engine replay.

Whole wall72.77min; extra7Bactive25.04min; peak sampled66.03GiB;
CPU/Thermistor15max74/91.5°C; no thermal/scientific failure. Supervisor544891
exited and both study/normal compute mutexes are free at closeout. Initial
network timeouts were local Tailscale connectivity, not an interrupted study.
The initial Cargo/PATH setup failure, qualification fixtures and all raw logs,
models,6.31GBtraces, sidecars and sources stay on bb128; partial local
report-generation output is retained in the ignored retrieval directory.
PR355 is open: its roots and PR350/352/353 dependencies remain protected.
Archive namespace`PR-355-nplayer-bb100-10b`; HDD/Drive archive/acceptance pending.
No new scientific evidence is copied to the HDD, uploaded or deleted by this
closeout. No new timer, another seed or other campaign is started.

The owner-requested post-hoc script-behavior audit reads all196,608 existing
initial random/check-call hands (blueprint identity only), with no new games.
[Counts and exact trace pins](docs/reports/nplayer-bb100-10b/script-behavior.json),
[reproducer](docs/reports/nplayer-bb100-10b/script_behavior.py),
[interpretation in final report](docs/reports/nplayer-bb100-10b/results.md#why-do-returns-fall-against-random-and-check-call).
Remote compact result:
`bb128:/home/dberweger/nplayer-bb100-10b-20261019/posthoc-script-behavior-v1/script-behavior.json`,
SHA256`4b18f51bd4a68704df415ae8a1fbdfee40d59f7b60f72945d44251a118f69807`.
Retrieve only that file via`scp bb128:EXACT_REMOTE_FILE FRESH_IGNORED_DIRECTORY/`
and verify SHA256. Local identical compact copy is in ignored
`results/pr355-final-20261019T2125/script-behavior.json`.
One-core wall13.81s is additional descriptive-analysis cost. Original roots,
trace bytes and all predeclared strength results stay unchanged; archival pending.

## bb128 NVMe evidence relocation — October19,2026

The owner explicitly requested moving previous rounds' evidence to the2TB
drive. Current GitHub checks show PR339/340/342 merged. **46.265GB /19,893files**
are SHA256-verified at both source and HDD destination before releasing only
the matching NVMe copies. NVMe free space is now**64.360GB**
(observed gain46.270GB). [Report](docs/artifacts/nvme-relocation-20261019.md),
[compact exact-path/manifests/runtime receipt](docs/artifacts/nvme-relocation-20261019.json),
receiptSHA256`feab7991d204381caa9cfea4bb490934b247ac66a9c33d57ceb70d364df47b5b`.

Destinations under`bb128:/mnt/data2tb/research-cloud/` are
`PR-339-nplayer-storage-benchmark/roots/`,
`PR-340-nplayer-fast-strength-study/roots/` and
`PR-342-nplayer-blueprint-promotion/roots/`, retaining original root names.
The receipt maps all13root/subdirectory relocations. Original NVMe paths now
resolve through compatibility symlinks. Full file inventories, copier, checked
PR statuses and initial process-inspection preflight failure remain in
`.storage-receipts/nvme-relocation-20261019T195815Z/`. Each destination hasKEEP.
PR340 main-v5's small controls also have a verified HDD copy; original controls
and the shared runtime stay on NVMe. No PR350/352/353/355 root/input, shared
Git/K50 table, other process, schedule or machine setting was moved or changed.

Restore selected evidence with`rsync -a bb128:EXACT_HDD_DESTINATION/ FRESH_IGNORED_DIRECTORY/`
and verify the relevant indexed manifest/memberSHA256s before use. These
locations supersede earlier local-retention notes below; historical original
paths keep working. **Drive archival/upload acceptance remains pending** for
these relocated roots; no Drive restoration link, upload or purge is claimed.
This specific owner-authorized local relocation does not expand the standing
original-deletion policy. The HDD copy must be retained. The owner separately authorized PR355 launch
during final disk sync; it started20:08:19UTC asPID544891, with its original
configuration hash and working runtime confirmed.
[Launch receipt](docs/reports/nplayer-bb100-10b/launch.json).

## PR355 — historical qualification and launch record

[PR355](https://github.com/dberweger2017/CFR-NLHE-6max/pull/355),
[proposal354](https://github.com/dberweger2017/CFR-NLHE-6max/issues/354),
[protocol](docs/nplayer-bb100-10b-study.md).
The owner-authorized main campaign launchedOctober19,20:08:19UTC asPID544891,
using the unchanged qualified source/configuration. Input verification and full
baseline audit precede the3B→10B continuation; no outcome read at startup.
[Launch/status/environment receipt](docs/reports/nplayer-bb100-10b/launch.json),
[launch scope and ETA](docs/reports/nplayer-bb100-10b/launch.md).
Qualification uses fresh owned small100BB/K50 fixtures and checks historical
native versus resumed checkpoint/export bytes, mixed-opponent replay and
instrumentation-on/off trajectories. The large PR350/352/353 input roots remain
read-only protected dependencies; no copies, archival or cleanup through this
PR. New metadata belongs to the new study root, bound to checkpoint/policy hashes.
Archive namespace`PR-355-nplayer-bb100-10b`; Research-Cloud/Drive acceptance pending.
Qualification passed under source`ecb08ada`. Fresh owned bb128 root:
`/home/dberweger/nplayer-bb100-10b-20261019/` contains source-v1, failedbuild-v1,
successfulbuild-v2 and qualification-v1. Main-v1/config.json remains frozen;
its owner-authorized main launch is recorded above. [Qualification report](docs/reports/nplayer-bb100-10b/qualification.md),
[compact source/native/proof/config/temperature receipt](docs/reports/nplayer-bb100-10b/qualification.json),
[informational75–94minute forecast](docs/reports/nplayer-bb100-10b/forecast.json).
Compact metadata was retrieved into ignored`results/pr355-qualification/`;
raw models/traces/mass metadata stay on bb128. The report gives retrieval and
qualificationSHA256 verification. The historical18.50GB free NVMe snapshot
was below25.11GB predicted output; the owner-requested completed-evidence
relocation above raises free space to64.36GB before launch. Compact launch
metadata is retained in ignored`planning/nvme-relocation-20261019/`.
No resource guard beyond the owner's temperature policy was introduced.
## PR353 — unpruned100BB3B existing-trace diagnosis

[PR353](https://github.com/dberweger2017/CFR-NLHE-6max/pull/353),
[Report](docs/reports/nplayer-bb100-diagnosis/results.md),
[compact results/input trace hashes/analyzer identity](docs/reports/nplayer-bb100-diagnosis/analysis.json),
[all path/pot strata and example references](docs/reports/nplayer-bb100-diagnosis/paths.csv),
[absolute and position intervals](docs/reports/nplayer-bb100-diagnosis/returns.csv),
[read-only analyzer](docs/reports/nplayer-bb100-diagnosis/analyze.py).
Owner authorized this short diagnosis October19; it reads eight preexisting
`comparison-{nodes,clock}/evaluation/*-baseline/play-0.jsonl` files under
`bb128:/home/dberweger/nplayer-pruning-strength-20261019/evaluation-recovery-v1/`.
393,216 initial hands, two disjoint cohorts of the same fixed unpruned PR3503B
policy. Reproductions are proofs, not extra statistical samples. Existing
SHA256/proof receipts were checked and decision counters reconciled; no new
training, play, model loading or engine replay. Parent PR352 status was open
when inspected; source roots, protected PR350 inputs and all failures remain
untouched. Only compact output returned to ignored
`results/bb100-diagnosis-20261019/analysis.json`; it is split into readable JSON
and complete strata CSV for Git. No raw traces were copied. Archival/Drive
acceptance for the new diagnosis remains pending; no cleanup or upload claimed.
The report gives the read-only recomputation/retrieval path and preserves the
baseline checkpoint/policy pins. No archive restoration link exists yet.

## PR352 — verified final pruning comparison; original failure preserved

**Final completion October19,18:13:14UTC:** recovery supervisor525334 exited,
all eight stages returned0, status complete/results settled. Both matrices
passed10-case proofs:983,040initial hands plus983,040exact reproductions,
all independently replayed. [Final report](docs/reports/nplayer-pruning-strength/results.md),
[precomputed results/model hashes](docs/reports/nplayer-pruning-strength/results.json),
[completion/manifests/audits/cost receipt](docs/reports/nplayer-pruning-strength/metadata.json),
[ten contrasts](docs/reports/nplayer-pruning-strength/results.csv),
[singleton coverage](docs/reports/nplayer-pruning-strength/coverage.csv).
No measured active-training saving; direct strength differences inconclusive.
Compact final results were retrieved into ignored
`results/pr352-final-20261019/`; remote results SHA256
`6a14ad28314f98770db9bf6665b4513cef09a336e0ad0fd8c95d88a524eb7a9a`
was verified locally. Raw checkpoints/averages/traces/logs/failures remain
on bb128 in the exact original and recovery roots below. PR352 is open;
no raw copying/archiving/cleanup was performed. Research-Cloud archival and
Drive acceptance remain pending; no archive restoration link exists yet.


[PR352](https://github.com/dberweger2017/CFR-NLHE-6max/pull/352),
[protocol](docs/nplayer-pruning-strength-study.md),
[proposal351](https://github.com/dberweger2017/CFR-NLHE-6max/issues/351).
The owner authorized qualification and launch on October19 after reviewing the
implementation. Frozen controller/harness source`66150f3b5089edc4c4dabf66c2a3a439d565953f`,
native library/arena`b9882e7e728847a58691995e64eabd4563ea0991`.
Isolated active NVMe control/build/qualification root:
`bb128:/home/dberweger/nplayer-pruning-strength-20261019/`.
Per-PR archival namespace`PR-352-nplayer-pruning-strength`; no Drive upload or
cleanup is claimed. Source bundle/partial Git object scope and hashes are in
`deployment.json` under the control root; no research model payloads were copied
into the deployed source. The existing K50 tables and managed Python are read-only
shared inputs. Real-model qualification passed: exact resumed/uninterrupted checkpoint bytes,
clock carry-over, early snapshot, two-model cache, both audit/replay/readout paths.
16 focused Linux Python tests and4 release native example tests passed.
Main configuration is frozen at
`bb128:/home/dberweger/nplayer-pruning-strength-20261019/study-v1/config.json`;
source66150f3b remains unchanged. [Compact qualification/pins](docs/reports/nplayer-pruning-strength/qualification.json).
Main launched2026-10-19 16:41:35UTC, supervisorPID517163, after the owner explicitly
authorized reviewing CI after launch. CI is not a compute-start gate.
[Launch command/authorization/config receipt](docs/reports/nplayer-pruning-strength/launch.json).
The supervisor exited17:22:33UTC when evaluation startup could not import
`pokers`. Training and both full-average exports completed;3B hash/recipe
verification and the250,000,119-row independent audit passed. Zero evaluation
hands ran. The failed root/config/source/logs and both snapshots remain unchanged.
[Failure and validated training evidence](docs/reports/nplayer-pruning-strength/startup-failure.json),
[diagnosis and tested interpreter fix](docs/reports/nplayer-pruning-strength/startup-failure.md).
After the owner explicitly requested resumption, an evaluation-only recovery
launched17:44:02UTC asPID525334 at
`bb128:/home/dberweger/nplayer-pruning-strength-20261019/evaluation-recovery-v1`.
[Recovery launch/config/environment receipt](docs/reports/nplayer-pruning-strength/evaluation-recovery-launch.json),
[21-test Linux and actual-parent qualification](docs/reports/nplayer-pruning-strength/evaluation-recovery-qualification.json).
Frozen recovery controller`5ce973c98c152ebb08a5a717cc76d4dbfe0bbd08` uses the
original unchanged native binaries and model bytes. It verified model hashes,
inherited the completed3B audit, then ran the original nodes and clock matrices
with their replay/reproduction/readout barriers. No training is repeated.
Original source/root/failures remain unchanged; raw models are read in place.
The same temperature-only resource policy applies; disk/swap checks remain manual. All480 development/reproduction hands are fixture evidence
only, with disjoint roots and no final-outcome inference.
Manual prelaunch sample:132.17GB available RAM,55.03GB free NVMe,1.083TB free
HDD,227.9MB swap used; CPU37°C/Thermistor1531°C. No resource thresholds added.

The two-stage comparison remains fresh pruned3B, then only the remaining time
up to the unpruned630.740595090997s active traversal. Temperature-only automatic
resource stops: CPU90°C/Thermistor15100°C, including missing required readings.
Disk/swap inspection is manual; no runtime/RAM/address-space cap. Preflight
manual sample16:31UTC:111.1GB available RAM,55.2GB free NVMe,1.083TB free HDD;
swap26.406GB used of26.406GB. These are observations, not admission thresholds.
All fixtures, logs, failed attempts and raw outputs remain preserved.

The read-only dependency is PR350's
`bb128:/mnt/data2tb/research-cloud/PR-350-nplayer-bb100/bounded-20261019-v3/calibration-continuation/`:
`3000000000.gz` SHA256`ea0c7dca97ae627b08a39d4196cdd824d6e0767d85ca64c829eae5dcceb2da6b`,
`3000000000-average.gz` SHA256`c602c3727df28160a9807716d3c9211d988e420c33ed7b0c04c2fd899afef06b`.
[Existing timing/verification receipt](docs/reports/nplayer-bb100/continuation-admission-stop.json).
These remain protected dependencies for this open study even after PR350 merges.
Do not copy/move/archive/clean its original roots or parent inputs through this
implementation. Future research retrieval/archival requires the owning PR status,
SHA256 verification and the [storage policy](docs/artifact-storage.md).

## PR347 — contiguous storage, M1 validation and owner-authorized merge

[PR347](https://github.com/dberweger2017/CFR-NLHE-6max/pull/347) merged October19
14:48:06UTC as`950611b68840fa9b4c01a1e0b9e73c319b434930` after the owner-authorized
fixed M1 check passed. [Results](docs/reports/pr347-m1/results.md),
[compact source/protocol/identity/cost receipt](docs/reports/pr347-m1/receipt.json).
Baseline`e0472485d1a09822889edd2bb1fa92b638dc7334`; tested PRhead`4b92f066cf974c5ab0e7d4c1811cf59976af428b`.
All59 native integration tests and all identity/resource/performance gates pass.
Fresh80M training/save/wall essentially unchanged; peak RSS2.201→2.127GiB.
This is4threads/10Mkeys/one seed/two repeats per arm, not bb12816thread/250M evidence.

Raw working root`/Users/dberweger/Local/cfr-nplayer-bb100-20261019/results/pr347-m1-20261019/`
retains both pinned sources/binaries, original full protocol/runner, commands,
resource/background-load samples, every checkpoint/export, results and input tables.
It is protected and has not been archived or cleaned. Original K50 inputs are from
mergedPR163: whole archive/member verification, Drive ID/member paths/pins and
restore provenance are in[the existing receipt](docs/reports/cygnus-x1-artifacts/input-restoration.json).
Research-Cloud destination remains`PR-347-store-entry-records`; upload acceptance,
archive/member receipt and model retrieval IDs are pending. Do not treat the
existing PR163 input archive as coverage for newly generated PR347 evidence.
No bb128 job, source snapshot, setting or checkpoint was changed.

## PR350 — three-player 100 BB (3B qualified; main cost admission refused)

**Owner-authorized merge October19 16:19:23UTC:** all five checks pass on
`7661d70c`; merge`b8978231cb3e1e846433adccc762069187b6ef69`. The owner cancelled
the unlaunched12h/100GiB readmission and requested closeout as the3B result.
PR352 now targets main and still depends on the immutable3B checkpoint/average;
all original roots, sources, failures and parent inputs remain protected. No
archival/copy/cleanup or Drive acceptance is claimed through this merge.

[PR350](https://github.com/dberweger2017/CFR-NLHE-6max/pull/350),
[proposal349](https://github.com/dberweger2017/CFR-NLHE-6max/issues/349),
[protocol](docs/nplayer-bb100-admission.md), [results](docs/reports/nplayer-bb100/results.md),
[compact receipt](docs/reports/nplayer-bb100/receipt.json) and
[exact checkpoint paths/hashes/counts](docs/reports/nplayer-bb100/costs.csv).

- **Terminal main admission refusal October19 15:02:02UTC/17:02:02Madrid:**
  [Full cost/proof report](docs/reports/nplayer-bb100/continuation-admission-stop.md),
  [compact source/events/hashes/stage accounting](docs/reports/nplayer-bb100/continuation-admission-stop.json).
  V3 reaches3,000,011,203nodes; membership freezes at2,088,867,258nodes with
  250,000,475entries and unchanged anchor/final keyset. Both every-row audits,
  checkpoint readbacks and36x128 calibration cases pass27648 replay+27648
  reproduction hands. Full main quote10.106h>8h and82.538GiB with25%reserve>80GiB;
  actual sampled mature evaluation peak66.030GiB. No thermal/runtime RSS stop,
  final10Bseed, main budget, final strength outcome or automatic retry.
  Supervisor492733 exited; both compute locks free at compact check. Only owned
  TensorBoard492788 remains. All raw paths below and v2parent dependencies
  retained unchanged; no root copy/archive/cleanup, Drive acceptance pending.
  Compact diagnostic retrieval: ignored`results/pr350-terminal-admission-20261019/`.
- **Historical owner-authorized continuation launched October19 13:21:12UTC/15:21:12Madrid:**
  [Historical launch and first phase](docs/reports/nplayer-bb100/continuation-launch.md),
  [compact source/config/PID/deadline receipt](docs/reports/nplayer-bb100/continuation-launch.json),
  [independent review and26Linux tests](docs/reports/nplayer-bb100/continuation-review.md),
  [read-only parent pins](docs/reports/nplayer-bb100/continuation-parent-pins.json).
  Output`bb128:/mnt/data2tb/research-cloud/PR-350-nplayer-bb100/bounded-20261019-v3/`;
  supervisor492733, controller source`b9882e7e728847a58691995e64eabd4563ea0991`,
  control`/home/dberweger/nplayer-bb100-bounded-20261019/source-continuation-v1`.
  Existing`binaries-v4` unchanged. Fixed2B→3B qualification deadline
  `1792423272.9440205`=15:21:12UTC/17:21:12Madrid; main starts automatically only
  if all unchanged mature qualification/resource/full8h cost gates pass.
  First snapshot validated parent files; the terminal receipt above supersedes it.
  Raw receipts/resources stay in owned root; small snapshot retrieved only to
  ignored`results/continuation-launch-20261019-v3/`. Retrieve once into a fresh
  ignored directory with `python3.11 docs/reports/nplayer-bb100/collect_bounded.py DEST --root /mnt/data2tb/research-cloud/PR-350-nplayer-bb100/bounded-20261019-v3`.
  Own TensorBoardPID492788/port6007/local8607 now reads v3; old20BB6006 untouched.
  PR350 open: all roots and v2parent/input dependencies protected; no archival,
  cleanup or Drive acceptance claimed. No further automatic retry/extension.
- **Corrected attempt terminal October19 12:31:49UTC/14:31:49Madrid:**
  native calibration returns0 at2,000,003,197nodes/244,485,627entries. The250Mcap
  never triggered, so validation refuses the predeclared2B endpoint. No
  pretraining-freeze, cost quote, finalseed, mature audit/eval or strength result.
  [Full diagnosis/costs/next prospective step](docs/reports/nplayer-bb100/calibration-cap-stop.md),
  [compact native/checkpoint/small-matrix metadata](docs/reports/nplayer-bb100/calibration-cap-stop.json).
  Native423.45active seconds,1485.09wall,9087.44CPU seconds,22.23GiB peak.
  Retain both1B/2B checkpoints and2Baverage in the preserved v2root below;
  2BcheckpointSHA256`43320d93b5dda9981d4f99e1d8b4898b924e38acfe8f809f6693ff79cdc41566`,
  averageSHA256`4637b9911b89a241be9dd4d3b03e0d80f483669516bd56009c8ada6e5ccb3bb7`.
  Complete small matrix passes432replay+432reproduction hands/12policy loads.
  Supervisor483894 exited. No retry/cap/endpoint/deadline change or model copy
  toMac. The subsequently authorized continuation above uses this immutable parent.
- **Reviewed corrected qualification launched October19** after explicit owner
  request for a review subagent before resuming. [Independent review and fixes](docs/reports/nplayer-bb100/review-before-resume.md),
  [23Linux/process tests + native rebuild/reuse proof](docs/reports/nplayer-bb100/review-engineering-tests.json),
  [exact new launch](docs/reports/nplayer-bb100/reviewed-launch.json).
  Source`c4b04bf826688be546d68c76d14db711d0c788d6`,1045files verified,
  bundleSHA256`755685cf87023c8cd15c6798a47a01b02cb5e952b798ac9aa060151a0aa294ec`;
  configSHA256`588379a7b3159528cf5085bf56de43da85979ad34c821a43509511fa088a2042`.
  Output`bb128:/mnt/data2tb/research-cloud/PR-350-nplayer-bb100/bounded-20261019-v2/`,
  supervisor483894, control`/home/dberweger/nplayer-bb100-bounded-20261019/`;
  source-v4/binaries-v4 match the independently reviewed and engineering-tested
  source-review-v1 bytes. Failed source-v3/root retained. Original qualification
  cutoff1792416758.7111406 (13:32:38UTC) remains; main8h starts only if admitted.
  No new final seed or outcomes claimed. Collector command adds
  `--root /mnt/data2tb/research-cloud/PR-350-nplayer-bb100/bounded-20261019-v2`
  and writes to a fresh ignored destination. Own TensorBoard6007/local8607 is
  switched to this new attempt; old20BB6006 remains untouched.
- **Terminal October19 11:39:11UTC/13:39:11Madrid:** bounded full-matrix smoke
  crossed80GiB familyRSS (80.105GiB);CPU53/Thermistor58,23.22GiB available RAM.
  New batch wrapper repeatedly loaded process-lifetime fixed K50 tables.
  No mature calibration, final10B seed, complete matrix or strength result.
  [Diagnosis](docs/reports/nplayer-bb100/bounded-terminal.md),
  [exact receipt](docs/reports/nplayer-bb100/bounded-terminal.json).
  Supervisor478791 exited; root/source-v3/binaries-v3/config/deadline/partials
  retained unchanged. Prospective wrapper fix and its engineering cache test are
  separate; [72-case card-table reuse engineering test](docs/reports/nplayer-bb100/card-table-cache-test.json)
  passes at1.13GiB whole-command sampled peak,13.48s including build. Test-only
  source`source-cache-fix` and receipt`cache-fix-build` remain in control. No
  scientific retry or deadline reset. Snapshot retrieved to
  ignored`results/bounded-eta-20261019-check1` with the collector below.
- **Owner-authorized capped-table qualification launched October19**, frozen
  source`24157c92b52998e9eca06fd715ee53f7386dd2db`,1043 deployed source/config
  files, bundleSHA256`51c60d7f56224809431230b1cfe9d0832445bfcfe5a37267ac7b19798f7d0f08`.
  [Prospective protocol](docs/nplayer-bb100-bounded-protocol.md):250M-key cap,
  freeze-boundary anchors, three fresh10B seeds,16threads,CPU90/Thermistor100,
  swap telemetry only. Final seeds start automatically only after correctness,
  mature-memory and full-cost admission; no current strength result.
  Separate two-hour qualification and eight-hour main deadlines. Supervisor478791;
  control`bb128:/home/dberweger/nplayer-bb100-bounded-20261019/` contains
  `source-v3`, pinned`binaries-v3`, and all bootstrap/failed engineering build
  receipts. `bootstrap-v3` passes57native+20focused Python tests.
  New owned output`bb128:/mnt/data2tb/research-cloud/PR-350-nplayer-bb100/bounded-20261019/`
  retains source/config/binary receipts, checkpoints, raw traces and partials.
  ConfigSHA256`d7cdfb5c0f8d3d4bc485fe633c37bee961f693498cb7aab9c5b3278face9cdbf`.
  Lightweight status retrieval: `python3.11 docs/reports/nplayer-bb100/collect_bounded.py FRESH_IGNORED_DESTINATION`.
  TensorBoard owns port6007 onbb128, local tunnel8607, logdir in the new output
  root; the old20BB dashboard/process is unchanged. No model/trace copying toMac,
  no cleanup, cloud acceptance or main-strength claim.
- Owner authorized 100 BB only, targeting 10B per seed after cost admission;
  200 BB is a separate future run. One calibration seed2026101935001 completes
  100M/200M/500M with saves, all seven native stages return0, no failure,
  exact one-vs-sixteen-thread and fresh/resume fixture hashes match. No final
  strength seeds, poker outcomes, release/default change or long run.
- October19 10:15:31–10:31:40UTC, 16.16min wall /0.656child CPU-hours.
  500M has112,968,920entries /10.53GiB sampled peak; traversal5.21Mnodes/s
  on the last interval, final save389.17s /3,989,512,255bytes.
  CPU64C/Thermistor15 74.5C maximum; zero swap growth, existing22.85GiB
  host swap remains telemetry only. No OS/fan/cache/other-job changes.
- Frozen source0b8d16c9e0a7299b164a543200f535a48d216a05;
  qualified CLI SHA256 `fc37a562f8d3753d920b07b5d35c6deabe75fc846196b176f749187a3b3ac790`.
  Controller/source/config originals remain at
  `bb128:/home/dberweger/nplayer-bb100-pilot-20261019/`:
  `source-v2`/`config-v2.json` are launched, initial `source`/`config.json`
  are retained prelaunch provenance. Supervisor466186 exited normally.
- All raw checkpoints, commands, resources, summaries and source/config evidence
  remain at `bb128:/mnt/data2tb/research-cloud/PR-350-nplayer-bb100/pilot-20261019/`.
  Original results.json SHA256`76b4e7ca27bc5587a0282c45e4c35ff68016da536cac57f6fbca7131f0cbdf3e`.
  Compact retrieval: `/Users/dberweger/Local/cfr-nplayer-bb100-20261019/results/bb100-pilot-20261019T103150Z`;
  no model or trace copied to the Mac. Reproduce with the report's SSH
  `collect.py` command into a fresh ignored path, then `summarize.py`.
  Read-only PR340 CLI/venv and PR292 K50 tables remain protected dependencies.
- Last-interval linear scenarios give150M entries near0.719B and1.718B
  entries /131.8GiB peak RSS at10B. These are not bounds or proof of saturation;
  they do not admit the unchanged150M-entry full campaign. Larger-capacity
  growth and evaluation-memory qualification was attempted under the separate
  capped protocol above, and stopped before the mature trajectory.
- PR350 is open. Raw originals remain protected; Drive ZIP/file IDs,
  matching upload acceptance and cloud restoration are pending. No archival,
  cleanup, eviction or deletion claim.

## PR346 — overnight three-player20BB campaign (complete; mixed results; archival pending)

**Verified complete October19 08:44:04UTC /10:44:04Madrid.** All three30B models pass export/every-row audits (328,640,906rows). All36 final lineups replay/reproduce before settled readout:1,769,472 final+1,769,472 reproduction hands. [Final report](docs/reports/nplayer-overnight/results.md), [compact receipt](docs/reports/nplayer-overnight/completion.json), [exact settled result](docs/reports/nplayer-overnight/source-results.json), [model/checkpoint pins and training costs](docs/reports/nplayer-overnight/models-and-training.csv).

Same-seed oriented contrasts1541/42/43:+1.66[−1.54,+4.86],+5.89[+2.88,+8.91],+4.59[+1.46,+7.72]BB/100. All-three improvement gate fails (first inconclusive); cyclic−5 safeguard passes. Random-opponent return regresses across all three seeds; seed1542 check-call also regresses under the12-way adjustment. No default/release/stronger-family adoption. Source native4cd199a5 and full36×8192 matrix remain unchanged; later Git commits contain evidence/integration only.

Final continuation2h32m19s wall/18.36 child CPU-hours; training9.91GiB/save10.49GiB peak, evaluation63.99GiB peak with33.74GiB minimum available RAM. Evaluation host swap peaks23.09GiB (telemetry only); it cannot be attributed to particular pages from these receipts. Overall campaign13h24m56s includes pauses and retained failures; exact whole-campaign CPU unknown, successful-stage receipts total54.75CPU-hours. All failures and partials remain indexed below.

Raw result SHA256`e47b9e07bae8a6ad1f898a8c4175ffb070807dc1f1dac716e713566ab912a695`; evaluation manifestSHA256`99364b06c47aa6077e27da64166274f3886355bc637737c1517a7f4010cf6cde`. Compact metadata retrieved to ignored`results/overnight-complete-20261019T094456Z/`; no model/hand trace retrieval. Read-only exact-result command:`ssh bb128 cat /tmp/nplayer-overnight-20261019-finish-noswap/results.json > FRESH_DESTINATION/source-results.json`, then verify the SHA256. Original/cache paths remain as below, exact final/anchor checkpoint/export paths and hashes in the model CSV/completion receipt. PR346 merged October19; no new ZIP/Drive receipt exists, so archive/upload acceptance is pending. No deletion or cleanup.

[Proposal345](https://github.com/dberweger2017/CFR-NLHE-6max/issues/345); [frozen protocol](docs/nplayer-overnight-blueprint.md). The existing PR340~3B raw checkpoints/averages are read-only inputs. New owned tmpfs workspace `/tmp/nplayer-overnight-20261018` has retained, hash-verified copies in a new per-PR2TB cache root; exact [pins/root/launch receipts](docs/reports/nplayer-overnight/launch.md) record frozen source4cd199a5 and supervisor358105. Preserve all failures and partials. No originals deleted; cloud archival/acceptance pending.

October18 owner amendment requested Thermistor15 stop100°C after the next completed20B checkpoint, CPU90°C and the original deadline retained. **Terminal20:46:30UTC: old95°C guard stopped before20B, so100°C never activated. Last periodic progress17.47B;10B checkpoint retained, no further seed/final evaluation or automatic restart.** [Terminal receipt](docs/reports/nplayer-overnight/terminal-stop.md). Separate one-shot handoff code and `thermal-handoff-{armed,started,interruption,active,failure}.json` receipts live in the same owned run root; the interrupted stage and existing10B/20B checkpoints remain intact. The original frozen source/native binary are unchanged. `armed` is pending, not proof of activation; consult `active` and continuation measurements. No failed-science retry or recurring schedule.

**Recovery terminal October19 01:34:58UTC/03:34:58Madrid:** seeds1541/1542 completed30B with export/audit returncode0; seed1543 stopped near12.20B, with10B saved. Absolute host swap269,004,800bytes crossed the conservative256MiB guard; CPU61°C/Thermistor94°C and82.4GiB RAM remained available. No final held-out evaluation or strength conclusion, no automatic restart; original deadline now passed. [Partial evidence and checkpoint hashes](docs/reports/nplayer-overnight/recovery-terminal.md).

Explicit subsequent owner recovery: [100°C recovery launch and setup-refusal provenance](docs/reports/nplayer-overnight/recovery100.md). Fresh root `bb128:/tmp/nplayer-overnight-20261018-resume100-v2`, supervisor371963; same10B input, frozen native binary and original deadline. Prior thermal failure and initial recovery setup refusal remain intact. Combined owned storage and absolute swap are charged to the original ceilings; no cleanup or cloud acceptance.

October19 owner instruction removed swap as a campaign stop condition in the updated code; absolute usage/growth remain telemetry. Historical stops and remote source copies remain retained. No new run or deadline reset.

October19 owner instruction “please resume the run”: [remaining-work continuation](docs/reports/nplayer-overnight/finish-noswap.md), root `bb128:/tmp/nplayer-overnight-20261019-finish-noswap`, supervisor437572. New explicit4h allocation06:11:45–10:11:45UTC; previous expired allocation and all failed roots remain historical evidence. Reuse the two audited30B averages read-only; resume seed1543 from10B, then unchanged full final evaluation. No swap stop, CPU90°C/Thermistor15100°C; combined storage limits retained. Final traces go directly to the new owned HDD cache/evaluation path; no deletion/Drive acceptance.

## PR334 — three-player search cost calibration: completed groundwork; archival pending

[PR334](https://github.com/dberweger2017/CFR-NLHE-6max/pull/334), [protocol](docs/nplayer-search-cost-pilot.md), [report and retrieval commands](docs/reports/nplayer-search-cost-pilot.md).
October 17, 2026: fixed 1,000-hand three-player blueprint baseline, seed
`202610173401`, source `2fe300e2`; zero search solves. Raw output remains at
`bb128:/home/dberweger/nplayer-search-cost-20261017/baseline/`; local ignored
copy and 43 extracted legal observations are under
`/tmp/cfr-three-player-search-cost-pilot/results/nplayer-search-cost-20261017/`.
Trace: 2,438,056 bytes, SHA256
`d39d160c1d0d193b29056872c74c5a1e2a3d724d4b77dbdc0b281fef2e75399f`.
Input model: PR292 `training/2026101541/1000m-average.gz`, SHA256
`990246065bfc1f8a13c5ca3456090689b5ab52105c860d4bca1531b3f5e3db70`;
its [accepted archive/member provenance](docs/reports/nplayer-blueprint-phase2-artifacts/archive-model-members.json)
and restoration links remain in the PR292 entry. Inputs were read in place.
Drive archival of this new run is pending; no upload acceptance or cleanup is
claimed. Preserve these active originals until closeout and dependency review.

## PR342 — three-player blueprint promotion (complete; archival pending)

[PR342](https://github.com/dberweger2017/CFR-NLHE-6max/pull/342),
[proposal341](https://github.com/dberweger2017/CFR-NLHE-6max/issues/341),
[frozen protocol](docs/nplayer-blueprint-promotion.md),
[verified report](docs/reports/nplayer-blueprint-promotion/results.md),
[compact receipt](docs/reports/nplayer-blueprint-promotion/completion.json).

- Owner accepted15–30min bb128 compute with existing models. Frozen source
  `d6cb8ebdb9384142b78d8ee93fa609b9dbe6b133`; later commits are evidence only.
  `bb128:/home/dberweger/nplayer-blueprint-promotion-20261018`, PID336533,
  October18 16:38:01–16:50:09UTC, complete/no failure. All3 stages return0,
  all12 cases independently replay and exactly reproduce before settled readout:
  589824 final plus589824 reproduction hands; excluded smoke144+144.
- Same-seed contrasts1541/42/43: +5.92[+2.55,+9.30], +5.38[+1.96,+8.80],
  +4.35[+0.87,+7.83]BB/100. Cross-seed1541vs42/42vs43/43vs41:
  +3.02[−0.42,+6.45], +5.18[+1.71,+8.65], +5.58[+2.22,+8.94].
  Primary improvement and cross-seed−5 noninferiority gates both pass.
  These are oriented singleton contrasts, not pooled player return.
- Total12.13min wall/1.142 child CPU-hours,56.22GiB sampled family RSS;
  CPU69C/Thermistor15 81.5C max,2.75MiB swap growth,55.70GB minimum free NVMe.
  Six workers across affinity0–15. No training, new models or environment changes.
- [Six model/binary pins](docs/nplayer-blueprint-promotion-inputs.json) depend
  read-only on PR292 production1B and PR340 fast600s full averages. Preserve
  those roots and the shared tables/arena/venv; do not clean dependencies while
  needed by this open PR. PR292 Drive restoration is indexed below; PR340 raw
  archival remains pending. Never infer cloud acceptance for either new root.
- All raw traces, logs, excluded smoke, frozen source and launch hashes remain
  in the owned root. Compact metadata retrieved by SSH into ignored
  `/tmp/cfr-nplayer-blueprint-promotion/results/promotion-completion.json`;
  no models/raw traces copied locally. Reanalysis command and exact provenance
  are in the report. Cloud archival/upload acceptance is pending, no deletion.

## PR340 — PR335 strength study (complete; archival pending)

[PR340](https://github.com/dberweger2017/CFR-NLHE-6max/pull/340),
[completed report](docs/reports/nplayer-fast-strength/results.md),
[compact verification/cost receipt](docs/reports/nplayer-fast-strength/completion.json),
[frozen protocol](docs/nplayer-fast-strength-study.md).
Owner authorized all16 threads, three fixed seeds and the one fresh v5 attempt
at immediate CPU90C/Thermistor15 95C stops, then explicitly requested merging
PR335 and PR340. Tested PR335 head `b9923248cb97bc52c7db34491d9ff70e2845b4ec`
merged at15:15:57UTC as `a846300ed94f297f5d62d0aecd4fc28963ce167f`.
Fast mode remains opt-in; production default and PR336/pruning are unchanged.
[Results posted on PR335](https://github.com/dberweger2017/CFR-NLHE-6max/pull/335#issuecomment-6251556909).
PR340 awaits final CI and its owner-authorized merge.

- **Completed v5:** `bb128:/home/dberweger/nplayer-fast-strength-20261018-main-v5/`,
  frozen source `8f6fb76dade872b6ab282f1a0a4f6f3abee7dbfa`, PID306072 exited
  normally. October18 13:00:26–14:42:31UTC:102.08min wall/9.16 child CPU-hours.
  All19 measured stages return0, no failure;12 cases verify,589824 final hands
  replay and589824 reproduction hands match exactly before settled readout.
  All9 new exports pass every-row audits across294564707 rows.
- **Strength:** equal1B-node contrasts for seeds1541/42/43 are
  −0.20[−3.70,+3.29],+1.42[−2.04,+4.87],−0.48[−4.07,+3.10]BB/100:
  all lower bounds clear−5. Equal600s contrasts are
  +9.18[+5.63,+12.73],+9.73[+6.21,+13.26],+8.86[+5.13,+12.59]:
  all lower bounds clear0. Statistic=(fast-singleton−production-singleton)/2,
  not pooled individual-player return. Both declared gates pass.
  [Strength CSV](docs/reports/nplayer-fast-strength/strength.csv);
  [all role/seat/position intervals](docs/reports/nplayer-fast-strength/seats-and-positions.csv).
- **Compute:** fast600s processes2.910–3.004B nodes versus0.610–0.621B production,
  4.75–4.91×. Peak fast train/saveRSS5.14GiB, evaluation family59.86GiB;
  CPU74C/Thermistor94C maxima,6.25MiB maximum swap growth during evaluation.
  Training clock excludes load/save/hash. Production writerpool1 versusfast16;
  six versus three checkpoints confound end-to-end saving comparisons.
  [Nine checkpoints, exact hashes/paths/counts](docs/reports/nplayer-fast-strength/checkpoints.csv),
  [training costs](docs/reports/nplayer-fast-strength/training-costs.csv),
  [all stage costs](docs/reports/nplayer-fast-strength/stage-costs.csv),
  [case/identity/street coverage](docs/reports/nplayer-fast-strength/coverage.csv).
- **Qualification retained:** `bb128:/home/dberweger/nplayer-fast-strength-20261018/`,
  source0c394c98;50 native tests, default parity,fast1/2/4/8/16 identity,
  cross-thread resume and ten identical100M→120M endpoints pass.16 selected:
  median3.972s versus22.695s one fast thread,9.8% throughput over8.
  [Receipt](docs/reports/nplayer-fast-strength/qualification.json),
  [scaling rows](docs/reports/nplayer-fast-strength/scaling.csv).
- **Failures retained:** `-main` disk refusal,`-main-v2` Python3.13 install,
  `-main-v3` pretty-JSON parser stop; none started final seeds. The v4 root
  `bb128:/home/dberweger/nplayer-fast-strength-20261018-main-v4/`, frozen2ff320d4,
  remains terminal at12:05:39UTC during first fast seed:420956111nodes/87.498s,
  precedingCPU68/Thermistor84.5C; exact crossing sample unavailable.
  No v4 final evaluation. Owner later explicitly authorized v5; native science,
  roots/counts and original18:31:32UTC deadline stayed fixed.
  [Failure report](docs/reports/nplayer-fast-strength/terminal.md),
  [setup/launch provenance](docs/reports/nplayer-fast-strength/launch.json),
  [v5 admission](docs/reports/nplayer-fast-strength/retry-launch.json).
- **Inputs protected:** PR292 raw/average inputs and K50 tables under
  `bb128:/home/dberweger/nplayer-blueprint-phase2-20261015/` remain read-only
  dependencies. [Exact input pins](docs/nplayer-fast-strength-inputs.json),
  [accepted PR292 archive members/restoration](docs/reports/nplayer-blueprint-phase2-artifacts/archive-model-members.json).
- **Retrieval:** compact verified metadata only retrieved into ignored
  `/tmp/cfr-nplayer-fast-strength/results/pr340-complete-20261018T1450/`.
  Raw root `results.json` SHA256
  `fea5f71b0f39c912e9019fd49749eeb093a8fa09543f589a7239112e4c1eb942`;
  evaluation manifestSHA256
  `2ba4a487b3b15be835340c030d0a01d21e006ac2a6cb45c6e84f3256f93c4d45`.
  Example:`scp bb128:/home/dberweger/nplayer-fast-strength-20261018-main-v5/results.json FRESH_DESTINATION/results.json`.
  New model checkpoint/export SHA256 and exact root/member paths are in the
  nine-row CSV. Verify before any retrieval use; no model payload enters Git.
- **Archival pending:** intended cache/Drive folder
  `PR-340-nplayer-fast-strength-study`; no ZIP/manifest/Drive ID or acceptance
  receipt exists yet, so no Drive restoration is claimed. PR335/340 were both
  OPEN at closeout inspection. Their roots, all failures/traces/checkpoints,
  sources/binaries and shared dependencies remain intact; no archive copy,
  cleanup or deletion. Temporary Mac checkout was missing at final wake and
  restored from retained7db86b11 branch/index; bb128 scientific data unchanged.
  Study timer disabled on verified completion; no new science scheduled.

## PR339 — N-player storage and parallel-save comparison (complete; archive pending)

[PR339](https://github.com/dberweger2017/CFR-NLHE-6max/pull/339),
[fixed protocol](docs/nplayer-storage-merge-benchmark.md),
[launch, source/toolchain/admission and setup failures](docs/reports/nplayer-storage-benchmark/launch.json).
The authorized comparison independently resumes the same PR292 three-player
checkpoint under baseline, PR331, and PR331+PR333 to 1.1B/1.2B/1.3B.
[Completed comparison](docs/reports/nplayer-storage-merge-benchmark.md):
all nine checkpoints match exactly; combined storage+saving takes11.20min
versus31.17min, with4.99× faster saves and58.9% less peak RSS. Recommend
#331+#333 together; the owner authorized and merged both on October18
(merge commits `ad3082433e` and `05f837c152`). No playing-strength claim.

- **Retained completed root:** `bb128:/home/dberweger/nplayer-storage-benchmark-20261018-v2/`;
  supervisor PID213705 admitted October18 at09:10:07UTC. Sources, patches,
  source manifest (141 file hashes), binaries, configuration, raw logs/resource
  traces and checkpoints remain there. All three builds, 42/44/44 native library tests, and fresh/resume
  identity fixtures passed. The baseline large-checkpoint arm started loading
  by09:13:15UTC. Source freeze `ce6a3b5a`. All three main arms exited0;
  `complete-identical` after79.06min, finishing10:29:11UTC October18.
  [Exact rows/totals](docs/reports/nplayer-storage-benchmark/summary.json),
  [completion/source/resource receipt](docs/reports/nplayer-storage-benchmark/completion.json).
- **Preserved setup:** `bb128:/home/dberweger/nplayer-storage-benchmark-20261018/`.
  Initial lock refusal launched no workload. Later baseline/compact library
  checks passed, but the PR333 harness failed to compile because its save API
  requires a gzip argument. No 1B continuation ran. The fresh corrected setup
  selects `Gzip::Compatible`; the adapter is recorded in its source manifest.
- **Read-only input:** retained PR292 member `training/2026101541/1000m.gz`,
  1,199,517,402 bytes, SHA256
  `262334b77373c7f418078861ea57fbce181d126c5dda032aa2ff22758a876f21`.
  Its original source mtime matches the recorded member. Native loading verifies
  SHA256 before every arm. PR292 is merged; its root is not modified.
  [Accepted archive/member provenance](docs/reports/nplayer-blueprint-phase2-artifacts/archive-model-members.json)
  and the PR292 entry below provide Drive restoration links and commands.
- **Retrieve retained evidence:** copy only the needed files from the retained
  root into a fresh ignored directory with
  `scp -r bb128:/home/dberweger/nplayer-storage-benchmark-20261018-v2/measurements FRESH_DESTINATION/`.
  Input retrieval remains through PR292's accepted archive; verify the pinned
  SHA256 after retrieval. Own run archival to Research-Cloud is pending;
  PR339 remains open and its roots are protected. The benchmark released
  its mutex; another holder had acquired it at final validation. No large
  archive/copy/upload was started, and no upload acceptance or deletion is
  claimed. Preserve both roots.

## PR330 — v0.5.5 confirmation: card luck and public-action diagnosis

[PR330](https://github.com/dberweger2017/CFR-NLHE-6max/pull/330); [report](docs/reports/v055-confirmation-diagnostics.md), [reproduction commands](docs/reports/v055-confirmation-diagnostics/REPRODUCE.md), [complete storage/input/member receipt](docs/reports/v055-confirmation-diagnostics/storage.json). Calculation/result freeze `fc19783d390c9850130b3d664667695ee7489fb6`: 30,000 new card-only per-hand corrections and public-action diagnosis over 70,000 distinct completed hands. No play, training, model computation or own-action correction. Protocol v2's raw qualification stands.

- **Drive folder:** [PR-330-v055-confirmation-diagnostics](https://drive.google.com/drive/folders/1ueATVOG6U3hgyjP5eKiMQfp4LW4nYrtW). Uncompressed cache: `bb128:/research/PR-330-v055-confirmation-diagnostics/` (resolved `/mnt/data2tb/research-cloud/PR-330-v055-confirmation-diagnostics/`). Raw journals, historical/new per-hand data, source ZIPs, source export, summaries, charts, tables, failures and reproduction logs remain there. No originals were removed.
- **Main archive:** `gdrive:PR-330-v055-confirmation-diagnostics/v055-confirmation-diagnostics-20261017.zip`, **77,186,931 bytes**, SHA256 `b8a19db561a5c8255968356a08d7c90ae3aa502d57495934f7748993c1cd5668`, Drive MD5 `1497f2d536f5b5bd051ff11d2b34ea28`, file ID `1AvXlWYatfU7Pic1jLHJmeeIIEuLpVUdH`. Embedded `ARCHIVE-MANIFEST.json` SHA256 `ba7a00c8c634958a1dedafea77e3a9acfc29388668e0cd2eb7bed0e1818c2e29`; all 400 payload members read back and match uncompressed SHA256s.
- **Complementary closeout archive:** `v055-confirmation-diagnostics-closeout-20261017.zip`, **11,224 bytes**, SHA256 `6c44aef485abcdf04bd69452bb0115617f73c7aef61caef5fe4ab28b1e039502`, Drive MD5 `efe1d7d07bed9ab4401d3e4423c38334`, file ID `1BVqop1jQck1e2EJw28J1vVWH9sziVcsf`. Embedded manifest SHA256 `20abaf1ee18c19a658ed1801393224a77a356dc796cedab4b9bf05e6c49bc524`; all 11 payload members read back. It supplies the three `inputs/pr{318,304,316}/ARCHIVE-MANIFEST.json` files skipped by the main builder and preserves upload plumbing logs/fixes. Its root manifest also has an identical `closeout/ARCHIVE-MANIFEST.json` member.
- **Acceptance:** both uploaded from the cache with deployed `research_cache.py upload`, using the resolved ZIP path after the deployed symlink-path receipt error. `.drive-receipt.json` covers **414/414 files**, zero uncovered/changed. Independent Drive metadata matches each ZIP's MD5/size and file ID; this is not a remote SHA256/member audit or redownload. Failures, recovered startup/transfer problems, input-prefix provenance and the final folder-ID metadata correction are retained in the linked receipt and archive logs.
- **Required inputs:** the three original source ZIPs at `inputs/` retain #318/#304/#316's indexed whole SHA256s, with uncompressed `inputs/pr318/`, `inputs/pr304/`, `inputs/pr316/`. The two exploratory journals are `inputs/exploratory/prefix/journal.jsonl` and `inputs/exploratory/part2/journal.jsonl`. Exact archive/member/journal pins are in the linked receipt; all eleven chains verified before use. New data: `outputs/m1/perhand-confirmation-{a,b,c,pooled}.jsonl`; historical data: `inputs/pr316/perhand-*.jsonl`. No model is a restoration dependency.
- **Restore:** copy the uncompressed cache into a fresh destination with `scp -r bb128:/research/PR-330-v055-confirmation-diagnostics/ FRESH_DESTINATION/`. Drive fallback: `rclone copy gdrive:PR-330-v055-confirmation-diagnostics/ FRESH_DESTINATION/`; verify both whole ZIP SHA256s and manifests, then extract the main ZIP followed by the closeout ZIP with `unzip -n` in that fresh destination. This preserves the main root manifest and restores the separate closeout manifest. Follow `source/final/docs/reports/v055-confirmation-diagnostics/REPRODUCE.md`; verify required members before use. Never overwrite active inputs.

## PR319 — HU200 v0.5.5 release packaging verification

[Packaging PR](https://github.com/dberweger2017/CFR-NLHE-6max/pull/319),
[readiness and compact receipts](docs/releases/v0.5.5/READINESS.md).
Verified-cache runtime: 30 independently replayed hands, first/reused startup,
refusal and restart checks. Two full prepared-part reconstructions reproduce
all three seed averages and the exact `59a6dd35…` raw / `ce3ecc2c…` average blend.
Scientific source/model remains #306's audited blend. Tested runtime source
`db0102c1`, integrated reconstruction `df9269c4`, fresh 49-asset review bundles
`ea5301bb`; later changes only record evidence. Released October 18 from merge
`ef0e3a41aee720a220520c10bb248740ae7a7154`: all 49 authenticated asset readbacks
and all 15 stable public-URL hashes pass. The owner cancelled the remaining
post-publication checks and reconstruction from public seed parts.
[Publication record, asset IDs and verification scope](docs/releases/v0.5.5/PUBLICATION.md).
The original packaging evidence below remains unchanged.

Archives in `gdrive:PR-319-HU200-v055-release-package/`:

| Archive | Bytes | Local ZIP SHA256 | Accepted Drive MD5 |
|---|---:|---|---|
| [hu200-v055-release-evidence-20261017.zip](https://drive.google.com/file/d/1bjhMpDlFOWDKWW_5-PjmgHLXUenNHHii/view) | 3,736,393,894 | `dc3e1a20d998a25848a49b681a0f4e60fc8118636e8b053d151f228ac5dc246e` | `165689dfb51c4a5204d94239581e6838` |
| [hu200-v055-release-supplement-20261017.zip](https://drive.google.com/file/d/1JatAzvdHLNJo1gT32V2g5hSLCwJhpF1p/view) | 11,649,759 | `d5703208a622f900f29b6a591dc69fdc0d283cd2cd46785715a6410fbe91e16e` | `beb2c4c21279fd3a5297cc094c0a3664` |

Main embedded `ARCHIVE-MANIFEST.json`: SHA256
`2eec44706d11fc75ffdd1f88cbd88918c2ef8c12703b115f9235a73c001c792d`.
Supplement embedded `postseal-20261017-2131/SUPPLEMENT-MANIFEST.json`: SHA256
`94b32e3f02633b78034bb8e7353478a63c76936888794223050e17c5688fafeb`.
Every member's bytes/SHA256 read back locally; the unchanged deployed cache tool
accepts Drive size/MD5 and local CRC coverage for **6,874 main / 104 supplemental
members**, including manifests. Drive MD5 acceptance is not a remote SHA256 audit.
Immutable local-verification receipts are also uploaded:
[main](https://drive.google.com/file/d/1iuCg85iyXVlwhQikQyLOkdrw3ErOeT9M/view)
(588 bytes, MD5 `b3b4f8a0751c70b500be50f3b358e66d`) and
[supplement](https://drive.google.com/file/d/1kGPpSr1aI-OFyTI6ZCCmbiGgcrrKHviP/view)
(549 bytes, MD5 `a9b5dc24b9cdebd3295eb7b17df19a61`).
Their pre-upload local status remains unchanged; separate cloud-acceptance records
and `.drive-receipt.json` record accepted uploads.

### October 18 publication and cancellation evidence

The following additional archives are accepted in the same Drive/cache root.
The owner cancelled the remaining public checks after the stable release's 15
asset hashes passed; the incomplete public standalone run, closed guard,
completed results and cancellation receipt are retained. The public seed rebuild
never started. Downloaded release binaries remain separate from research ZIPs.
All originals remain; no cleanup or complete-folder coverage is claimed.

| Evidence | Archive / Drive ID | Bytes | Local ZIP SHA256 | Accepted Drive MD5 | Members |
|---|---|---:|---|---|---:|
| Approved publication build | [hu200-v055-publication-build-ef0e3a41-20261018.zip](https://drive.google.com/file/d/1seQyq3rT7xQE4M95E7nj31aA3hKtubzy/view) | 1,417,571 | `17bbbc534b6c3366f62e7d53e6ba0f14c8c3fcd52438b8b506fb45946f8259b6` | `6db917369f3aa685b31cfab30f0c2e42` | 33 |
| Stable authenticated readbacks | [hu200-v055-auth-stable-ef0e3a41-20261018.zip](https://drive.google.com/file/d/1n953cWOZJp4xA_ZmdGKDnhQ9L5oBwCN9/view) | 63,296 | `8334ce29482671451db67878710cd9d0a019bec99a687e8bef734e2bd0d75532` | `f5eec69ac54605ccc9b3c721fbad22bb` | 18 |
| All authenticated readbacks | [hu200-v055-auth-all-ef0e3a41-20261018.zip](https://drive.google.com/file/d/1uVzFtVRbAdzTjCvmZtHYGfF6LQwX91gd/view) | 664,326 | `9163300c246e53868463e311776fb7723d80c4886929b2b786b08d7906b7643a` | `9e5f4f9fe7b298e17364a026120d0cae` | 354 |
| Publication metadata and closed prior guard | [hu200-v055-published-metadata-ef0e3a41-20261018.zip](https://drive.google.com/file/d/15BNfbUdrJ3VDg9A77-q2N93oZLKsm36P/view) | 9,392,573 | `6e7226e0caf5745abb56f423b8bf0835c4d74cf2001221a60eee67e272ae24f5` | `254f3e2fc429b8f648ad30477d367d5b` | 120 |
| Owner-cancelled public verification | [hu200-v055-owner-cancelled-verification-20261018.zip](https://drive.google.com/file/d/1o3sCsrcRHI8baKdxicLlQk4WFBfs_3Eq/view) | 3,693,778 | `7bb863c0e09e8924a965a40bc9bb4000f09004bfe4e7ab346cecf3d83be61f4f` | `1985254f14cc7670945cab0fa0de520e` | 91 |
| Documentation PR handoff | [hu200-v055-publication-record-handoff-20261018.zip](https://drive.google.com/file/d/1rivX8D1nCQeskv77zpZxSkUOfOP9ZpVY/view) | 77,591 | `4419e771a88696bf458f7d7231747d77a4ac94b06d83a9aac5173fa8edc048d9` | `dc69c9a5c604604986c88429a1a8608c` | 6 |

Embedded manifests, with local SHA256 readback:

- **Approved publication build:** `publication-ef0e3a41/BUILD-STAGE-ARCHIVE-MANIFEST.json`, SHA256 `a80b2b8fddc35deafc049c3f43086483aaa1649f564b4d188669a9c41a6e1b27`.
- **Stable authenticated readbacks:** `publication-ef0e3a41/AUTH-STABLE-ARCHIVE-MANIFEST.json`, SHA256 `a5853f7bed45e90caee4be27185b70d26aed9f24dfe1255172e2bca86049d4b8`.
- **All authenticated readbacks:** `publication-ef0e3a41/AUTH-ALL-ARCHIVE-MANIFEST.json`, SHA256 `89b5b018644212a6ec060cc2e13ce04617b4c09a2d08321a3a3104795acef73e`.
- **Publication metadata and closed prior guard:** `publication-ef0e3a41/PUBLISHED-METADATA-ARCHIVE-MANIFEST.json`, SHA256 `6174d65f6d43b0b5b66a45e9aeb157c44b88ec30e8fd1dbc9981e2946777ec4b`.
- **Owner-cancelled public verification:** `publication-ef0e3a41/OWNER-CANCELLATION-ARCHIVE-MANIFEST.json`, SHA256 `614cc3e16af0f6cbdb0941bf4111355f708bd3f268d8ab48843be20a7eb5248f`.

- **Documentation PR handoff:** `publication-ef0e3a41/publication-record-handoff/ARCHIVE-MANIFEST.json`, SHA256 `cff3edd50aa3832446e7d1a5896cc97d5da551ec9832f3f7dd757b8f2301a9bb`.

Every member was read back locally by size/SHA256. The unchanged deployed cache
tool accepted Drive object size/MD5 and the corresponding uncompressed local
member CRC coverage; this is not a remote SHA256/member audit. The manifests,
ZIPs and selected members remain immutable. The publication metadata includes
exact-source CI, tag/Latest/release metadata, all asset IDs and worker sources.
The cancellation archive includes `publication-ef0e3a41/owner-verification-cancelled.json`,
`publication-ef0e3a41/public-readbacks/`, the closed public download logs and the
closed v3 guard log. An empty public standalone output is retained as unfinished;
it is not a pass. Details specific to machines and operations stay in PR #319
and the evidence.

**Retrieve:** copy the named uncompressed members from
`/research/PR-319-HU200-v055-release-package/` to a fresh ignored destination.
Drive fallback: `rclone copy gdrive:PR-319-HU200-v055-release-package/ FRESH_DESTINATION/`;
verify the selected ZIP and embedded manifest SHA256s above, extract into that
fresh destination and check required member hashes. No Drive access is required
to reconstruct the frozen blend from the separate public GitHub seed pre-release.

All uncompressed evidence remains at
`/research/PR-319-HU200-v055-release-package/`, with `KEEP` and all originals retained.
Main members include journals, independent audits, refusal/failure evidence,
source/tool snapshots, input/retrieval provenance and unique partials. The
supplement adds fresh review-bundle proof, byte-identical shipped-doc snapshots,
later administrative notes, closed guard/upload logs and the retained receipt-path
failure plus its receipt-only repair. No deployed tool or archive bytes changed.
The 22 identical model copies were freshly SHA256-checked before exclusion; their
accepted canonical archives, member paths, bytes/hashes and commands are in main
member `canonical-model-restoration.json` and `indexed-model-exclusions.json`.
These include average `ce3ecc2c…` / raw `59a6dd35…` blend pins and all six seed pins.
Derived play/native build caches have inventories and regeneration provenance;
local app tokens are excluded. Release assets are separate. This is intentionally
not complete-folder coverage or permission to evict/delete.

**Retrieve from cache:** copy named uncompressed members from that cache root to
a fresh ignored working directory and verify their indexed SHA256 before use.
**Drive fallback:** `rclone copy gdrive:PR-319-HU200-v055-release-package/ DEST`,
verify the ZIP/manifest pins above, then extract into a fresh directory and verify
required member hashes. For an excluded model, use its exact canonical archive
and member from `canonical-model-restoration.json` (also indexed under #306 and
its input proofs), verify those archive/manifest pins, extract and check the model
SHA256. Never overwrite active inputs. Full failures, guards and plumbing notes
remain in the PR and archived evidence.

## PR318 — v0.5.5 confirmation (protocol version 2): the blend qualifies

The three confirmation accounts' journals, summaries and launchers, plus the pooled analysis, behind [the report](docs/reports/hu200-v055-blend-confirmation.md).

- **Archive:** `gdrive:PR-318-v055-blend-confirmation/v055-blend-confirmation-20261017.zip`, **15,259,085 bytes**, SHA256 `9b453e6073200476f91d39c4162a65f3513c61f7525ee4fc26295f7f41d1dfe1`, Drive MD5 `a148cce10ec91fde427415b6abac7d44`, Drive ID `1UMBiAryiC5b-cNmJfMCPds6VKNodiXLm`.
- **Manifest:** embedded `ARCHIVE-MANIFEST.json`, SHA256 `4b2449e1528604e3d44e8e97ee9cde88f8cd03d5672a409269d9538c5e1cb4e7`. It pins model SHA256 `ce3ecc2c…e6485` and client commit `e2f3de1c`.
- **Members (10):** the three `account-*/journal.jsonl` and `summary.json`, three launchers and `analysis/pooled-30000.json`.
- **Upload:** uploaded from cygnus-x1 with `research_cache.py`, whose receipt covers all 10 unpacked files at `/research/PR-318-v055-blend-confirmation/`.
- **Restore and reproduce:** `rclone copy gdrive:PR-318-v055-blend-confirmation/ DEST`, unzip, then `python -m scripts.analyze_slumbot_run account-a-* account-b-* account-c-* --out pooled.json`.

## PR316 — AIVAT on real Slumbot hands

Per-hand AIVAT corrections and analyzer summaries for #304's three runs and the v0.5.5 blend's exploratory run, behind [the report](docs/reports/slumbot-aivat-real-runs.md) and its charts.

- **Archive:** `gdrive:PR-316-slumbot-aivat-real-runs/slumbot-aivat-real-runs-perhand-20261017.zip`, **2,062,452 bytes**, SHA256 `51a525a617eb90c83d746e6bfd26347fa47f93774b3d379c172a4e091ca298ee`, Drive MD5 `e769f9873de0fbf2df0d60f446966d1f`, Drive ID `1uB46WMr3kTdEVJbjc79HVdeFEtNVWCAf`.
- **Manifest:** embedded `ARCHIVE-MANIFEST.json`, SHA256 `61a5d592f98015cd4ce264bbc3b45b8d7fd93aabf3abcb5776f8af7edb821943`. Members: four `perhand-*.jsonl`, four `summary-*.json` and `dump_aivat.py`.
- **Upload:** uploaded from cygnus-x1 with `research_cache.py`, whose receipt covers all 9 unpacked files at `/research/PR-316-slumbot-aivat-real-runs/`.
- **Restore:** `rclone copy gdrive:PR-316-slumbot-aivat-real-runs/ DEST`.
- **Inputs:** #304's journals are in PR304's archive. The blend run's journals are on cygnus-x1 under `~/slumbot-blend/runs/`.

## PR306 — frozen HU200 three-seed blend run

[PR306](https://github.com/dberweger2017/CFR-NLHE-6max/pull/306), completed fixed study;
[report](docs/reports/hu200-v055-blend-run.md). Owner-authorized October 16
continuation of merged #297's unplayed frozen campaign. All three original averages freshly reproduce exactly from their raw checkpoints on the 16 GiB M4. The single 156,208,331-key blend passes every-row audit. All fixed final counts run: 2,162,688 stored primary records replay/reproduce, and repeated blend fingerprints match before readout. No direct gain is established; all 21 paired scripted intervals include zero. The blend still loses 1.5× pot pressure, −29.39 [−55.24,−3.53] BB/100, retained as failed adverse research evidence without retry or tuning. Peak sampled family RSS is 12.75 GB. Main, input and administrative Drive acceptance and requested whole-archive/member-verified unpacked 2 TB retention are complete. Original clock/time-stop and prospectively authorized extension are preserved, with unchanged guard state. [Complete readout](docs/reports/hu200-v055-blend-run-artifacts/summary.json), [global barrier](docs/reports/hu200-v055-blend-run-artifacts/all-final-verified.json).

**Audited M4 blend, accepted main archive and verified unpacked copy:**
`~/Local/hu200-v055-blend-run/results/hu200-v055-blend/merge/`.
- `average.gz`: 6,282,968,150 bytes, SHA256 `ce3ecc2cb8ebffa1fb3e0a7f11c79d0900b74008b55d85093e1915ff4dde6485`.
- `checkpoint.gz`: 6,042,193,732 bytes, SHA256 `59a6dd353fb4ef06d77a86783c7251521d8c9f8b92a785bb7e11a9ae724d4123`.
- `current.gz`: 2,960,585,129 bytes, SHA256 `948b7dff67a52a1c2b475cc4da2d7153f00735448d5efc5360611d4a967ed860`.

[Full model pins](docs/reports/hu200-v055-blend-run-artifacts/blend-model-manifest.json)
and [independent every-row audit](docs/reports/hu200-v055-blend-run-artifacts/blend-every-row-audit.json).
Synthetic identity `hu200-v055-sequence-blend-2026101529701`; no training/resume
claim, release or default change. Main archive/member retrieval commands and
unpacked-HDD model locations are recorded below.

**Protected active dependencies:** M4 `~/Local/hu200-v055-blend-run/`, especially
`results/hu200-v055-blend/`, `results/hu200-v055-blend-inputs/`,
`results/hu200-v055-blend-qualified-tools/` and `planning/`; runtime
`~/Local/hu20-k50-5b-first-pass-20261012/.venv/`; shared Git and #297's retained
protected checkpoint/exporter/tables. M1 administrative worktree has the same
`~/Local/hu200-v055-blend-run/` spelling. Protect each source archive download
cache while restoration is active: PR265 full ZIP
`1dnVW4lVL_FjnlkrhdU5D5K1eqiXAKlsI` and PR278 seed1422 full ZIP
`1xAg4LpkRM_XLre2TsQcDkn0voN48dAwO`. Only this campaign may normally release
those accepted inactive caches after whole-archive/member hash verification and
exact average reproduction, with fresh native/cloud checks and receipts.
Both caches are now normally released after that complete proof, with
[first](docs/reports/hu200-v055-blend-run-artifacts/seed1302-archive-cache-released.json)
and [second](docs/reports/hu200-v055-blend-run-artifacts/seed1422-archive-cache-released.json)
receipts. Every extracted raw input and reproduced average remains protected.
The [PR297 raw-input dependency record](#pr297-frozen-hu200-v055-blend-raw-input-continuation)
and [#303 restoration paths](docs/artifacts/storage-vacuum-20261016.md) retain
all source archive/member/hash pins and retrieval commands.

M4 execution starts at source `13ccb498482c228776128e70ad9e733fb0f5621a`.
[Input inventory](docs/reports/hu200-v055-blend-run-artifacts/initial-inventory.json),
[root reservation](docs/reports/hu200-v055-blend-run-artifacts/root-reservation.json)
and [source pins](docs/reports/hu200-v055-blend-run-artifacts/source-pins.json).
Designated [evidence folder](https://drive.google.com/drive/folders/1FZiDigTX-_Do4pPihTF4pdZTDaxNRxPK),
ID `1FZiDigTX-_Do4pPihTF4pdZTDaxNRxPK`, direct project parent
`188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`, shared local spelling
`~/Local/Research-Cloud/PR-306-HU200-v055-blend-run/`. Main and input acceptance
and administrative acceptance are recorded below. All research
originals remain. No merge, Slumbot, server, release, tag or default change follows.

**Owner-requested unpacked 2 TB copy:** verified main and input bundles are
retained at `bb128:/research/PR-306-HU200-v055-blend-run/` (real path
`/mnt/data2tb/research-cloud/PR-306-HU200-v055-blend-run/`), in
separate unpacked bundle directories with their manifests and exact member
size/SHA256 verification and independent disk readback. The actual 2 TB ext4
mount is observed; main and administrative retrieval commands follow. [Plan](docs/reports/hu200-v055-blend-run-artifacts/local-unpacked-mirror-plan.json).


**Seed1421 checkpoint-only input archive, upload accepted:**
`~/Local/Research-Cloud/PR-306-HU200-v055-blend-run/hu200-v055-seed-2026101421-checkpoint-20261016.zip`,
4,957,760,250 bytes /2 members, whole SHA256
`51a893947508b4d6f9860dc79e5f32be45caf95cfb3e95856186d18672fbc08c`,
`ARCHIVE-MANIFEST.json` SHA256
`698e44d7cb27a58416cf51f40ea775bd9b86b9936781ea6021617d0709e9415c`.
All members read back locally. Required raw member
`inputs/seed-2026101421/checkpoint.gz`,4,957,752,665 bytes,
`c70e8e01b3b27c7fa8b8e0561bdbe5b77b321125de646f04614c82ecacacc676`.
M1 performs archive administration only, streaming this unchanged member from
its whole-hash/manifest-verified retained #278 local ZIP. No model construction,
export, cache or play runs on M1. The old #278 full cloud object remains partial;
this distinct checkpoint-only archive supplies a complete restoration dependency
with its own accepted upload. [Local receipt](docs/reports/hu200-v055-blend-run-artifacts/seed1421-checkpoint-archive-receipt.json).
[Drive archive](https://drive.google.com/file/d/1Kfp_fSXHg7LRTHffUn8Hv_Snb9pzcJFi/view?usp=drivesdk),
ID `1Kfp_fSXHg7LRTHffUn8Hv_Snb9pzcJFi`, parent this PR306 folder above.
Current native uploaded1/uploading0/no-conflicts and independent exact
ID/name/size/direct-parent readback accept the upload. Remote archive bytes
were not downloaded. [Acceptance](docs/reports/hu200-v055-blend-run-artifacts/seed1421-checkpoint-upload-acceptance.json),
[whole/manifest/member-verified retrieval command](docs/reports/hu200-v055-blend-run-artifacts/seed1421-checkpoint-restoration.json).
Download the named ZIP with the signed-in native client, then run that command
on M4 into its fresh ignored `results/retrieved/pr306-seed1421/` destination.
Only this required raw-checkpoint dependency is fixed; the old full archive
remains unaccepted, with all originals retained and no cleanup authorization.

The owner-requested unpacked 2 TB copy of this accepted input bundle is now
**verified and retained** at
`bb128:/mnt/data2tb/research/PR-306-HU200-v055-blend-run/hu200-v055-seed-2026101421-checkpoint-20261016/`.
Its manifest and both copied members pass size/SHA256 checks plus independent
disk readback. [Unpacked retention receipt](docs/reports/hu200-v055-blend-run-artifacts/seed1421-unpacked-retention.json).
The nested source-archive creation receipt predates upload acceptance; the
separate accepted Drive object above has the same whole SHA256. Retrieve
without downloading a ZIP:

```sh
mkdir -p results/retrieved/pr306-seed1421-hdd
rsync -a bb128:/mnt/data2tb/research/PR-306-HU200-v055-blend-run/hu200-v055-seed-2026101421-checkpoint-20261016/inputs/seed-2026101421/checkpoint.gz results/retrieved/pr306-seed1421-hdd/
shasum -a 256 results/retrieved/pr306-seed1421-hdd/checkpoint.gz
```

Require raw SHA256 `c70e8e01b3b27c7fa8b8e0561bdbe5b77b321125de646f04614c82ecacacc676`
and 4,957,752,665 bytes before use; choose a fresh destination and retain active
inputs. The final blend bundle is also retained as verified ordinary files below.

The input bundle additionally has its verified copy under the now-active owner
alias, `bb128:/research/PR-306-HU200-v055-blend-run/hu200-v055-seed-2026101421-checkpoint-20261016/`
(real `/mnt/data2tb/research-cloud/PR-306-HU200-v055-blend-run/...`).
[Canonical unpacked receipt](docs/reports/hu200-v055-blend-run-artifacts/seed1421-canonical-unpacked-retention.json)
verifies the same whole ZIP, manifest and both copied members, including
independent disk readback. The earlier copy above remains untouched.
PR306's running-campaign exception in [the storage policy](docs/artifact-storage.md)
permits its current native Drive archive method; final copies use `/research`.

**Main evidence archive, upload accepted and unpacked retention verified:**
`hu200-v055-blend-run-M4-20261016.zip`, **17,132,277,962 bytes /1,219 members**,
whole SHA256 `35075f721cb60de6f2ab1d56c9172c0d6bdfe08cfe94bfd34bb619c54ac54582`.
Embedded `ARCHIVE-MANIFEST.json` SHA256
`29a8212f30615a29b11f0d6ba006ab64bf5e26e7fbbd8c305175d1f0c35a0821`.
All member sizes/SHA256s and the whole archive pass local readback before atomic
publication. Native uploaded1/uploading0/no-conflicts and independent exact
ID/name/size/parent confirmation accept
[Drive object `1Jn57qQY7gliu3F32_B1-WM_xAIO9__hV`](https://drive.google.com/file/d/1Jn57qQY7gliu3F32_B1-WM_xAIO9__hV/view),
in the PR folder above, Drive MD5 `af29d81c92248ded58d023a49eb6c39a`.
A fresh direct Drive download to bb128 reproduces the whole archive SHA256;
the manifest and all 1,219 unpacked members pass copied size/SHA256 checks
and independent disk readback. The final copy has no outer ZIP container:
`bb128:/research/PR-306-HU200-v055-blend-run/hu200-v055-blend-run-M4-20261016/`.
[Creation/readback](docs/reports/hu200-v055-blend-run-artifacts/main-archive-receipt.json),
[native and independent acceptance](docs/reports/hu200-v055-blend-run-artifacts/main-archive-upload-acceptance.json),
[Drive-body readback](docs/reports/hu200-v055-blend-run-artifacts/main-archive-drive-body-readback.json),
[unpacked retention](docs/reports/hu200-v055-blend-run-artifacts/main-archive-unpacked-retention.json).
Creation-time nested `cloud_upload_accepted:false` receipts precede the separate
successful upload acceptance; acceptance-time `remote_archive_bytes_downloaded:false`
precedes the later successful bb128 Drive-body download and readback.

Model members are `research/hu200-v055-blend/merge/average.gz`,
`research/hu200-v055-blend/merge/checkpoint.gz`, and
`research/hu200-v055-blend/merge/current.gz`, with the sizes/SHA256s above.
The archive contains all raw comparison traces, independent replay/reproduction
receipts, global fingerprints, source/configuration, failures and the readable
report snapshot. Canonical inputs/tables are excluded only after hash checks
and remain indexed dependencies. The accepted administrative supplement retains the
closed live-archive guard and final resource/upload/unpacked-retention evidence.
No research original is removed.

Retrieve the average directly from the unpacked cache, into a fresh ignored
directory on M4 before any further authorized research:

```sh
mkdir results/retrieved/pr306-blend-hdd-NEW
rsync -a bb128:/research/PR-306-HU200-v055-blend-run/hu200-v055-blend-run-M4-20261016/research/hu200-v055-blend/merge/average.gz results/retrieved/pr306-blend-hdd-NEW/
shasum -a 256 results/retrieved/pr306-blend-hdd-NEW/average.gz
```

Require **6,282,968,150 bytes** and SHA256
`ce3ecc2cb8ebffa1fb3e0a7f11c79d0900b74008b55d85093e1915ff4dde6485`.
The always-available Drive path, including after cache eviction, is:

```sh
mkdir results/retrieved/pr306-blend-drive-NEW
rclone copyto --immutable --drive-root-folder-id 1FZiDigTX-_Do4pPihTF4pdZTDaxNRxPK gdrive:hu200-v055-blend-run-M4-20261016.zip results/retrieved/pr306-blend-drive-NEW/hu200-v055-blend-run-M4-20261016.zip
shasum -a 256 results/retrieved/pr306-blend-drive-NEW/hu200-v055-blend-run-M4-20261016.zip
```

Require the whole-archive size/SHA256 above before opening the ZIP. Read
`ARCHIVE-MANIFEST.json` and require its pinned SHA256; extract only the needed
member into a fresh ignored destination and require its pinned bytes/SHA256
before use. For the raw checkpoint or auditor current export, substitute the
exact corresponding member and pins above. The cached manifest at the unpacked
root provides every other source/trace member's bytes and SHA256.


**Administrative supplement, upload accepted and unpacked retention verified:**
`hu200-v055-blend-run-closeout-M1-20261016.zip`, **1,537,961 bytes /125 members**,
whole SHA256 `72c3baadf640c38d1a780c42c7b8293bf6f9f48bb0cf5af6cd0f5e26a6f3be8a`,
embedded `ARCHIVE-MANIFEST.json` SHA256
`2c824bc41bdab4027b2a83750309b85724f6a4156296e241483d17a5de98a5f0`.
[Drive object `1C47m9ixAVbnAsUA-BrnRRYLc7bWiduxt`](https://drive.google.com/file/d/1C47m9ixAVbnAsUA-BrnRRYLc7bWiduxt/view),
parent PR306 folder above, Drive MD5 `82c59402fe7012d7e51bd1fa2d57810e`.
All source members and whole archive pass local readback before atomic native
publication; uploaded1/uploading0/no-conflicts and independent exact cloud
ID/name/size/parent agree. The direct Drive download reproduces MD5 and whole
SHA256; all unpacked member sizes/SHA256s and independent disk readback pass.
[Creation/readback](docs/reports/hu200-v055-blend-run-artifacts/admin-archive-receipt.json),
[acceptance](docs/reports/hu200-v055-blend-run-artifacts/admin-archive-upload-acceptance.json),
[Drive-body readback](docs/reports/hu200-v055-blend-run-artifacts/admin-archive-drive-body-readback.json),
[unpacked retention](docs/reports/hu200-v055-blend-run-artifacts/admin-archive-unpacked-retention.json).
Scientific source is `13ccb498482c228776128e70ad9e733fb0f5621a`;
administrative documentation snapshot is `3d8b90ed9dc936297ec006e1cee36311c0a59f2b`.
The supplement includes the closed main-archive guard's raw resource trace,
final guard-held state, all compact scientific/resource/upload/retention records,
and the dated report/index/roadmap snapshot. Its own final acceptance and
retention receipts live in Git, avoiding an archive self-reference. No research
originals are removed; the open PR's dependencies remain protected.

Cached ordinary files (no outer ZIP) and always-available Drive retrieval:

```sh
mkdir results/retrieved/pr306-closeout-hdd-NEW
rsync -a bb128:/research/PR-306-HU200-v055-blend-run/hu200-v055-blend-run-closeout-M1-20261016/ results/retrieved/pr306-closeout-hdd-NEW/
mkdir results/retrieved/pr306-closeout-drive-NEW
rclone copyto --immutable --drive-root-folder-id 1FZiDigTX-_Do4pPihTF4pdZTDaxNRxPK gdrive:hu200-v055-blend-run-closeout-M1-20261016.zip results/retrieved/pr306-closeout-drive-NEW/hu200-v055-blend-run-closeout-M1-20261016.zip
shasum -a 256 results/retrieved/pr306-closeout-drive-NEW/hu200-v055-blend-run-closeout-M1-20261016.zip
```

Require the indexed archive bytes/SHA256 and embedded manifest SHA256 before
extracting; validate extracted members against that manifest. With the cached
copy, validate its `ARCHIVE-MANIFEST.json` hash and every needed member directly.

## M1-prioritized cleanup — October 16 afternoon

Owner-requested cleanup retired **40 M1 paths /16 unique inodes**, representing
**14,747,889,664 allocated bytes (14.748 GB upper bound)**, and **four M4 paths /
4,693,065,728 allocated bytes (4.693 GB)**. Free space at the final pass checks:
**M1 16.855 GB /M4 57.727 GB**; other activity changes these readings.
M1 removed completed release/package/probe copies, one redundant retrieved ZIP
and one redundant table; M4 removed four redundant PR211 pilot-model copies.
Canonical inputs, small scientific/failure records, shared Git and open
PR301/306/314 dependencies remain. Nothing inside synced Drive was deleted or
offloaded. Current PR312/313 storage/contributor changes were checked first;
the live cache tool and cron were not changed.

[Exact paths, preservation, administrative failures and restoration](docs/artifacts/storage-cleanup-afternoon-20261016.md).
[Full receipt ZIP](https://drive.google.com/file/d/1vEmYHa3c63-YWoWFCuuE81JlmWEsUJSm/view),
**84,338 bytes**, SHA256
`c369b620fafaf3c7f9ef6d1f7fa8c19d83f4cbdd13041c6c3db53e4c6193e0cb`,
MD5 `d6cf7038f54b2a640458037c06916171`, embedded manifest SHA256
`acd9f514549dac787c84fb9dcb2e1ce710222454062c8c957f8c13cb1397ed07`.
All 18 members passed readback. The bb128-only immutable upload accepted Drive
MD5/size and all 19 local files are covered by `.drive-receipt.json`.
Uncompressed cache: `/research/PR-315-storage-cleanup-afternoon-20261016/`.
Always restore with `rclone copy gdrive:PR-315-storage-cleanup-afternoon-20261016/ FRESH_DIRECTORY`,
then verify the ZIP/manifest and read `evidence/complete-receipt.json`.

## Research storage policy — owner-approved October 16, 2026

**Google Drive holds all research files long-term.** The only new-upload route is
bb128's fast HDD cache at `/research/PR-<n>-<name>/` (owner symlink to
`/mnt/data2tb/research-cloud`; use that real path until the symlink exists).
`gdrive:` is rooted at [deepcfr-research-results](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s),
so the same per-PR name maps to the Macs' Research-Cloud. Mac synced Drive folders
are now **read-only**: fetch missing material and copy it out; never write/delete
inside them. Prefer restoring through bb128 so the cache fills. The often-away
M1 can continue fetching through Drive. Active work stays on NVMe.

Keep an **uncompressed** final cache copy with the ZIP's folder structure; upload
from bb128 with `/research/.tools/research_cache.py upload 'PR-<n>-<name>' ZIP`.
`receipt` verifies files already uploaded; `.drive-receipt.json` records Drive
ID/MD5/size and local member size/CRC32 coverage. `status` lists cache folders.
Every archive entry must record owning PR/source/run, Drive file ID/path,
MD5, archive bytes/SHA256, manifest path/SHA256/readback, coverage, failures,
required model/input member SHA256s, and both retrieval paths:

- Cached: `/research/PR-<n>-<name>/` while retained.
- Always available: `rclone copy 'gdrive:PR-<n>-<name>/' '/research/PR-<n>-<name>/'`,
  then verify the archive/manifest/member hashes and extract the needed files.

The owner authorized the existing **04:00 daily cache-only eviction**: seven
unused days, all files covered/unchanged, matching live Drive size/MD5 and local
content reread without updating atime, no open PR/KEEP/open process. GitHub-list
failure aborts all eviction/purge. Evicted data spends another seven days in
`/research/.evicted/`, timed by its name stamp; restore it locally during that
window, or from Drive afterward. Decisions are logged in
`/research/.eviction-log.jsonl` with available Drive IDs and restore commands.
This is the sole unattended-cleanup exception; NVMe/Mac original retention stays.

[Full storage contract](docs/artifact-storage.md), [deployed README copy](docs/research-cache-deployed-readme.md),
[tool import hashes and review findings](docs/artifacts/research-cache-import-20261016.md).
Repository fixes are not deployed without owner review/approval. Existing PR301,
PR306 and other already running campaigns keep their current method to completion.
The planned private M4↔bb128 cable is not assumed working. Only one large upload
at a time, without Slumbot competition. Credentials never enter evidence; no
rclone operation may delete/change Drive. Old Mac/native acceptance records below
are historical receipts, not authorization for new Mac uploads.

## M4 storage for open PR306 — October 16, 2026

Owner-prioritized cleanup removed 17 unchanged inactive HU100 input/model copies
from merged PR246/251/254/260: **13.923 GB actual free-space increase**, leaving
**93.812 GB free** at verification while PR306 restoration/export continued.
All HU200 and open PR inputs remain. [Scope and restoration](docs/artifacts/m4-pr306-headroom-20261016.md),
[exact per-path receipt](docs/artifacts/m4-pr306-headroom-20261016.json).
[Accepted administrative receipt](https://drive.google.com/file/d/1lJcCPEuCXFCUniCgmDlXIhOOsBWeu943/view?usp=drivesdk),
27,151 bytes, SHA256 `9d14366dbe4283a83287fa5f7a0fa6acee8db98d303116e3df6e4a77a2bfe80d`,
parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. Existing archive/member proofs,
current native and independent cloud confirmation were reused without payload
re-downloads/hash audits; eight protected input pins remained unchanged.

## Storage cleanup — October 16, 2026

Owner-requested post-merge cleanup retires **49 paths /48 unique inodes** from
merged PR297/298. Measured free-space increases: **M1 6.527 GB /M4 19.408 GB**;
free immediately after: **17.459 GB /83.394 GB**. Canonical publication models,
assets and tables, PR292 archival dependencies and active PR301 roots/transfers, failed PR278 seed1421 full
archive dependencies, shared Git and synced files remain.

[Scope, exact restoration sources and verification](docs/artifacts/storage-vacuum-20261016.md).
[Complete per-path receipt](https://drive.google.com/file/d/1Z_XSRBqoRzIDgxz3NMFr1lOJWH-TfRhs/view?usp=drivesdk):
`storage-vacuum-20261016-receipt.json.gz`, **78,255 bytes**, SHA256
`0c37861cdb05e6fa775eb8f764a0783f8b261e66e24485913a1f812c6db8569c`,
parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. Current native upload acceptance
and independent cloud ID/name/size/parent agree. Existing manifests/input proofs
and unchanged source metadata were used without research-payload re-downloads
or repeated hash audits; 267 retained files verify unchanged.

## PR304 — v0.5.5 Slumbot confirmation (two seeds pass, 2026101302 fails)

Archive `~/Local/Research-Cloud/PR-304-HU200-v055-slumbot-confirmation/hu200-v055-slumbot-confirmation-20261015.zip`, **15,256,156 bytes**, SHA256 `51f4587dc3fec12a65537be51e27572c3f1eec147952c8ed383f1c7689c57137`; embedded `ARCHIVE-MANIFEST.json` SHA256 `4c3d53ca809f9b03715aa0a3adb0edbfca5b1da32d822efc589baf3f83f35e1a`. All 25 members were read back against the manifest before copying:
- `v055-runs/seed-2026101302-*/` and `v055-runs-pr278/seed-202610142{1,2}-*/`: the six journals (part 1 and part 2 per seed) and five `summary.json` files. Seed 2026101422's part 1 ended without a summary.
- `analysis/v055/`: the three pooled 10,000-hand analyses, also in [the report's folder](docs/reports/hu200-v055-slumbot-confirmation/).
- `run-v055-seed-*.sh`: the six launchers; `translation-runs-pr271/*/summary.json`: the October 14 exploratory runs of the same frozen 20B model; `repo-v055-part2-HEAD.txt`: the part-2 commit `98658f7`.

Restore with `python3 -m zipfile -e ARCHIVE results/retrieved/pr304` and check the manifest; reproduce each row with `python -m scripts.analyze_slumbot_run PART1 PART2 --hands 10000 --out pooled.json` (models, caches and tables are pinned in [#278's index](docs/reports/hu200-v055-confirmation.md)). Journals name the Slumbot account only; no tokens or credentials. Copied into the synced folder with its local hash verified; Drive upload acceptance was not separately checked. Originals are kept on db-ocean in `~/deepcfr-slumbot/` and on the M1 in `~/Local/v055-slumbot-confirmation/`.

## PR292 — Three-player full-average blueprint (merged; cloud archive complete)

[PR292](https://github.com/dberweger2017/CFR-NLHE-6max/pull/292), branch
`feature/nplayer-blueprint-phase2`; [protocol](docs/nplayer-blueprint-phase2-protocol.md),
[report](docs/reports/nplayer-blueprint-phase2.md). Fresh sequential cash seeds
2026101541–1543, all-street averages, scheduled 200M/500M/1B endpoints. Harness
qualification passes; all three seeds reached 1B nodes with all nine scheduled
checkpoint/export/every-row-audit endpoints and whole-seed guards passing.
Final tables contain 29,025,056 /29,370,052 /29,668,448 entries. Exact admissions,
checkpoint/export SHA256s and per-street coverage are recorded in the
[per-seed receipts](docs/reports/nplayer-blueprint-phase2-artifacts/).
Final regression closeout and all 42 final comparisons passed. Every one of
2,064,384 final hands replayed and exactly reproduced before verified readout.
The learning rule passes on all three seeds; [full results and intervals](docs/reports/nplayer-blueprint-phase2.md).
bb128 compute was released at approximately20:17Madrid onOctober15.

**October 16 archival closeout complete:** [full receipt and restoration](docs/artifacts/pr292-closeout-20261016.md),
[final ordered 237-piece cloud index](https://drive.google.com/file/d/1rZHM3IWAZeBjYV_a6EJ15ACdfP11lGHx/view?usp=drivesdk) ([Git copy](docs/reports/nplayer-blueprint-phase2-artifacts/archive-main-cloud-final.json)).
Main ZIP **15,887,630,020 bytes**, SHA256
`ea57f0e4910c458c5597c194da25342aaf912f2f098452e8e0982b1121dddb3f`; embedded `MANIFEST.json`
SHA256 `ae9903fa0a8fea8b59bddb55d0441528de7b87f66136071d4adc26fc4c44700c`. All 689 original members/119 host parts
passed local readback before transport. Each of 237 pieces now has native
uploaded/no-pending/no-conflicts and independent ID/name/size/parent acceptance;
the final folder listing matches every ID/name/size. Existing scientific
hash/member proofs were reused, without remote archive-byte downloads or
another full research-payload audit.

Final cloud-index file: **147,762 bytes**, SHA256
`0c603f26408c1f37deb953c6028d049e33259d55e7ba92df26b5c70550335a46`, Drive ID `1rZHM3IWAZeBjYV_a6EJ15ACdfP11lGHx`.
[Transport/failure provenance ZIP](https://drive.google.com/file/d/1V-W7wvjn__b7IvjSCR7AJ2vdUX5UA_TT/view?usp=drivesdk), **95,901,180 bytes**, SHA256
`b2e55702c593a8f8cac59f09913799051cddd2c2f03daef4f81317cb01cdad90`, embedded `ARCHIVE-MANIFEST.json` SHA256
`7289bc8b33d9bea044d318d08e81a6a4f3abcaca23605e4dc6478e5c34bf94da`; all 1,363 new provenance members passed local
size/SHA256/CRC readback. Final index has native/cloud acceptance; the provenance bundle has a
zero-difference rclone MD5 check against its retained HDD copy plus independent
cloud metadata, recorded in the
[final receipt](docs/reports/nplayer-blueprint-phase2-artifacts/archive-cleaner-final.json).
Both are in [the existing PR292 folder](https://drive.google.com/drive/folders/1O7yc5RzlIRGD0iWn8nSXoyElcBWdriI9).
The previously accepted archive-guard closeout remains there unchanged,
53,823 bytes, SHA256 `77691215a001e50f9edf1adcdaf341a229c3b0167d3b48c1a5fa35f3ecf99357`;
[its acceptance and manifest](docs/reports/nplayer-blueprint-phase2-artifacts/archive-closeout-cloud.json).

[Required model/runtime/input members](docs/reports/nplayer-blueprint-phase2-artifacts/archive-model-members.json)
pin paths, bytes and SHA256s. Retrieve pieces with
`rclone copy gdrive:PR-292-nplayer-blueprint-phase2/ results/retrieved/pr292-parts/ --include 'main-evidence.zip.part*'`,
then use `python3 -m scripts.restore_nplayer_phase2_archive --receipt docs/reports/nplayer-blueprint-phase2-artifacts/archive-main-cloud-final.json --parts results/retrieved/pr292-parts --out results/retrieved/pr292-restored-NEW --member training/2026101541/1000m-average.gz`.
The restorer verifies piece/whole/manifest/member hashes; choose other indexed
members as required. A verified 64 MiB HDD cache of piece0117-0 remains at
`/mnt/data2tb/research-cloud/PR-292-nplayer-blueprint-phase2/main-evidence.zip.part0117-0`; its direct MD5 check/Drive ID are in the final receipt.

**Cleanup deferred; all scientific originals and host archives/parts retained.**
Dependency inspection was denied for five owned bb128 processes, so the
pre-removal helper stopped and no removal ran. Active inputs, shared Git,
environments, PR291 smoke and #283 tables remain. Disposable accepted Mac
transport buffers alone were retired with archived regeneration/removal logs.
The earlier [133-piece partial index](docs/reports/nplayer-blueprint-phase2-artifacts/archive-main-cloud-partial.json)
and [restart/bridge block](docs/reports/nplayer-blueprint-phase2-artifacts/archive-transport-block.json)
remain historical evidence, superseded for current acceptance by the final index.
[The original handoff](docs/artifacts/pr292-archive-cleanup-handoff.md) points to
this completed closeout. No scientific retry, recurring schedule or M4 access.

## PR297 — frozen HU200 v0.5.5 blend, raw-input continuation

[PR297](https://github.com/dberweger2017/CFR-NLHE-6max/pull/297),
[report](docs/reports/hu200-v055-blend.md),
[corrected protocol and predeclared seed weights](docs/hu200-v055-blend-protocol.md).
Based on main `98658f7b`; initial stop source `7790a5eb`, continuation declaration
`33215e6b`, qualified scientific source `24df6228`. **Final capacity stop /no playing result.**
All three raw checkpoint SHA256s verify and all released average SHA256s
reproduce exactly. The union contains **156,208,331 keys**: 88,880,705 in one
seed,34,741,832 in two,32,585,794 in all three. The declared disk gate needs
**74,474,288,086 bytes free** with floor/margin; **63,332,925,440** are available,
a **11,141,362,646-byte shortfall**. Only the fixed unplayed compression probe
exists; no full blend, cache build, pilot or final hand runs. The original
normalized-export stop is preserved separately. The M4 releases October16 at
**01:19:22 Madrid /October15,23:19:22UTC**, both locks free,63.30GB available.
All canonical inputs/unique evidence remain; only two verified inactive ZIP
cache copies are normally released, preserving cloud files/placeholders.
No research-original removal, release, tag, default, Slumbot or merge change.

Designated [Research-Cloud folder](https://drive.google.com/drive/folders/1lX59J6TcKq7FzTIEN3r7VjJqgESxz-qH),
ID `1lX59J6TcKq7FzTIEN3r7VjJqgESxz-qH`, direct project parent
`188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`, shared local spelling
`~/Local/Research-Cloud/PR-297-hu200-v055-blend/`.

**Corrected raw-input continuation, archives accepted:**

| ZIP /Drive ID | Bytes /members | Whole SHA256 | Manifest SHA256 |
|---|---:|---|---|
| [hu200-v055-blend-continuation-M4-20261016.zip](https://drive.google.com/file/d/1m0o8SUM_JjkxV4k4YpKx99s5T8RhcQw3/view) | 10,571,715 /188 | `1f1c86dad2f5306074aa1e86226255e23a9fd5aedd004ebabedf76a403b608b6` | `6a2e3aeada17b3c09318aecf6063ed5788ef3d8feac31783930de707b4a77689` |
| [hu200-v055-blend-continuation-admin-M1-20261016.zip](https://drive.google.com/file/d/1ga1ryoykMblzH_muVnXhJ_ZpTi5ckcK7/view) | 263,319 /55 | `a33d20b808b50d926b26ceeccca62949c321af8458e126c529c9d8a0d4f4e602` | `4f75323572a4e7737fc86faf3f7c6f5c25ac2a618225e27aa9d57174360784fd` |
| [hu200-v055-blend-continuation-admin-final-M1-20261016.zip](https://drive.google.com/file/d/116HIFdiynffhQUhNedsTPL3gnUw5BD6U/view) | 298,943 /62 | `8908a84839687f06c2cb8222694decc14db2da979c2aa8150a7049553a1f9b61` | `237836ae89b886bd4482a87cba87454c6a2bd6276a46701ef859e54e905699d0` |

All members verify against embedded `ARCHIVE-MANIFEST.json`, followed by whole
archive SHA256. Separate current native/upload and independent exact Drive
ID/name/size/direct-parent checks accept the upload; remote output-archive bytes
are not downloaded. [Readback](docs/reports/hu200-v055-blend-artifacts/continuation-archive-receipt.json),
[acceptance](docs/reports/hu200-v055-blend-artifacts/continuation-primary-upload-acceptance.json),
[union manifest](docs/reports/hu200-v055-blend-artifacts/continuation-union-scan.json),
[gate/resource summary](docs/reports/hu200-v055-blend-artifacts/continuation-capacity-stop.json),
[M4 release](docs/reports/hu200-v055-blend-artifacts/continuation-m4-release.json).

Retrieve the ZIP into a fresh ignored directory, verify its whole SHA256,
then extract and verify each member against `ARCHIVE-MANIFEST.json`.
`research/hu200-v055-blend/` contains input proofs, source-cache receipts,
raw resources/failures, union/probe/audit/gate and stop summary;
`research/hu200-v055-blend-{inputs,tooling,tooling-post-review,python-tests,qualified-tools}/`
preserves earlier proof/build/check histories. `control/`, `source/` and
`bin/hu200_blend` preserve exact implementation. The M1 administrative ZIP preserves the closed
M4 archive guard, release and primary-upload receipts, plus report/source metadata;
[admin readback](docs/reports/hu200-v055-blend-artifacts/continuation-admin-archive-receipt.json) and
[admin upload acceptance](docs/reports/hu200-v055-blend-artifacts/continuation-admin-upload-acceptance.json).
The final M1 supplement also preserves the administrative import failure,
its unchanged-function correction, main-integration/conflict resolution and
acceptance of the two earlier ZIPs.
[Final supplement readback](docs/reports/hu200-v055-blend-artifacts/continuation-admin-final-archive-receipt.json) and
[final supplement acceptance](docs/reports/hu200-v055-blend-artifacts/continuation-admin-final-upload-acceptance.json).
Its own final native/cloud observations remain as compact Git receipts, avoiding
recursive archival. No model/hand payload is processed on M1.
Indexed canonical input files
are excluded after SHA256 verification and retained locally; their retrieval
links below remain dependencies. No full blended player is claimed.

**Historical normalized-export stop archives, both accepted:**

| ZIP /Drive ID | Bytes /members | Whole SHA256 | Manifest SHA256 |
|---|---:|---|---|
| [preflight-M4-20261015.zip](https://drive.google.com/file/d/1sNQv6L7WMcSMB73AEvy-robzwQwMieIg/view) | 157,264 /35 | `59667b090aa52987ab8658ee9c6b42577a3f78588f0665704fe1aa6591b407ec` | `c46abb7d35977c6dfdc55e980c7e30cda3e5fe72543e302a87eb96adb2668e2a` |
| [closeout-M1-admin-20261015.zip](https://drive.google.com/file/d/1DdiCXX_odWKJXkjzH1q3VTeG8a2DAkpI/view) | 29,834 /15 | `7669f8d3ce21b56e6a94e6edeb3c4e0bfa3a98e7762992162ff7072895361dda` | `94d5b7d7a039581dccb7960a5c6fc4a0adb65b81a6cf1ee7d951e2fb286cd016` |

Each embeds `ARCHIVE-MANIFEST.json`; every member size/SHA256, manifest bytes
and whole archive hash pass local readback. Separate current native
uploaded1/uploading0/no-conflicts and independent exact ID/name/size/direct-parent
metadata confirm both uploads. Remote output archive bytes were not downloaded.
[Primary readback](docs/reports/hu200-v055-blend-artifacts/archive-receipt.json),
[native/cloud acceptance](docs/reports/hu200-v055-blend-artifacts/native-upload-observation.json),
[independent primary metadata](docs/reports/hu200-v055-blend-artifacts/cloud-upload-observation.json),
[closeout readback](docs/reports/hu200-v055-blend-artifacts/closeout-receipt.json),
[closeout native](docs/reports/hu200-v055-blend-artifacts/closeout-native-upload.json),
[closeout independent metadata](docs/reports/hu200-v055-blend-artifacts/closeout-cloud-upload.json).

The primary stores `research/guards/operations/input-verification/` raw resources,
intent, worker/stop/receipt and the first failed archive guard; `source/` holds
exact exporter/averager/guard and administrative helpers. Its incomplete restore
read is not a verified archive/input hash. The closeout stores the successful
sealing guard at `closed-seal-guard/`, final release, no-removal receipt and
expanded setup-failure summary under `receipts/`. All originals remain.
[Failures](docs/reports/hu200-v055-blend-artifacts/admin-failures.json).
Restoration: download a named ZIP into a fresh ignored path; verify the whole
SHA256 above, then verify each extracted member against `ARCHIVE-MANIFEST.json`.
Neither ZIP contains a model or a completed union/evaluation.

**Corrected raw-input dependencies:** accepted PR265 full ZIP
`1dnVW4lVL_FjnlkrhdU5D5K1eqiXAKlsI`, whole
`5fe98dddba46eff70b402ded1448c39280902b58cdded109d3cd3dec00aa404f`,
member `research/frozen/20000000000.gz`,4,960,844,586 bytes,
`c5929bda17457911347e47cd77a83dd8b34618a5542731bed96ece1fb4288b6f`;
[PR265 restoration index](#pr265-exact-hu200-k50-frozen-continuation-october-1314).
PR278's seed2026101421 local checkpoint and seed2026101422 full archive use the
[existing per-seed model/index/restore commands](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101421-model-index.json)
and [second-seed model/index/restore commands](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101422-model-index.json).
Second full archive `1xAg4LpkRM_XLre2TsQcDkn0voN48dAwO`,20,953,054,295 bytes,
whole `73e76b94333ae9236ab4b280a04b33d5c619abfa333cda1b7486160949347fbb`,
member `research/seed-2026101422/frozen/20000000000.gz`,4,957,316,628 bytes,
`e265c384686f003521e49158c5162e57175d3b53e405140cb494d30a8ec9660c`.
Use the same PR163 table pins/restoration record; originals/tables/shared Git
and open-PR dependencies stay protected. No current remote raw-input hash check
is claimed merely from cloud metadata. Full SHA256 verification is mandatory
before use. The stopped-preflight release is historical: the owner then
reauthorized M4 use for this corrected continuation.

PR297 merged October 16. The checkout and unique small evidence remain;
five independently archived restored inputs were retired in the
[October 16 cleanup](docs/artifacts/storage-vacuum-20261016.md). Remaining M4 working root:
`~/Local/hu200-v055-frozen-blend/`; keep its
`results/hu200-v055-blend/`, earlier preflight/input/tooling roots and runtime
`~/Local/hu20-k50-5b-first-pass-20261012/.venv/` protected. Verified read-only
checkpoint1421, frozen exporter and tables are APFS-cloned to
`results/hu200-v055-blend/protected-inputs/`;
[exact copy/hash receipt](docs/reports/hu200-v055-blend-artifacts/continuation-copy-receipt.json).
The removed seed1302/1422 raw checkpoints and reproduced averages formerly
lived at `results/hu200-v055-blend/inputs/<seed>/`; their exact restoration
archive/member/hash pins are in the cleanup receipt.
Accepted inactive archive download caches may be normally released only after
whole archive/checkpoint hash and exact average reproduction, with native/cloud
checks and per-file receipts. No forced offload or synced deletion.

**October 15,20:38 UTC cache receipt:** the verified PR265 archive's inactive
local download cache releases 26,698,072,064 allocated bytes via one ordinary
FileManager request. The same cloud file
[`1dnVW4lVL_FjnlkrhdU5D5K1eqiXAKlsI`](https://drive.google.com/file/d/1dnVW4lVL_FjnlkrhdU5D5K1eqiXAKlsI/view)
and same-size placeholder remain; no synced path or research original is deleted.
Its retained checkpoint/average paths, SHA256 pins, source archive/member,
current native/cloud evidence, raw resource summary and complete cache receipt
are [recorded here](docs/reports/hu200-v055-blend-artifacts/continuation-seed-2026101302-verified.json).
Restoration is the existing [PR265 command](#pr265-exact-hu200-k50-frozen-continuation-october-1314),
into a fresh ignored path, followed by the whole/archive-member SHA256 checks above.


**October 15,23:06 UTC cache receipt:** the verified seed2026101422 archive's
inactive local download cache releases 20,953,055,232 allocated bytes through
one ordinary FileManager request. The same
[`1xAg4LpkRM_XLre2TsQcDkn0voN48dAwO`](https://drive.google.com/file/d/1xAg4LpkRM_XLre2TsQcDkn0voN48dAwO/view)
and same-size placeholder remain; no synced path or research original is deleted.
[Exact retained checkpoint/average paths, input/archive/member SHA256s,
current native/cloud checks and cache receipt](docs/reports/hu200-v055-blend-artifacts/continuation-seed-2026101422-verified.json).
Restoration uses the [existing PR278 per-seed retrieval commands](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101422-model-index.json)
into a fresh ignored path, with whole archive and extracted-member SHA256 verification.

## PR298 — M1 v0.5.3 package prepared for owner review

[PR298](https://github.com/dberweger2017/CFR-NLHE-6max/pull/298),
[readiness](docs/releases/v0.5.3/READINESS.md),
[science](docs/reports/hu100-v053-translation.md).
**PR298 merged October 15.** The nonsynced M1 checkout
`~/Local/hu100-v053-release-package/`, canonical models/tables and publication
assets remain. The [October 16 cleanup](docs/artifacts/storage-vacuum-20261016.md)
retired 44 archived-evidence/redundant-copy paths with exact restoration receipts.
That cleanup performs no release, tag, publication or default change.
Candidate: PR272 original seed 2026100601, declared without selection;
verified average 3,196,291,551 bytes, SHA256
`c3a8edc4cc78098f07ac3e4ecbbb3dacae298a266b9fcd5fc788d0e2b6fcfc8e`.
The task’s initial size was the earlier parent’s; no candidate substitution.
Scientific source `3bfabb9d1d46f95544826f602686292acc2b538a`, canonical plan SHA256
`a2eec9a4ca9499f63df906ef61c8bcb4b205b410e2d65d99e9f994ea253cc5b4`.

All 720,896 original final hands replay/reproduce before readout. Seven paired
contrasts 0.00 [0.00,0.00] BB/100 pass the declared safeguard; fresh descriptive
direct +37.10 [30.16,44.04] BB/100. No v2 witness selected in this scientific
panel; random’s off-menu all-ins retain uniform fallback. All three real
v0.5.0–v0.5.2 trace hashes and old manifests match. Actual M1 smoke, every retained
failed/successful-attempt journal including the partial hand, and wrong
model/table/identity refusals verify. [Runtime/audit receipts](docs/releases/v0.5.3/READINESS.md).

Final 12 assets: `results/v053-release-package/assets/` in that checkout,
clean package source `ffa9ff7d9b68cd96c9cec218088f5a62fc6dcca2`; later integration/docs retain tested bytes.
[Every asset’s bytes/hash](docs/releases/v0.5.3/verification/asset-inventory.json).
Three parts plus K50 tables; fresh stdlib-only whole-model reassembly verifies.

Accepted science/evidence folder
[PR-298-hu100-v053-release-package](https://drive.google.com/drive/folders/1bK_JcDKPW16zIvwRGZyKli3Mp690ZQH-),
ID `1bK_JcDKPW16zIvwRGZyKli3Mp690ZQH-`, parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`.
Raw hands/decisions and full reproductions, sources, resource traces, partials,
all failures and restoration/rebuild provenance are retained in:

| Archive | Bytes | Whole SHA256 | Embedded manifest SHA256 |
|---|---:|---|---|
| [hu100-v053-package-evidence-M1-20261015.zip](https://drive.google.com/file/d/1V_ma54XVi0PTAFUDLe8nJJt1L5ADfGGd/view) | 603730754 | `8704a092b928de163bc8955dbd5fa2d4b2b965f4f0455996a1f857c420418599` | `c11cd598f329e905d4f63c3f7ab3100d01e74d10796645321edfe8060569184b` |
| [hu100-v053-package-lifecycle-M1-20261015.zip](https://drive.google.com/file/d/1BQUpP4dlG-mrPPF1H3P59rMC3bzOBrIN/view) | 262131 | `2670a634a6a2d4e958bf61c4876f289b3a146584bc268149e2de3d1805e1fc23` | `8ce1793af80459502c9ac566f5c219e81148d1f2a9960b7bfce5ec1d667ab58c` |

Each embedded member manifest is `ARCHIVE-MANIFEST.json`; every local member’s
size/SHA256 read back. Native uploaded=1, uploading=0, no pause/conflicts/trash,
exact document size and independent cloud ID/name/size/parent match establish
separate upload acceptance. **Remote archive bytes were not downloaded.**
The lifecycle ZIP closes the evidence archive guard and acceptance records;
its own final guard observations/acceptance are preserved in the compact Git
[closing receipt](docs/releases/v0.5.3/verification/archive-lifecycle-closing.json), avoiding a recursive archive. The exact ZIP backup made before native-client recovery remains. The later
October 16 cleanup retires only the explicitly receipted originals/copies.

Restore an evidence ZIP from the linked Drive ID or the current native client:

```sh
mkdir -p results/pr298-restored
cp "$HOME/Local/Research-Cloud/PR-298-hu100-v053-release-package/hu100-v053-package-evidence-M1-20261015.zip" "results/pr298-restored/hu100-v053-package-evidence-M1-20261015.zip"
printf "%s  %s\n" "8704a092b928de163bc8955dbd5fa2d4b2b965f4f0455996a1f857c420418599" "results/pr298-restored/hu100-v053-package-evidence-M1-20261015.zip" | shasum -a 256 -c -
python3 -m zipfile -e "results/pr298-restored/hu100-v053-package-evidence-M1-20261015.zip" "results/pr298-restored/hu100-v053-package-evidence-M1-20261015"
cp "$HOME/Local/Research-Cloud/PR-298-hu100-v053-release-package/hu100-v053-package-lifecycle-M1-20261015.zip" "results/pr298-restored/hu100-v053-package-lifecycle-M1-20261015.zip"
printf "%s  %s\n" "2670a634a6a2d4e958bf61c4876f289b3a146584bc268149e2de3d1805e1fc23" "results/pr298-restored/hu100-v053-package-lifecycle-M1-20261015.zip" | shasum -a 256 -c -
python3 -m zipfile -e "results/pr298-restored/hu100-v053-package-lifecycle-M1-20261015.zip" "results/pr298-restored/hu100-v053-package-lifecycle-M1-20261015"
```

`research/science/` contains raw experiment files, declarations and receipts;
`research/runtime-smoke*` contains failed/successful journals and independent
byte-verified audit snapshots. `source/` captures changed tracked source at the
archive’s recorded clean revision. Verify the embedded manifest/member hashes
before using a restored member. The private local play token is excluded.

Canonical inputs are separately indexed dependencies, excluded from these ZIPs:
[full model/table/archive/member pins](docs/releases/v0.5.3/TRANSLATION_PROTOCOL.md).
Model archive Drive `1p7LmF9xRGXroTLDqNiY4eRwPuMC2IRiX`, folder
`1YeDWiUGZjIgiwNsA2BAoc6SLWVb7hsZq`; member
`averages/5000000000.average.gz`, 3,196,291,551 bytes /C3 hash above.
Tables archive Drive `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`, folder
`1gwungsUq-b9uey8InGy0yOD2GbaMRhp-`; members under
`hu20-equity-buckets-20261005/`, with all three full sizes/hashes in that protocol.
The restore tools verify whole archive, manifest and member pins:

```sh
python -m scripts.retrieve_hu100_model --release v0.5.3 \
  --archive "$HOME/Local/Research-Cloud/PR-272-hu100-v2-frozen-5b/hu100-v2-frozen-5b-average-M4-20261014.zip" \
  --out models/pr298-v053-restored
python -m scripts.retrieve_hu100_tables \
  --archive "$HOME/Local/Research-Cloud/PR-163-equity-buckets/hu20-equity-buckets-20261005.tar.gz" \
  --manifest "$HOME/Local/Research-Cloud/PR-163-equity-buckets/ARCHIVE-MANIFEST.json" \
  --out models/pr298-k50-restored
```

The three real compatibility models use the exact published
[v0.5.0](docs/releases/v0.5.0/PUBLICATION.md),
[v0.5.1](docs/releases/v0.5.1/PUBLICATION.md),
[v0.5.2](docs/releases/v0.5.2/PUBLICATION.md) assets/pins. Retrieve each with
`gh release download v0.5.2 --repo dberweger2017/CFR-NLHE-6max --dir models/pr298-v052-restored`
(substitute v0.5.0/v0.5.1 and a fresh directory), then check its published
bytes/hashes. The v0.5.2 whole model remains 2,121,415,396 bytes, SHA256
`0ed7f9512996bb3e9535a7258a5d0e4bc8c00f22734d511c642c0e5b95cbd3c0`.
No inference model was added to Git.

[Interim cache/archive-cache cleanup](docs/releases/v0.5.3/verification/cleanup-interim.json),
[primary cache retirement](docs/releases/v0.5.3/verification/cleanup-primary-receipt.json)
and [package rebuild retirement](docs/releases/v0.5.3/verification/package-rebuild-retirement-receipt.json)
name exact paths, input pins, unchanged inventories, no-live-handle checks and
rebuild commands. The primary caches reclaimed 10,063,863,808 allocated bytes;
accepted inactive native archive-cache eviction reclaimed 5,188,251,648 bytes,
leaving same-ID/size uploaded placeholders and all extracted inputs. Completed
legacy caches were also retired. The initial failed package’s large payloads
were temporarily retired for a fresh corrected build, then byte-identically
restored through verified hardlinks; no net package-space reclamation is claimed.
All unique evidence, canonical models/tables, auxiliary source and other PRs’
dependencies remain. No synced deletion or forced offload.

## More M1/M4 storage — October 15

This owner-requested pass retires **8.370 GB on M1 /7.675 GB on M4**;
verified free **37.297 GB /80.231 GB**. **516 archived original paths** (474 unique
inodes) from merged PR149/164/169/185 are recoverable from current accepted
archives. M1 also removes unused install staging and old unopened browser-resource
cache files. Earlier passes are excluded. Open PR292/297/298, current release/blend
inputs, source/worktrees/Git, failed PR278 uploads, personal data and installed
apps remain. **223 stable retained files** pass metadata checks.

[Restoration and regeneration](docs/artifacts/storage-vacuum-20261015-more.md) ·
[all exact archive/member/hash locators](docs/artifacts/storage-vacuum-20261015-more-locators.csv) ·
[accepted private receipt](https://drive.google.com/file/d/1OyTa15dy7wUsLUyw2rByRMXfT1mcsU-g/view?usp=drivesdk)
(4,525,074 bytes, SHA256 `d11197619fabaeb909971d2ce8fcd2ea1043717d6a2457bf6ab644afcc337274`).
Existing manifests/provenance and unchanged source history are used with current
native/cloud acceptance; no archive/member payload download or rehash. No synced
deletion, force offload, scientific retry or unattended schedule.


## M4 and M1 storage — October 15 evening

Owner-requested cleanup reclaims **17.075 GB on M4 /25.208 GB on M1**;
verified free **73.785 GB /38.578 GB**. M4 retires PR296's unchanged restored
seed1502 average, two rebuildable policy caches and two accepted uploaded ZIP
caches. M1 retires 1,353 unchanged merged PR149 retrieval paths (391 unique
inodes, 8.918 GB), plus 16.290 GB of inactive rebuildable caches/installers.
Open PR292/297/298 dependencies, HU100 release inputs, HU200 blend inputs,
Slumbot originals/journals, tables, partial/failure evidence, worktrees/Git and
failed PR278 seed1 uploads remain. **12,686 protected files** pass metadata checks.

[Exact restoration and rebuilds](docs/artifacts/storage-vacuum-20261015-evening.md)
record all archive/member/hash pins and retained paths. [Accepted private receipt](https://drive.google.com/file/d/1dS_sRfn8TrUQuR1Jf1zLmRwtKDtP4ab5/view?usp=drivesdk):
1,672,016 bytes, SHA256 `b582c20ca41bffd4a0197b771f1910a2d5d45a471c3b4146c31eecdc03dda325`.
Current native/cloud acceptance and recorded source modification history are
checked; no archive payload is downloaded or rehashed. Ordinary per-file native
eviction only; no synced deletion, forced offload or unattended schedule.


## PR296 — frozen HU100 v0.5.3 completion and three-seed readout

[PR296](https://github.com/dberweger2017/CFR-NLHE-6max/pull/296),
[readout](docs/reports/hu100-v053-completion.md),
[operational declaration](docs/hu100-v053-completion.md).
The owner authorized only the eight never-started comparisons from merged#286.
Canonical scientific plan SHA256 remains
`f61d0140cfdb0dc39610ed62ec369afb1ab724b4768f0db691f4cd23268d7a20`;
scientific source `ed090caecde29569a5c7cd44e49f6dc434145e9c`, native binary
`4f6abcbb954c3c744448c2a3542ab3164e0e1a015cb05ecebeda077525991cd4`.
The operational adapter was committed before hands in `3662b2f2`; its exact SHA256,
new10102-second cap,16:50:09UTC deadline, original pilot-derived costs,1.25margin
and1800s closeout reserve are in the declaration/readback receipts.
No new pilots, count changes, failed-hand reruns or scientific changes.

**Final:** all17comparisons /1,703,936original final hands independently replay
and exactly reproduce before readout. Prior nine comparisons /983,040hands
are unchanged; eight newly completed comparisons /720,896hands use the exact
roots20261015286110–20261015286117 and full16384panel/131072direct blocks.
All three seeds meet#272’s historical rule; descriptive direct gains against
translated v0.5.2 are +47.04[40.13,53.94], +40.95[34.02,47.87],
+45.42[38.49,52.36]BB/100. Full panels retain deficits, including half-pot.
This is no release gate or overall package verdict; the owner decides merge.
[Per-comparison inputs/roots/counts/raw pins](docs/reports/hu100-v053-completion-artifacts/final-verification-summary.json),
[all exact/selected reached support](docs/reports/hu100-v053-completion-artifacts/summary.json),
[coverage CSV](docs/reports/hu100-v053-completion-artifacts/coverage.csv).

M4 unsynced working root `~/Local/hu100-v053-complete-20261015/` remains protected
while this PR is open. `frozen-source/` is the clean exact scientific checkout;
`final/` holds only the eight new comparisons, `readout-view/` references the
unchanged nine in#286, and `inputs/2026101502.average.gz` is the restored average.
Protect the original#286 root/shared Git, its original-seed input, released
v0.5.2 input and canonical K50 table dependencies. No model/checkpoint/evidence
or synced file was deleted. The two inactive candidate caches were already
absent per#286’s final-phase retirement receipts; the release cache was also
already retired at terminal closeout. Only the two required caches were rebuilt,
and both are retained. [No-removal cleanup receipt and rebuild provenance](docs/reports/hu100-v053-completion-artifacts/cleanup-receipt.json),
[cache state](docs/reports/hu100-v053-completion-artifacts/cache-retirement-state.json).

New designated folder [PR-296-hu100-v053-complete-readout](https://drive.google.com/drive/folders/1ZNCG7X8600YA-qTk0wC1LtUSSyDj8VcE),
ID `1ZNCG7X8600YA-qTk0wC1LtUSSyDj8VcE`, direct parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`.
Both ZIPs have embedded `ARCHIVE-MANIFEST.json`, complete local member size/SHA256
readback and whole hashing. **Both uploads are accepted separately:** current
native uploaded/no-pending/no-conflicts/exact-size state plus independent Drive
ID/name/size/direct-parent metadata. Remote ZIP bytes were not downloaded or
verified. [Catalog and individual local/native/cloud receipts](docs/reports/hu100-v053-completion-artifacts/archive-catalog.json).

| Accepted archive | Bytes /members | Whole SHA256 | Manifest SHA256 |
|---|---:|---|---|
| [hu100-v053-completion-evidence.zip](https://drive.google.com/file/d/12l23aygPaBinIZNDtp_K0shR_wx6zqf3/view?usp=drivesdk) | 635,934,911 /144 | `0603c5b0975aa3ca8e70d1665fdf59a56b7a9521ba1e453d73b8594fb5e79417` | `83c35dbffaa47e0db72dcce2467fe3d334217d84683da05ea88370989eae0dfa` |
| [hu100-v053-completion-lifecycle.zip](https://drive.google.com/file/d/1KLpN8GNx_1y96R3upHQxUgXCqMlWEHNj/view?usp=drivesdk) | 38,620 /11 | `fedbbbe2ca7ea854bfe0afc58d4ab064bbbb46d83678fcec295c9369ca9def59` | `660e38da0897955b1435e1f841d9719b89be03d7aedb3bf75690e4de53dd1fb2` |

Evidence archive ID `12l23aygPaBinIZNDtp_K0shR_wx6zqf3` retains the eight original/reproduction
trace sets, every replay/selected-support/cost receipt, global barrier/summary,
input restoration, prospective envelope/readback, failures/setup observations,
cleanup receipt, adapter/closeout commands and the closed739-sample scientific
guard. It references the accepted#286 raw archive for the nine reused comparisons,
not a new copy or rerun. Lifecycle archive ID `1KLpN8GNx_1y96R3upHQxUgXCqMlWEHNj` retains the closed
evidence-archive guard (two raw samples), evidence acceptance/catalog inputs and
readout rendering source. Its own final two resource samples survive in the
compact [M4 release receipt](docs/reports/hu100-v053-completion-artifacts/m4-released.json).
All743five-second observations are accounted for; no breach or scientific failure.
[Final resource summary](docs/reports/hu100-v053-completion-artifacts/final-resource-summary.json).

The seed2026101502 inference input was restored and SHA256-verified from accepted
Drive archive `1thfF0zPFYQT5QxAa0pav_RWZpYE66p0u`, whole
`275f7ed7ca143f05ca64a27d93163a08e829c2e7ca2c9d71b1a2a9791fc6f0df`,
manifest `e3f56f9b972009dd96c83e5f4d66842514c2bbd7bd421e5b611c080baffd027b`,
member `averages/2026101502/5000000000.average.gz`,3,187,447,872bytes,
SHA256 `a476afa7334968087e5dfdb268d3897f9c2afba13905694c054bca2db4a59c19`.
[Restoration receipt](docs/reports/hu100-v053-completion-artifacts/input-restoration.json)
records the original archive path and exact member; [PR286](#pr286--hu100-v053-three-seed-campaign-terminal-partial)
provides the accepted archive link and model restore command. The release model
remains hash `0ed7f9512996bb3e9535a7258a5d0e4bc8c00f22734d511c642c0e5b95cbd3c0`;
#163’s three K50 pins and all model hashes match the plan.

For a raw member, download the accepted named ZIP to a fresh ignored path,
then verify whole/manifest/member hashes and extract without overwriting inputs:

```sh
python - <<'PYRESTORE'
import json
from pathlib import Path
from scripts.run_hu100_k50_v2 import restore
catalog = json.loads(Path('docs/reports/hu100-v053-completion-artifacts/archive-catalog.json').read_text())
receipt = dict(catalog['archives']['evidence'], path='results/pr296-downloads/hu100-v053-completion-evidence.zip')
restore(receipt, 'research/final/direct-2026101502/play/hands.jsonl.gz',
        Path('results/pr296-restored/final/direct-2026101502/play/hands.jsonl.gz'))
PYRESTORE
```

Other exact raw members follow `research/final/<label>/play|reproduction/`;
the manifest gives their sizes/hashes. Scientific raw resources are
`research/guards/operations/completion/resources.jsonl`; closed evidence-archive
resources are in the lifecycle ZIP at
`research/guards/operations/archive-evidence/resources.jsonl`.
Original#286 pilots/training/nine-comparison failures and raw evidence remain
in its already accepted archives; no original archive was re-audited for cleanup.

**M4 released15:10:38UTC /17:10:38CEST October15:** all owned scientific/archival
workers exited, both locks verified free,56.51GiB free. This was posted and read
back in the PR, alongside revised PR closeout ETA15:45UTC /17:45CEST; actual
merge remains the owner’s decision. No further research/archival CPU, background
schedule, release, tag or default change is authorized by this closeout.

## Merged PR286 storage retirement — October 15, 13:45 UTC

Owner-requested cleanup after current merged-status/upload/dependency review
reclaims **50.124 GB** on M4: eight unchanged archived training/model originals
**28.261 GB** and two accepted model ZIP caches **21.863 GB**. Verified
**78.787 GB free**. This supersedes earlier local-original retention only for
the eight exact paths; their final averages/checkpoints/current exports remain
restorable through four accepted model/average Drive archives.
[Exact archive/member/whole/manifest hashes and restoration](docs/artifacts/storage-vacuum-20261015-pr286.md);
[accepted private receipt](https://drive.google.com/file/d/1HKyQUkGffO1_UH-PzllfayS0eM7_N7AL/view?usp=drivesdk),
`1HKyQUkGffO1_UH-PzllfayS0eM7_N7AL`, 84,810 bytes, SHA256 `ea0a16e468b58b0a907e2eb7385eb80ac5ccf02d83ad6cb82dd652c3c779a06f`.
All source/worktrees/shared Git, original-seed/released inputs, canonical tables,
partial/failure/raw evidence and open PR292 dependencies remain; 109 protected
files match metadata. Same-size online-only ZIP placeholders/cloud IDs survive.
No payload download/repeated hashes, synced deletion/force/unpin, process signal,
scientific readout/retry or unattended work.

## M4 uploaded-cache supplement — October 15, 12:42 UTC

Another **10.593 GB** released normally from five confirmed uploaded unused ZIP
caches as PR286 packs its evidence. Total for this owner's closeout cleanup is
**28.828 GB**; M4 has **28.742 GB free** after creating the large archives.
Both full-model ZIPs and all PR286 originals/inputs remain; 12 protected paths
match metadata again. Same-size native placeholders/cloud files survive.
[Exact five paths, residency restoration and checks](docs/artifacts/storage-vacuum-20261015-closeout.md#uploaded-cache-supplement-during-archive-packing--1242-utc);
[accepted supplement receipt](https://drive.google.com/file/d/1h9Mp1FyPc10U5WyOEjAXHWQHujnh6Nxm/view?usp=drivesdk),
`1h9Mp1FyPc10U5WyOEjAXHWQHujnh6Nxm`, 24,884 bytes, SHA256 `b61caabfd1c12e9a006e025adfd3fb8c2439b7ebfd3a4e321282ddcf850b372c`.
Normal native per-file eviction only; no forced offload/unpin/synced deletion,
active original retirement, repeated payload hashes or unattended cleanup.

## M4 evidence-closeout space — October 15 afternoon

Owner-requested cleanup reclaims **18.235 GB**: six unchanged archived inactive
HU200 model copies (17.343 GB), six unused Rust debug caches and pip downloads
(0.891 GB). M4 has **40.041 GB /37.291 GiB free** at 12:33:12 UTC.
All current PR286 model/input/table/evidence/policy-cache paths and PR292 work
remain; server copies are intact. Earlier local-retention notes are superseded
only for the six named copies. Seed1 full retry is missing/unaccepted; its
checkpoints/current export and failed canonical/Lost and Found stay.
[Exact model/archive/member hashes, source-history checks and rebuilds](docs/artifacts/storage-vacuum-20261015-closeout.md);
[accepted receipt](https://drive.google.com/file/d/19BFM2fOtr4K5jQ6axgTTyxUjPzM8_D2M/view?usp=drivesdk),
`19BFM2fOtr4K5jQ6axgTTyxUjPzM8_D2M`, 6,617,574 bytes,
SHA256 `e22e8d7d9d6e0e9592e2121e66d215c8f599300aff3a438a6287a365daa66831`.
[Owner-requested Vacuum Cleaner Bot comment](https://github.com/dberweger2017/CFR-NLHE-6max/pull/286#issuecomment-6192153333) confirms
headroom for archival closeout, with no change to the scientific stop/retry.
No payload download/repeated hashes, synced deletion, force offload or process
signaling. No unattended cleanup/monitoring is scheduled.

## PR291 — N-player size measurements and bounded smoke (owner-reviewed, October 15, 2026)

[PR291](https://github.com/dberweger2017/CFR-NLHE-6max/pull/291), branch
`feature/nplayer-size-smoke`; [report](docs/reports/nplayer-size-smoke.md),
[protocol](docs/nplayer-size-smoke-protocol.md). The owner cleared the independent
PR289 review at `5df55c52` before these dependent measurements. Size study
source `78954644`; export/loader native implementation `0e836e52`; fixed smoke
runner `cdd8959a`. Full source, binary and input pins are in the report receipts.

**Protected working evidence, not an accepted cloud archive:**
`bb128:/home/dberweger/nplayer-size-smoke-20261015/`. Retain the complete root:
pilot/main size measurements, commands/logs/watchdog resources, source bundles,
key-compatibility checkpoints, policy fixtures, the fixed smoke's fresh/prefix/
resumed checkpoints, scoped-average export and privileged replay traces,
independent audits, regression payloads and all setup/failure evidence.
Compact receipts and the growth figure live in
`docs/reports/nplayer-size-smoke-artifacts/`. Generated checkpoint/policy/trace
payloads are not committed. Cloud archival/upload acceptance and cleanup remain
pending; no original has been removed. A transport ref-name error before the
small audit test was corrected before any compute; it did not rerun an experiment.

For a needed model, copy its receipt-named path into a fresh ignored directory,
for example `rsync -a bb128:/home/dberweger/nplayer-size-smoke-20261015/smoke/scoped-average.gz results/nplayer-smoke/`,
and verify its full SHA256 against the smoke result before use. This is host
retrieval, not cloud restoration. The policy explicitly combines a preflop
average with postflop current regret matching; it is not a released model.
The completed 200,000,154-node smoke has a 335,278,630-byte fresh/resumed
checkpoint, SHA256 `2bfe844a2bba1161b354bc5d7af721221786a23a57d775447cf8ede2fcc33b4a`.
Its 225,158,368-byte scoped export has SHA256
`fcbe8bd5733572fe9f9046840d6e277a0b11ce0ac96936546df0815be218485e`.
[Recovery pins](docs/reports/nplayer-size-smoke-artifacts/smoke--recovery.json),
[export audit](docs/reports/nplayer-size-smoke-artifacts/smoke--export-audit.json)
and [exact operations](docs/reports/nplayer-size-smoke-artifacts/smoke--operations.json)
record the remaining paths and identities.

Dependencies: `repo` is a shared clone of PR289's host checkout, which itself
depends on PR288 and #283's shared Git objects. `.venv` and `tables` refer to
#283's qualified environment and pinned K50 inputs. Original Drive archive,
member, hashes and retrieval provenance are in
[#283's input receipt](docs/reports/cygnus-x1-artifacts/input-restoration.json).
Protect the entire dependency chain, active worktree and ignored local
`planning/nplayer-size-smoke/` helpers/receipt copies. No M4 use or cleanup.

## PR289 — N-player traversal and known games (merged with owner authorization, October 15, 2026)

[PR289](https://github.com/dberweger2017/CFR-NLHE-6max/pull/289), branch
`feature/nplayer-traversal-known-games`; [report](docs/reports/nplayer-traversal.md),
[protocol](docs/nplayer-traversal-protocol.md). Initial scientific source
`1578d66fe7e47bed1d72ee34651893d76d625824`; final core/confirmation source
`7900a8019ed6b868891c0b733adfa0da768f1a1e`, native tree
`e3f8ad4e4190fefbdde4f7cdeb68f81e848a0fa0`. Rebase after the owner's PR288 merge
produces `f4bc8d2b689060ce56f4fedd6fcb4b375aa19a78` with identical native bytes.

**Protected open-PR working evidence, not an accepted cloud archive:**
`bb128:/home/dberweger/nplayer-traversal-20261015/`. Retain the complete root,
including failed setup probes, first failed Leduc quality study, separately
owner-approved passing confirmation, analytical/uniform reference profiles,
original-endpoint byte reproduction, commands, logs, watchdog telemetry,
source bundles/stashes, binaries, small-game checkpoints/exports and cash/HU
regression payloads. Compact receipts live in
`docs/reports/nplayer-traversal-artifacts/`. No generated policy or checkpoint
is committed to Git. Cloud archival/upload acceptance and cleanup are pending;
no original has been removed.

Each initial/confirmation result names its relative average-profile path and
SHA256 plus its sibling checkpoint SHA256. Exact runtime arguments, binary
hashes and source pins are in the corresponding admission/command receipts.
For a needed payload, copy its receipt-named path into a fresh ignored local
folder, for example `rsync -a bb128:/home/dberweger/nplayer-traversal-20261015/leduc-confirmation-results/leduc-2026101511/ results/nplayer-confirmation-seed1/`,
then verify complete SHA256s against
[confirmation results](docs/reports/nplayer-traversal-artifacts/leduc-confirmation-results--results.json).
This is host retrieval, not accepted cloud restoration. This experiment's
small-game exports are evaluator inputs, not cash-game policies for play.

Dependencies: `repo` is a shared Git clone of PR288's host checkout and relies
on both that object store and #283's qualification object store. Its `.venv`
points to `/home/dberweger/cygnus-qualification-20261014/repo-main/.venv`;
`reference-packages` is a separate OpenSpiel 2.0.2 installation, leaving the
qualified environment unchanged. `tables` points to #283's qualification K50
inputs; original archive/member/hash/retrieval provenance is in
[#283's input receipt](docs/reports/cygnus-x1-artifacts/input-restoration.json).
Retain all these dependencies, the active checkout and its ignored local
`planning/nplayer-traversal/` helper/receipt copies through independent review.
No M4 data or process is used.

## PR288 — N-player rules parity (reviewed and owner-merged, October 15, 2026)

[PR288](https://github.com/dberweger2017/CFR-NLHE-6max/pull/288), branch
`feature/nplayer-game-parity`; [report](docs/reports/nplayer-game-parity.md).
Scientific source `35483892a3aba6e51cc1ba3f1c0963c7e3fb9c34`, native tree
`a863c89425bb5f36f231dad52018c24e7b744f18`. One million three-player hands,
5,981,964 decisions, zero pinned-engine mismatches; the ordered complete-trace
SHA256 is `67ae6a3f153e021ec579f5547e1fb9b2fba132633da3b455c6ad1293ec21c366`.
Traces stream without retaining bulky successful fixtures; the pinned source,
engine and seeds in the [result](docs/reports/nplayer-game-parity-artifacts/million--result.json)
reproduce the stream. No N-player training model has been produced.

**Protected open-PR working evidence, not an accepted cloud archive:**
`bb128:/home/dberweger/nplayer-phase1-20261015/`. This contains the failed initial
pilot, corrected pilot, million/supplemental parity runs, exact commands, logs,
watchdog telemetry and HU regression checkpoints/exports. Compact results are in
`docs/reports/nplayer-game-parity-artifacts/`. Generated payloads remain outside
Git. No Drive archive/upload acceptance or cleanup is claimed; archival closeout
is pending. Retain this root and its dependencies through independent review.

HU regression payload pins and commands are recorded in
[HU identities](docs/reports/nplayer-game-parity-artifacts/hu-identities--receipt.json),
[#250 fresh/resume](docs/reports/nplayer-game-parity-artifacts/gate-results--checkpoints.json)
and [HU20 identity](docs/reports/nplayer-game-parity-artifacts/hu20-release-identity--result.json).
For a needed payload, copy its receipt-named path from bb128 into a fresh ignored
`results/` directory with `rsync -a bb128:/home/dberweger/nplayer-phase1-20261015/<path> results/<new-path>`
and verify its complete SHA256 against the corresponding receipt before use.
This is host retrieval, not cloud restoration.

Read-only dependencies: `repo/.venv` points to
`/home/dberweger/cygnus-qualification-20261014/repo-main/.venv`; the new shared
Git clone also depends on that qualification checkout's object store.
`tables` points to `/home/dberweger/cygnus-qualification-20261014/tables`.
All three full K50 inputs were rehashed before use. Their exact Drive archive,
member paths, sizes, hashes and retrieval commands remain in
[#283's input restoration receipt](docs/reports/cygnus-x1-artifacts/input-restoration.json).
Do not remove these inputs, the shared Git store, or either active checkout.

## M4 headroom for HU100 seed qualification — October 15

Owner-requested cleanup reclaims **17.826 GB** from five unchanged archived
PR278 seed-2 checkpoints/current export after its current merged status,
upload acceptance and dependency/modification-history checks. Verified M4
**64.977 GB /60.514 GiB free** at 2026-10-15T06:33:23Z.
Both final averages, all seed1 originals, shared inputs/tables, new HU100 root
and server preparations remain. Seed1 full retry is still unaccepted, so its
checkpoints/current export remain. Earlier PR278 local retention snapshots are
superseded only for these five exact paths.
[Exact archive/member/hash restoration and preservation](docs/artifacts/storage-vacuum-20261015-m4-admission.md);
[accepted per-path receipt](https://drive.google.com/file/d/1OSxDRcAd6hfmwf5cX9lJzOvycoqWZskG/view?usp=drivesdk),
`1OSxDRcAd6hfmwf5cX9lJzOvycoqWZskG`, 39,825 bytes,
SHA256 `847837f8987c157acc4eef7ffb5866e39dfa27fd1a70ddb93da904a95befa11e`. No payload download/repeated hashes,
synced deletion, force offload or research-process signaling.

## PR278 — v0.5.5 confirmation seeds (science complete, upload handoff, October 15, 2026)

[PR278](https://github.com/dberweger2017/CFR-NLHE-6max/pull/278), branch
`feature/hu200-v055-confirmation`. [Report](docs/reports/hu200-v055-confirmation.md).
M4 source `9c449929e4b41e8c60383e682bea1e0e1e4c01d5`; ignored unsynced root
`~/Local/hu200-v055-confirmation-20261014/results/hu200-v055-confirmation`.
Fixed first-build clock October 14 15:57:16 UTC through October 15 03:57:16 UTC.
Initial disk block is preserved; fresh owner-cleared admission passed.

Seed **2026101421**: **20,000,000,322 actual nodes /85,373,916 unchanged keys**,
every-row final current/average audit passes at 20:05:35 UTC. Final average
`seed-2026101421/frozen/20000000000.average.gz`, **3,162,671,080 bytes**, SHA256
`c08d86a9615022df7015d34e5dc3de2705bbb8346ed6976bd72284e71d91f444`.
[All model pins/audit](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101421-final.audit.json),
[complete lineage](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101421-frozen-complete.json).
Retain cap, 5B and final checkpoints for resume. Seed **2026101422** launches
20:22:19 UTC after those audits with 7.58 hours left and 58.66 GiB free; its
cap is 755,276,076 actual nodes /85,373,928 entries. Its verified frozen save is
20,000,000,096 nodes /16,827,728 iterations with unchanged keys; training and
exports and every-row audits are complete at October 15 **00:38:20 UTC**.
Final average `seed-2026101422/frozen/20000000000.average.gz`, **3,162,064,602 bytes**,
SHA256 `b191c5ed8b943d138e6076fb4a1b0117c98964d92dd2d6253e157f696f691f6f`.
[Final model pins/audit](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101422-final.audit.json),
[closed resources](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101422-resource-summary.json).
Both seeds finish inside the original deadline with unchanged guards; M4 workers
are exited and both research locks are free. Both server model/cache preparations
and owner-started launchers now pass; no play. Seed 2 archives fit by sealing
the full ZIP on M1 and the separate average ZIP on M4, in the same cloud folder.
[Second cache/launcher receipts](docs/reports/hu200-v055-confirmation-artifacts/server-seed-2026101422/launcher-receipt.json).

First average transfer to db-ocean is SHA256 verified, its new read-only cache
passes all payload hashes, and `~/deepcfr-slumbot/run-v055-seed-2026101421.sh`
is prepared/syntax checked, not started. [Server receipts](docs/reports/hu200-v055-confirmation-artifacts/server-seed-2026101421/cache-receipt.json). Other server sessions/paths
are protected. Canonical archive folder
[PR278](https://drive.google.com/drive/folders/1-0y8ETC4xqzfGzSMOnt9BWMJAUkqpNiP),
ID `1-0y8ETC4xqzfGzSMOnt9BWMJAUkqpNiP`, under project folder
`188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. Per-seed full and separate final-average
ZIPs are all locally sealed/readback verified. Seed 1's full ZIP is locally verified:
**20,952,808,971 bytes**, SHA256 `88554b5a0698bfe1eb9b7a596340df71500ba7d1caf6bf1d41114704676b932d`,
manifest `6fe3742f89c50288381045d87f5309c04538ea9eb91e8806b5fc974764383b39`, 52 members.
Separate final-average ZIP: **3,162,672,661 bytes**, SHA256
`27790a65a55f4e95e7818511118ac62b09387c41f432727a102522f53611f85f`,
manifest `678205c4f4894d643f75e4b08d064649e2e983bc0f5e7901505d640997de8f25`, one member.
[All archive IDs, member pins and usable local restoration command](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101421-model-index.json).
**Final-average ZIP accepted**: [Drive `1OAKKAxH91_flAKK9eWa4peCy_jUImhDl`](https://drive.google.com/file/d/1OAKKAxH91_flAKK9eWa4peCy_jUImhDl/view?usp=drivesdk),
native uploaded1/uploading0/no conflicts and independent ID/name/3,162,672,661-byte
size/direct-parent match. **Full ZIP is sync-blocked:** Drive UI reports “Can’t sync file, moved it to
‘Lost and Found’ folder”; native uploaded0/uploading1 is stale and remote size
still partial. The intact verified local full ZIP remains canonical; the separate
Lost and Found copy is an earlier **1,481,657,243-byte partial**. Both are retained.
[Exact paths and read-only error receipt](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101421-sync-error.json).
Never restore either partial copy. No remote bytes downloaded or verified. The
closeout supplement was initially blocked; its later accepted upload is recorded below. Seed 2's average-only ZIP is locally member-readback verified:
**3,162,066,289 bytes**, SHA256 `76a82e8c1f757f295a7f2498b429047eff23befb29fe3f7d48580f4cdb84332e`,
manifest `14ec89c65d748a7fd2204546793108a152515d24933aded0753404ec29539089`,
one member `averages/seed-2026101422/final.average.gz`. **Upload accepted:**
[Drive `1nOhwFtDzJakpkB7MnHdk5JgY75CRnQjT`](https://drive.google.com/file/d/1nOhwFtDzJakpkB7MnHdk5JgY75CRnQjT/view?usp=drivesdk),
native uploaded1/uploading0/no conflicts plus independent ID/name/size/parent
match. No remote archive bytes downloaded. Seed 2 full ZIP is now locally
verified: **20,953,054,295 bytes**, SHA256
`73e76b94333ae9236ab4b280a04b33d5c619abfa333cda1b7486160949347fbb`,
manifest `6c8cafeca8e855e7d8251bf0110f09ff1b3cc3e0e722254479c06a9a3ac553b1`,
48 members, complete local readback. [Drive `1xAg4LpkRM_XLre2TsQcDkn0voN48dAwO`](https://drive.google.com/file/d/1xAg4LpkRM_XLre2TsQcDkn0voN48dAwO/view?usp=drivesdk)
is **upload-accepted at 05:51 CEST**: native uploaded1/uploading0/no conflicts
and independent ID/name/exact20,953,054,295-byte size/direct-parent match.
Seed 1 full remains sync-blocked; its partial remote version is not a restoration source.
The owner later authorized retry and handoff without waiting for completion.
`hu200-v055-seed-2026101421-full-retry-20261015.zip` in the same canonical folder
is an APFS clone of the complete verified original: **20,952,808,971 bytes**,
whole SHA256 `88554b5a0698bfe1eb9b7a596340df71500ba7d1caf6bf1d41114704676b932d`
and the same manifest/member hashes. **Visibly uploading**, native uploaded0/
uploading1; no cloud acceptance yet. Original/failed partials retained.
[Retry](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101421-upload-retry.json),
[acceptance handoff to Vacuum Cleaner](docs/reports/hu200-v055-confirmation-artifacts/upload-handoff.json).
The [closeout supplement](https://drive.google.com/file/d/1Pg4fSvilquKi53C0EIFfjE0SPf6qgLhi/view?usp=drivesdk) is **upload-accepted**: **873,329 bytes**,
SHA256 `14f92de8e5423bd743af96ea4d14b47d81fa55d2f6bc041fda77585b7152f458`,
manifest `b6b1dacebf5b9ddd48ce70658f0ae645dcbdd4614b089bf56994e255ab9c1edb`,
159 members; full local readback, native uploaded/no-pending/no-conflicts and
independent ID/name/size/direct-parent match. It retains all closed administrative,
server, observer and archive failure/source/resource evidence, excluding private
callback data. No remote archive bytes downloaded.
[Receipt](docs/reports/hu200-v055-confirmation-artifacts/closeout-archive-receipt.json),
[restore command](docs/reports/hu200-v055-confirmation-artifacts/closeout-archive-index.json).
Retry upload is confirmed progressing at **10%**; Vacuum Cleaner takes over
completion/acceptance and Drive ID indexing per owner. No new monitor or cleanup.
Campaign interval and disabled webhook removed at the terminal block; [receipts](docs/reports/hu200-v055-confirmation-artifacts/schedule-removal.json).
[Second seed model pins and full/average local restore commands](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101422-model-index.json).
This campaign removed or evicted no research originals or synced files;
other open roots are untouched. The later owner-authorized seed-2 ZIP cache
release is recorded separately below. Preserved administrative failures; no scientific retry.

## Completed-work cleanup — October 15

Owner-requested pass reclaims **19.342 GB**: M1 **10.733 GB** /M4 **8.609 GB**.
Verified free space M1 **37.846 GB** /M4 **47.149 GB**. Five fully accepted unused
ZIP caches become online-only; one unchanged backed-up PR283 coordinator ZIP
and four inactive Rust debug caches/one PR268 policy cache are removed outside
sync. Model/table originals, all worktrees/shared Git and separate server inputs
remain. Failed seed1 canonical ZIP, its still-uploading retry and Lost and Found
remain protected; PR278 is open for administrative closeout.
[Exact paths, restore/rebuild commands and preservation](docs/artifacts/storage-vacuum-20261015-completed.md);
[accepted receipt](https://drive.google.com/file/d/14AXtp0Bl3JbPNCHuDvdU-7SwT1ch5nP9/view?usp=drivesdk), `14AXtp0Bl3JbPNCHuDvdU-7SwT1ch5nP9`,
3,182,322 bytes, SHA256 `cf174b03d1780d48c546042dbbc958f7707dfe7f35ff6a305cfae4142bf2fec8`.
Current native/cloud acceptance, dependency/open-handle checks and exact
size/modification history precede cleanup. No payload download/repeated hashes,
synced deletion, force eviction, unpinning or unattended maintenance.

## Urgent M1 uploaded cache release — October 15

Owner-requested urgent cleanup releases **20.953 GB**, restoring
verified M1 free space to **27.310 GB** at 2026-10-15T05:21:29Z.
Only PR278's uploaded, unused seed-2 full ZIP cache becomes online-only; its
[unchanged Drive file](https://drive.google.com/file/d/1xAg4LpkRM_XLre2TsQcDkn0voN48dAwO/view?usp=drivesdk) and same-size placeholder remain. Standing
inactive-cache permission applies after current upload/identity/dependency/open
handle checks; no original or active input is removed. Failed seed1 canonical
ZIP and Lost and Found, both open roots and server/model inputs are untouched.
[Exact path/restoration and preservation](docs/artifacts/storage-vacuum-20261015-m1.md),
[accepted receipt](https://drive.google.com/file/d/1_gUqcJQor8xpb_1EbdJr2y_2_AVeOh1X/view?usp=drivesdk) (ID `1_gUqcJQor8xpb_1EbdJr2y_2_AVeOh1X`, 6,335 bytes,
SHA256 `88092d3dc5c84cf75a3e6cf45a6e3101bcc14a15c666bb4c18198a83e7d37385`). No retry/manipulation of the failed upload,
payload download, repeat hashes, synced deletion, force offload or unpinning.

## PR283 cygnus-x1 qualification — October 14–15, RAM still partial

[PR283](https://github.com/dberweger2017/CFR-NLHE-6max/pull/283), owner-authorized qualification record.
[Report](docs/reports/cygnus-x1-qualification.md) ·
[Archive/member/retrieval/upload receipt](docs/reports/cygnus-x1-artifacts/archive-main.json).
Scientific source `ebd3d8d567e4248f9f1eb57edfaf25262338aa31`;
main archive feature snapshot `0fa1d860`. Run root
`bb128:/home/dberweger/cygnus-qualification-20261014/`; coordinator
`~/Local/cygnus-x1-qualification/results/cygnus-qualification/`.

**Accepted main bundle:** [cygnus-main-20261015.zip](https://drive.google.com/file/d/11bu2M3AY66AscCgF5onO4tHampdxErMf/view?usp=drivesdk),
ID `11bu2M3AY66AscCgF5onO4tHampdxErMf`, **3,553,618,907 bytes**,
SHA256 `35c53b9460d0ec1c5492b8e824c53e51c1bcd98757fd4b61ea29e78087f3925c`;
[folder](https://drive.google.com/drive/folders/1-zIf0hQhu_VcUwqnGJsDKfpOGfJrBFBa)
ID `1-zIf0hQhu_VcUwqnGJsDKfpOGfJrBFBa`.
Embedded `ARCHIVE-MANIFEST.json` SHA256
`e3007e860523ac036c4b72d71dfba864fb992d2a622541e2e0ee9553c0faa0aa`;
all **528 member sizes/hashes passed readback on cygnus**. Whole archive and
manifest hashes pass after transfer; cloud staging bytes also match.
At October15 **01:23 UTC**, native uploaded/no-pending/no-conflicts/exact-size
acceptance and independent Drive ID/name/size/parent confirmation pass.
**Remote Drive bytes were not downloaded.** No originals are removed.

The linked compact receipt names all four checkpoint members and the native
binary, with full sizes/SHA256s and usable restoration commands. Matched 500M
is `research/benchmark-results/500m.gz`, SHA256
`2c4c1484b7e4ebefca2bb364223d6cd12e886f98b20784b51ff6ac6678f4312d`;
20M fresh/resumed members reproduce exact #250 SHA256
`4009bbbce8d95a722e4e63e96dfc6e2b67957095f06c53487a29e4bf3d3acc8b`.
Full raw logs, failed attempts and original three-hour RAM timecap are preserved,
including the approximately1.8GiB initial memlock-shrink output. Eight original
112GiB instances had zero observed errors/ten completed patterns, not a full pass.
[Full-suite outcome](docs/reports/cygnus-x1-artifacts/tests-passed.json):
2219Python/54subtests/16Rust pass in strict-MKL mode, twoMac-specific skips;
both preceding failures remain archived and diagnosed.

**Additional RAM screen closed at04:50UTC /06:50Madrid:**16166.65s,
zero errors all8, four completed patterns, Walking Zeroes123–127/128 incomplete;
8/16-bit writes not reached. Peak68°C,no swap/throttle. All eight actual child
waitcodes−15/SIGTERM, all owned PIDs gone. Expected deadline stop is partial,
not a full RAM pass. [Final per-instance outcomes/thermal hash](docs/reports/cygnus-x1-artifacts/memory-extra-final.json).
**Accepted final closeout:** [cygnus-closeout-20261015.zip](https://drive.google.com/file/d/1e7WOsx1JNQfSway6AuAcB9BUpTay3bK4/view?usp=drivesdk),
ID `1e7WOsx1JNQfSway6AuAcB9BUpTay3bK4`, same owning folder,
**1,973,287bytes /98members**, SHA256
`de676c142fa9288d46d72ad13754a9d1932b510539166e459d5cc813ae6e8c91`.
Embedded `ARCHIVE-MANIFEST.json` SHA256
`32cce8027be12305a1d6cc359aa28b9399d67b0151bacb863181e559c6aecf0c`.
All member sizes/hashes passed local readback; staging copy SHA matches.
At04:56UTC native uploaded/no-pending/no-conflicts/exact-size and independent
Drive ID/name/size/parent checks pass; no remote Drive byte download.
[Final pins/upload evidence/retrieval commands](docs/reports/cygnus-x1-artifacts/archive-closeout.json).
Feature snapshot `ef021cb95a906916330317baec91dfa793feb106`; no models in this
closeout (use main archive). Main archive guard raw telemetry is now included.
Both immutable bundles retain report snapshots preceding their own upload
acceptance; these Git receipts/index provide the final acceptance record.
Recurring qualification checks are disabled; no subsequent testing scheduled.
Pinned K50 inputs are excluded as independently retrievable dependencies:
[PR163 restoration/member hashes and commands](docs/reports/cygnus-x1-artifacts/input-restoration.json).
All three table sizes/fullSHA256s passed on both coordinator and bb128 before use.
The retained8GiB fio scratch and rebuildable caches are excluded. Keep the open
PR root/dependencies intact. No cleanup, campaigns, Slumbot, XMP changes,
proprietary driver installation or persistent changes to other machines.

## Another 30 GB on M4 — October 14

Owner-requested cleanup exceeds the target with **32.500 GB**
reclaimed: five unchanged archived HU100 originals and three explicitly approved
inactive rebuildable policy caches under merged PR272. Verified M4 free
**77.768 GB** at 2026-10-14T16:20:35Z; live PR278 trainer still observed.
[All five archive/member/hash restoration records and three exact cache rebuilds](docs/artifacts/storage-vacuum-20261014-30gb.md),
[accepted private receipt](https://drive.google.com/file/d/1MHJdvblmb-eNeqKm2fiVWhtUaPCi9P2J/view?usp=drivesdk) (ID `1MHJdvblmb-eNeqKm2fiVWhtUaPCi9P2J`, 157,663 bytes,
SHA256 `eb0d3fc94ca336847ea50da106ab1e9a7871a487e93b95888fcb75df91b4457c`). Current upload/dependency/source-history checks
precede original retirement; parent copies match accepted PR260 pins without
checkpoint retrieval or repeat payload hashes. Canonical tables, PR265 HU200
averages, released model/Slumbot inputs and active #278 roots remain. Original
retention snapshots are superseded only for these exact eight paths; cloud
files remain. Owner now permits inactive rebuildable caches/regenerable output
without repeated approval when there is no data loss or active-PR impact.

## M4 disk admission cleanup — October 14 evening

Owner-requested cleanup releases **15.132 GB** on M4: two
explicitly owner-approved uploaded PR272 ZIP caches and two merged inactive Rust
debug caches. Verified **49.562 GiB /53.217 GB free**
at 2026-10-14T15:44:29Z, above PR278's 45 GiB admission threshold.
[Exact cache paths/restoration, retained source pins and safeguards](docs/artifacts/storage-vacuum-20261014-evening.md),
[accepted private receipt](https://drive.google.com/file/d/16ZKIrqlQIwtp9vOjcb5QlJKYFJsJ0enx/view?usp=drivesdk) (ID `16ZKIrqlQIwtp9vOjcb5QlJKYFJsJ0enx`, 79,609 bytes,
SHA256 `98d0c8010a3539b78eb07672e453c1012adae52b7ff35f21cff59e66e9d7ee1d`). Specific owner approval covers only PR272's two
uploaded unused ZIP caches while its PR is open; its worktree/models/tables and
all scientific originals remain. Both cloud files/IDs/placeholders survive;
69 checked research/model/table files match before/after metadata. No synced
deletion, force offload, unpinning, payload download or repeated hashes.
[Owner-authorized PR278 comment](https://github.com/dberweger2017/CFR-NLHE-6max/pull/278#issuecomment-6172261185) delivered and independently
read back. M1 inspected only; no other agent's reclamation credited.

## PR286 — HU100 v0.5.3 three-seed campaign (terminal partial)

**Completion follow-up:** [PR296](#pr296--frozen-hu100-v053-completion-and-three-seed-readout) finishes the frozen eight never-started comparisons and opens the all-17 readout. The original terminal-partial record below is historical; later model retirement is recorded in#295.

[PR286](https://github.com/dberweger2017/CFR-NLHE-6max/pull/286),
[report](docs/reports/hu100-v053-three-seeds.md), [protocol](docs/hu100-v053-three-seeds-protocol.md).
Scientific checkout `ed090caecde29569a5c7cd44e49f6dc434145e9c` on M4;
branch `feature/hu100-v053-three-seeds`. Native main tree
`39bdd06f9362512699cf02ed6ab5e3d598ff3557`, binary SHA256
`4f6abcbb954c3c744448c2a3542ab3164e0e1a015cb05ecebeda077525991cd4`.
Both fresh seeds complete training and every-row audits, with unchanged sorted
keys: 2026101501 reaches5,000,004,085 nodes /1,794,239 iterations /97,291,138entries;
2026101502 reaches5,000,003,034 /1,776,372 /97,291,445.
[Exact four-model pins per seed](docs/reports/hu100-v053-three-seeds-artifacts/model-index.json).

**Terminal stop October15 12:00:39 UTC:** next-cache preventive admission would
leave17,107,308,881bytes below the16GiB floor. Nine/17 comparisons and983,040
original final hands replay/reproduce; all17 global barrier is absent. No
outcomes/coverage readout, qualification claim, scientific retry or budget extension.
The canonical prospective roots/counts/cost plan and PR readback remain unchanged,
SHA256 `f61d0140cfdb0dc39610ed62ec369afb1ab724b4768f0db691f4cd23268d7a20`.
Full16,384panel/131,072direct counts selected; unused counts are not rerun.
Both model sets remain at the M4 unsynced root
`~/Local/hu100-v053-three-seeds-20261015/results/hu100-v053-seeds`.
Only the owned, unused regenerable release cache was removed with full
manifest/input/rebuild provenance. No model, unique evidence, other PR root or
synced file was removed. The campaign's T3 timer is disabled.

Designated folder [PR-286-hu100-v053-three-seeds](https://drive.google.com/drive/folders/1xZlQ09yZnQ9VekGtRlBE5sd1U1pCqVQW),
ID `1xZlQ09yZnQ9VekGtRlBE5sd1U1pCqVQW`, direct parent
`188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`.
The following have embedded `ARCHIVE-MANIFEST.json`, complete local member
size/SHA256 readback and whole hashing. Average members also match their
existing full training audit pins. **All seven ZIPs have upload acceptance:**
native uploaded/no-pending/no-conflicts/exact-size status plus independent
Drive ID/name/size/direct-parent metadata. [Complete archive catalog and eight
model member pins](docs/reports/hu100-v053-three-seeds-artifacts/archive-catalog.json).
Local readback and cloud acceptance are separate recorded checks; remote ZIP
bytes were not downloaded or verified.

| Locally verified ZIP | Bytes | Whole SHA256 | Manifest SHA256 |
|---|---:|---|---|
| [hu100-v053-seed-2026101501-average.zip](https://drive.google.com/file/d/1pSFspz05rmjRU57FUEfOxR6-ov8pZxtT/view?usp=drivesdk) | 3,190,246,314 | `19b1510446d5f5b76603e91d01dab347aa92d2e21115ebe339ab2eb827ff31ed` | `e0e79eeda29f02f8e2bb3fa858e0edc7c2c36f680b0088b370d2910b64009b0e` |
| [hu100-v053-seed-2026101502-average.zip](https://drive.google.com/file/d/1thfF0zPFYQT5QxAa0pav_RWZpYE66p0u/view?usp=drivesdk) | 3,187,451,673 | `275f7ed7ca143f05ca64a27d93163a08e829c2e7ca2c9d71b1a2a9791fc6f0df` | `e3f56f9b972009dd96c83e5f4d66842514c2bbd7bd421e5b611c080baffd027b` |
| [hu100-v053-terminal-partial-evidence.zip](https://drive.google.com/file/d/1CThwAwlt_kJxM7Pq_A_ia304as4C6bUm/view?usp=drivesdk) | 1,018,868,376 | `234909d4986b4339467e063029fdf5861c492d39d3d736dda48b1232a55890e0` | `e81816387ac453068acb509fad7992e221b999ba21e028db01cca7be68cda278` |
| [hu100-v053-seed-2026101501-models.zip](https://drive.google.com/file/d/1DyUOyR9PGV7z5GjUO1H9qeUUsjACog4C/view?usp=drivesdk) | 10,931,284,102 | `d992cabf4ab34253a7304f1c3e69abb02006471c9d221f27913b6de15e4093ce` | `82e3d69d536a657e3e602f4379bef157a00abe6996613c22c26d21fd32bca67a` |
| [hu100-v053-seed-2026101502-models.zip](https://drive.google.com/file/d/1p5qbkxd2dbh_YyArMhM_JfYkMM92uJi2/view?usp=drivesdk) | 10,931,431,016 | `4bf18e7d43fe85767acab9ad12876431a77ea6a47df4cf2c0d06cb0724182f29` | `2601251e90e707c5bf91f1d6f4e546d49779006a286378dd0d38e6697dea3f4c` |

The475-member partial evidence ZIP retains all pilots/final raw traces, both
training lineages/telemetry/audits, source/native build, prospective declarations,
closed whole-campaign guard samples and failures. It excludes averages (separate
ZIPs), stage1/final checkpoints/current exports (retained, separately sealed model
bundles), indexed inputs and its own live archival guard. Closed archival guard
readings and final lifecycle receipts follow in a separate lifecycle ZIP.
Model bundles total21,862,715,118bytes with3members each. The owner freed
space; both were sealed/read back inside the original deadline with16.91GiB
remaining. Historical storage-admission refusals remain in receipts. No models
or synced files were deleted.

Average members are `averages/2026101501/5000000000.average.gz` (3,190,242,513bytes,
SHA256 `83771d644b423dc3e32fd313b0bb127b18920b6eb58d7ec6b6f90a7036087000`)
and `averages/2026101502/5000000000.average.gz` (3,187,447,872bytes,
SHA256 `a476afa7334968087e5dfdb268d3897f9c2afba13905694c054bca2db4a59c19`).
All remaining exact model paths/bytes/hashes are in the linked model index;
both model ZIPs pass local readback and cloud upload acceptance. Protected indexed dependencies:
[#272 original average](#pr272--hu100-v2-frozen-5b-october-14-2026),
[#163 K50 tables](#pr163-full-deck-equity-buckets--october-5-closeout),
[v0.5.2 released model](docs/releases/v0.5.2/PUBLICATION.md).

The closed preservation guard's6raw readings are in the8-member lifecycle ZIP
[hu100-v053-terminal-partial-lifecycle.zip](https://drive.google.com/file/d/1lBZqdODLY0lPXT6o3_x2M0rn5n9f1PXl/view?usp=drivesdk),
14,603bytes, whole SHA256 `6df10db32c400dfcfac8e9878185b5436ddc12a4fbcb95c344aff1b67beb3ed0`,
manifest SHA256 `2569c69dcc5c81dc784e6704f0f0e131e49049d47508bde3b8926fe48a930371`.
Complete local readback passed. Its native uploaded/no-pending/no-conflict state
and independent Drive ID/name/size/direct-parent metadata are accepted; receipts
are in the report artifacts. Its own final two observations are retained in
[the compact final lifecycle receipt](docs/reports/hu100-v053-three-seeds-artifacts/partial-final-lifecycle.json),
with the original raw stream also retained locally. Both average uploads and the final closeout ZIP below now also have native and
independent Drive acceptance. The full2026101501model ZIP is also accepted by
native upload status and independent ID/name/size/direct-parent metadata;
[cloud receipt](docs/reports/hu100-v053-three-seeds-artifacts/cloud-model-2026101501-metadata.json) and
[native receipt](docs/reports/hu100-v053-three-seeds-artifacts/native-model-upload-observation-ci-green-1.json).
The2026101502model ZIP is now also accepted; [native receipt](docs/reports/hu100-v053-three-seeds-artifacts/native-model-upload-observation-check-6674072.json)
and [independent cloud receipt](docs/reports/hu100-v053-three-seeds-artifacts/cloud-model-2026101502-metadata.json).
Remote archive bytes were not downloaded or verified.

Final [hu100-v053-terminal-closeout.zip](https://drive.google.com/file/d/1YOJk7Vm3o5x0JTRhdEOOaLkYyEjJO1-S/view?usp=drivesdk),
472,010bytes /84members, whole SHA256
`350d0f056d20bf063a4eb2baf1f8a3991474dae8e7bccb7e7a74ef74bd73a02f`,
manifest SHA256 `6a99e468e469ed8cdb7ed6e57a2a750a275ec5f55dd09fcc9c6481d2f97598d7`.
It retains the closed model-archive guard, previous lifecycle guard,
all model/archive receipts, final report snapshot, failures and36comparisons of
archived raw trace hashes against existing play/reproduction completion pins,
without another raw-hash pass or outcome readout. Native and independent cloud
acceptance pass. Its final two guard observations are in
[terminal-final-lifecycle.json](docs/reports/hu100-v053-three-seeds-artifacts/terminal-final-lifecycle.json),
with raw originals retained. Across all operations3,914five-second samples
survive in raw archives or the tiny compact final lifecycle receipt.
[M4 released receipt](docs/reports/hu100-v053-three-seeds-artifacts/m4-released.json):
all owned science/archive workers exited and both locks verified free;
26.77GiB free at the release observation after owner-managed cleanup. Archival closeout is complete;
final reporting-branch CI and owner review remain. The campaign timer stays disabled.

After downloading an accepted named archive to a fresh ignored directory, this
command verifies whole, embedded manifest and extracted member hashes. Change
`seed` to2026101502 for the second average. Do not overwrite active inputs.

```sh
python - <<'PYRESTORE'
import json
from pathlib import Path
from scripts.run_hu100_k50_v2 import restore
seed = 2026101501
receipt = json.loads(Path(f'docs/reports/hu100-v053-three-seeds-artifacts/{seed}-average-archive-receipt.json').read_text())
receipt['path'] = f'results/pr286-downloads/hu100-v053-seed-{seed}-average.zip'
restore(receipt, f'averages/{seed}/5000000000.average.gz',
        Path(f'results/pr286-restored/{seed}/5000000000.average.gz'))
PYRESTORE
```

For a checkpoint instead of an average, select its exact filename from
`archive-catalog.json["models"][str(seed)]`, use that row’s `archive` and
`member`, and load the corresponding archive receipt; the same `restore`
function verifies the whole/manifest/member hashes before use.

For a raw evidence member use the partial archive receipt, its downloaded ZIP
path and the exact `research/...` member from its manifest. For closed resource
traces use the lifecycle receipt and
`research/guards/operations/partial-preservation/resources.jsonl`.
For a model checkpoint/current export, use the corresponding `<seed>-model-archive-receipt.json`, downloaded `hu100-v053-seed-<seed>-models.zip` and member `research/<seed>/<filename>` from the linked model index. Both seeds’ model archives are accepted; exact Drive IDs and eight archive/member/size/hash mappings are in the catalog above.
Closeout CI on5395cc9 failed the inherited N-player example allocation test
(19,928vs20,072bytes), after37library tests passed. The executing test now
uses thread-local allocation accounting; production counters remain global.
Both targeted tests and both non-test example checks pass. [Failure receipt](docs/reports/hu100-v053-three-seeds-artifacts/ci-5395cc9-allocation-failure.json);
raw job log retained at `planning/ci-5395cc9-full-0-job.log` and the linked CI job.
The stopped M4 scientific source and outputs are unchanged.
No release, default change or merge; owner decides.

## PR272 — HU100 v2 frozen 5B (October 14, 2026)

[PR272](https://github.com/dberweger2017/CFR-NLHE-6max/pull/272),
[report](docs/reports/hu100-v2-frozen-5b.md),
[predeclared protocol](docs/hu100-v2-frozen-5b-protocol.md).
**Final science and all three archives accepted; owner decides merge.**
Scientific source `fd066d26e61cab1ecc2d7f9e131ce2beac296998`; canonical plan SHA256 `ff344a114e8d30fd16643b9b801de880828d00d0cf26bb211f6a97665fb53f75`. All **1,179,648 final original hands** replay and exactly reproduce before readout, at full requested counts: 16,384 blocks per each of seven opponents in both panels and 131,072 descriptive direct blocks. The predeclared v0.5.3 candidate rule **passes**; no release/default change. The absent #260 terminal was regenerated byte-identically, then frozen at all **97,290,578 entries** to **5,000,006,023 nodes**. Every current/average row audits. Stored visits/key **5.2673**, zero visits **32.70%**, discarded updates **1,092,540,595**; river training misses **64.10% traverser /56.66% opponent** over the full frozen continuation. These differ from played-hand coverage. [Exact models, restoration members and dependencies](docs/reports/hu100-v2-frozen-5b-artifacts/model-index.json).

Canonical folder `~/Local/Research-Cloud/PR-272-hu100-v2-frozen-5b/`: [Drive folder `1YeDWiUGZjIgiwNsA2BAoc6SLWVb7hsZq`](https://drive.google.com/drive/folders/1YeDWiUGZjIgiwNsA2BAoc6SLWVb7hsZq).

| Accepted ZIP | Bytes | Whole SHA256 | Manifest SHA256 | Members |
|---|---:|---|---|---:|
| [hu100-v2-frozen-5b-M4-20261014.zip](https://drive.google.com/file/d/1SKEvKCzuoWeMvBSYY8_iafuKQcb6pmT7/view?usp=drivesdk) | 11,540,258,992 | `1faf65de41c374921cd3aae0a7c06bc675ba28fa2cd4ca2d4a904ca6f1d24fed` | `bae16b98314493a72c23e8a531952ee35fadc86a8adb96262262501084166e98` | 436 |
| [hu100-v2-frozen-5b-average-M4-20261014.zip](https://drive.google.com/file/d/1p7LmF9xRGXroTLDqNiY4eRwPuMC2IRiX/view?usp=drivesdk) | 3,196,298,276 | `ea29e019781d390d6fb284c7e4675b73f197587ad28103656247f89304d7df2d` | `bc31a32e532d276fb95e501ff1e014c8fc419219b48c5a1c71c5005b923e6e67` | 1 |
| [hu100-v2-frozen-5b-closeout-M4-20261014.zip](https://drive.google.com/file/d/13GqboDZGAryfPWUxuD1yGeEccpOtgwJS/view?usp=drivesdk) | 23,419 | `029481254f52895326a825df59981a9ad309dab2f553658415ddb62d75af8aed` | `abdc2cd06d6d51a7dba8a0dde23cd3f349c1867f5636ae2e338475b80609bdfb` | 7 |

Each ZIP embeds `ARCHIVE-MANIFEST.json`; all member sizes/hashes passed complete local readback and whole hashing. Separate [native uploaded/no-pending/no-conflicts](docs/reports/hu100-v2-frozen-5b-artifacts/native-upload-acceptance.json) and [independent Drive ID/name/size/direct-parent confirmation](docs/reports/hu100-v2-frozen-5b-artifacts/cloud-upload-acceptance.json) accept all three. **Remote archive bytes were not downloaded or verified.**

Full evidence includes `research/training/5000000000{,.current,.average}.gz`, all final/pilot hand and decision traces under `research/{primary-OPPONENT,learning-OPPONENT,direct,pilot-*}/{play,reproduction}/`, independent replay receipts, canonical plan/readback, every-row audit, parent regeneration telemetry, build/source snapshots and closed scientific guards. The separate average ZIP contains `averages/5000000000.average.gz`. The closeout ZIP retains every reading from the closed archive guard plus archive receipts and the all-operation resource summary. No reading is dropped. The pre-hand admission failure and original logs remain in the full ZIP; no scientific retry, hand replacement, reduction or extension.

| Frozen model | Full ZIP member | Bytes | SHA256 |
|---|---|---:|---|
| average | `research/training/5000000000.average.gz` | 3,196,291,551 | `c3a8edc4cc78098f07ac3e4ecbbb3dacae298a266b9fcd5fc788d0e2b6fcfc8e` |
| checkpoint | `research/training/5000000000.gz` | 4,869,874,972 | `401fe31263c763c5b805b0cff2f6af332d2dc7a3e9b7d8b99f1120b0216f58d6` |
| current | `research/training/5000000000.current.gz` | 2,589,617,212 | `21c6a2ca5c755fb689119ac98f3a539ad05d83eb56cec702ed06ac0e72c5fed7` |

Restore: download the selected linked ZIP into a fresh ignored unsynced directory, verify its whole SHA256 above, then `python -m zipfile -e ARCHIVE.zip NEW_RESTORE_ROOT`. Verify `ARCHIVE-MANIFEST.json` and selected member size/SHA256 against this index before use. For the average alone: `python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract("averages/5000000000.average.gz",sys.argv[2])' AVERAGE_ARCHIVE.zip NEW_RESTORE_ROOT`, then `shasum -a 256 NEW_RESTORE_ROOT/averages/5000000000.average.gz` against the model hash above.

Protected indexed dependencies are referenced rather than repacked: [PR260 parent checkpoint/average, exact accepted archive members and hashes](docs/reports/hu100-k50-v2-artifacts/model-index.json), [PR163 tables and restoration](#pr163-full-deck-equity-buckets--october-5-closeout), and the [v0.5.2 pinned release bundle](docs/releases/v0.5.2/PUBLICATION.md). [Exact input SHA256s, source publication verification and actual paths](docs/reports/hu100-v2-frozen-5b-artifacts/evaluation-inputs.json). Source checkpoint retrieval from Drive was forbidden and did not occur: [byte-identical regeneration receipt](docs/reports/hu100-v2-frozen-5b-artifacts/parent-verified.json). Policy caches are reproducible from those pinned averages in a fresh nonsynced cache directory.

M4 compute is released: [worker and lock confirmation](docs/reports/hu100-v2-frozen-5b-artifacts/release-confirmation.json). No further policy compute is scheduled. All new originals, active inputs and caches remain; no synced deletion, forced offloading or automatic cleanup.

Storage admission retired four unchanged #270 checkpoint/current originals
after current merged status, native uploaded/no-conflicts and independent
Drive ID/name/size/parent confirmation. **14,203,023,130 logical bytes**
removed; all inference averages, tables and synced archives retained.
[Exact removed paths, member hashes and restoration links](docs/reports/hu100-v2-frozen-5b-artifacts/storage-admission-receipt.json).
Restore those exact members from
[the accepted #270 full ZIP](https://drive.google.com/file/d/1zvA11Jr_6pwDehqMnVIGPcSGrPZdQMpb/view):
18,420,960,366 bytes, whole SHA256
`2197b5691542376a3eb03915bb9e4d432648df959439424001a75a6bea253276`,
`ARCHIVE-MANIFEST.json` SHA256
`c83e175494e0d7c3893d2931caeea4d2b71ee9ffd4deb47ca0082967b770c625`.
Use `python -m zipfile -e ARCHIVE.zip NEW_IGNORED_ROOT`, then verify each
receipt's exact member SHA256 before use. No remote bytes or repeated
archive/member audits were required for cleanup.

The owner separately authorized removal of four specified reproducible
#268/#270 policy-cache directories: **21,239,201,909 logical bytes**;
[paths and rebuild provenance](docs/reports/hu100-v2-frozen-5b-artifacts/cache-removal-receipt.json).
Rebuild them with `AveragePolicy` from their retained SHA256-pinned inference
averages and a fresh nonsynced cache directory. The final `9128f71c…` cache
used by #271 remains. Measured post-removal M4 free space
**65,799,921,664 bytes**; subsequent training writes consume part of it.
No synced deletion, forced offloading or raw-evidence removal.

## Uploaded cache pass during HU100 work — October 14 afternoon

Owner-requested cleanup releases **25.425 GB**: 56 M1 historical
payload caches, four M4 accepted PR270/271 archive caches and two inactive M1 Rust
debug caches. M1 releases 3.574 GB; M4 21.851 GB.
Verified free **M1 60.510 GB /M4 83.941 GB**.
[All 60 same-file restoration links and exact build-cache provenance](docs/artifacts/storage-vacuum-20261014-afternoon.md),
[accepted private receipt](https://drive.google.com/file/d/1KN0Puu2kDFcSgiec5cF5xazC6W46UTdb/view?usp=drivesdk) (ID `1KN0Puu2kDFcSgiec5cF5xazC6W46UTdb`, 361,557 bytes,
SHA256 `45adea400fce865b7cfa46a252e93aaa4d046b4069f635a7e32fe56908b8553a`). Fresh merged-owner/native/independent cloud and
dependency checks precede normal cache release; cloud identities and same-size
placeholders remain. Historical loose-file ownership comes from exact inventory
scope rows; uncertain scopes are retained. Active #272 and #260/#246/#163 inputs,
HU200 averages/Slumbot dependencies and shared Git remain. No research originals
removed or other agent's cleanup credited; no synced deletion, force offload,
unpinning, download or repeated payload hashing.

## PR271 — frozen HU200 K50 action translation (October 14, 2026)

[PR271](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/271), [report](docs/reports/hu200-k50-translation.md). **Final science; PR open for the owner’s merge decision; both archives accepted.** Source `fd44d53f22c4c795d2d725f94babc065bde14f90`, run `~/Local/hu200-k50-translation-20261014/results/hu200-k50-translation` on M4. Canonical run identity/plan SHA256 `6bafd8894609387d884eee285c5e3d0d479bfe5cfeeffa39f3599561e2b3f476`. Same frozen 20B average/tables/cache on/off, translation 512/128; 131,072 direct blocks and 16,384 paired blocks per seven scripts. All **720,896 final hands** independently replay and exactly reproduce before readout. Paired 1.5× pot gain **+181.88 [153.07,210.69] BB/100**, half-pot **+34.73 [20.74,48.72]**, five exact zero controls and direct **+0.51 [−4.15,5.18]**. Rule passes; pot pressure still beats translation **−60.95 [−86.51,−35.38]**. No training/release/default/merge or live confirmation.

Canonical folder: `~/Local/Research-Cloud/PR-271-hu200-k50-translation/`, [Drive folder `1eqXwISuoMNctkGGt-xY3IIM_2Bxzaezf`](https://drive.google.com/drive/folders/1eqXwISuoMNctkGGt-xY3IIM_2Bxzaezf), direct child of project folder `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`.

| Accepted ZIP | Bytes | Whole SHA256 | `ARCHIVE-MANIFEST.json` SHA256 | Members |
|---|---:|---|---|---:|
| [hu200-k50-translation-M4-20261014.zip](https://drive.google.com/file/d/1k3lH3i0uwyOIXx4ySdZdMkYvzJLrXkeU/view?usp=drivesdk) | 552,632,844 | `bb80207f411951ead76b8067408caf1e610ea96125fd0b0daeaa3048a51e3f03` | `5d94af454cb334f617b7b90aafede2c4b24caf0ef322a5cbdb37c630b326b719` | 186 |
| [hu200-k50-translation-closeout-M4-20261014.zip](https://drive.google.com/file/d/1Epue4rtQGTLTx57iTlkgXIk4fEkU_LLq/view?usp=drivesdk) | 85,014 | `ac2d3d0a747cd674c9269bec73cc6b155c6cc4fb71fc18d6f62b03ecb6cfe27a` | `c17fbe2e028ae18f236dfd640ee517c783a0d07c1fe886fb52b37f3432b08c20` | 39 |

All member sizes/SHA256s passed complete local ZIP readback and whole hashing: [primary receipt](docs/reports/hu200-k50-translation-artifacts/archive-receipt.json), [closeout receipt](docs/reports/hu200-k50-translation-artifacts/closeout-archive-receipt.json). Separate current native uploaded1/uploading0/no-conflicts and independent connector archive/folder ID/name/size/direct-parent confirmation accept both: [primary native](docs/reports/hu200-k50-translation-artifacts/native-upload-acceptance.json), [primary cloud](docs/reports/hu200-k50-translation-artifacts/cloud-upload-acceptance.json), [closeout native](docs/reports/hu200-k50-translation-artifacts/closeout-native-upload-acceptance.json), [closeout cloud](docs/reports/hu200-k50-translation-artifacts/closeout-cloud-upload-acceptance.json). **Remote archive bytes were not downloaded or verified.** No deletion, eviction or offloading; all originals remain.

Primary members include `research/{inputs,specs,canonical-plan,plan-posted,summary,all-final-verified}.json`; `research/{direct,panel-OPPONENT}/{play,reproduction}/{hands,decisions}.jsonl.gz`; eight cost pilots, replay/cost receipts; main/branch v1 byte-identity traces under `research/v1-identity-{main,branch}/`; complete scientific guard readings under `research/guards/science/`; source/protocol snapshots and pre-science administrative failures. The supplement includes `closeout/science/{independent-recount,resource-summary,archive-receipt,detached-complete}.json`, all closed archive/recount readings under `closeout/closed-guards/`, helper source/CI/seed reservation and server preparation/client/launcher/native/cloud receipts and administrative failures. Source paths, sizes, mtime and member SHA256s are embedded in each manifest. No scientific retry, hand replacement, reduction or extension.

**Protected indexed inputs, excluded from new ZIPs and Git:** the 3,164,563,975-byte average at `~/Local/hu200-k50-frozen-20261013/results/hu200-k50-frozen/frozen/20000000000.average.gz`, SHA256 `9128f71c602f18a9cb7219b18cd43ff4e3f2b7ed6a30f9babe7ed033840ac7b6`. Reuse [PR265’s accepted average ZIP](https://drive.google.com/file/d/1iVND4K_trvJ8S6gnDnyDc4tj5fNR2mDh/view), whole SHA256 `fe3465bea7591e82a762943e197d88d89fa36c8002b4143e6ebf70a887b2d943`, manifest `d349217a651c7d28ac536124be40609778c8b55827d4b000e6840e49544eddc5`, member `averages/20000000000.average.gz`. [Exact model restoration index](docs/reports/hu200-k50-frozen-artifacts/model-index.json). Model SHA256, header/parent and every-row audit were checked before use; current owner statuses and actual read-only paths are in [inputs](docs/reports/hu200-k50-translation-artifacts/inputs.json).

#163 tables remain at `~/Local/hu200-k50-frozen-20261013/results/hu200-k50-frozen/tables`, with [accepted archive `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`](https://drive.google.com/file/d/1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T/view), whole SHA256 `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`, members `hu20-equity-buckets-20261005/{flop,turn,river}-k50.bin`. Pins: flop **12,867,944 /`084e243ded9fe93ad03cd59601f22f16c3210592f51e1e3646a60983b572c111`**, turn **139,600,524 /`c0bc6a8aa0535553118109d18a32d3b4dc6880e937c263cdc87472b1ae9f168f`**, river **1,231,562,564 /`70c1cb5ecf4cd292e4c89dc2200f7c8381100be3b0288ceeb0a12a3e83977629`**. [PR163 restore record](#pr163-full-deck-equity-buckets--october-5-closeout). All hashes were verified before use. The shared read-only cache under `~/Local/hu200-frozen-evaluation-20261014/results/hu200-frozen-evaluation/policy-cache/9128f71c...-hu200-native-reopening-ordered-history-equity-k50-v1-compact-average-cache-v1` remains an input dependency; it can be rebuilt from the pinned average/tables. Keep this open PR root, original inputs and referenced cache intact. M4 model compute/recount have ended and its shared research lock is free; no further policy compute is scheduled by this entry.

Restoration: download a named ZIP to a fresh ignored unsynced directory, verify its whole SHA256, then `python -m zipfile -e ARCHIVE.zip NEW_RESTORE_ROOT`; verify the embedded manifest hash and the selected member hashes/sizes. For the model: `python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract("averages/20000000000.average.gz",sys.argv[2])' MODEL_ARCHIVE.zip NEW_RESTORE_ROOT`, then `shasum -a 256 NEW_RESTORE_ROOT/averages/20000000000.average.gz` against the pinned hash. Verify the table TAR whole hash, extract named members with `tar -xzf TABLE_ARCHIVE.tar.gz -C NEW_IGNORED_TABLES_DIR --strip-components 1 hu20-equity-buckets-20261005/flop-k50.bin hu20-equity-buckets-20261005/turn-k50.bin hu20-equity-buckets-20261005/river-k50.bin`, then verify all three table hashes. Scientific source: `git checkout fd44d53f22c4c795d2d725f94babc065bde14f90`. Restoring evidence does not authorize rerunning a campaign or overwriting active inputs.

**Conditional confirmation prepared only** on db-ocean: separate `~/deepcfr-slumbot/repo-translation-pr271` clone pinned to scientific source; existing frozen average/tables/cache read-only. Launcher `~/deepcfr-slumbot/run-f20b-tr-pr271.sh` /SHA256 `6aa0fc890b1cd5b16654b98ea4c23863789ec93f4affd71917b0702aac5dacab` requests 5,000 hands, account `deepcfr-f20b-tr`, fresh seed20261014027101, translation512/128, existing `cache-frozen --cache-read-only`, fresh `translation-runs-pr271/5000-hands-seed-20261014027101`. [Launcher/client receipts](docs/reports/hu200-k50-translation-artifacts/launcher-receipt.json). Zero API requests/hands, no credentials/account work; the live repo/pane/run/launcher stay untouched. The owner supplies the account and starts it.

## PR270 — HU200 v2 frozen 5B (October 14, 2026)

[PR270](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/270), [report](docs/reports/hu200-v2-frozen-5b.md), [protocol](docs/hu200-v2-frozen-5b-protocol.md). **Science and all three archive acceptances complete.** Training source `bbfa6a1df1fc70f323b1335ccf2146804d0dcc30`, final evaluation source `9477419a0d33711c8156b9ecebfc8a16a1c1e580`, native main base `e2bcdc63` /binary `4f6abcbb954c3c744448c2a3542ab3164e0e1a015cb05ecebeda077525991cd4`. Root `~/Local/hu200-v2-frozen-5b-20261014/results/hu200-v2-frozen-5b`. Fresh/resumed20M bytes match; frozen5B reaches **5,000,000,090 nodes /95,707,874 entries**, and every current/average row audits. Full requested 16,384 panel blocks per seven opponents and 131,072 descriptive direct blocks; all **720,896 final primary hands** independently replay/reproduce before readout. Pressure contrast **+238.59 [201.61,275.57]**, half-pot **−32.31 [−59.14,−5.48] BB/100**; three safeguards fail. **No Slumbot preparation, live play, release or default change.** Owner decides merge.

Folder: [PR-270-hu200-v2-frozen-5b](https://drive.google.com/drive/folders/111S5yxcZei3l4IfvVzY9OviZKi4Qnswx), ID `111S5yxcZei3l4IfvVzY9OviZKi4Qnswx`; actual M4 destination `~/Local/Research-Cloud/PR-270-hu200-v2-frozen-5b/`. [Full model/archive index](docs/reports/hu200-v2-frozen-5b-artifacts/model-index.json).

| ZIP | Bytes | Whole SHA256 | Embedded manifest SHA256 | Members |
|---|---:|---|---|---:|
| [hu200-v2-frozen-5b-M4-20261014.zip](https://drive.google.com/file/d/1zvA11Jr_6pwDehqMnVIGPcSGrPZdQMpb/view?usp=drivesdk) | 18,420,960,366 | `2197b5691542376a3eb03915bb9e4d432648df959439424001a75a6bea253276` | `c83e175494e0d7c3893d2931caeea4d2b71ee9ffd4deb47ca0082967b770c625` | 271 |
| [hu200-v2-frozen-5b-average-M4-20261014.zip](https://drive.google.com/file/d/1XwE9T6K84_tZPv00soy_d8VtQAHSUEGD/view?usp=drivesdk) | 2,876,032,489 | `bbd1abc9abdf550504ca2c3b5a6ffc72b162c8b8fea8aadc04364a9718ed623a` | `fb32c4da340cdcf91821e437b4ed5851c718b98915e82c4f30f540504ad965e5` | 1 |

Embedded manifest path: `ARCHIVE-MANIFEST.json`. Every member's size/SHA256 passes local readback; [full receipt](docs/reports/hu200-v2-frozen-5b-artifacts/archive-receipt.json), [average receipt](docs/reports/hu200-v2-frozen-5b-artifacts/average-receipt.json). Native uploaded1/uploading0/no-conflicts and independent ID/name/size/direct-folder listing accept full ID `1zvA11Jr_6pwDehqMnVIGPcSGrPZdQMpb`, average ID `1XwE9T6K84_tZPv00soy_d8VtQAHSUEGD`, and closeout ID `1N1q4Svr1CqRnPsMv81ufwRbyUGfs3p5t`. [Native acceptance](docs/reports/hu200-v2-frozen-5b-artifacts/native-upload-acceptance.json), [independent metadata](docs/reports/hu200-v2-frozen-5b-artifacts/cloud-upload-acceptance.json).

[Closeout ZIP](https://drive.google.com/file/d/1N1q4Svr1CqRnPsMv81ufwRbyUGfs3p5t/view?usp=drivesdk): **1,083,082 bytes /50 members**, whole SHA256 `8b48b1857f6fc25cf7c36945a2ab0344a3e18f8d82957d15c6c721ee4bb62cc0`; embedded `ARCHIVE-MANIFEST.json` SHA256 `b2da37bb09d1bc298299d068a35d1e8dcccd9d2dced60ce15fbc89f3916cd14c`. Every member passes local readback; [receipt](docs/reports/hu200-v2-frozen-5b-artifacts/closeout-archive-receipt.json), [native acceptance](docs/reports/hu200-v2-frozen-5b-artifacts/closeout-native-acceptance.json). It contains closed archive/upload samples and acceptance, controller sources, closed resource summaries and receipts. The final supplement guard's 168 raw readings are retained locally in `~/Local/hu200-v2-frozen-5b-20261014/results/hu200-v2-frozen-5b-closeout-guards/`, with [closed receipt](docs/reports/hu200-v2-frozen-5b-artifacts/closeout-guard.json); its own live stream is excluded from its ZIP. All earlier scientific/archive/upload readings are archived. No local removal, synced deletion or eviction; the final raw guard remains a protected dependency. Remote archive bytes were not downloaded or verified.

V2 average member `averages/5000000000.average.gz` (average ZIP), also `research/training/5000000000.average.gz` (full): **2,876,030,727 bytes**, SHA256 `ba4811a4e2bdb82fca382758a3713bca6701bfe2c13c661131abb3105e28b6b3`. Full checkpoint member `research/training/5000000000.gz`: **4,435,470,459 bytes**, SHA256 `39355b6c8f2653b11a8db44c99b540e1ada60fde2b3cbd5d96c7cb706f2ace75`. Current member `research/training/5000000000.current.gz`: **2,517,248,308 bytes**, SHA256 `7077fdf83b4c674aea8b11fae5611984a4f6d7cd7d4fe24878cde6afd7d8f847`. Freeze parent is `research/training/freeze.gz`, **3,274,048,973 bytes**, SHA256 `bc72d3e0cc34c8903d784702fcfe96c5e5cba796e6092f3caf871a3e4bcb3284`. All gate/2B/final recovery, logs, failures and raw hands are included in the full ZIP. Caches are reproducible derived local files and are excluded.

Retrieval after downloading the named ZIP to a fresh ignored path:

```sh
mkdir -p results/restore-pr270
shasum -a 256 results/restore-pr270/hu200-v2-frozen-5b-average-M4-20261014.zip
unzip -p results/restore-pr270/hu200-v2-frozen-5b-average-M4-20261014.zip ARCHIVE-MANIFEST.json > results/restore-pr270/manifest.json
shasum -a 256 results/restore-pr270/manifest.json
unzip -p results/restore-pr270/hu200-v2-frozen-5b-average-M4-20261014.zip averages/5000000000.average.gz > results/restore-pr270/v2-5b.average.gz
shasum -a 256 results/restore-pr270/v2-5b.average.gz
```

Compare whole/manifest/model hashes with the table and model index before use. For recovery/current, verify the full ZIP/manifest hashes and extract the exact full member above into another fresh ignored destination. Restore scientific source with `git checkout 9477419a0d33711c8156b9ecebfc8a16a1c1e580`; the original training source and metadata-admission correction remain pinned separately.

Protected comparison input: `~/Local/hu200-k50-frozen-20261013/results/hu200-k50-frozen/frozen/5000000000.average.gz`, **2,756,501,598 bytes**, SHA256 `43aa3b3cd3c7365c5be1b177dcc8a7c04e01c8470403c38327aa845922726512`. Restore from [PR265's accepted average ZIP](https://drive.google.com/file/d/1iVND4K_trvJ8S6gnDnyDc4tj5fNR2mDh/view), whole `fe3465bea7591e82a762943e197d88d89fa36c8002b4143e6ebf70a887b2d943`, manifest `d349217a651c7d28ac536124be40609778c8b55827d4b000e6840e49544eddc5`, member `averages/5000000000.average.gz`; [model index](docs/reports/hu200-k50-frozen-artifacts/model-index.json). #163 tables are indexed dependencies, copied after current merged-owner and full table hash checks. Accepted table archive [Drive 1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T](https://drive.google.com/file/d/1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T/view), SHA256 `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`; [table sizes/hashes and tar retrieval](docs/reports/hu200-k50-first-artifacts/inputs.json). Keep this open PR root, copied tables/models/caches, protected comparison input, upload observer root and compatibility checkout intact. All originals remain; no synced deletion or eviction.

## Merged overnight storage pass — October 14, 2026

Owner-requested cleanup released **62.996 GB**: eight confirmed
uploaded archive caches and 17 unchanged merged originals (#248 M1 /#265 M4).
M1 released 4.373 GB; M4 58.623 GB.
Verified free **M1 59.304 GB /M4 83.146 GB**.
[Every removed path/archive/member/hash and restoration command](docs/artifacts/storage-vacuum-20261014.md),
[accepted private receipt](https://drive.google.com/file/d/1LYG6QcCFqP0d1gBEHIzbgJzlLnU3y4w4/view?usp=drivesdk) (ID `1LYG6QcCFqP0d1gBEHIzbgJzlLnU3y4w4`, 110,507 bytes,
SHA256 `a479d640cd8061f076238e8f84695dcbb01c19bc4a95b48086eee6dbcc836f4b`). Current native/independent cloud acceptance,
recorded path/size/modification history and dependency review precede retirement.
All three HU200 averages, baselines/tables, prepared Slumbot inputs, unarchived
policy caches and shared Git remain. Historical originals-retained statements
are superseded only for these exact 17 paths. No synced deletion, forced offload,
unpinning, archive download or repeated payload hashing.

## PR268 — HU200 K50 frozen-table playing comparison (October 14, 2026)

[PR268](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/268), [report](docs/reports/hu200-frozen-evaluation.md), [protocol](docs/hu200-frozen-evaluation-protocol.md). **Final scientific result and accepted evidence.** M4 source `cc98b63858ed508ccff3491fc86c9e5f8bca87f6`, run `~/Local/hu200-frozen-evaluation-20261014/results/hu200-frozen-evaluation`. Fixed 262,144 primary /131,072 learning-curve blocks and 16,384 per seven scripts; no reduction. All **1,245,184 final hands** independently replay and exactly reproduce before readout. Final 20B minus 752M is **+76.95 [71.93,81.96] BB/100**; paired final-minus-5B performance against 752M **+0.09 [−8.36,8.54]** is inconclusive, not a direct duel. The fixed rule passes and recommends external confirmation. No new Slumbot hands, account creation, credentials, merge, release or default change.

Actual [Drive folder](https://drive.google.com/drive/folders/1Dl6kCUsCh_4Y7SXIYMEg9zSmvln-n6Md), ID `1Dl6kCUsCh_4Y7SXIYMEg9zSmvln-n6Md`, parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`; native destination `~/Local/Research-Cloud/PR-268-hu200-frozen-evaluation/`.

| Archive | Bytes | Whole SHA256 | Embedded ARCHIVE-MANIFEST.json SHA256 | Members |
|---|---:|---|---|---:|
| [hu200-frozen-evaluation-M4-20261014.zip](https://drive.google.com/file/d/1EwsMAG3ZdX7SVW1SIigpf8dgr5Vgd02_/view?usp=drivesdk) | 971,526,585 | `884cfb06fe9af9f70e8dc26d18f16750f103554ff63c3145bf984e0f0bcdd2d3` | `1390563a4858e04ea8dccd020bde9f479a603f26e41b1419e1881774e29f7d00` | 229 |
| [hu200-frozen-evaluation-closeout-M4-20261014.zip](https://drive.google.com/file/d/1Zv1zSZZDwTm1o2gKircuWG3Qv62e-6ZY/view?usp=drivesdk) | 153,967 | `3be0d7e75116da0b0511ce0e63518cbe769409862c07e23c85dd2f2448542565` | `ad58731d46553cd7329cd7c1be17fc8dc31b99542e45621b8a000b5e433cf0b8` | 25 |

Every local archive member passed complete size/SHA256 readback, then whole hashing. [Scientific local receipt](docs/reports/hu200-frozen-evaluation-artifacts/archive-receipt.json), [closeout local receipt](docs/reports/hu200-frozen-evaluation-artifacts/closeout-archive-receipt.json). Separate **current native uploaded1/uploading0/no-conflicts** and independent Drive **ID/name/size/direct-parent** confirmation accept both ZIPs: [scientific native/cloud](docs/reports/hu200-frozen-evaluation-artifacts/native-upload-acceptance.json), [scientific independent metadata](docs/reports/hu200-frozen-evaluation-artifacts/cloud-upload-acceptance.json), [closeout native](docs/reports/hu200-frozen-evaluation-artifacts/closeout-native-upload-acceptance.json), [closeout independent metadata](docs/reports/hu200-frozen-evaluation-artifacts/closeout-cloud-upload-acceptance.json). Earlier pending statuses are superseded. **Remote archive bytes were not downloaded or verified.** No local original or cache was deleted; no synced deletion, eviction or forced offload.

Scientific members include `research/{canonical-plan.json,plan-posted.json,inputs.json,summary.json,coverage.csv}`, each contrast's `research/{primary,curve,panel-OPPONENT}/{play,reproduction}/{hands,decisions}.jsonl.gz`, independent replay receipts, cost pilots, source/protocol snapshots and the complete 916-reading scientific guard. The supplement's `closeout/closed-archive-guard/` has the two closed archive readings/log/receipt; `closeout/resources.jsonl` retains all 136 offline server preparation readings. It includes cache/client/copy receipts, launcher/helper source, cloud/native receipts and all administrative failures, including the original metadata helper import error. No failed hand or scientific attempt was rerun. Actual archive member hashes and original paths/mtime are in each embedded manifest.

**Model/input dependencies are excluded from these ZIPs and from Git.**

| Required average | Existing archive ID /member | Bytes | SHA256 |
|---|---|---:|---|
| #250 actual 752,593,175-node terminal | `1DMz8kmY4DIQfO-NSIdEiOu9k-tl1hzrB` /`research/training/1000000000.average.gz` | 2,221,370,011 | `60bd37c979e018f11f136370f468cc41b8e1435550531707e89d45f28709ec7c` |
| #265 actual 5,000,000,031-node average | `1iVND4K_trvJ8S6gnDnyDc4tj5fNR2mDh` /`averages/5000000000.average.gz` | 2,756,501,598 | `43aa3b3cd3c7365c5be1b177dcc8a7c04e01c8470403c38327aa845922726512` |
| #265 actual 20,000,002,032-node final average | `1iVND4K_trvJ8S6gnDnyDc4tj5fNR2mDh` /`averages/20000000000.average.gz` | 3,164,563,975 | `9128f71c602f18a9cb7219b18cd43ff4e3f2b7ed6a30f9babe7ed033840ac7b6` |

Use [PR250's complete archive/member/restoration index](docs/reports/hu200-k50-first-artifacts/model-index.json) and [PR265's model index](docs/reports/hu200-k50-frozen-artifacts/model-index.json). Baseline ZIP whole SHA256 `4e6fc9f34b93f8a4e08628e31ba72ebe0b13f08605c02adc62d6354127c33165`, manifest `78b893820f2fcfb18af69e3da99ee68798d373ac90a543dc8c9205edb27e10db`; frozen average ZIP whole `fe3465bea7591e82a762943e197d88d89fa36c8002b4143e6ebf70a887b2d943`, manifest `d349217a651c7d28ac536124be40609778c8b55827d4b000e6840e49544eddc5`. Candidate audits and key-set digest were matched to the current PR265 report/index and every full model/table hash checked before use. Live owners were checked before reading/copying; the owner explicitly authorized the chosen candidate originals and server copy. Baseline restored into ignored `models/752m.average.gz`; frozen originals in `~/Local/hu200-k50-frozen-20261013/results/hu200-k50-frozen/frozen/` and their three tables stayed read-only. [Actual paths, audits, hashes and retrieval provenance](docs/reports/hu200-frozen-evaluation-artifacts/inputs.json).

#163 tables reuse its accepted archive `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`, whole SHA256 `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`, members `hu20-equity-buckets-20261005/{flop,turn,river}-k50.bin`. Full member SHA256s are flop `084e243ded9fe93ad03cd59601f22f16c3210592f51e1e3646a60983b572c111`, turn `c0bc6a8aa0535553118109d18a32d3b4dc6880e937c263cdc87472b1ae9f168f`, river `70c1cb5ecf4cd292e4c89dc2200f7c8381100be3b0288ceeb0a12a3e83977629`; retain the [PR163 restoration record](#pr163-full-deck-equity-buckets--october-5-closeout).

Restoration into a **fresh ignored unsynced** directory: download the pinned evidence or model ZIP, verify its whole SHA256, then `python -m zipfile -e ARCHIVE.zip NEW_RESTORE_ROOT`; verify `ARCHIVE-MANIFEST.json` against the listed manifest SHA256 and every selected member's size/SHA256. For one model use `python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract(sys.argv[2],sys.argv[3])' MODEL_ARCHIVE.zip EXACT_MEMBER NEW_RESTORE_ROOT`, followed by `shasum -a 256 NEW_RESTORE_ROOT/EXACT_MEMBER` against its pin. Verify the table TAR whole hash then extract its named members to a fresh path and verify all three member hashes. Scientific source restores by `git checkout cc98b63858ed508ccff3491fc86c9e5f8bca87f6`; restoration does not authorize another campaign or overwrite active inputs.

The external confirmation is **prepared only** on db-ocean. Verified final model `~/deepcfr-slumbot/inputs/model-frozen/hu200-k50-frozen-20b.average.gz`, separate verified `~/deepcfr-slumbot/cache-frozen`, unchanged existing repo/venv. [Copy/cache/client receipts](docs/reports/hu200-frozen-evaluation-artifacts/cache-receipt.json), [server memory measurements](docs/reports/hu200-frozen-evaluation-artifacts/server-memory-summary.json). Launcher `~/deepcfr-slumbot/run-frozen-20b.sh` /SHA256 `95e6f20552a826b012c2ce0a29088259530b930ae5586aa58867555c05696c02` requests 5,000 hands, fresh policy seed20261014026801 and account **deepcfr-k50-frozen-20b**. The owner creates the account and starts it. Existing `slumbot-*` sessions and `runs/` were untouched; no new play or credential access. Cache arrays can be rebuilt from the pinned average/tables with the archived offline helper using the existing venv. New model/cache files remain active server inputs and must not be removed.

## PR265 — exact HU200 K50 frozen continuation (October 13–14)

[PR265](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/265), [report](docs/reports/hu200-k50-frozen.md). **Scientific result final; PR merged and all three archives now accepted.** M4 source `c53f7935ebbc45180e179e5a3aea74af48bff783`, run `~/Local/hu200-k50-frozen-20261013/results/hu200-k50-frozen`. Exact #250 20M recovery and 752M cap reproduction; frozen continuation reaches **20,000,002,032 nodes /16,670,844 iterations /85,373,907 unchanged keys**. Both 5B/final current and average exports pass every row. Playing evaluation is separate; no release/tag/default change. Scientific exports/audits finished within nine hours. M4 compute released October 14 **00:40:27 Madrid**. The owner authorized merge while the full ZIP was uploading. Its upload is now accepted; [October 14 cleanup](docs/artifacts/storage-vacuum-20261014.md) retires only the listed unchanged originals while preserving both averages. No further cleanup is performed by this campaign.

Destination `~/Local/Research-Cloud/PR-265-hu200-k50-frozen/`; [observed Drive folder](https://drive.google.com/drive/folders/1qrozNU9QvCgN5QTF1OKyQZxhmUHlb6dK), ID `1qrozNU9QvCgN5QTF1OKyQZxhmUHlb6dK`, independently confirmed parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`.

| ZIP | Bytes | Whole SHA256 | ARCHIVE-MANIFEST.json SHA256 | Members | Cloud acceptance |
|---|---:|---|---|---:|---|
| `hu200-k50-frozen-full-M4-20261013.zip` | 26,698,069,587 | `5fe98dddba46eff70b402ded1448c39280902b58cdded109d3cd3dec00aa404f` | `26760f63abd5da6ffd3c42b18f93cba27707a842b7d9963f781c8b3d891663ce` | 98 | Accepted October 14 cleanup check; ID `1dnVW4lVL_FjnlkrhdU5D5K1eqiXAKlsI` |
| [hu200-k50-frozen-averages-M4-20261013.zip](https://drive.google.com/file/d/1iVND4K_trvJ8S6gnDnyDc4tj5fNR2mDh/view?usp=drivesdk) | 5,921,067,848 | `fe3465bea7591e82a762943e197d88d89fa36c8002b4143e6ebf70a887b2d943` | `d349217a651c7d28ac536124be40609778c8b55827d4b000e6840e49544eddc5` | 2 | Accepted; ID `1iVND4K_trvJ8S6gnDnyDc4tj5fNR2mDh` |
| [hu200-k50-frozen-closeout-M4-20261014.zip](https://drive.google.com/file/d/1WuM9CHSwQUcJCfwKpsc0es6HZBLzaWuf/view?usp=drivesdk) | 5,996,895 | `f3be634bb72b7bd1b1867e482f6adcf46be6a303d5fe58c1efc558d21fd607c0` | `2e797040d914d72a86a65b56748aa06746d66dc47f89d34da175665a9fa0fde5` | 27 | Accepted; ID `1WuM9CHSwQUcJCfwKpsc0es6HZBLzaWuf` |

All members of each local ZIP passed complete size/SHA256 readback, followed by whole hashing. [Local receipts](docs/reports/hu200-k50-frozen-artifacts/archive-receipt.json), [average receipt](docs/reports/hu200-k50-frozen-artifacts/averages-receipt.json), [closeout receipt](docs/reports/hu200-k50-frozen-artifacts/closeout-receipt.json). Primary ZIP snapshots the closed scientific prefix; the closeout ZIP supplies every closed stage2/retention resource reading, completion/sealing receipts and the original failed optional plotting attempt. Scientific bytes passed on their first attempt. At campaign closeout models, tables and partial evidence remained; only earlier checkpoints had been removed after verified successors. The separate [October 14 storage pass](docs/artifacts/storage-vacuum-20261014.md) subsequently retired 11 exact archived originals and released accepted archive caches, preserving both averages and tables.

[Native observation](docs/reports/hu200-k50-frozen-artifacts/native-upload-observation.json) records uploaded1/uploading0/conflicts0 for the averages and closeout ZIPs. [Independent metadata](docs/reports/hu200-k50-frozen-artifacts/cloud-upload-observation.json) confirms their exact IDs/names/sizes/direct parent. The original full-upload observation was pending. [Current cleanup acceptance](docs/artifacts/storage-vacuum-20261014.md) confirms the full ZIP uploaded with independent ID/name/size/parent acceptance. Null historical file IDs were unknown. **Remote archive bytes were not downloaded or verified.**

Required model members (exact pins also in the [model index](docs/reports/hu200-k50-frozen-artifacts/model-index.json)):

| Model | Full ZIP member | Bytes | SHA256 |
|---|---|---:|---|
| Fresh 20M gate | `research/gates/fresh20m.gz` | 270,143,830 | `4009bbbce8d95a722e4e63e96dfc6e2b67957095f06c53487a29e4bf3d3acc8b` |
| Recovered 20M gate | `research/gates/resumed20m.gz` | 270,143,830 | `4009bbbce8d95a722e4e63e96dfc6e2b67957095f06c53487a29e4bf3d3acc8b` |
| Reproduced cap | `research/stage1/1000000000.gz` | 3,442,723,146 | `4b25e8029ed0ebfbeeb42ac02dee3179303e7f2300c23c21d32d27382f390da4` |
| 5B checkpoint | `research/frozen/5000000000.gz` | 4,357,232,664 | `56244a81d90575eb4c7f73992ccdf36a304d778923076850cadc1531afe21721` |
| 5B current | `research/frozen/5000000000.current.gz` | 2,289,968,280 | `b9c4961b6de9b214950d4d272a220312b5b8445a433d4046e1b6ee37b786ebf7` |
| 5B average | `research/frozen/5000000000.average.gz` | 2,756,501,598 | `43aa3b3cd3c7365c5be1b177dcc8a7c04e01c8470403c38327aa845922726512` |
| Final checkpoint | `research/frozen/20000000000.gz` | 4,960,844,586 | `c5929bda17457911347e47cd77a83dd8b34618a5542731bed96ece1fb4288b6f` |
| Final current | `research/frozen/20000000000.current.gz` | 2,301,966,028 | `352f233a86e422702877a2b6d14eb47c02806f3f2d8ab6a68f688a30ca353688` |
| Final average | `research/frozen/20000000000.average.gz` | 3,164,563,975 | `9128f71c602f18a9cb7219b18cd43ff4e3f2b7ed6a30f9babe7ed033840ac7b6` |

The average-only ZIP uses `averages/5000000000.average.gz` and `averages/20000000000.average.gz` with identical model sizes/hashes. Tables are not duplicated: use the [accepted PR163 table record](#pr163-full-deck-equity-buckets--october-5-closeout) and [this campaign's full input pins](docs/reports/hu200-k50-frozen-artifacts/inputs.json). The target-named stage1 `1000000000.gz` contains 752,593,175 actual nodes; it did not reach 1B.

Retrieval: download the linked averages ZIP to a fresh ignored `results/` directory, or read the local synced archive on M4. Verify the whole ZIP before extracting, then verify every selected model's size/SHA256. This command reads the local archive, creates a unique ignored restore root and never launches science:

```sh
python - <<'PY'
import hashlib, json, tempfile
from pathlib import Path
from zipfile import ZipFile
z = Path.home() / 'Local/Research-Cloud/PR-265-hu200-k50-frozen/hu200-k50-frozen-averages-M4-20261013.zip'
def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda: f.read(1024**2), b''): h.update(chunk)
    return h.hexdigest()
assert sha(z) == 'fe3465bea7591e82a762943e197d88d89fa36c8002b4143e6ebf70a887b2d943'
Path('results').mkdir(exist_ok=True)
dest = Path(tempfile.mkdtemp(prefix='pr265-restore-', dir='results'))
pins = json.loads(Path('docs/reports/hu200-k50-frozen-artifacts/model-index.json').read_text())['required_model_members']
with ZipFile(z) as archive:
    for name in ['averages/5000000000.average.gz', 'averages/20000000000.average.gz']:
        p = Path(archive.extract(name, dest))
        assert p.stat().st_size == pins[name]['bytes'] and sha(p) == pins[name]['sha256']
        print(p)
PY
```

For the full ZIP use its filename/whole hash above and select the exact `research/…` model members from the table. For the closeout ZIP use its filename/whole hash and extract `research/stage2-resources.jsonl` and `research/retention-resources.jsonl`. The [accepted full ZIP](https://drive.google.com/file/d/1dnVW4lVL_FjnlkrhdU5D5K1eqiXAKlsI/view?usp=drivesdk) is available with the pins above. Only the [11 exact October 14 M4 paths](docs/artifacts/storage-vacuum-20261014.md) were retired; both inference averages remain.


## PR265 M4 inactive-evidence cleanup — October 13, 2026

Owner-authorized cleanup for [PR265](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/265) removed **38 unchanged files /28,373,295,553 bytes** from merged, inactive PR207/254/260 unsynced results roots. Current native accepted upload and independent Drive ID/name/size/direct-parent acceptance preceded deletion; recorded original paths/sizes/mtime and live dependencies were checked. Two uncertain PR207 files were retained. [Receipt and all restoration links/commands](docs/artifacts/pr265-m4-storage-20261013.md), [per-file archive/member/hash receipt](docs/reports/hu200-k50-frozen-artifacts/m4-cleanup-receipt.json), [dependency review](docs/reports/hu200-k50-frozen-artifacts/m4-cleanup-dependency-review.json). PR207 retry ZIP ID `1iowJoQBQqB3tLRnU6GD0JcniF0qDIvgj` now has current confirmed acceptance, superseding its earlier upload-pending snapshot. No repeated archive/member hash audit, synced deletion, eviction or forced offload. Source/environments/tables/shared Git and active inputs remain. After removal the filesystem reported 101,546,766,336 free bytes; removed-file bytes are the accountable cleanup total, not the entire observed free-space change. Historical originals-retained statements are superseded only for the receipt paths.

## Uploaded cache pass — October 13 evening

Owner-requested storage pass releases **32.176 GB** from
nine confirmed uploaded archive caches and one inactive #258 Rust debug cache.
Verified free **M1 59.940 GB /M4 73.163 GB**.
[Exact cache paths/restoration and safeguards](docs/artifacts/storage-vacuum-20261013-evening.md),
[private receipt](https://drive.google.com/file/d/1CFS_jPYS8vpoiFv49W4KNdsNRSkrVcAK/view?usp=drivesdk) (ID `1CFS_jPYS8vpoiFv49W4KNdsNRSkrVcAK`, 26,988 bytes,
SHA256 `8a431cf112236d90f8ff707d8f2d1f75b9d265f04c9376ff1e30b1f9af86e8d5`; current confirmed Research-Cloud upload).
Active #265 and its lineage/engineering/evaluation/table dependencies remain.
Its authorized original cleanup is separate; this pass removes no research
originals and credits no other agent's reclamation. Same-ID/same-size cloud
copies and placeholders remain; no synced deletion, force offload, unpinning,
archive download, repeated payload hashing or research/schedule change.

## PR267 HU200 missing-only check/call fallback — October 13, 2026

[PR267](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/267), pending owner review. **Final, verified, predeclared rule fails**: direct −4.43 [−14.27, +5.42] BB/100; random and half-pot improve, no severe scripted regression. Default uniform unchanged; no training, translation, new Slumbot account or confirmation. Scientific source **134719693a3204dedb0c92ba7b59f5add563837e**, main base `c53f7935`; direct root **2026101309001 /131,072 duplicate blocks**, panel root **2026101309002 /16,384 blocks per each of seven opponents**. All **720,896 primary hands** replay and exactly reproduce before readout; final+readout 56.44 minutes with guards passing. [Report](docs/reports/hu200-missing-key-fallback.md), [frozen plan](docs/reports/hu200-missing-key-fallback-artifacts/final-plan.json), [complete results/coverage](docs/reports/hu200-missing-key-fallback-artifacts/paired-results.json).

Archive **hu200-missing-key-fallback-PR267-20261013.zip**, **375,510,415 bytes**, whole SHA256 **04c3f863b8a450b41dbabf2980a3a7207b62bf70647056d8129132088256c5bd**. [Drive file ID `1gDOgSgoEbAdWjUplAK2hgwCd4KwuJeUB`](https://drive.google.com/file/d/1gDOgSgoEbAdWjUplAK2hgwCd4KwuJeUB/view?usp=drivesdk), [folder ID `1-AGjB4gZBnMLB285DHXWKAjXq8LWMswU`](https://drive.google.com/drive/folders/1-AGjB4gZBnMLB285DHXWKAjXq8LWMswU), Research-Cloud parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. Native M1 alias `~/Local/Research-Cloud/PR-267-hu200-missing-key-fallback/`; producing and retained server ZIP `/home/davide/deepcfr-eval/missing-key-cc/hu200-missing-key-fallback-PR267-20261013.zip`. Embedded **ARCHIVE-MANIFEST.json**, SHA256 **50c6bc8d2e92446928886d6977afb93624506f643446c72a2bb1c44573dccfed**; **all 282 member sizes/SHA256s read back** on production. M1 transfer whole SHA256 matches. [Archive receipt](docs/reports/hu200-missing-key-fallback-artifacts/archive-receipt.json), [upload acceptance](docs/reports/hu200-missing-key-fallback-artifacts/cloud-upload-acceptance.json): native uploaded1 /uploading0 /zero unresolved conflicts, independently confirmed cloud ID/name/size/parent and folder parent. Remote Google Drive archive bytes were **not** downloaded or verified.

Payloads: `research/final/{direct,random,check_call,tight_aggressive,loose_aggressive,pot_pressure,half_pot_pressure,matched_pot_pressure}/{play,reproduction}/{hands,decisions}.jsonl.gz`; all compressed trace files fit below 2 GB and are included. Full readout `research/final/readout.json`, raw five-second guard readings `research/{pilot,final,reanalysis-guarded,real-identity-guarded}/guards.jsonl` plus `research/final/readout-guards.jsonl`, cost-only pilot/verified closures, canonical `research/final-plan.json`, publication readback `research/publication.json`, specs, source patches/runtime pins, M1 fixture identity traces/commands, real 752M main-versus-branch HU200 identity and descriptive analyses. Post-pack successful archive-guard/upload/CI receipts remain Git lifecycle records rather than an archive rewrite.

Failures retained: the initial descriptive server pass lacked guards, then the **same anchored prefix** was reverified under guards with an identical result; original source patch and both analyses remain. Local full-suite clean-source checks initially saw report edits, then passed on a clean checkout. Two archive-only setup failures (missing import path, then shell-quoting syntax error) wrote **no ZIP**, played **no hands**, had no resource breach and are embedded under `research/archive-guarded{,-02}/` with original helper copies. Successful archive guard is [separate](docs/reports/hu200-missing-key-fallback-artifacts/archive-guards.json). No scientific failed hand, sample extension, rerun, training, deletion, synced-folder eviction or force offload. Server/M1 originals, own worktrees and all shared inputs remain.

Inputs are read only and excluded from this ZIP. Reuse [PR250 terminal-average restoration](#pr250-first-hu200-k50-model--october-13-2026) /[model index](docs/reports/hu200-k50-first-artifacts/model-index.json): Drive `1DMz8kmY4DIQfO-NSIdEiOu9k-tl1hzrB`, whole ZIP SHA256 `4e6fc9f34b93f8a4e08628e31ba72ebe0b13f08605c02adc62d6354127c33165`, member **research/training/1000000000.average.gz**, **2,221,370,011 bytes**, SHA256 **60bd37c979e018f11f136370f468cc41b8e1435550531707e89d45f28709ec7c**, actual 752,593,175 nodes. Extract with `python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract(sys.argv[2],sys.argv[3])' ARCHIVE.zip research/training/1000000000.average.gz NEW_RESTORE_ROOT`, then check `shasum -a 256 NEW_RESTORE_ROOT/research/training/1000000000.average.gz` against that member hash. #163's indexed tables retain SHA256s **084e243ded9fe93ad03cd59601f22f16c3210592f51e1e3646a60983b572c111** (flop), **c0bc6a8aa0535553118109d18a32d3b4dc6880e937c263cdc87472b1ae9f168f** (turn), **70c1cb5ecf4cd292e4c89dc2200f7c8381100be3b0288ceeb0a12a3e83977629** (river). Server paths remain `~/deepcfr-slumbot/inputs/{model,tables}` and verified `~/deepcfr-slumbot/cache`; none was written. Original #261 journals and the dedicated-account live journal are excluded; reanalysis records exact path/byte count/SHA256/tail for reproducible read-only prefixes.

Restore evidence into a **new ignored nonsynced directory**: download the indexed Drive ZIP (or `scp db-ocean:deepcfr-eval/missing-key-cc/hu200-missing-key-fallback-PR267-20261013.zip ARCHIVE.zip`), verify the whole SHA256 above, run `python -m zipfile -e ARCHIVE.zip NEW_RESTORE_ROOT`, then check the embedded manifest SHA256 and each required member's size/SHA256. Exact server-relative members are under `research/`. Restoring evidence does not authorize another campaign or Slumbot run.

## PR260 — capped HU100 K50 overbet menu (October 13)

[PR260](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/260), [report](docs/reports/hu100-k50-v2.md). **Final scientific evidence and accepted archives.** Source `d7e03e36bdaed5f3d8972d4320cc04ce73289325`, base current main `f4049b545fd106c8c3ba93d6045a417ef497306e`; run `results/hu100-k50-v2` on M4. The fixed cap stops at **332,894,788 actual nodes /97,290,578 entries**; 500M/1B unreached. All terminal current/average rows audit, exact 20M recovery passes, and all **688,128** final harness hands independently replay and exactly reproduce. Pot contrast −17.85 [−60.10,24.41] descriptively closes 79% of #254's earlier point gap; tight/loose severe regressions fail the candidate rule. No release/default/tag; owner subsequently authorized merge after final checks.

Destination: `~/Local/Research-Cloud/PR-260-hu100-k50-v2/`, observed [Drive folder](https://drive.google.com/drive/folders/1HbhCEqM_mu0JEjo7tUIimZpqqU6V4kUx), ID `1HbhCEqM_mu0JEjo7tUIimZpqqU6V4kUx`; independently confirmed parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. Main ZIP: [hu100-k50-v2-evidence.zip](https://drive.google.com/file/d/18H0Ve-4Uvzi4RLA0pFVZKGFhd-yQkkmv/view?usp=drivesdk), ID `18H0Ve-4Uvzi4RLA0pFVZKGFhd-yQkkmv`. Average-only ZIP: [hu100-k50-v2-terminal-average.zip](https://drive.google.com/file/d/1QNswSktLznNQq7NwBS9jyACeJFXmkJ6q/view?usp=drivesdk), ID `1QNswSktLznNQq7NwBS9jyACeJFXmkJ6q`. Both current cloud byte counts and direct parents match the locally verified receipts.

| Archive | Bytes | Whole SHA256 | Embedded ARCHIVE-MANIFEST.json SHA256 | Members |
|---|---:|---|---|---:|
| hu100-k50-v2-evidence.zip | 10,465,963,508 | `e21c2c525a37bd954a0a0a940289de287ee9f5da5e9e5e5e87a51baa0064b3ce` | `c9d7e039c5febb4587917abb4aa7069bea6d2bb6a8c0f579191a3741db21ccb3` | 542 |
| hu100-k50-v2-terminal-average.zip | 2,363,016,534 | `f80a243a58542d92653323701956b8f919b35cd238d7a165cfdf4efe06df1ca2` | `357d31fced09b5b7deca257746a65e234dd498949119eb45f9f99cec5c3ddde1` | 1 |
| hu100-k50-v2-archive-closeout.zip | 16,200 | `cf0657237b0a8843f3bd53ff6a096c2e3e79c4967ecef12894034b98b7c382bd` | `407a97b7a2e38ec71b274b219d4ca9adc48ddacd469bb11eeedbe09ab4c34ffd` | 9 |

Every member of all four locally sealed ZIPs was read back against exact size/SHA256 pins, followed by whole-archive hashing. The 542-member main ZIP retains training/gates, native binary, source snapshot, plans, all original/reproduced traces, independent replays and five-second resource streams. The separate average ZIP contains only `averages/332894788.average.gz` plus its manifest. The 9-member closeout ZIP preserves the otherwise excluded, closed archive guard readings and post-seal receipts. [Sealing receipts](docs/reports/hu100-k50-v2-artifacts/model-index.json), [closeout receipt](docs/reports/hu100-k50-v2-artifacts/closeout-archive-receipt.json).

Closeout ZIP cloud ID/name/size/direct parent were independently confirmed: [hu100-k50-v2-archive-closeout.zip](https://drive.google.com/file/d/1ewQbad_ctJNHeIC27N1Q1MfrPjfaU-Rg/view?usp=drivesdk), ID `1ewQbad_ctJNHeIC27N1Q1MfrPjfaU-Rg`. All four archives now have current native uploaded1/uploading0/unresolved-conflicts0/excluded0/paused0/trashed0 status with matching byte counts. Earlier pending-upload snapshots retained missing conflict fields as null, never presumed zero; these are historical evidence, superseded by current acceptance. [Current native status](docs/reports/hu100-k50-v2-artifacts/native-upload-current.json) and [cloud metadata snapshot](docs/reports/hu100-k50-v2-artifacts/cloud-upload-acceptance.json) distinguish native pending, cloud locators and local integrity. **New remote archive bytes were not downloaded or re-audited.**

Required new model members (actual-node names):

| Model | Full ZIP member | Bytes | SHA256 |
|---|---|---:|---|
| checkpoint | `research/training/332894788.checkpoint.gz` | 3,488,922,486 | `202058df8aff994612b441d26ffc4e70475ee790cc06a799635e4389e219db2f` |
| current | `research/training/332894788.current.gz` | 2,287,740,050 | `b97e553a0aedc79e57fd7631858df9ac031ea1480e7af4a7fa1c14ead787a49b` |
| average | `research/training/332894788.average.gz` | 2,363,005,114 | `96a179ceacc16d5050a3fa005800ad0678e6368a576da5e98b8a4542c03792fc` |

The average-only member `averages/332894788.average.gz` has the same 2,363,005,114 bytes /SHA256 `96a179ceacc16d5050a3fa005800ad0678e6368a576da5e98b8a4542c03792fc`. [Exact restoration index](docs/reports/hu100-k50-v2-artifacts/model-index.json).

Existing inputs are **references, not repacked payloads**. The #246 K50 v1 1B average was restored from the already accepted [averages ZIP](https://drive.google.com/file/d/14qFPvcNiJYorBapxb7QW9bxOyn1mxbIn/view), whole SHA256 `278e2b004cd883f47a6742415c29c12a4712b51380ab79745ba245908babd82c`, manifest `7840c4f40015bfb018b7febd1f1f04762c587794be3f7390dfbda8b8c46bf915`; member `averages/1000000000.average.gz`, **1,484,184,622 bytes**, SHA256 `8a6867b9419db7b71ecb8f347908f6d5094509a184ddc8f85d22e898d260a1f5`. The #246 full ZIP /`research/gates/fresh20m.gz` was independently restored and hash-verified solely to read the pinned lineage recipe. [#246 model/archive restoration commands and hashes](docs/reports/hu100-k50-2b-artifacts/model-index.json), [this run's verified retrieval receipts/header](docs/reports/hu100-k50-v2-artifacts/inputs.json).

The unchanged #163 table members and published v0.5.2 model use the exact accepted records/retrieval commands in [PR254's input index](#pr254--hu100-k50-2b-versus-released-v052-october-13), [input receipt](docs/reports/hu100-k50-vs-v052-artifacts/inputs.json). All original/copied table and model hashes were verified before use. Released average: 2,121,415,396 bytes, SHA256 `0ed7f9512996bb3e9535a7258a5d0e4bc8c00f22734d511c642c0e5b95cbd3c0`, verified by its own publication verifier at source `3a3bc4218bab96637d6a27a69b73383ee8bb196c`. Input owners163/246/254/256/258 were currently merged before restoration; own PR260 is open and this archival is explicitly owner-authorized.

Restore into a **fresh ignored nonsynced destination**; never overwrite an active input. Download the observed Drive ZIP link; with the retained mounted archive the commands are:

```sh
shasum -a 256 "$HOME/Local/Research-Cloud/PR-260-hu100-k50-v2/hu100-k50-v2-terminal-average.zip"
python3 -m zipfile -e "$HOME/Local/Research-Cloud/PR-260-hu100-k50-v2/hu100-k50-v2-terminal-average.zip" results/retrieved/pr260-average
shasum -a 256 results/retrieved/pr260-average/averages/332894788.average.gz
shasum -a 256 "$HOME/Local/Research-Cloud/PR-260-hu100-k50-v2/hu100-k50-v2-evidence.zip"
python3 -m zipfile -e "$HOME/Local/Research-Cloud/PR-260-hu100-k50-v2/hu100-k50-v2-evidence.zip" results/retrieved/pr260-full
shasum -a 256 results/retrieved/pr260-full/research/training/332894788.checkpoint.gz results/retrieved/pr260-full/research/training/332894788.current.gz results/retrieved/pr260-full/research/training/332894788.average.gz
python3 -m zipfile -e "$HOME/Local/Research-Cloud/PR-260-hu100-k50-v2/hu100-k50-v2-archive-closeout.zip" results/retrieved/pr260-closeout
```

Verify each ZIP against the whole hash above **before extraction**, then verify `ARCHIVE-MANIFEST.json` and each required member against the indexed manifest pins. Source restoration: clone the repository into a fresh checkout and `git checkout d7e03e36bdaed5f3d8972d4320cc04ce73289325`; scientific worker is `python -m scripts.run_hu100_k50_v2`, with all final roots and immutable counts in the archived canonical plan. Replay on restored copies, not the active output paths.

Post-seal metadata supplement: [hu100-k50-v2-upload-metadata.zip](https://drive.google.com/file/d/1leoWMGtGonX-dSR47Ill-NthznsdoBKf/view?usp=drivesdk), ID `1leoWMGtGonX-dSR47Ill-NthznsdoBKf`, **130,468 bytes /13 members**, SHA256 `7ac2b977dec68690b36a854abfbee70e1abcffbf77ec757768558d0f01efdf80`; embedded `ARCHIVE-MANIFEST.json` SHA256 `132eef5e2b449474af23882d9a68ca6b0e28476f7a5a67e19427578c3278d69d`. All members read back locally; native uploaded1/uploading0/conflicts0 and independent cloud size/direct parent accept it. It preserves `metadata/native-upload-history.jsonl`, upload/closure helpers, access/helper errors, earlier green-CI receipt and owner merge authorization. [Integrity receipt](docs/reports/hu100-k50-v2-artifacts/metadata-archive-receipt.json), [native receipt](docs/reports/hu100-k50-v2-artifacts/metadata-native-upload.json). Restore: verify the whole ZIP SHA256 above, then `python3 -m zipfile -e "$HOME/Local/Research-Cloud/PR-260-hu100-k50-v2/hu100-k50-v2-upload-metadata.zip" results/retrieved/pr260-metadata`; verify manifest/member hashes before use. No remote archive bytes were downloaded.

There was no scientific failure, guard stop, failed-hand rerun or outcome extension. Administrative upload-field parsing and helper import-path errors were corrected and retained in compact receipts without rerunning science. SSH interruptions changed no campaign processes. All originals and active inputs remain. **M4 released on PR260 at 17:54 Madrid**, after verified worker exit, free research lock and full local readback; background uploads may continue. No synced deletion, eviction, forced offload or open-PR cleanup.

## PR263 HU200 evaluation harness — October 13, 2026

[PR263](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/263) is open for the owner's merge decision. [Harness report and commands](docs/reports/hu200-evaluation-harness.md), [HU100 byte identity](docs/reports/hu200-evaluation-harness-artifacts/hu100-byte-identity.json), [cost/variance projections](docs/reports/hu200-evaluation-harness-artifacts/cost-projections.json). Implementation/scientific source `f0b3d46f7d3b2dec95b6bba38bb9d6f1f2bf6047`; main identity reference `ac19e29abb89b90312ebab4bf68036c3964df482`. Final engineering smoke only: 128 real-model direct duplicate blocks and 32 paired blocks per script, all hands/decisions replayed and reproduced; no campaign or reported playing outcomes. M1 only, 62.64s /0.963GiB sampled peak, normal pressure. HU100 64 hands /289 decisions match main's exact decompressed hand/decision/public-event bytes. All originals remain in the open PR root `~/Local/hu200-evaluation-harness-20261013/results/hu200-harness/`.

Accepted [Research-Cloud folder](https://drive.google.com/drive/folders/1zya8Fvw6QwEgm2N2I_h2tDTRQDdJOCrG), parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`, native `~/Local/Research-Cloud/PR-263-hu200-evaluation-harness/`. [hu200-evaluation-harness-M1-20261013.zip](https://drive.google.com/file/d/15xKqTRwRUVmdz3jxp-a5XRlOic67IKIE/view) is **780,220 bytes /196 verified members**, whole SHA256 `9fe0e564fdbab16cf129fcf9cc2789688327bbff2222ae388713711a6f88fab9`; embedded `ARCHIVE-MANIFEST.json` SHA256 `b9bfb1ebb94e191d9e8a0e56760edec232d27c502488bec18ff35f167f289b92`. Whole ZIP, manifest, all member sizes/SHA256 and native copy readback pass. Native uploaded1/uploading0/conflicts0 and independent connector ID/name/size/parent plus direct-folder membership accept it. [Acceptance](docs/reports/hu200-evaluation-harness-artifacts/archive-acceptance.json). Remote archive bytes were not downloaded or reverified.

Accepted [closeout metadata ZIP](https://drive.google.com/file/d/1OxylAtrZh0nQJXkGMI8nFE_czHhNB6xd/view) in the same folder: **192,513 bytes /12 verified members**, whole SHA256 `ed3b355ff6a701a2c732e45cd6b702eae11fc49f0df9837b1ccedc240b35f3d4`, embedded `ARCHIVE-MANIFEST.json` SHA256 `6afb583afd76e94bccfb196cb158ba339cad8006fde18b47e12db10e69b79937`. Source `27a6366dac0a2f7627bef3f3b5bc259eb8b60944`; adds an independent fixture recount of paired means/SD/intervals (21 HU200 tests pass), verified documented K50 spec preparation, report/index and primary acceptance/native/conflict readbacks. All local member/whole/native-copy checks and native uploaded1/uploading0/conflicts0 plus connector ID/name/size/parent acceptance pass; no remote-byte download. [Receipt](docs/reports/hu200-evaluation-harness-artifacts/closeout-acceptance.json). Restore by this pinned ID with its whole/manifest/member hashes as for the primary ZIP; it performs no further evaluation and changes no primary bundle. Final self-indexing metadata and CI status remain in Git/PR.

Members `evidence/real-direct/{play,reproduction}/`, `evidence/real-panel/{opponent}/{play,reproduction}/`, fixture outputs/models/cache, `evidence/resources.json`, smoke worker/supervisor and input stats/pins preserve all runs and receipts. `source/` contains the implementation files and pre-closeout report/roadmap snapshot. The early import-path setup failure made no evaluations; `evidence/setup-import-failure-{smoke.log,resources.json}` retains it. No scientific retry or outcome selection. The report/index and accepted-upload receipt are later Git metadata; the primary bundle is immutable.

Canonical #250 K50 input was used **read only**, not copied: `~/Local/slumbot-k50-20261013/model/research/training/1000000000.average.gz`, 2,221,370,011 bytes /SHA256 `60bd37c979e018f11f136370f468cc41b8e1435550531707e89d45f28709ec7c`, 752,593,175 actual nodes /85,373,907 entries. The `tables/` and verified `cache/` in that owner-provided root retain their original sizes/mtime; provenance/pins are `evidence/real-input.json`, confirmed by `evidence/read-only-verification.json`. Model archive/member/manifest hashes and restoration commands are the [PR250 record](#pr250-first-hu200-k50-model--october-13-2026); its separately indexed PR163 tables restore with the three pinned SHA256s. New local fixture caches are inside this PR root; existing model/cache roots, other worktrees and all running processes are untouched.

Restoration: download archive ID `15xKqTRwRUVmdz3jxp-a5XRlOic67IKIE` to a **new ignored nonsynced path**, check `shasum -a 256 ARCHIVE.zip` against the whole hash above, then extract with `python -m zipfile -e ARCHIVE.zip NEW_RESTORE_ROOT`. Check `ARCHIVE-MANIFEST.json` SHA256 above and each required member's recorded byte count/SHA256 before use. Tiny fixtures are `evidence/hu200-{left,right}/average.gz`; HU100 fixtures are `evidence/hu100-fixtures/{training,average}.gz`, with exact sizes/hashes in the manifest. Real averages/tables restore through PR250/PR163 rather than this evidence ZIP. Restoring evidence does not authorize a campaign. No local deletion, cache eviction or synced-folder cleanup.

## PR276/PR277 Slumbot: frozen 20B, translation and earlier models — October 14, 2026

[PR276](https://github.com/dberweger2017/CFR-NLHE-6max/pull/276) ([report](docs/reports/slumbot-frozen-20b-comparison.md)): first 5,000 hands, frozen 20B **−47 ± 49 BB/100**, K50 752M −75 ± 57, 200M −172 ± 72, random −297 ± 87; first 10,000, frozen 20B **−52 ± 36** and K50 752M −77 ± 42. [PR277](https://github.com/dberweger2017/CFR-NLHE-6max/pull/277) ([report](docs/reports/slumbot-translation-comparison.md)): frozen 20B with #271's translation **+33 ± 46** over exactly 5,000 hands, +80 [+13, +147] above the same model without it.

Archive `~/Local/Research-Cloud/PR-276-277-slumbot-frozen-20b-comparison/slumbot-frozen-20b-comparison-20261014.zip`, **26,922,026 bytes**, SHA256 `88fc2024f2098887a5e59aaebcdebd9051abd60fa9688e5ba1359de1b6afbf32`; embedded `ARCHIVE-MANIFEST.json` SHA256 `9a9c317a02907d1fb757f18d07282fdf67e07fbdbfa6d64ce5b4eabfc7e572a7`. Every member was read back against the manifest, and every journal's hash chain verified, before copying:
- `research/k50-752m/`: `k50-752m-20261013-1132/journal.jsonl` (588 hands) and `k50-752m-20261013-1218/journal.jsonl` (53,863 hands, 373,796,261 bytes).
- `research/frozen-20b/`: `hu200-k50-frozen-20b-20261014-080337/journal.jsonl` (490 hands) and a complete-row snapshot of the live `hu200-k50-frozen-20b-20261014-115437/journal.jsonl` (9,568 hands); the run continues to 50,000 on the Linux server.
- `research/frozen-20b-translation/`: `5000-hands-seed-20261014027101/` (4,971 hands) and `29-hands-seed-20261014027102/` (29), each `journal.jsonl` and `summary.json`.

Random and 200M journals are in PR264's archive. Analyses and profiles are committed beside both reports. Restore with `python3 -m zipfile -e ARCHIVE results/retrieved/pr276` and check the manifest; reproduce with `scripts.analyze_slumbot_run --hands N`, `scripts.plot_slumbot_runs --hands N` and `scripts.profile_slumbot_runs --hands N`. Journals contain no tokens or credentials. Copied into the synced folder with its local hash verified; Drive upload acceptance was not separately checked. Local originals stay in `~/Local/slumbot-k50-20261013/accounts/` and on the Linux server.

## PR264 Slumbot comparison on dedicated accounts — October 13, 2026

[PR264](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/264): 5,000 hands each against Slumbot: #248's 200M HU200 model on `deepcfr-v1-200m` **−172 ± 72 BB/100**, the random-legal floor on `dberwegerch` **−297 ± 87**, beside #261's K50 752M (−81 ± 56). [Report](docs/reports/slumbot-account-benchmarks.md).

Archive `~/Local/Research-Cloud/PR-264-slumbot-account-benchmarks/slumbot-account-benchmarks-20261013.zip`, **2,955,270 bytes**, SHA256 `150380088bba60a55c905669dde1e479185e64cfc5eb2831299bf40f91e59cdd`; embedded `ARCHIVE-MANIFEST.json` SHA256 `5dcc3de7d963ea6ead656800d73f6a09bcb381ad82948b9a9633cd471119aff4`. Every member was read back against the manifest before copying:
- `research/hu200-200m-20261013-1343/`: `journal.jsonl` (31,367,647 bytes), `summary.json`, `analysis.json`.
- `research/random-legal-20261013-1415/`: `journal.jsonl` (20,735,511 bytes), `summary.json`, `analysis.json`.

K50 752M's journals are in PR261's archive. Restore with `python3 -m zipfile -e ARCHIVE results/retrieved/pr264` and check the manifest; reproduce with `python -m scripts.analyze_slumbot_run` (the 200M model and its SHA256 are in [#248's index](docs/reports/hu200-200m-model.md)) and `python -m scripts.plot_slumbot_runs`. Journals contain no tokens or credentials. Copied into the synced folder with its local hash verified; Drive upload acceptance was not separately checked. Local originals are kept in `~/Local/slumbot-k50-20261013/accounts/` and on the Linux server.

## PR262 frozen native training table — October 13

[PR262](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/262), open/unmerged; [report and #250 resume command](docs/reports/frozen-table.md), [validation](docs/reports/frozen-table-artifacts/validation.json). Code source `e7798c7f18ce81f65a8b5c5e9ac145ea03f58d52`, main baseline `ac19e29a`, clean native tree `f664895f23acedbbf95ef27686cd7c8713afedfd`. M1-only bounded engineering: #250's fresh K50 20M recovery hash/size reproduced exactly, then 20.2M frozen resume preserves all 7,883,678 sorted keys and reconciles stored/discarded visits. No large continuation, playing evaluation, M4 access, release or merge. Own ignored working root `/Users/dberweger/Local/native-frozen-table/results/frozen-table/` and all originals remain; open-root archival is explicitly requested by the owner for this task. No cleanup authorization follows.

Accepted [evidence ZIP](https://drive.google.com/file/d/1cOtEtzdpo7EP25ocJJAzOYpDJE5avmpS/view?usp=drivesdk), `frozen-table-evidence-M1-20261013.zip`, **669,195,073 bytes /104 members**, SHA256 `249cafbcd15762440abcd083fb6781d2dcf1b79683beee1169a99268b2fce2bf`; `ARCHIVE-MANIFEST.json` SHA256 `5cdc1538a28be13f1b2dc0fc9b9f1c686c922897be3b53f4ddfec8857d1b9176`. Destination `~/Local/Research-Cloud/PR-262-frozen-table/`, [actual Drive folder](https://drive.google.com/drive/folders/16hQk2pijcEii5S3iozRYSs42nxFKLQEM). All member sizes/hashes and embedded manifest read back locally; whole ZIP hash retained. Later native uploaded1/uploading0/no conflicts and independent containing-folder ID/name/size readback accept the same archive ([receipt](docs/reports/frozen-table-artifacts/cloud-acceptance.json)). Initial archive receipt's upload-pending field is a dated snapshot; later acceptance is authoritative. **No remote archive bytes redownloaded.**

| Required model | Archive member | Bytes | SHA256 |
|---|---|---:|---|
| Fresh #250-recipe K50 20M recovery | `research/gates/hu200-k50-fresh20m.gz` | 270,143,830 | `4009bbbce8d95a722e4e63e96dfc6e2b67957095f06c53487a29e4bf3d3acc8b` |
| Frozen K50 20.2M recovery | `research/gates/hu200-k50-frozen20m2.gz` | 270,343,154 | `6835968c723cfb5247a8f2b6402493ccb73ee996300ef2b39efd74a80e63f1a2` |

For retrieval, download by the exact evidence Drive ID `1cOtEtzdpo7EP25ocJJAzOYpDJE5avmpS` into a **fresh ignored nonsynced** directory as `ARCHIVE.zip`; require `shasum -a 256 ARCHIVE.zip` to equal the whole SHA256 above. Then `python3 -m zipfile -e ARCHIVE.zip results/retrieved/pr262/NEW_ROOT`; verify `ARCHIVE-MANIFEST.json` hash, and each needed member's byte count/SHA256 against it. Models additionally require the exact hashes in the table above. Source snapshot, `research/main-source.tar`, main/candidate executables, build receipts, successful test/gate logs, initial development test failures, raw telemetry and 200-ms resource samples are preserved in the primary ZIP. This readback proves local contents; upload acceptance proves native/cloud metadata, not independently downloaded bytes.

K50 inputs were **read only**, never copied or modified: `~/Local/slumbot-k50-20261013/tables/`, named in `research/gates/real-table-inputs.json`. Dependency #163: [accepted archive](https://drive.google.com/file/d/1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T/view), whole SHA256 `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`; restore using the [existing exact #163 table/member retrieval record](docs/reports/hu200-k50-first-artifacts/model-index.json) and verify flop `084e243ded9fe93ad03cd59601f22f16c3210592f51e1e3646a60983b572c111`, turn `c0bc6a8aa0535553118109d18a32d3b4dc6880e937c263cdc87472b1ae9f168f`, river `70c1cb5ecf4cd292e4c89dc2200f7c8381100be3b0288ceeb0a12a3e83977629`. The main #250 752M checkpoint itself remains in its existing archive/index; it was not retrieved or resumed here.

Primary ZIP is immutable. Accepted [closeout metadata ZIP](https://drive.google.com/file/d/1OcCMwcE5bZIHWQklOaUxlq8YE8RS0_V_/view?usp=drivesdk), `frozen-table-closeout-M1-20261013.zip`, **605,951 bytes /12 verified members**, whole SHA256 `091167082bd623c2e7f1fb1a5538b91fe2d9e51e883f284439258ab595cff265`, `ARCHIVE-MANIFEST.json` SHA256 `a141ad2ce3b6380b2b72115b3f4ac02516a09b8fa43dc72bfbf5dd87af255815`. It retains the report/index snapshot before this self-indexing receipt, compact validation, primary acceptance/native readings and the later 21-test recovery log. Whole/member local readback, native uploaded1/uploading0/no conflicts and independent folder membership/ID/name/size agree ([receipt](docs/reports/frozen-table-artifacts/closeout-acceptance.json)); no remote bytes redownloaded. Restore by exact Drive ID `1OcCMwcE5bZIHWQklOaUxlq8YE8RS0_V_`, verify the whole/manifest hashes above, then extract into a new ignored root and verify every needed member against its manifest. Current Git receipts are authoritative for the final self-indexing text and CI status. Native initial disconnected-upload readings and subsequent acceptance are retained. No scientific failures, budget resets or reruns; all original files and other PR dependencies remain.

## PR261 Slumbot benchmark of the K50 752M HU200 model — October 13, 2026

[PR261](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/261): #250's K50 HU200 terminal average against Slumbot's live API, 5,000 verified hands in three parts on the owner's account: **−81 ± 56 BB/100** raw, −74 ± 51 all-in adjusted. [Report](docs/reports/hu200-k50-752m-slumbot-benchmark.md).

Archive `~/Local/Research-Cloud/PR-261-hu200-k50-752m-slumbot-benchmark/hu200-k50-752m-slumbot-benchmark-20261013.zip`, **1,914,314 bytes**, SHA256 `2695052be90e8eb488a30a2a315c2698f9dad7b4b9dc100272b54d73231421ac`; embedded `ARCHIVE-MANIFEST.json` SHA256 `f19a570b41a47cc014836446a7acdebc8f7a4dfff85e0e072407d4d54026a033`. Every member was read back against the manifest before copying:
- `research/account-5000/`, `account-5000-part2b/`, `account-5000-part3/`: each part's `journal.jsonl` and `summary.json` (part 3's journal 32,116,972 bytes).
- `research/benchmark-5000-analysis.json`: the pooled analysis.
- `research/anonymous-smoke-10/`: the anonymous 10-hand check of K50 loading.
- `research/server-account-dberwegerch-81-hands/journal.jsonl`: 81 hands this model played on the owner's account from the Linux server by mistake; not part of the benchmark.

Restore with `python3 -m zipfile -e ARCHIVE results/retrieved/pr261`, check the manifest, then reproduce with `python -m scripts.analyze_slumbot_run` on the three part directories with `--out`, the model and tables from [#250's index](docs/reports/hu200-k50-first-artifacts/model-index.json). Journals contain no tokens or credentials. Copied into the synced folder with its local hash verified; Drive upload acceptance was not separately checked. Local originals are kept in `~/Local/slumbot-k50-20261013/`.

## PR253 first Slumbot benchmark of the 200M HU200 model — October 13, 2026

[PR253](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/253): #248's 200M HU200 average against Slumbot's live API, 1,796 verified hands on the owner's account: **−103 ± 110 BB/100** raw, −112 ± 99 all-in adjusted. Plus 300 anonymous random-bot hands showing Slumbot's baseline follows the client's actions. [Report](docs/reports/hu200-200m-slumbot-benchmark.md).

Archive `~/Local/Research-Cloud/PR-253-hu200-slumbot-benchmark/hu200-200m-slumbot-benchmark-20261013.zip`, **695,367 bytes**, SHA256 `5b49db306132ba4755bb809c71a0368dbbcb0443f641845837705314a02e32d3`; embedded `ARCHIVE-MANIFEST.json` SHA256 `80d5ee72e951432a0e6f684149281ab65eb5eddf1287c8b2e8291d22b00e08d9`. Every member was read back against the manifest before copying:
- `research/journal.jsonl` (11,194,028 bytes), `research/summary.json`, `research/analysis.json`: the benchmark run.
- `research/random-sanity/journal.jsonl` and `summary.json`: the random-bot check.
- `research/hu200-200m-3000-20261013.log`: the log of an anonymous start stopped during model loading at the owner's request, before any hand; the benchmark itself ran in the owner's terminal.

Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-253-hu200-slumbot-benchmark/hu200-200m-slumbot-benchmark-20261013.zip results/retrieved/pr253`, check the manifest, then reproduce the analysis with `python -m scripts.analyze_slumbot_run` on a copy of the run directory without `analysis.json`, passing the model and its SHA256 from [#248's index](docs/reports/hu200-200m-model.md). Journals contain no tokens or credentials. Copied into the synced folder with its local hash verified; Drive upload acceptance was not separately checked.


## PR258 owner-review correction evidence — October 13, 2026

[PR258](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/258), [review corrections](docs/reports/overbet-correctness.md#owner-review-corrections). Code `e59bdf4202371b754ade2e6e56f3e1569362bbde`, native tree `0aeb9974f32a99b141e9eabe3e641e819320d242`; final local verification of the four owner findings, with 32 Python /71 native tests and 18 Rust checks passing. No campaign or external model retrieval. All 15 native checkpoint/export/resume files, four compressed harness streams and six bench exports match main byte-for-byte. [Build/hashes/model members](docs/reports/overbet-correctness-artifacts/review-identity.json).

Archive `~/Local/Research-Cloud/PR-258-overbet-correctness/review-fixes-M1-20261013.zip`, **3,669,959 bytes**, SHA256 `a9dcee36e2e269b499ce6e037245bf32e859a66db0ba650f2f1365791b59c598`; embedded `ARCHIVE-MANIFEST.json` SHA256 `86e06646cb64052ef42253ae3846535cdaa4736ad0d354cd23ae8ebe60f0210f`, all **55** files locally read back for exact sizes/hashes. Contains build receipt/binary, native controls and exports, normal/full-gzip readbacks, benchmark roots/exports/stderr receipts, final code patch, test logs and corrected setup/compiler-attempt notes. [Archive receipt](docs/reports/overbet-correctness-artifacts/review-archive-receipt.json). Required native model member paths/bytes/SHA256 are listed under `model_members` in the review identity JSON. Own ignored source root `~/Local/overbet-correctness/planning/v2-review-fixes/`; all originals retained.

Destination is the same PR258 folder under confirmed [Research-Cloud parent](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s). Native/cloud archive acceptance and folder/archive IDs remain pending; no remote download or verification is claimed. No synced deletion, offload or open-PR cleanup. Restore to a fresh ignored root with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-258-overbet-correctness/review-fixes-M1-20261013.zip planning/retrieved/pr258-review`; first verify the ZIP SHA256, then each required member against the embedded manifest. This does not schedule upload checks or cleanup.

## PR258 overbet-menu correctness evidence — October 13, 2026

[PR258](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/258), [report](docs/reports/overbet-correctness.md), [79-call/launcher inventory](docs/reports/overbet-correctness-artifacts/inventory.md), [complete identity/model-member receipts](docs/reports/overbet-correctness-artifacts/identity.json). Engineering checks on the M1 only; no campaign, external-service calls, strength claim, tag, publication, deletion or cleanup. Baseline main `9fc168414f5205f7483d0c6d474919afd7f9b777`; primary native/menu code `070207f377901814535ca04f10c39a793667c3cf`; final historical-wrapper correction `17cd74717565cfe99183148f9990a13262448b0c`. Native tree `a56ce73696e81a89e4a0fd2c66b8626f7ff91f35`. Final local verification record; cloud upload acceptance pending.

Own ignored work root `~/Local/overbet-correctness/planning/v2-correctness/`; separate pristine baseline checkout `~/Local/overbet-main-identity/`. Local Research-Cloud destination `~/Local/Research-Cloud/PR-258-overbet-correctness/`. Parent [deepcfr-research-results](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s), ID `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`, was independently read through Drive. Destination-folder and archive IDs are **pending**, not invented: native files are uploading (uploaded=0/uploading=1), zero unresolved conflicts; connected cloud search has no corresponding items yet. No cloud acceptance or remote-byte download/hash verification is claimed. All originals, own open-PR roots and dependencies remain; nothing was deleted or evicted in synced storage.

| Bundle in PR-258-overbet-correctness | Bytes | ZIP SHA256 | Embedded ARCHIVE-MANIFEST.json SHA256 |
|---|---|---|---|
| Primary verification: `overbet-correctness-M1-20261013.zip` | 10,216,477 | `1794a49806138c5f02ae79438dd39451f5a4ac82ae9aa39eb259ab29bb9717e6` | `f51bff0d309fb71399c7bcc2a93d079f6ddaab7e631ac875cb31eadf619392a9` |
| Fixed-gzip identity: `fixed-gzip-identity-M1-20261013.zip` | 35,295 | `71daf47dba42102c389a89b1c2e8fdbc303cf72eaed744f8eb0b85741924a6e9` | `60b3a9beabfb8d66cb7b18a81c341e1b9539a8e4375088bbc4551b4fbfb688e6` |
| CI regression closeout: `ci-regression-closeout-M1-20261013.zip` | 52,420 | `9f719ccc75450df77217487e9f157af1fbd49cb1a798969223573b29d62f582f` | `ed7167a62ca68d749354d07737c1049a2e40562dc8c2b8d627fe6f4439c3c4d9` |

All 91 primary, 27 fixed-gzip and 5 CI-closeout files were read back from their newly created ZIPs against exact size/SHA256 manifests. [Primary receipt](docs/reports/overbet-correctness-artifacts/archive-receipt.json), [fixed-gzip receipt](docs/reports/overbet-correctness-artifacts/fixed-gzip-archive-receipt.json), [CI closeout receipt](docs/reports/overbet-correctness-artifacts/ci-archive-receipt.json). Primary contains main/branch native build receipts and binaries, native HU20/HU100 v1/v2 10k-node checkpoints/current/average files and HU100/v2 20k-node resume, normal-clock direct/pressure traces, all earlier test failures/logs, exact recipes and `research/code-source.tar`. The fixed-gzip supplement contains pristine-main/branch replayed hands/decisions at gzip mtime 1234567890 and `research/reproduce_fixed_gzip.py`; all four complete compressed streams match. The CI supplement preserves both initial failure logs, final source patch and all 33 affected local passing regressions. No failed evidence was replaced.

Required generated models/inputs: every main/branch native member path, byte count and SHA256 is under `native.archive_members` in the linked identity JSON (members `research/main-native/FILE` and `research/final-native/FILE`). The hand fixture is exactly reconstructible from the archived test source and recipes. No external model/table retrieval was needed. To retrieve the primary from the mounted, retained archive into a fresh ignored path:

```sh
python3 -m zipfile -e ~/Local/Research-Cloud/PR-258-overbet-correctness/overbet-correctness-M1-20261013.zip planning/retrieved/pr258-primary
python3 -m zipfile -e ~/Local/Research-Cloud/PR-258-overbet-correctness/fixed-gzip-identity-M1-20261013.zip planning/retrieved/pr258-fixed-gzip
python3 -m zipfile -e ~/Local/Research-Cloud/PR-258-overbet-correctness/ci-regression-closeout-M1-20261013.zip planning/retrieved/pr258-ci
```

Before extracting, verify the ZIP SHA256 above; after extraction, verify the named member's bytes/SHA256 from `ARCHIVE-MANIFEST.json` (also recorded in the identity JSON for native models). Run the archived recipes with `PYTHONPATH=.` from the indexed source revisions. Folder/ZIP cloud locator acceptance can be recorded later; this record neither authorizes cleanup of open-PR evidence nor schedules it.


## Post-merge M1/M4 storage pass — October 13, 2026

Owner-requested cleanup retires **88.890 GB** of existing research copies:
13 uploaded native cache releases and **36 unchanged own #246/#252 evidence paths**.
Separately authorized uploaded personal backup cache releases **19.529 GB** on M1;
public records omit personal filenames. Verified free **M1 65.986 GB /M4 104.323 GB**.

[Safeguards and receipt](docs/artifacts/storage-vacuum-20261013.md),
[every removed path and exact archive/member/hash locator](docs/artifacts/storage-vacuum-20261013-locators.md),
[full private research receipt](https://drive.google.com/file/d/1SDqMIa6b-aBNfGqvG7Wx9iUgUzrA01gM/view?usp=drivesdk) (ID `1SDqMIa6b-aBNfGqvG7Wx9iUgUzrA01gM`, 66,745 bytes,
SHA256 `307e8062e2c182514983ca21ef25816e692b319dc178a2a7830b43d71fd5ec03`; current confirmed Research-Cloud upload).
Current merged/upload/dependency/path/size/modification-history and open-handle
checks precede removal. Existing manifests are trusted without remote downloads
or repeated payload audits. Live Slumbot #248 model/root, source/shared Git,
tables, installed release caches and uncertain/changed/unarchived files remain.
Incomplete #246 prefix remains unchanged online; no original removal relies on
it. No synced deletion, forced offload, unpinning or research/schedule change.
Earlier retained-original snapshots are superseded only for the 36 locator rows.

## PR249 Slumbot client live protocol checks — October 13, 2026

[PR249](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/249) played 32 anonymous live hands against Slumbot's public API to check the client: 12 probe-bot hands and 20 check/call hands through `scripts.play_slumbot`. No model and no strength claim. [Report](docs/reports/slumbot-client.md).

Archive `~/Local/Research-Cloud/PR-249-slumbot-client/slumbot-client-live-20261013.zip`, **17,238 bytes**, SHA256 `ef6c023676ef66b98591b6516bfaecfb285812d67711aa65447bc1a131341454`; embedded `ARCHIVE-MANIFEST.json` SHA256 `e10a9807d4ff5e4753a136f1dd9f61be8f20e9b19d491d655867c499c0ed2ab5`. Members, every one read back against the manifest before copying:
- `research/probe-hands-20261013.jsonl`: the 12 probe hands' responses, without tokens. The same hands are the test fixture `tests/fixtures/slumbot/live-hands-20261013.json`.
- `research/check-call-journal.jsonl`: the 20-hand hash-chained journal, tail `f06fe8008de81edd37c972c1d0f7ca7ae9dc1c04d05c7f9dd8c37800f3df49e0`.
- `research/check-call-summary.json`: that run's summary.

Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-249-slumbot-client/slumbot-client-live-20261013.zip results/retrieved/pr249`, check the manifest, then `python -c "from pathlib import Path; from src.arena.external.journal import verify_journal; print(verify_journal(Path('results/retrieved/pr249/research/check-call-journal.jsonl')))"`. Copied into the synced folder with its local hash verified; Drive upload acceptance was not separately checked. No local originals besides scratch copies; nothing was deleted from synced folders.


## PR254 — HU100 K50 2B versus released v0.5.2 (October 13)

[PR254](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/254), M4-only evidence. Scientific source `23af700ba79b62693cef1f5cf09d8693a1ec064e`; fresh roots `20261013101101/02/03`; canonical SHA256 `78e71e60720132edebff831abe3d78938411d06c9742ca755eb431549f35ff2a`, [posted/read back before final hands](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/254#issuecomment-6140708969). Fixed 262,144 direct blocks and 4,096 shared scripted blocks/opponent across K50 off, v0.5.2 on512/128 and off. All **770,048 final harness hands** independently replayed and exactly reproduced before readout. [Report](docs/reports/hu100-k50-2b-vs-v052.md), [compact evidence](docs/reports/hu100-k50-vs-v052-artifacts/summary.json).

Direct +23.31 [20.12,26.50] BB/100 meets the direct-only candidate rule. K50 without translation fails the scripted pot-pressure safeguard versus released translation-on v0.5.2 (−85.00 [−121.88,−48.12]); off-control −9.25 [−41.01,22.51] is inconclusive. The owner decides; no release/default/tag/new training. No scientific failure, failed-hand rerun or extension. A false trailing-newline posting check was resolved by exact complete-body verification before final hands, preserving original plan/source/counts; its failure/readback/receipt remain retained.

**Existing input archives are references, not new payloads.** K50 original was absent, so selected member `averages/2000000000.average.gz` was restored read-only into ignored `results/hu100-k50-vs-v052/models/` from [#246’s average-only ZIP](https://drive.google.com/file/d/14qFPvcNiJYorBapxb7QW9bxOyn1mxbIn/view), 3,488,716,045 bytes, whole SHA256 `278e2b004cd883f47a6742415c29c12a4712b51380ab79745ba245908babd82c`. Embedded `ARCHIVE-MANIFEST.json` SHA256 `7840c4f40015bfb018b7febd1f1f04762c587794be3f7390dfbda8b8c46bf915`; selected average **2,004,530,099 bytes**, SHA256 `dbc6772a1f3a2b5d39dea7b01af163d508211cc5c593a2b8e6fba2ceaab828d8`. Whole/manifest/member hashes matched before use; [exact PR246 model restoration index](docs/reports/hu100-k50-2b-artifacts/model-index.json).

Manual restore to a fresh ignored nonsynced destination: download that observed Drive URL as `AVERAGES.zip`; `shasum -a 256 AVERAGES.zip` must match the whole hash; `python -m zipfile -e AVERAGES.zip RESTORE_ROOT`; `shasum -a 256 RESTORE_ROOT/averages/2000000000.average.gz` must match the member hash. Do not overwrite active inputs.

K50 tables reference [PR163 archive ID `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`](https://drive.google.com/file/d/1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T/view), whole SHA256 `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`. Members `hu20-equity-buckets-20261005/{flop,turn,river}-k50.bin` restore with `tar -xzf TABLE_ARCHIVE.tar.gz -C NEW_IGNORED_TABLES_DIR --strip-components 1` followed by the three named members. Verify flop **12,867,944 bytes /`084e243ded9fe93ad03cd59601f22f16c3210592f51e1e3646a60983b572c111`**, turn **139,600,524 /`c0bc6a8aa0535553118109d18a32d3b4dc6880e937c263cdc87472b1ae9f168f`**, river **1,231,562,564 /`70c1cb5ecf4cd292e4c89dc2200f7c8381100be3b0288ceeb0a12a3e83977629`**. Archive/member hashes verified before this restoration/use; [native key report](docs/reports/native-equity-bucket-keys.md).

Control: fresh `gh release download v0.5.2 --repo dberweger2017/deepcfr-texas-no-limit-holdem-6-players --dir NEW_IGNORED_RELEASE_DIR`; `python NEW_IGNORED_RELEASE_DIR/verify_hu100_bundle.py NEW_IGNORED_RELEASE_DIR --expect-source 3a3bc4218bab96637d6a27a69b73383ee8bb196c --require-publication`. [Published model download](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/releases/download/v0.5.2/O4B-HU100-opponent-sampled-average-seed-2026100601.jsonl.gz): **2,121,415,396 bytes**, SHA256 `0ed7f9512996bb3e9535a7258a5d0e4bc8c00f22734d511c642c0e5b95cbd3c0`. Bundled verifier and model hash passed before use. Input owners163/226/240/246 were currently merged before restoration/copying. [Complete input receipt](docs/reports/hu100-k50-vs-v052-artifacts/inputs.json).

**Final evidence archive accepted:** [hu100-k50-vs-v052-M4-20261013.zip](https://drive.google.com/file/d/1uf4oknvw5Vr7fuTAEVYGgLr7CLS_n-d8/view), ID `1uf4oknvw5Vr7fuTAEVYGgLr7CLS_n-d8`, in [PR254 folder](https://drive.google.com/drive/folders/1i0Zxl7vw8eGr7BO0RX-a1WnoKy8qnTS-), ID `1i0Zxl7vw8eGr7BO0RX-a1WnoKy8qnTS-`, Research-Cloud parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. Native path `~/Local/Research-Cloud/PR-254-hu100-k50-vs-v052/hu100-k50-vs-v052-M4-20261013.zip`; **2,115,058,522 bytes /575 members**, whole SHA256 `6399a48d0f799d71b9f498e85d2522f53b2384763e193428826bc353823274d3`. Embedded `ARCHIVE-MANIFEST.json` SHA256 `76d0942e568d1c5b0911e53fcfdaa96f8b705adf51a52ae9e094e99641e94e06`; every local member size/SHA256 read back successfully. The ZIP retains plans, traces, independent replays/reproduction, receipts, guard readings, source/provenance, both independent reviews and the administrative posting failure. Models/tables/release payloads are excluded and referenced above.

[Local integrity receipt](docs/reports/hu100-k50-vs-v052-artifacts/archive-receipt.json), [current native receipt](docs/reports/hu100-k50-vs-v052-artifacts/native-upload-current.json), and [independent Drive metadata acceptance](docs/reports/hu100-k50-vs-v052-artifacts/cloud-upload-acceptance.json) are separate claims. Current native uploaded1/uploading0/unresolved-conflicts0 and independent cloud ID/name/size/direct parent both accept the archive. The earlier locally-verified receipt's upload-false field is a historical sealing snapshot, superseded by these dated acceptance receipts. **Remote archive bytes were not downloaded or verified.** Post-seal archive guard/upload receipts and the final readable report are compact Git records; the ZIP remains immutable.

Restoration: download the observed Drive file into fresh ignored nonsynced storage as `EVIDENCE.zip`; `shasum -a 256 EVIDENCE.zip` must match the whole hash above; `python -m zipfile -e EVIDENCE.zip NEW_IGNORED_RESTORE_ROOT`; verify `NEW_IGNORED_RESTORE_ROOT/ARCHIVE-MANIFEST.json` against the manifest hash above, then verify each named member's bytes/SHA256 against that manifest before use. Plans/traces/replays/receipts use the `research/` member prefix; source/report snapshots use the manifest's exact paths. Required large inputs restore separately from the existing indexed archives/release as described above. No model was re-archived.

All working originals, models, tables, closed archive-guard logs and other PR roots remain retained. No deletion, synced-folder eviction or unattended cleanup.


## PR248 HU200 200M pipeline model — verified and uploaded, October 13

[PR248](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/248), [report](docs/reports/hu200-200m-model.md), [model/dependency index](docs/reports/hu200-200m-model-artifacts/model-index.json). Final research-only record. M1 worktree `~/Local/hu200-200m-model-20261013/`, ignored root `results/hu200-200m-20261013/`. Source main `d5c113f76efa0b4c63dc5956b278a4acbe53f718`, execution start `16d762a569933abf0411dba787e2e3a2b26004a7`, native tree `25aafbce93956aa54cf885c7275cbe73581810e0`; archive source snapshot `0850baa7`. Fresh seed **2026101301**, HU200 200 BB, opponent-sampled average, linear weighting, one root per seat, v1 cards and existing menu. **200,001,087 nodes /111,844 iterations /31,582,921 entries**. A 200M-node model is far below any release budget and exists to exercise the pipeline. No Slumbot requests, external matches, strength claim, adoption or release.

20M full/resumed compressed bytes agree; all 200M checkpoint/current/average rows audit. Compact load and all 64 internal hands replay/reproduce; independent native replay verifies 452 decisions with zero mismatched hands. Mean traverser visits/key **1.2576**, zero visits **50.7704%**; [#216 comparison and actual timers/RSS](docs/reports/hu200-200m-model.md#recovery-and-measured-training). Science closes in **35.88 minutes**; initial disk refusal/setup probe preserved, no failed scientific stage or retry.

[Folder](https://drive.google.com/drive/folders/13IqBjF7qfu7zpIUkSPAM_qVvYlBZVcOq), ID **13IqBjF7qfu7zpIUkSPAM_qVvYlBZVcOq**, Research-Cloud parent **188bEt6i0RHqegCCdvpf3wPzUiRw78N2s**, native path `~/Local/Research-Cloud/PR-248-hu200-200m-model/`.

| Archive / Drive ID | Bytes | Whole SHA256 | Verified payload members |
|---|---:|---|---:|
| [Full evidence](https://drive.google.com/file/d/1z0vFrM0ChRs1TIErlnxip467IIWaUfqM/view?usp=drivesdk), `1z0vFrM0ChRs1TIErlnxip467IIWaUfqM`, `HU200-200M-M1-evidence-20261013.zip` | 4,132,696,783 | `f3f169bd93e67d6b72d195747bff5989789ebd4a0eaafdaf4984af0481aef794` | 73 |
| [Average only](https://drive.google.com/file/d/1jIH2tfKsjTcYTv_YyCQb9qarIRXREDyc/view?usp=drivesdk), `1jIH2tfKsjTcYTv_YyCQb9qarIRXREDyc`, `HU200-200M-average-only-20261013.zip` | 800,092,256 | `6930374dc65ac59f7167c62e5501275926732cec257d19a04bcebf8af3cc72d2` | 1 |

Embedded `ARCHIVE-MANIFEST.json` SHA256 **6da6a8b48e65f838d5cdcdeb61e1f556d4a89a843f3dae8dd013a31469a0ab12**. All local member sizes/SHA256s agree. Current native **uploaded /not uploading /not paused /stable size+mtime /no upload error /zero conflicts**, plus independent cloud **ID/name/size/parent** confirmation, accept both ZIPs. [Native receipt](docs/reports/hu200-200m-model-artifacts/native-upload-acceptance.json), [cloud receipt](docs/reports/hu200-200m-model-artifacts/cloud-confirmation.json), [local readback receipt](docs/reports/hu200-200m-model-artifacts/archive-receipt.json). **No remote archive bytes were downloaded or verified.** Local integrity and remote upload acceptance remain distinct claims; upload delay did not trigger further science.

The [model index](docs/reports/hu200-200m-model-artifacts/model-index.json) gives every required model/recovery/runtime/source member path, bytes, SHA256, archive Drive URL/ID and safe retrieval command. The small ZIP's only member is `HU200-200000000.gz.average.gz`, **800,092,100 bytes**, SHA256 **b7c15eb642f2edec82df04983b28a8f80b8c3db310f3d6ea53e21aab6d120402**. Retained local average: `~/Local/hu200-200m-model-20261013/results/hu200-200m-20261013/HU200-200000000.gz.average.gz`. Require hash verification before reuse; load with `AveragePolicy(..., expected_schema=HU200_SCHEMA, sorted_rows=True)`.

Example average-only retrieval through the existing native Drive shortcut, in the supported Python environment (or download the observed Drive URL to a fresh ignored archive path and change the archive variable):

```sh
python - <<'PY'
from pathlib import Path
from zipfile import ZipFile
import hashlib, shutil
archive=Path.home()/"Local/Research-Cloud/PR-248-hu200-200m-model/HU200-200M-average-only-20261013.zip"
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024**2),b''):h.update(block)
    return h.hexdigest()
assert archive.stat().st_size==800092256 and sha(archive)=="6930374dc65ac59f7167c62e5501275926732cec257d19a04bcebf8af3cc72d2"
destination=Path("results/retrieved/pr248-200m-average-NEW")
destination.mkdir(parents=True,exist_ok=False)
target=destination/"HU200-200000000.gz.average.gz"
with ZipFile(archive) as z, z.open("HU200-200000000.gz.average.gz") as source, target.open('xb') as output:
    shutil.copyfileobj(source,output,1024**2)
assert target.stat().st_size==800092100 and sha(target)=="b7c15eb642f2edec82df04983b28a8f80b8c3db310f3d6ea53e21aab6d120402"
print(target.resolve())
PY
```

All own originals remain, including the active average. No source deletion, synced deletion/eviction, other-PR cleanup, M4 access, binary Git addition or unattended work. The full manifest records original paths, sizes, SHA256s and mtime identities for later authorized cleanup. Local source/provenance and accepted restoration archives remain dependencies; no automatic retraining or live run follows retrieval.

## PR246 — HU100 K50 at equal 1B and 2B training (October 12–13)

## PR250 first HU200 K50 model — October 13, 2026

[PR250](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/250), source native base `30c4a9dcd2da8e936e23d278cd912c4bac276b3b`, archive snapshot `1fbc71fe5e07ab406bca22cfb6f0db79fad757db`. **Verified entry-cap terminal**, seed2026101302, 752,593,175 nodes /493,496 iterations /85,373,907 entries; 500M also recoverable. 1B/1.5B/2B/2.5B/3B unreached. Every current/average row audited; no matches or release. [Report](docs/reports/hu200-k50-first.md), [model/restoration index](docs/reports/hu200-k50-first-artifacts/model-index.json), [final guards](docs/reports/hu200-k50-first-artifacts/resource-summary-final.json).

Actual [Drive folder](https://drive.google.com/drive/folders/1XU7Ac4LWDD0mzFwibLz2JMed65d52Dvw), native `~/Local/Research-Cloud/PR-250-hu200-k50-first/`, Research-Cloud parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`.

- [Full ZIP](https://drive.google.com/file/d/1Lrsw5tYJ6lQExmBJpZEQ6xILqOcsVvKW/view?usp=drivesdk), `hu200-k50-first-full-M4-20261013.zip`, **11,207,049,594 bytes /62 members**, SHA256 `3cc16676c4c61b896560f463f01617427fa452502ff0a771dfe7985a1e9f2a69`; embedded `ARCHIVE-MANIFEST.json` SHA256 `9b2f2e6873b0c98127d740da2e8d2c10eb3582ba8f3e83048105b3d7799653dc`.
- [Terminal-average-only ZIP](https://drive.google.com/file/d/1DMz8kmY4DIQfO-NSIdEiOu9k-tl1hzrB/view?usp=drivesdk), `hu200-k50-first-averages-M4-20261013.zip`, **2,221,371,477 bytes /1 model member**, SHA256 `4e6fc9f34b93f8a4e08628e31ba72ebe0b13f08605c02adc62d6354127c33165`; embedded `ARCHIVE-MANIFEST.json` SHA256 `78b893820f2fcfb18af69e3da99ee68798d373ac90a543dc8c9205edb27e10db`. No1B average exists. Terminal member `research/training/1000000000.average.gz`, **2,221,370,011 bytes**, SHA256 `60bd37c979e018f11f136370f468cc41b8e1435550531707e89d45f28709ec7c`; the target-named1B filename holds the 752.6M cap terminal.

Complete local member size/SHA256 readback and whole hashes pass. Current native uploaded1/uploading0/conflicts0 and independent Drive ID/name/size/direct-parent-folder membership both accept each archive. [Native snapshots](docs/reports/hu200-k50-first-artifacts/native-status-003.json), [cloud listing](docs/reports/hu200-k50-first-artifacts/cloud-acceptance.json). **Remote archive bytes were not downloaded or reverified.** Earlier pending snapshots are retained; final acceptance supersedes them.

Manual restoration: download the selected pinned ID as `ARCHIVE.zip` into fresh ignored nonsynced storage, `shasum -a 256 ARCHIVE.zip` against the whole hash above, verify `ARCHIVE-MANIFEST.json`, then `python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract(sys.argv[2],sys.argv[3])' ARCHIVE.zip research/training/1000000000.average.gz RESTORE_ROOT`; require the member size/SHA256 above. The model index binds 500M/terminal checkpoint/current/average locators and retrieval commands. Native executable is `research/bin/hu20-trainer`; source is recovered by Git at the indexed revision. PR163 tables restore from indexed archive `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`, member prefix `hu20-equity-buckets-20261005/`, whole SHA256 `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`, with all three full table hashes in the input/model index. Original retrieval receipt's folder-valued archive_id is explicitly corrected there.

All setup observations, byte-identical gate runs, source/build/binary, telemetry and guard readings are preserved. No scientific failure/retry/guard breach. At this record all originals remain; any later cleanup requires current merged-owner/upload/dependency/stat acceptance and its own receipt. PR246 root/uploads are untouched.

K50 at 2B versus v1 at 2B is **+31.14 [+27.79, +34.50] BB/100**, a nominal paired 95% interval. Recommend K50 for HU200; the owner decides.

[Report](docs/reports/hu100-k50-2b.md), [model/restoration index](docs/reports/hu100-k50-2b-artifacts/model-index.json), [canonical freeze](docs/reports/hu100-k50-2b-artifacts/canonical-plan.json). Final source `36dbe21ed36b2c3196f93c4b170446e97009d88b`; verified final research-only record. Native/cloud upload acceptance is separate from local member readback. No remote archive download; originals remain.

- [full: hu100-k50-2b-completed-M4-20261012.zip](https://drive.google.com/file/d/1TR5HaryZUk8dpH1Jq6RPzctPxv2ILPmg/view?usp=drivesdk), ID `1TR5HaryZUk8dpH1Jq6RPzctPxv2ILPmg`, [parent folder](https://drive.google.com/drive/folders/1yk7cz-WqjB2DEnIpaCIievrxbe5uiXGL) ID `1yk7cz-WqjB2DEnIpaCIievrxbe5uiXGL`, **13,402,862,469 bytes**, whole SHA256 `42d3106440c57b2061e7e4ff85de65af68e52e1ce7960514ecf0b3151914ccb4`, manifest `ARCHIVE-MANIFEST.json` SHA256 `e95f19d2dbea47498a5a3b2c8aa2760a45a49b2d9c92773610989912c27b3816`; all 204 local member sizes/hashes passed.
- [averages: hu100-k50-2b-averages-M4-20261012.zip](https://drive.google.com/file/d/14qFPvcNiJYorBapxb7QW9bxOyn1mxbIn/view?usp=drivesdk), ID `14qFPvcNiJYorBapxb7QW9bxOyn1mxbIn`, [parent folder](https://drive.google.com/drive/folders/1yk7cz-WqjB2DEnIpaCIievrxbe5uiXGL) ID `1yk7cz-WqjB2DEnIpaCIievrxbe5uiXGL`, **3,488,716,045 bytes**, whole SHA256 `278e2b004cd883f47a6742415c29c12a4712b51380ab79745ba245908babd82c`, manifest `ARCHIVE-MANIFEST.json` SHA256 `7840c4f40015bfb018b7febd1f1f04762c587794be3f7390dfbda8b8c46bf915`; all 2 local member sizes/hashes passed.

Checkpoints/current/average exports restore from the full archive’s `research/training/` members; exact sizes/SHA256s and executable commands are in the linked model index. Verify whole archive SHA256, extract only the named member into a fresh ignored nonsynced directory, and verify member SHA256 before use. Small ZIP averages are `averages/1000000000.average.gz` and `averages/2000000000.average.gz`. Controls remain pinned release downloads; tables remain the indexed #163 archive. Source/build/recovery, guards, traces, audits, setup/credential failures and retrieval provenance are preserved. No cleanup or other-PR dependency changes. Original incomplete ZIP prefix remains retained separately, with no accepted-model claim. This accepted record supersedes the earlier pending-storage handoff below; its model paths remain protected.

## PR246 — HU100 K50 1B/2B guarded partial (October 12)

Historical stop record, superseded by the accepted owner-authorized final continuation above. The original failures and prefix remain preserved.

Both K50 training targets and every-row export audits completed. **No final strength comparison ran.** The cost-only pilot stopped on warning memory pressure; preservation then stopped on fixed-baseline swap growth. The HU100 abstraction question remains unanswered.

[Report](docs/reports/hu100-k50-2b.md), [model index](docs/reports/hu100-k50-2b-artifacts/model-index.json), [pending storage](docs/reports/hu100-k50-2b-artifacts/pending-storage.json). Training source `be2692c311eaedc8670d9e12e6e424f73d2d3b60`; pilot source `1db150f106f4bb80aefec824456fd0d72316bd81`. M4 released; no further research/packaging worker scheduled.

- [Incomplete uploaded ZIP prefix](https://drive.google.com/file/d/1M4GB44ButQ4sFQ18bisG8NexnqHQXZjk/view?usp=drivesdk), ID `1M4GB44ButQ4sFQ18bisG8NexnqHQXZjk`, **2,075,422,594 bytes**, local path `~/Local/Research-Cloud/PR-246-hu100-k50-2b/hu100-k50-2b-M4-20261012.zip`. [Folder](https://drive.google.com/drive/folders/1yk7cz-WqjB2DEnIpaCIievrxbe5uiXGL), ID `1yk7cz-WqjB2DEnIpaCIievrxbe5uiXGL`, Research-Cloud parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. Native and independent cloud metadata confirm only this prefix. No completed member manifest/whole SHA256/member readback: **not an accepted or usable model archive**. Separate averages ZIP not created.
- Six completed originals remain protected on M4 in `/Users/dberweger/Local/hu100-k50-2b-20261012/results/hu100-k50-2b/training/`. Model index records each exact path, kind, byte count, audited full SHA256, actual nodes/iterations/entries, modification metadata and conditional owner-authorized direct-copy/hash commands. No accepted archive member/retrieval locator exists yet. Retain all originals, inputs, guards and partials; no cleanup is permitted.
- Controls remain pinned v0.5.0/v0.5.1 release downloads with their own `--require-publication` verifiers and exact expected sources. #163 tables remain in the existing indexed archive `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`, whole SHA256 `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`; exact table members/pins/restoration commands remain in #235’s external-dependency record and `docs/reports/k50-evaluation-support-artifacts/restoration.json`.

No remote archive bytes downloaded or re-audited. Complete native audits are separate from incomplete archival. Pilot warning-pressure and archive swap-growth failures are preserved; no final sample freeze, no final hands, no strength classification, no release/adoption/default or HU200 training. Archival awaits an owner-coordinated admissible window; no unattended work.

## PR242 HU20 K50 5B-to-10B continuation — verified, accepted evidence, October 12

[PR242](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/242), [report](docs/reports/hu20-k50-10b.md), branch `feature/hu20-k50-10b`, task-owned non-synced M4 root `~/Local/hu20-k50-10b-20261012/results/hu20-k50-10b/`. Native base `045c793a4abd2e371d4d77de663fd3dd2f00316b`, exact tree `06f98b959e7b56068918bb0cc7b9c162511c7686`; unchanged source. Three exact 5B lineages reach 10B concurrently in 52.64 minutes; every current/average row audits. All 49,152 descriptive hands independently replay. **10B versus own 5B +0.22 [−3.98, +4.42] BB/100**, nominal paired 95% conditional on fixed policies: further improvement is inconclusive, not a plateau or release decision. No extension, failed-hand rerun, release confirmation, adoption or model selection. Scientific Python source is pinned to main `600bd34cca328cd19b65f5fb14141fdcb397e966`; task control sources are member-hashed in the full ZIP. Merge and cleanup follow reviewed final-head checks.

The owner explicitly authorized the exact archived executable after the new-root build mismatch caused the required stop. [Restoration receipt](docs/reports/hu20-k50-10b-artifacts/restoration.json) records the accepted #238 [ZIP](https://drive.google.com/file/d/1FdnBZP2pRu-JB0JtHgtTuijNlXhxNmh-/view), **4,697,444,347 bytes**, SHA256 `2b7e5f8bf41ebdd8f8a9f8dcd5ed0d1d174e865ab62c49962bea4089a6241f27`, embedded `ARCHIVE-MANIFEST.json` SHA256 `528f23792f27488882a37f76ff6f2ac453af2dcf69fafead3ae6b41b406b3fc0`. Its executable member `research/bin/hu20-trainer`, **1,349,488 bytes**, SHA256 `aa7d3a5ef197f113c82a3e861abdc3081af9f5262f96f991e093d6d5a7a0add6`, restores to the own ignored `inputs/bin/hu20-trainer` after whole/archive/member verification and chmod. Failed-build evidence remains preserved.

Required 5B checkpoints and averages restore from the same accepted ZIP, using only the six named K50 members in [#238's exact model index](docs/reports/hu20-k50-5b-first-pass-artifacts/model-index.json). All bytes and SHA256s reverify; hashes/schema/iterations/key counts and original telemetry agree. [Table receipt](docs/reports/hu20-k50-10b-artifacts/tables-restoration.json) records the whole-hash-verified #163 archive and every table member; see its existing indexed Drive ID `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`. No payload is copied from another open PR root or committed to Git.

Manual executable retrieval into a fresh ignored directory, after verifying the whole ZIP hash:

```sh
unzip -p ARCHIVE.zip ARCHIVE-MANIFEST.json > NEW_IGNORED_DIR/ARCHIVE-MANIFEST.json
shasum -a 256 NEW_IGNORED_DIR/ARCHIVE-MANIFEST.json
unzip -p ARCHIVE.zip research/bin/hu20-trainer > NEW_IGNORED_DIR/hu20-trainer
shasum -a 256 NEW_IGNORED_DIR/hu20-trainer
# Verify 1,349,488 bytes and the exact manifest/member hashes above before chmod/use.
chmod 755 NEW_IGNORED_DIR/hu20-trainer
```

The [20M fresh/resumed byte identity and three native 5B load checks](docs/reports/hu20-k50-10b-artifacts/gates-complete.json) pass; no load-only iterations/saves occurred. [Fixed budget](docs/reports/hu20-k50-10b-artifacts/budget.json) ends 21:17:03 Madrid /19:17:03 UTC. [Root reservation](docs/reports/hu20-k50-10b-artifacts/root-reservation.json) reserves 20261012081101 before outcomes for exactly 8,192 descriptive duplicate blocks per seed, seats rotated. M4 compute was explicitly released **19:20 Madrid /17:20 UTC**, October 12. The original total-finish estimate was **19:50 Madrid /17:50 UTC**; #242 merged at 19:41:06 Madrid /17:41:06 UTC and its own-original cleanup is complete, as recorded below. Final housekeeping PR checks and merge close the task. No scientific work remains. The verified 10B model index and accepted full/three-average-only archives follow.

**Accepted archive folder:** [PR-242-hu20-k50-10b](https://drive.google.com/drive/folders/1vrNcioy93qEB54uVrdsk7lMEqIibnLTw), ID `1vrNcioy93qEB54uVrdsk7lMEqIibnLTw`, Research-Cloud parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`, native `~/Local/Research-Cloud/PR-242-hu20-k50-10b/`.

**[Full checkpoint/export/audit/trace ZIP](https://drive.google.com/file/d/1ujJsK7kwCGtGFDckBZHAzoZ_FJdpTTIe/view?usp=drivesdk)**, ID `1ujJsK7kwCGtGFDckBZHAzoZ_FJdpTTIe`: `hu20-k50-10b-M4-20261012.zip`, **3,483,316,284 bytes /143 payload members**, whole SHA256 `b585f5310405ab4a3772e1cd760827c20e35cbba5f4726a95000f185b9885472`, embedded `ARCHIVE-MANIFEST.json` SHA256 `57624c79975fb4bd3cc70579a4de750936ed6cea708baa9db073dca50a3ebcd6`; every member size/hash reads back locally.

**[Separate three-average-only ZIP](https://drive.google.com/file/d/1m6u4L0rmmnKf166LsbW6HFoxI_Qc_Unb/view?usp=drivesdk)**, ID `1m6u4L0rmmnKf166LsbW6HFoxI_Qc_Unb`: `hu20-k50-10b-averages-M4-20261012.zip`, **1,000,556,370 bytes /3 payload members**, whole SHA256 `0a31114ba0e295e517b48314501a87ddb11c23bc73a05c5a478a1658390bff01`, embedded `ARCHIVE-MANIFEST.json` SHA256 `374f09c3d311f9ea842c79b443dd9912fe6ffbfd0a690790cabfd9f180719bf7`; every member size/hash reads back locally.

**[Corrected metadata closeout ZIP](https://drive.google.com/file/d/1WiNxxxlKklwmA_xp6PPjxfI4baioJ-x9/view?usp=drivesdk)**, ID `1WiNxxxlKklwmA_xp6PPjxfI4baioJ-x9`: **133,054 bytes /20 members**, SHA256 `f110f29e34b1d8434957491d3defb46781805ce51ad7d97b44585f8171636efb`, manifest SHA256 `34d5a7e3ae24696885a3c339b7182d3e70861f035f60d7dcdc276ed7f7d7edec`. Initial sidecar inventory failure, failed ZIP and latch remain preserved; normalized-path repair is metadata-only, with no scientific rerun or reset. Failed `hu20-k50-10b-closeout-M4-20261012.zip` remains in the same synced folder and is not an accepted evidence archive.

Separate [native/independent main-average acceptance](docs/reports/hu20-k50-10b-artifacts/archive-acceptance.json) and [corrected closeout acceptance](docs/reports/hu20-k50-10b-artifacts/closeout-archive-acceptance.json) confirm actual IDs/names/sizes/parents and uploaded/no-pending/no-conflicts/not-paused/not-excluded/not-trashed state. **Remote bytes were not downloaded or verified.** Local content integrity and cloud upload acceptance remain distinct. Original indexed inputs are dependencies, not duplicated payloads; [input provenance](docs/reports/hu20-k50-10b-artifacts/indexed-input-dependencies.json) includes the restored #185/#182 v1 10B checkpoints and full member/archive pins.

**Nine 10B model members:** [exact index with bytes, SHA256, parent-5B checkpoint, actual nodes/iteration and per-model retrieval command](docs/reports/hu20-k50-10b-artifacts/model-index.json). Averages use the 1.001-GB ZIP; checkpoints/current policies use the full ZIP.

| Seed | Kind | Archive member | Bytes | SHA256 |
| --- | --- | --- | ---: | --- |
| 2026100601 | checkpoint | `research/training/K50-2026100601-10000000000.json.gz` | 506,904,575 | `f07b0c7a4f827dfbb27d2d82cb4b65c160cb767d7ba029da37d69211af60ba54` |
| 2026100601 | current | `research/policies/k50-2026100601-10b.current.json.gz` | 236,118,962 | `5f12a663655632023d40b94785e9ce5e4c65cad2186a72172f977f448ad6877c` |
| 2026100601 | average | `research/policies/k50-2026100601-10b.average.jsonl.gz` | 331,877,769 | `462a2bfaac9a87f1a9a5eae772e756146de1d2d4661735b2649d24ecd3cba340` |
| 2026100602 | checkpoint | `research/training/K50-2026100602-10000000000.json.gz` | 511,801,980 | `f1338496e1df5c1d8c5404f8c006c80175c8bee2bf8f76c87def086259926006` |
| 2026100602 | current | `research/policies/k50-2026100602-10b.current.json.gz` | 238,695,972 | `1422a4772cb6d339db0bf3ac164b88b90c83e83ade6f6ae485df1e25153bae29` |
| 2026100602 | average | `research/policies/k50-2026100602-10b.average.jsonl.gz` | 335,115,559 | `a6910c43332627ca0702817178f0dad92ec49a520fc3825163bda2268aa789b5` |
| 2026100603 | checkpoint | `research/training/K50-2026100603-10000000000.json.gz` | 509,311,840 | `fc6958b88fcc6aa4b64d0187edd1a1e630e64aed96e0f6837ce11b4ec8391f14` |
| 2026100603 | current | `research/policies/k50-2026100603-10b.current.json.gz` | 237,605,937 | `09c490150edc94742788ca4f98151dff0da3984d1ef173fdaffa0e6d65c53e46` |
| 2026100603 | average | `research/policies/k50-2026100603-10b.average.jsonl.gz` | 333,559,395 | `04cf08faad2bbe14c9dab150d7a63d15a1bef5eead98cb574b0acdd9ff782758` |

**Example future average retrieval:** download the indexed average-only ZIP to a fresh ignored `ARCHIVE.zip`; verify whole SHA256 `0a31114ba0e295e517b48314501a87ddb11c23bc73a05c5a478a1658390bff01`.

```sh
unzip -p ARCHIVE.zip ARCHIVE-MANIFEST.json > NEW_IGNORED_DIR/ARCHIVE-MANIFEST.json
shasum -a 256 NEW_IGNORED_DIR/ARCHIVE-MANIFEST.json
unzip -p ARCHIVE.zip research/policies/k50-2026100601-10b.average.jsonl.gz > NEW_IGNORED_DIR/k50-2026100601-10b.average.jsonl.gz
shasum -a 256 NEW_IGNORED_DIR/k50-2026100601-10b.average.jsonl.gz
```

Verify manifest SHA256 `374f09c3d311f9ea842c79b443dd9912fe6ffbfd0a690790cabfd9f180719bf7`, and the named member’s bytes/SHA256 from the table before use. Restore pinned #163 tables through the indexed dependency receipt; never overwrite an active input. Post-merge cleanup trusts current confirmed uploads and existing manifests/provenance without downloading archives or repeating member audits; exact own path/size/mtime and dependencies remain mandatory. No synced deletion/offload.

**Post-merge cleanup completed:** #242 merge `64e076cf7d431c8f3ab75b4202dc8e89dfc911dd`, October12 17:41:06UTC. **29 unchanged own files /8,217,050,986bytes** removed, **8.288GB measured gain /100.550GB free**. [Every removed path, member/hash and restoration archive](docs/reports/hu20-k50-10b-artifacts/cleanup-completed-receipt.json); [initial no-deletion hold](docs/reports/hu20-k50-10b-artifacts/cleanup-receipt.json). The sole denied owned handle query is a verified Apple ContextStoreAgent, narrowly excluded by exact executable/command/cwd/PID/creation identity; no research dependencies or uncertain owned metadata remained. Fresh native/input/cloud acceptance and dependency/path/size/mtime checks preceded removal. Existing confirmed archives/manifests are trusted without remote downloads or repeated payload/member audits. Synced files, other agents’ dependencies, source/environment, shared Git, guards/budget/failure history, compact or changed/unarchived files remain protected.

**[Accepted cleanup receipts](https://drive.google.com/file/d/1S110ykCT546ld7wmA16iZw3PKdpluYOj/view?usp=drivesdk)**, ID `1S110ykCT546ld7wmA16iZw3PKdpluYOj`, same PR242 folder: `hu20-k50-10b-cleanup-receipts-M4-20261012.zip`, **117,934bytes /10members**, SHA256 `b71f8ba3ab546d401e816ac1412f00b05a271971f09c531f8c8660f9a1afd66f`, `ARCHIVE-MANIFEST.json` SHA256 `9d652b5cec0b2c27daad5e9d743bed20a0f8df97505b11f0c2af79d8d8be623a`. [Native/independent acceptance](docs/reports/hu20-k50-10b-artifacts/cleanup-archive-acceptance.json), every member reads back; remote bytes not downloaded. Contains exact deletion/restoration records, system-daemon hold/resolution, fresh acceptance/owner/dependency records and cleanup controls. Nothing is deleted in synced folders or force-offloaded; no unattended follow-on.

## Extended M1/M4 cleanup — October 12, 2026

Owner requested maximum eligible reclamation without a fixed target. **109.818 GB of existing allocated copies retired**: 192 unchanged accepted research paths, 819 supported uploaded/unpinned cache releases and one idle committed worktree. Verified **M1 95.980 GB /M4 102.388 GB free**. Active #242/#243, #238 inputs/binary/archive, #163 tables, current release caches, canonical #207 originals, current source/build/Git, uncertain/changed/unarchived files and personal data remain protected.

[Receipt/safeguards and worktree restoration](docs/artifacts/storage-vacuum-20261012-max.md), [all 192 removed paths and exact archive/member/hash locators](docs/artifacts/storage-vacuum-20261012-max-locators.md), [full private receipt](https://drive.google.com/file/d/1iDEI_hToPPf-D9xOXvX_PbijpmWD20F4/view?usp=drivesdk) (5,735,125 bytes, SHA256 `5a884ece439f6da732debfc6cbaa5c72754b61e927746c6be63710844f46b956`; confirmed Research-Cloud upload). Current merged/upload/dependency/path/size/modification-history checks and all hard links were reviewed; existing manifests/provenance were used without remote downloads or repeated payload audits. Earlier originals-retained statements are superseded only for the listed paths. No synced deletion, force offload, unpinning, app shutdown, scientific retry or schedule change.

**Newly accepted preservation of #236's existing calibration ZIP:** [hu100-4b-seed-replication-calibration-initial-20261011.zip](https://drive.google.com/file/d/1UwytNKE5M0GxAPJyicpSE81nX3yD7Ozu/view?usp=drivesdk), DriveID `1UwytNKE5M0GxAPJyicpSE81nX3yD7Ozu`, **14,318,147,951 bytes**, whole SHA256 `2f0be37f6583c8ab11ece4a910d3ad421f5fc247d94ebe0377433f6045f6324e`, existing embedded-manifest SHA256 `149d31b89e4e137527aff3e89d61ac3acaeca9f44a21fc15eef6a2f98c172738`  /542 previously locally verified members. Existing #236 folder `1OUNJcDqZLFRXsffKrtjDfliumj_DmdaI`, Research-Cloud parent 188bEt6i0RHqegCCdvpf3wPzUiRw78N2s. Copied as the already sealed ZIP without repacking; current native/cloud acceptance precedes original removal and cache release. The newly created backup cache is excluded from the existing-copy total to avoid double counting. The original calibration container restores as a whole archive through the exact locator row.

**Failure retained online:** incomplete #207 original ZIP is still unaccepted as scientific backup, but its own complete 3,354,661,317-byte uploaded failure file and same-ID/same-size placeholder remain after native cache release. No original removal relies on that incomplete ZIP; canonical #207 originals and accepted retry are retained. This supersedes only earlier local-cache-retained snapshots.

## M4 uploaded archive cache release for open K50 PR238 — October 12, 2026

Owner-requested cleanup released **19.778 GB** of native cache from merged #236's uploaded main ZIP. **M4 43.364 GB /40.386 GiB free**, above #238's original 38 GiB entry target; **M1 80.039 GB free**, no cleanup needed. Same Drive ID/name/logical size/parent and dataless local placeholder remain, with 6,787,072 allocated bytes. No research originals were removed; active #238 inputs and all #236 originals remain. No synced deletion, force offload, unpinning, app shutdown or research/schedule change.

[Receipt, exact cache path and restoration](docs/artifacts/storage-vacuum-20261012.md), [full private cleanup receipt](https://drive.google.com/file/d/19s6rartMoLUjyiCQZv3Iq8ydh2ynWjEP/view) (481,394 bytes, SHA256 `922ad752d9874785e98035550de499f139cb6fdeaa6f5bc7404394ac253b0b8d`; confirmed Research-Cloud upload). Current #236 merged status, native upload/conflict/pin/download state, open handles, exact stat identity and independent cloud readback were checked. Existing manifest saved without remote downloads or repeated archive/member payload audits. The accepted #236 scientific archive below remains preserved online, and its historical originals-retained statement still holds.

## PR236 HU100 near-4B seed replication and translated safeguard — October 12

[PR236](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/236), branch feature/hu100-4b-seed-replication; isolated M4 run /Users/dberweger/Local/hu100-4b-seed-replication-20261011. **Final verified evidence with disclosed owner-authorized continuation.** Training source8817a4732eebb05256da0eca544ef9b49840bfbd; science/main-archive source9516eecfef73ecbaf4e0a9e4c683f27cf1be4c28; basec3869c9d8884cf7eaab66790b17b3e36398a3ac3. Later current-main integration427cb7098382ddba343116b8d7bb43c9642c5cf3 does not change or rerun the frozen science.

[Protocol](docs/hu100-4b-seed-replication.md), [report](docs/reports/hu100-4b-seed-replication.md), [20-asset model/restoration index](docs/reports/hu100-4b-seed-replication-artifacts/model-index.json). Fixed capacity terminals3,885,473,598 /3,967,101,196 nodes improve over2B by +18.67[15.94,21.40] /+19.42[15.58,23.25] BB/100, two97.5% Bonferroni primary intervals. Not nominal4B or a training-seed population effect. Original seed0601 full4B vs2B scripted panel has no severe95%-upper<-20 flag; pot pressure still wins. All4,358,144 final hands/22,185,262 actions replay/reproduce.

**Accepted main archive:** [hu100-4b-seed-replication-M4-20261011.zip](https://drive.google.com/file/d/1SsCcSHSsXNPKW0q9rq7rqlXv8jzXPGK4/view?usp=drivesdk), ID `1SsCcSHSsXNPKW0q9rq7rqlXv8jzXPGK4`, **19,777,801,324 bytes**, SHA256 `7cce272f16d292c62c62cdb0ac6b27e007fb51ef1460bb8e04fd9934f686ecb5`.
Embedded `ARCHIVE-MANIFEST.json` SHA256 `3bfe24115e1ee069dc0f146812bbc3ac93d2f72c97dc21ffe05bbf096c45400c`; all878 member sizes/SHA256 read back locally.
**Accepted administrative archive:** [hu100-4b-seed-replication-M4-20261012-closeout.zip](https://drive.google.com/file/d/1_QHe6UZCyYp4P8oDP1uBgMPzpfJOsx0T/view?usp=drivesdk), ID `1_QHe6UZCyYp4P8oDP1uBgMPzpfJOsx0T`, **208,091 bytes**, SHA256 `582591cc5cfd867112e707bddbccd3e762dc4ce875006f47b16daff09a2bebf7`; embedded manifestSHA `290d8dbafe51c56c2b721ab4753522d889fad35c30692bd616c5ba38ee9e5894`, all17 members read back. Contains closed archive guard/resource/log, upload/source/review calculation and CI provenance, no models.

[Designated Drive folder](https://drive.google.com/drive/folders/1OUNJcDqZLFRXsffKrtjDfliumj_DmdaI), ID1OUNJcDqZLFRXsffKrtjDfliumj_DmdaI under Research-Cloud parent188bEt6i0RHqegCCdvpf3wPzUiRw78N2s. Separate [native](docs/reports/hu100-4b-seed-replication-artifacts/native-upload-status.json)/[cloud](docs/reports/hu100-4b-seed-replication-artifacts/cloud-acceptance.json) and [admin-native](docs/reports/hu100-4b-seed-replication-artifacts/admin-native-upload.json)/[admin-cloud](docs/reports/hu100-4b-seed-replication-artifacts/admin-cloud-acceptance.json) receipts confirm uploaded/no-pending/no-conflicts and independent actual ID/name/bytes/parent metadata. **No remote archive bytes downloaded or verified**; local full content audits and upload acceptance are separate.

**Required models:** six new terminal files are in the main ZIP under research/training/2026100901/4000000000/ and research/training/2026100902/4000000000/ (directory milestone name does not imply4B actual nodes). Exact member/byte/SHA rows:

| Seed | Kind | Bytes | SHA256 |
| --- | --- | ---: | --- |
| 2026100901 | average.gz | 2,105,039,090 | `2769138651b8fa4400e93bfa64d8d9f8fa35784282fbf07aa1cb6a0ba62968d3` |
| 2026100901 | checkpoint.gz | 3,245,525,601 | `2d5647f32d9d9287e02ff8b72893d351776fd30224d62b6c2b13b9030eb04733` |
| 2026100901 | current.gz | 1,771,845,892 | `47e066bd1cb1f61df61cead417b3ee8ebbf35a2429e0f30f4af210eaa0b09366` |
| 2026100902 | average.gz | 2,109,645,122 | `80bf1f313188f60d825e53e5d6b09e7900c70f7c25d4530d927dfbc873cc7313` |
| 2026100902 | checkpoint.gz | 3,252,700,327 | `d88119b73a1f1f0badd52655eea0ffcb6e67f9cc3f796ac02557e7b29e2f2d33` |
| 2026100902 | current.gz | 1,772,752,185 | `85b7ed3d88fbb1d242bc756b358e2c5619ca231857caa7737ee92a329d25d8ba` |

The other fourteen required assets are not duplicated: fresh lower-gate checkpoints/current/average files match indexed #215/#226 bytes, and original seed0601 4B/2B averages restore through accepted #226/#223 archives. Every row in the20-asset index resolves an exact prior archive/member/hash/byte/retrieval command; see also [#226 index](docs/reports/hu100-4b-seed-ladder-artifacts/model-index.json), [#215 index](docs/reports/hu100-independent-stages-artifacts/model-index.json), [#223/#207 input index](docs/reports/hu100-3b-ladder-artifacts/model-input-index.json). Both original candidate/comparator averages were restored from retained hash-verified M4 originals; historical full audits reused explicitly, no absent old checkpoint/current fresh-audit claim.

**Restoration:** download the observed main archive URL into a fresh ignored ARCHIVE.zip, verify the whole SHA, extract only the required member into a fresh RESTORE_ROOT, then verify its model SHA. For seed0901 terminal average:

```sh
shasum -a 256 ARCHIVE.zip
python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract(sys.argv[2],sys.argv[3])' ARCHIVE.zip research/training/2026100901/4000000000/average.gz RESTORE_ROOT
shasum -a 256 RESTORE_ROOT/research/training/2026100901/4000000000/average.gz
```

Expected whole SHA is7cce272f16d292c62c62cdb0ac6b27e007fb51ef1460bb8e04fd9934f686ecb5; expected member SHA2769138651b8fa4400e93bfa64d8d9f8fa35784282fbf07aa1cb6a0ba62968d3. Per-asset commands in the index cover all20inputs. Reconstruct science from Git9516 and continuation sources from research/owner-authorized-continuation-v1/source/; original frozen models/roots/samples and owner authorization are archived. No overwriting active inputs.

**Failures and provenance retained:** initial401 and preventive27.3/48GiB disk refusals; seed0902 pre-native Python-symlink bootstrap import error; original7GiB descriptive stop at7,516,454,912bytes and its interrupted trace; explicit owner9GB soft-ceiling continuation, identical fixed descriptive rerun in a new folder, primaries/scripted reused unchanged; continuation pre-worker qualification receipt-path failure and corrected qualification. [Failures](docs/reports/hu100-4b-seed-replication-artifacts/failures.json), [authorization](docs/reports/hu100-4b-seed-replication-artifacts/owner-continuation-authorization.json), [resources](docs/reports/hu100-4b-seed-replication-artifacts/resources.json). Initial latch/partials remain archived; this is not an uninterrupted original-protocol run.

No release/tag/publication, native-trainer edit, M1 science, paid compute or cleanup. All working originals/open dependencies retained; no synced deletion/eviction. Compact final evidence-review and exact-head CI receipts live with the report.

## PR238 — HU20 K50 matched 5B; verified science and accepted closeout

[PR238](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/238), [report](docs/reports/hu20-k50-5b-first-pass.md).
Native main source 045c793a4abd2e371d4d77de663fd3dd2f00316b; canonical scientific source f1c3a978; evidence source db8164da.
Binary SHA256 aa7d3a5ef197f113c82a3e861abdc3081af9f5262f96f991e093d6d5a7a0add6.
Seeds 2026100601/602/603 sequentially reach complete-iteration 5B, only card buckets differ from byte-reproduced v1.
All terminal exports fully audit. Fixed 32,768 duplicate blocks/seed/contrast: primary **+10.31 BB/100 [7.66,12.96]**,
secondary v0.4.2 **+9.97 [7.09,12.85]**, nominal paired Student-t 95% conditional on these policies.
All 393,216 final hands independently replay. Recommend the longer protocol; owner decides next, no adoption/release.

**Accepted main archive:** ~/Local/Research-Cloud/PR-238-hu20-k50-5b-first-pass/hu20-k50-5b-first-pass-M4-20261012.zip.
[Drive archive](https://drive.google.com/file/d/1FdnBZP2pRu-JB0JtHgtTuijNlXhxNmh-/view?usp=drivesdk), ID 1FdnBZP2pRu-JB0JtHgtTuijNlXhxNmh-; [folder](https://drive.google.com/drive/folders/1CzL7umDojmOIhsOBPiLMC_J8_uKO6Ep4), ID 1CzL7umDojmOIhsOBPiLMC_J8_uKO6Ep4.
**4,697,444,347 bytes**, SHA256 **2b7e5f8bf41ebdd8f8a9f8dcd5ed0d1d174e865ab62c49962bea4089a6241f27**.
Embedded ARCHIVE-MANIFEST.json SHA256 **528f23792f27488882a37f76ff6f2ac453af2dcf69fafead3ae6b41b406b3fc0**.
All 245 member sizes/hashes read back locally in 19.53s; archive guard completed 21.95s.
Native uploaded1/uploading0/conflicts0/trashed0/paused0/excluded0 and no upload error; independent cloud ID/name/size/parent agree.
Remote archive bytes were not downloaded. [Separate acceptance](docs/reports/hu20-k50-5b-first-pass-artifacts/archive-acceptance.json).

[New model members, byte counts and SHA256s](docs/reports/hu20-k50-5b-first-pass-artifacts/model-index.json).
Download that ZIP into a fresh ignored nonsynced directory, verify whole SHA256 above, extract ARCHIVE-MANIFEST.json
and the named research/training/ or research/policies/ members with unzip -n, then verify requested member bytes/hashes.
Main ZIP retains every final/pilot action/decision/public digest/deal seed, new terminal/gate payload,
closed scientific guard, source/binary and pre-archive provenance.

Already indexed inputs are verified exclusions; exact archive/member size/SHA256/retrieval appears in the manifest's
indexed_input_dependencies and research/*restoration.json: PR163 table TAR (ID 1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T),
PR185 seed6021B reference, PR182 seed6015B and PR185 seed602/6035B controls. Original milestone ZIP/manifest/member pins
remain in this index's PR182/185 records. The v0.4.2 reference is the pinned release asset,
249,237,403 bytes, SHA256 15736cc61a72baa1e6722b1566897917ffb6fdf8bea8874a82b5485fe95d4bae.
No indexed archive, synced file or other PR root changed or was deleted.

**Supplemental closeout startup failure:** the 60ms sidecar worker could not import scripts from planning/.
It created no sidecar and performed no scientific operation. Main ZIP and scientific results remain verified.
Failure latch/receipt/log preserved; corrected bootstrap prepared, not run. No guard/budget reset or retry.
Main ZIP omits its own live archive guard; its closed guard and later failure remain local under
results/hu20-k50-5b/guards/operations/archive-final/ and archive-closeout-sidecar/, plus
[compact failure evidence](docs/reports/hu20-k50-5b-first-pass-artifacts/closeout-startup-failure.json).
PR stays draft/unmerged pending owner decision on supplemental closeout. All originals/inputs retained; no cleanup.

## PR235 K50 evaluation support — correctness smoke, October11

[PR235](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/235), branch `feature/k50-evaluation-support`, isolated M1 worktree `/Users/dberweger/Local/k50-evaluation-support`, current-main base `c3869c9d8884cf7eaab66790b17b3e36398a3ac3`.
Smoke source `d97d6c789206de74db116c834622ecb0172379b3`; audit/archive source `888e8ccc1ef7e6ce348d7168a8fcd9c1bdb0112f` has the same production source. No native trainer changes, M4 use or full-game campaign.
[Report](docs/reports/k50-evaluation-support.md), [proposal, not run](docs/hu20-k50-full-game-proposal.md), [independent review](docs/reports/k50-evaluation-support-artifacts/source-review.json).

Native 20,000,204 nodes/59,105 iterations/1,693,042 keys; 256 direct v0.4.2 +8 LBR +16 native-pressure hands. All280 hands/1,361 actions replay; Rust/Python real-table keys have zero mismatches. Every stored row's export totals/normalization audited. Correctness only, no strength estimate. Smoke peak whole-family RSS1.50GiB; checkpoint/K50-average/v0.4.2 load11.90/10.09/40.66s. [Summary](docs/reports/k50-evaluation-support-artifacts/smoke-summary.json), [replay](docs/reports/k50-evaluation-support-artifacts/replay-audit.json), [exports](docs/reports/k50-evaluation-support-artifacts/export-audit.json), [both guards/extrema](docs/reports/k50-evaluation-support-artifacts/resources.json). AC/normal pressure, zero swap, minimum51% free memory and78.65GiB disk throughout; owned sessions empty. Initial table FileProvider hydration explains most of the649.96s smoke wall time, with no scientific stop/retry.

**Accepted immutable archive:** [k50-evaluation-smoke-M1-20261011.zip](https://drive.google.com/file/d/1yHj86jLr6qYleIFH10qB29yOo7qTJPST/view), ID `1yHj86jLr6qYleIFH10qB29yOo7qTJPST`, **164,073,954bytes**, SHA256 `fe11c7631fd3ed33de717239bfa80a5a7b0eff08286e2d1838e28b95a3640088`.
[PR235 folder](https://drive.google.com/drive/folders/1KOsHYBJ2QOPQOgfGItDaZFlJSN9wCQk4), ID `1KOsHYBJ2QOPQOgfGItDaZFlJSN9wCQk4`, under Research-Cloud `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`; local path `~/Local/Research-Cloud/PR-235-k50-evaluation-support/k50-evaluation-smoke-M1-20261011.zip`.
Embedded `ARCHIVE-MANIFEST.json` SHA256 `b0a58ce29200f609e189f971898293c8c7768e21f70bced967a83138f1340130`; all830 member sizes/hashes locally read back. Contains smoke models/telemetry/full hands/guard logs and offline parity/source/helpers/native executable. Mutable outer audit-supervisor streams retain separate compact guard/extrema receipts in Git; original streams remain local. [Local ZIP receipt](docs/reports/k50-evaluation-support-artifacts/archive-receipt.json), [native uploaded/no pending/conflicts](docs/reports/k50-evaluation-support-artifacts/native-upload.json), [connected cloud ID/name/size/parent acceptance](docs/reports/k50-evaluation-support-artifacts/cloud-acceptance.json). No remote archive bytes downloaded.

[Exact model/member index](docs/reports/k50-evaluation-support-artifacts/model-index.json): `smoke/checkpoint.gz`69,544,679bytes SHA256 `5884878c0fdc6ca9fffaee02f76479a0582a522adf657be609b8429e8ca089a1`; `smoke/average.gz`48,965,799bytes SHA256 `71f561adcb203ec5e4fd9ba5aa8a8d0d5645a67baa182486cf20478617b82ab2`; `smoke/current.gz`42,442,967bytes SHA256 `0be2b62683eb1df21864e835a2c007b54544f6657adc3faacac83cc527161b03`; `closeout/hu20-trainer`1,352,416bytes SHA256 `14e5acc012781a961b7a05ff1f1941cc8216c0797213b9a388c174321aba6d45`.
Download the linked ZIP into an ignored location, verify the whole hash, extract selected members into a fresh ignored root and verify each against the index/manifest:

```sh
shasum -a 256 ARCHIVE.zip
python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract(sys.argv[2],sys.argv[3])' ARCHIVE.zip smoke/average.gz results/k50-restored
shasum -a 256 results/k50-restored/smoke/average.gz
```

**External dependencies, not duplicated:** #163 tables restore from [hu20-equity-buckets-20261005.tar.gz](https://drive.google.com/file/d/1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T/view), ID `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`,1,991,949,530bytes SHA256 `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`, [original folder](https://drive.google.com/drive/folders/1gwungsUq-b9uey8InGy0yOD2GbaMRhp-). [Restoration receipt](docs/reports/k50-evaluation-support-artifacts/restoration.json) pins all three `hu20-equity-buckets-20261005/{flop,turn,river}-k50.bin` members, byte counts and hashes. After whole-archive verification:

```sh
mkdir -p results/k50-restored/tables
tar -xzf TABLE_ARCHIVE.tar.gz -C results/k50-restored/tables --strip-components=1 hu20-equity-buckets-20261005/flop-k50.bin hu20-equity-buckets-20261005/turn-k50.bin hu20-equity-buckets-20261005/river-k50.bin
shasum -a 256 results/k50-restored/tables/*-k50.bin
```

Compare those hashes to the restoration receipt before any model load. The v0.4.2 reference is the pinned existing release `O10B-HU20-opponent-sampled-average-seed-2026100601.jsonl.gz`, SHA256 `15736cc61a72baa1e6722b1566897917ffb6fdf8bea8874a82b5485fe95d4bae`. Retrieve using `gh release download v0.4.2 --repo dberweger2017/deepcfr-texas-no-limit-holdem-6-players --pattern O10B-HU20-opponent-sampled-average-seed-2026100601.jsonl.gz --dir results/k50-restored/release`, then `shasum -a 256` the downloaded file.

**Specific authorized cleanup:** after accepted uploads, all audits and exact path/size/mtime/SHA256/no-open-handle checks, only this worktree's three own extracted `results/k50-smoke/tables/*-k50.bin` files were removed (1,384,031,032bytes). [Exact cleanup receipt/restoration links](docs/reports/k50-evaluation-support-artifacts/cleanup-receipt.json). The owner's task explicitly authorizes this particular open-PR action; no general open-root cleanup occurred. Models, downloaded release, original logs, source/build and all synced files/other PR dependencies remain. A receipt-generation helper initially used `member` instead of the manifest's `path` field; it failed before any cleanup, was corrected, and generated the receipts without changing the archive or rerunning science. CI's unrelated uniform-fixture interface failure and repair are documented in the report and PR issue comment; no failed check is bypassed.

## Storage cleanup for K50 evaluation and HU100 replication — October 11, 2026

Owner-requested cleanup for new M1 #235 /M4 #236 tasks left **M1 86.501 GB free** and **M4 97.866 GB free** at verification. M4 released **42.403 GB native uploaded cache** plus **27.749 GB measured original-removal gain**, exceeding the provisional 77.567 GiB campaign forecast; fresh research admission and pilot refinement remain required.

**49 unchanged merged #226 paths** were removed after current #226/#207/#215/#223 merged status, native/cloud upload acceptance and dependency review. [Receipt/safeguards](docs/artifacts/storage-vacuum-20261011.md), [every removed path and restoration archive/member/hash](docs/artifacts/storage-vacuum-20261011-locators.md), [full cleanup receipt](https://drive.google.com/file/d/1lj6nZVoI8vSlsxY2OYluTdnmPDPCmxp9/view) (444,294 bytes, SHA256 `bc6666cd7ad25c0d9f3a073772462523d97f7214de42a718c2126db2719d4b0b`; confirmed Research-Cloud upload). Existing manifests and byte-exact model receipts were used without remote downloads or repeated research payload audits. Six candidate/reference models, both new work roots, K50 inputs, canonical #207 originals, source/build/Git and changed/unarchived files remain protected.

Four unpinned uploaded cache files retain unchanged cloud files/placeholders with zero allocated blocks. This includes the fully uploaded **incomplete #226 failure ZIP**, whose contents and failure status remain preserved online; it is still unaccepted as a scientific archive, and no original-removal backup depends on it. The accepted recovery ZIP remains #226's scientific backup. The incomplete #207 original cache remains unchanged. Historical “all originals retained” statements are superseded only for the 49 listed paths. No synced deletion, force offload, app shutdown, science retry or unattended maintenance.

## PR226 HU100 4B and independent 2B direct ladders — October11

[PR226](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/226), branch feature/hu100-4b-seed-ladder, isolated M4 root
/Users/dberweger/Local/hu100-4b-seed-ladder-20261010.
Executed scientific source d3120c2c195b5eca136b7f0d9969e32ba5159fff, base ff984da9a16bf1e76e891fab239d0785188a93af.
[Protocol](docs/hu100-4b-seed-ladder.md), [report](docs/reports/hu100-4b-seed-ladder.md), [exact model/restoration index](docs/reports/hu100-4b-seed-ladder-artifacts/model-index.json).

Three adjusted98.333333% primary contrasts pass: original seed4B vs2B **+17.90 [14.98,20.83] BB/100**; independent seeds2026100901/0902 2B vs1B **+28.14 [24.87,31.41]** / **+27.90 [24.65,31.15]**.
All4,718,592hands and23,336,185actions replay/reproduce. Both descriptive cross-seed2B intervals cross0.
Fixed seeds/samples support conditional repetition, not a training-seed population effect, external qualification, release or default change.

**Accepted archive:** [hu100-4b-seed-ladder-M4-20261010-recovery-20261011.zip](https://drive.google.com/file/d/1qfgsSf9CodCtYE6rjH57zI1ovbT0t23E/view?usp=drivesdk), DriveID 1qfgsSf9CodCtYE6rjH57zI1ovbT0t23E, **22,545,560,259bytes**, SHA256 ea58899645688f3fb391c12b501dc0941754878e96eec165b835e1847b4105b1.
[Designated folder](https://drive.google.com/drive/folders/1YP4RR_c6HlPjGyGSUoZQaVI33kgF-TfW), ID 1YP4RR_c6HlPjGyGSUoZQaVI33kgF-TfW, under Research-Cloud parent188bEt6i0RHqegCCdvpf3wPzUiRw78N2s.
ARCHIVE-MANIFEST.json SHA256 5dad61abfe120225592fb3b29f11bb812febc6ca438635ccb1d333b9ea4dd664; all460member sizes/SHA256 read back locally.
[Native uploaded/no-pending/no-conflicts receipt](docs/reports/hu100-4b-seed-ladder-artifacts/native-upload-status.json) and [independent cloud ID/name/size/parent receipt](docs/reports/hu100-4b-seed-ladder-artifacts/cloud-acceptance.json) are separate. No remote archive bytes downloaded/verified.

**Failure preserved:** original archive-final exceeded86.644682s at87.126210s. Its incomplete19,314,987,621-byte hu100-4b-seed-ladder-M4-20261010.zip has no ZIP end-directory and remains unchanged/unaccepted in the same synced folder.
Owner explicitly approved a separately named replacement under doubled173.289365s; recovery completes112.413s, no science rerun.
[Recovery/authorization/worker/controller provenance](docs/reports/hu100-4b-seed-ladder-artifacts/archival-recovery.json) and [both guard receipts/extrema](docs/reports/hu100-4b-seed-ladder-artifacts/campaign-resources.json) preserve that stop. Initial recovery launcher was blocked before a worker by the original campaign stop marker; the authorized archival guard uses a separate record and unchanged resource limits. Neither stop nor sample freeze was overwritten.

**Models:** nine new checkpoint/current/average files are research/training/2026100601/4000000000/*.gz,
research/training/2026100901/2000000000/*.gz and research/training/2026100902/2000000000/*.gz.
The [21-file index](docs/reports/hu100-4b-seed-ladder-artifacts/model-index.json) pins each byte count/SHA256/member/retrieval command.
Twelve byte-exact historical model copies are omitted, restoring through #207/#223 [exact reference index](docs/reports/hu100-3b-ladder-artifacts/model-input-index.json) and #215 [model index](docs/reports/hu100-independent-stages-artifacts/model-index.json).
For #215 restore each canonical_member (average aliases resolve to final/*/models/*.json.gz); check the whole/archive/member hashes before use.
No archived state was retrieved to resume training.

**Restoration:** download the linked ZIP into a fresh ignored location, verify its whole SHA256, then extract only required members into a fresh destination and verify member hashes.
For the new4B average:

```sh
shasum -a 256 ARCHIVE.zip
python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract(sys.argv[2],sys.argv[3])' ARCHIVE.zip research/training/2026100601/4000000000/average.gz RESTORE_ROOT
shasum -a 256 RESTORE_ROOT/research/training/2026100601/4000000000/average.gz
```

Expected averageSHA256 0ed7f9512996bb3e9535a7258a5d0e4bc8c00f22734d511c642c0e5b95cbd3c0.
Restore scientific source with git checkout d3120c2c195b5eca136b7f0d9969e32ba5159fff in a fresh clone; controls/protocol also appear under source/.
research/bin/hu20-trainer SHA256 de8dcee4b8a6592439b3def04e2d745e061e5df52c37d4085df4f08ebcfbda6b.
research/final-direct/* retains frozen schedules/specs, original traces, full replay and reproduction; research/training/* has gates/telemetry/full audits.
Archive manifest source_path/mtime/size pins restore provenance. Raw original/recovery archival guards and administrative consoles remain outside this ZIP at the owning root; compact closed receipts/provenance are Git evidence, as declared by the protocol.

All scientific originals remain under results/hu100-4b-seed-ladder; local accepted ZIP is /Users/dberweger/Local/Research-Cloud/PR-226-hu100-4b-seed-ladder/hu100-4b-seed-ladder-M4-20261010-recovery-20261011.zip.
No deletion, eviction, other-PR cleanup or paid compute.
The single [end evidence review](docs/reports/hu100-4b-seed-ladder-artifacts/evidence-review.json) is clear with no open findings; green final-head checks precede merge. Accepted archival completion does not erase the original guard failure. The52-operation resource aggregate includes an earlier monitor-qualification preparation fixture (source3fd71759); actual science uses d312.

## M1/M4 storage cleanup — October 10, 2026

Owner-authorized cleanup for open #225/#226 preserved their roots and current inputs. **M1: 18.497 GB native cache released /41.924 GB free at verification. M4: 32.978 GB native cache released plus 37.051 GB measured original-removal gain /96.163 GB free.** Free space fluctuates; the M4 check exceeds the historical 87.5 GiB campaign estimate, pending pilot refinement.

**819 unchanged manifested M4 original paths** from merged #215/#223, #202 results and #176/#185 copied inputs were removed after live merged status, current native/cloud upload acceptance and dependency review. #223 reference copies restore from #207; #185 copied references restore from #176. Canonical #207 originals/incomplete synced partial, K50 inputs, source/build/Git, active PR work, external links and changed/unarchived files remain protected. Earlier originals-retained descriptions remain historical; this entry and its exact path list supersede them only for the selected 819 paths.

[Receipt and safeguards](docs/artifacts/storage-vacuum-20261010.md), [all removed paths and exact restoration locators](docs/artifacts/storage-vacuum-20261010-locators.md). [Full cleanup receipt](https://drive.google.com/file/d/1cOGjCi1ZPSYGiO-3X22h0GO6RDcWHPBR/view?usp=drivesdk) (970,734 bytes, SHA256 `c25312817f3d4393f77005781200fd5ca0f683cd2795cda996d8edb4cab00c40`; confirmed cloud ID/name/size/Research-Cloud parent).

Sixteen native unpinned uploaded cache items are online-only with unchanged local placeholders, logical sizes, Drive IDs and cloud metadata; no synced deletion or force offloading. Existing archive manifests/provenance were used without downloading archives or repeating payload hashes. Retrieval still verifies indexed hashes before research use. No scientific retry, app shutdown or unattended cleanup.

## PR223 HU100 terminal 2B direct ladder — October 10

[PR223](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/223),
`feature/hu100-3b-ladder`, isolated M4 checkout from main
`3ca6f81c064595b27e5c1fcaa665769f7c5b4ba5`.
Executed scientific source `38c83f2eab09b5247a8c16344ce6d0a3d00c43af`;
later report, storage and comment edits do not change the executed experiment.
[Protocol](docs/hu100-3b-ladder.md), [report](docs/reports/hu100-3b-ladder.md),
[raw-evidence summary](docs/reports/hu100-3b-ladder-artifacts/summary.json),
[model/input restoration](docs/reports/hu100-3b-ladder-artifacts/model-input-index.json).

Fresh #207 seed 2026100601 reproduces the indexed 500M and 1B checkpoint hashes
exactly, then reaches **2,000,000,460 nodes /54,626,283 entries**.
The 3B segment was refused prospectively because its measured export workspace
forecast would cross the unchanged disk floor; no actual guard breach, trainer
source change or scientific retry occurred. The native gate remains
`terminal_capacity_stop=false`: this is a preventive admission stop.
All three evaluated checkpoints were stream-exported and fully audited.

The terminal-minus-1B primary passes at **+29.51 [26.82,32.20] BB/100**;
1B-minus-500M is descriptively +38.93 [35.92,41.95].
Each distinct rung has 524,288 independent duplicate blocks, translation off.
The admitted translated secondary uses five opponents, 4,096 blocks each,
512 states/128 events; all five paired gains are inconclusive.
All **2,260,992 final hands** replay and reproduce.
The 9.93-hour full-scope quote was posted before final play.
One fixed training seed supports these conditional comparisons; no release,
default or external-strength qualification follows.

**Accepted native upload plus independent cloud metadata:**
[hu100-terminal-2b-ladder-20261010.zip](https://drive.google.com/file/d/15DBpUxBH2MYbyr1bgKLPyAqSvuwtkFGd/view),
Drive ID `15DBpUxBH2MYbyr1bgKLPyAqSvuwtkFGd`, **7,503,720,854 bytes**,
SHA256 `e7836f6400e39b589723191c4b6f24ceafdea45cfb8e077843294212fe5e48fb`.
Embedded `ARCHIVE-MANIFEST.json` SHA256
`6071b334e45c89922dc73e95e874668b7c3d7449b39624ebc3d97f1c3576fcd0`; **477 members /123 restoration aliases**.
Every stored member’s size and SHA256 passed local readback.
[Acceptance](docs/reports/hu100-3b-ladder-artifacts/archive-acceptance.json)
separates native upload/conflict checks from cloud ID/name/size/parent checks;
no remote ZIP bytes were downloaded.
[Designated folder](https://drive.google.com/drive/folders/1K9iLLPtHZrduVPQf_btzv3OyV1Oe19jp)
is under Research-Cloud parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`.

Local ZIP: `/Users/dberweger/Local/Research-Cloud/PR-223-hu100-3b-ladder/hu100-terminal-2b-ladder-20261010.zip`.
All originals remain at
`/Users/dberweger/Local/overnight-equity-hu100-20261009/stage-b/results/hu100-3b-ladder`.
No synced-folder eviction/deletion or other-PR cleanup was performed.

**New 2B models, in this archive:**

| File | Member | Bytes | SHA256 |
| --- | --- | ---: | --- |
| checkpoint.gz | `research/training/2000000000/checkpoint.gz` | 2,460,507,577 | `e84039c7a934a966a2c01f237748a23951124a8b665edc2585ef4809e5681676` |
| current.gz | `research/training/2000000000/current.gz` | 1,381,038,201 | `94576d2684a05b19f2bc1f864961d45dc753240ff04a3783a9a762d687c6b1e6` |
| average.gz | `research/training/2000000000/average.gz` | 1,603,422,956 | `e6f79ccac39a651352424e05382681f4d1994bb570b025f692556d170f87e9ae` |

**Indexed model dependencies:** the six byte/hash-verified fresh 500M/1B
checkpoint/current/average copies are omitted. Restore their matching originals
from [accepted PR207 ZIP](https://drive.google.com/file/d/1iowJoQBQqB3tLRnU6GD0JcniF0qDIvgj/view),
SHA256 `ba3e82d8fa79be32d445c54eb240069c4a717cb75af9713f3eaf7ac86364fddf`,
members `research/training/{500000000,1000000000}/{checkpoint,current,average}.gz`.
The [model/input index](docs/reports/hu100-3b-ladder-artifacts/model-input-index.json)
lists all nine exact model hashes, member paths and per-member retrieval commands.
The manifest resolves other SHA-identical aliases; do not create duplicate model ZIP copies.

**Restoration:** download the named ZIP into a fresh ignored working directory,
verify its whole SHA256 with `shasum -a 256 ARCHIVE.zip`, and extract only needed
members. For the 2B average:

```sh
python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract(sys.argv[2],sys.argv[3])' ARCHIVE.zip research/training/2000000000/average.gz RESTORE_ROOT
shasum -a 256 RESTORE_ROOT/research/training/2000000000/average.gz
```

Expected model SHA256 is in the table above. Use the separately indexed PR207 ZIP
for the six dependency models and verify each member before use.
Frozen schedules/specifications, full play/replay/reproduction, telemetry,
native full audits, original source reviews and preventive-stop records are
`research/*`; orchestration/report helpers are `planning/*`.
Executed-source member `research/source-code-38c83f2.tar` SHA256 `81229e253da5262bfdbfb8d1bece7d8dc55da22a2037afbef96df3fb46b4b0d4`
omits only grandfathered research payloads, with exact Git-blob restoration.
Native runtime `runtime/hu20-trainer` SHA256 `7d0af59cb2f83e23f74847ee67abb086beeb1ecc0728557015118d42fa0317fc`.
Upload/validation/end-review receipts generated after packing remain compact Git evidence;
archive originals and all scientific members remain unchanged.

## PR230 owner-requested nine-root partial analysis — October 10

After #230's blind terminal merge, the owner requests analysis of the available outcomes and posting it on that PR. First numeric inspection is recorded at **19:17:03 UTC on October 10**; [the posted analysis](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/230#issuecomment-6101289186) covers exactly the first nine sorted completed roots, fold counts 5/4. No timing pilot or incomplete root is included. Matched K50 − v1 at 3M is **−0.1485 [−0.3181, +0.0341] BB**, and the 10M contrast is **−0.1211 [−0.2692, +0.0388] BB**, with exploratory nine-root intervals. No frozen 40-root classification, scoring, training or retry. Original blind stop evidence stays immutable; any future completion must disclose this inspection. [Report](docs/reports/hu20-equity-bench-partial-analysis.md), [independent numeric review](docs/reports/hu20-equity-bench-partial-analysis-artifacts/partial-analysis-review.json).

Accepted derived-output bundle in the existing PR230 folder: `~/Local/Research-Cloud/PR-230-hu20-equity-bench-scoring/hu20-equity-bench-nine-root-analysis-20261010.zip`, Drive [1cH3M-B2jdapSpgok_w-wbB1V9FhEN_6x](https://drive.google.com/file/d/1cH3M-B2jdapSpgok_w-wbB1V9FhEN_6x/view), folder [1fZajb4vTipfV7AnGgiNjkrZM8RL3POgx](https://drive.google.com/drive/folders/1fZajb4vTipfV7AnGgiNjkrZM8RL3POgx). **185,103 bytes /11 payload members**, SHA256 `37d85e0442c1e97660e468e12061bb43de1a97dee9fd6061330e0fa4966771bd`; embedded `ARCHIVE-MANIFEST.json` SHA256 `f9f199fde46118a9a63c18b7f2258b6ee812d12af2a8ea38d53c6b90ac463505`. [Archive receipt](docs/reports/hu20-equity-bench-partial-analysis-artifacts/partial-archive-receipt.json) records local member size/SHA readback; [upload acceptance](docs/reports/hu20-equity-bench-partial-analysis-artifacts/partial-cloud-upload.json) records native uploaded=1/uploading=0/unpaused/no conflicts and independent cloud ID/name/size/parent. No remote archive bytes redownloaded. This contains only new derived summaries, all 21 E/Q placements and contrasts, curves, review, helpers and retrieval provenance; no accepted raw inputs, exports or tables are duplicated.

Fresh isolated current-main analysis checkout `~/Local/hu20-equity-bench-partial-analysis`, base `5875ecd36bf0b35abeeb718dba2e7b7f4b6765c4`, branch `feature/hu20-equity-bench-partial-analysis`. Ignored retained inputs: `results/equity-bench-partial-analysis-20261010/inputs`, **29 files**: nine score results from PR230, 18 B/L/P collect/relock results plus input pins and matched freeze from PR222. Every restored path, source archive/member/bytes/SHA and whole/manifest hash is in [partial-restoration.json](docs/reports/hu20-equity-bench-partial-analysis-artifacts/partial-restoration.json). Restoration/analysis command: the shared repository Python runs `planning/analyze_partial_equity.py`; the archived helper performs verified selective extraction and standalone descriptive aggregation. It does not invoke the failed campaign or its full report. Keep these small inputs and outputs; no new cleanup occurs.

To reproduce, download the indexed derived ZIP to a fresh ignored directory, verify its SHA256 and member manifest, extract `planning/analyze_partial_equity.py` and `planning/publish_partial_equity.py`, then retrieve the two accepted input archives at their recorded paths. Each source archive ID and pin is in the helper and restoration receipt. Run the analysis helper from a checkout of the recorded baseline with a fresh `results/equity-bench-partial-analysis-20261010`; it restores only named members and verifies every SHA256 before numeric decoding. The later inspection disclosure leaves all original stop summaries/receipts untouched.

## PR230 owner-authorized frozen scoring continuation — October 10

[PR230](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/230) restores the predetermined five uninspected completed roots from #225's accepted pressure-stop archive and starts the remaining 35 under the owner's explicit 10,000,000,000-byte swap amendment. It stops on AC power at 19:47:10 Madrid with 9/40 complete (five retained, four new), after 2,656.902 seconds. Other guards pass, all frozen science is unchanged, and no numeric outcome, report or classification occurs. Timer disabled, no retry. [Terminal report and authorization](docs/reports/hu20-equity-bench-scoring-continuation.md), [summary](docs/reports/hu20-equity-bench-scoring-continuation-artifacts/final-stopped-summary.json).

The blind pilot completes at 602.803 seconds/root with clean guard/cleanup. [Full quote](docs/reports/hu20-equity-bench-scoring-continuation-artifacts/pilot-quote.json) is posted before the once-only remaining-35 evaluation starts at 17:02:53 UTC, source `0c97db88890783aed5b1dfe3d482189b4c8e538a`, byte-identical reviewed scientific code. [Source/admission/launch](docs/reports/hu20-equity-bench-scoring-continuation-artifacts/evaluation-launch.json). The interrupted fifth new root and both failed operation latches remain preserved. Earlier #222/#225 stops and archives are unchanged.

Accepted terminal archive: `~/Local/Research-Cloud/PR-230-hu20-equity-bench-scoring/hu20-equity-bench-scoring-ac-stop-M1-20261010.zip`, Drive [1qIOW9fJIWWmXEEEQsu4KZJ0fBhH5Ka9y](https://drive.google.com/file/d/1qIOW9fJIWWmXEEEQsu4KZJ0fBhH5Ka9y/view), in [PR230 folder](https://drive.google.com/drive/folders/1fZajb4vTipfV7AnGgiNjkrZM8RL3POgx). **1,195,153 bytes /132 payload members**, SHA256 `eadf2fa3eaa79334227b5e79daeb45e3ca061ad24a47edcb8744ca40b1e13183`; embedded `ARCHIVE-MANIFEST.json` SHA256 `f9b86d4ff2d7f1446031369321566922289b18155f24338116771dc202eab6e5`. All local member sizes/SHA256 read back as opaque bytes. [Archive receipt](docs/reports/hu20-equity-bench-scoring-continuation-artifacts/final-archive-receipt.json), [native/cloud acceptance](docs/reports/hu20-equity-bench-scoring-continuation-artifacts/final-cloud-upload.json): uploaded=1, uploading=0, unpaused/no conflicts, independent cloud archive ID/name/size/parent and folder confirmed. Remote archive bytes were not redownloaded. Contains own partial outputs, pilot/runtime evidence and administrative failure history, not restored exports/tables or the 80 prepared-request copies. Those requests reconstruct through the archived helper and localization hashes.

Restoration of this terminal evidence: download the named PR230 ZIP into a fresh ignored `results/` directory, verify its whole SHA256 and embedded manifest, then extract the required `results/equity-bench-scoring-continuation-admitted-20261010/work/eval/<job>/...` or administrative members and verify their member size/SHA256. Five retained root results retain exact #225 member provenance in `continuation.json`; their original native traces remain in #225's accepted archive. Member hashes and job IDs are preserved without score-based selection.

Own extraction (now removed): `~/Local/hu20-equity-bench-scoring-continuation/results/equity-bench-scoring-continuation-20261010/restored`, 281 member files plus 24 aliases, every size/SHA256 verified. Restoration command: the shared repository Python runs `-m planning.restore_scoring` through `scripts.guard_hu20_equity_scoring --name restore --swap-ceiling-bytes 10000000000`. Per-file archive members, SHA256s, retrieval paths and modification times are recorded in the attempt's `restoration.json`, archived at that exact member path; prepare rechecked every member and alias. Both stopped working roots and all partials remain. Historical own restored/runs/reference symlinks require fresh verified retrieval before reuse.

One [independent end evidence/dependency review](docs/reports/hu20-equity-bench-scoring-continuation-artifacts/final-evidence-review.json) is clear, with no findings. Owner-specific cleanup removes only the 305 own extracted input copies after upload acceptance and immediate exact-set/path/size/mtime/SHA and empty-lsof checks: **3,755,888,589 logical bytes including aliases**. [Cleanup receipt](docs/reports/hu20-equity-bench-scoring-continuation-artifacts/final-cleanup-receipt.json) records every removed path, exact archive ID/member/size/SHA and canonical member for aliases. No other PR file or synced file is removed; all scores, native partials, receipts, localizations and prepared requests remain.

Input archive locators and complete model-member pins remain in [#222's model-input index](docs/reports/hu20-equity-bench-artifacts/model-input-index.json): #222 Drive `1CloDY_sTImLcn4lffU5OHWQAdT7RLb37`, archive SHA256 `c1f305a85282330ef14deadb176a8c97a560f0976fb632e75e387da9e265a8f9`; #190 evaluator Drive `1LM6DGFHa56yNQHVyW2_xJVKlnWdqXNx6`, member `inputs/pr149/pooling-engineering-05-mac`, SHA256 `fb32974d9d211fa66001d1efb330ec4af2d825005d24b287dc6cf3c37fa8812f`; #163 tables Drive `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`, members `hu20-equity-buckets-20261005/{flop,turn,river}-k50.bin`, pinned in the same index. Existing accepted input archives are reused and will not be duplicated in PR230's evidence archive.

Five result files are copied opaquely with whole/archive-manifest/member verification from #225 Drive `1KKCV4dLBJplxi_NVScGTSXgkcHahXhLH`, archive SHA256 `f78c1327d413d519a0da57d99f9cc341f92fea074c3a2465317e85d64f4cd935`, manifest SHA256 `fb6f4bc66d3e16a7b75fb8c890af8f1e16e4b7954b3f6d71eebd8bde27417422`, direct members `results/equity-bench-scoring-admitted-20261010/work/eval/<first-five-frozen-job-IDs>/result.json`. Command: guarded `python -m scripts.continue_restored_hu20_equity_bench seed --base results/equity-bench-scoring-continuation-admitted-20261010 --prior-archive ~/Local/Research-Cloud/PR-225-hu20-equity-bench-scoring/hu20-equity-bench-scoring-pressure-stop-M1-20261010.zip`. Exact selected IDs/member hashes and remaining 35 IDs are in `continuation.json`. Nested solver receipts are excluded from root counting. The initial administrative selector failure and its latch remain preserved; corrected source has independent review and 34 passing focused tests. No scoring ran in the failed setup root.

## PR225 fixed-source scoring stopped on system pressure — October 10

Executed source `9310cb7574b196788fb0e508390337dcb4954d3c`, owner [authorization 6097292716](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/225#issuecomment-6097292716), one clear source review and 29 focused tests. The helper-free timing pilot completes in 627.0966 seconds with a full blind quote posted before scoring. Full scoring stops at 15:23 Madrid after 3,129.1473 seconds and **5/40 completed roots**, on normal→warning system pressure. Peak whole-family RSS 4,058,202,112 bytes stays below 7 GiB; AC/swap/disk pass. [Summary](docs/reports/hu20-equity-bench-scoring-artifacts/final-pressure-stopped-summary.json), [executed source](docs/reports/hu20-equity-bench-scoring-artifacts/final-executed-source.json), [report](docs/reports/hu20-equity-bench-scoring.md). No numeric outcomes inspected, primary decision, report command or scientific retry. Scheduler disabled; failure latch and all partials preserved.

Ignored run `results/equity-bench-scoring-admitted-20261010` used its own verified input copies at `results/equity-bench-scoring-fixed-20261010/restored` through a symlink. Those extracted copies are now removed after accepted archival and dependency review; all run outputs/receipts/latches remain. All 281 members /24 aliases /three K50 tables match. Its earlier prospective 9 GiB headroom refusal launched no evaluator and remains separate. Restoration provenance remains in each run's `restoration.json`; original [PR222 model/input index](docs/reports/hu20-equity-bench-artifacts/model-input-index.json), [PR190 evaluator index](#pr190-global-equity-bucket-validation-october-8) and [PR163 K50 report](docs/reports/native-equity-bucket-keys.md) retain input member hashes and locators. Do not duplicate these inputs in the partial archive.

Accepted partial archive: `~/Local/Research-Cloud/PR-225-hu20-equity-bench-scoring/hu20-equity-bench-scoring-pressure-stop-M1-20261010.zip`, Drive [1KKCV4dLBJplxi_NVScGTSXgkcHahXhLH](https://drive.google.com/file/d/1KKCV4dLBJplxi_NVScGTSXgkcHahXhLH/view), in [PR225 folder](https://drive.google.com/drive/folders/1-GljAPB9ONeCPIaljdZ7p1FWAjkdM4gi). **1,356,843 bytes /123 payload members**, SHA256 `f78c1327d413d519a0da57d99f9cc341f92fea074c3a2465317e85d64f4cd935`; embedded `ARCHIVE-MANIFEST.json` SHA256 `fb6f4bc66d3e16a7b75fb8c890af8f1e16e4b7954b3f6d71eebd8bde27417422`. All local member sizes/SHA256 read back. [Archive receipt](docs/reports/hu20-equity-bench-scoring-artifacts/final-archive-receipt.json), [native/cloud acceptance](docs/reports/hu20-equity-bench-scoring-artifacts/final-pressure-cloud-upload.json): uploaded=1, uploading=0, no conflicts/paused sync; independent cloud ID/name/size/parent confirmed. Remote archive bytes not redownloaded.

For partial-run retrieval, download the indexed Drive ZIP into a fresh ignored directory, verify its whole SHA256, then use `python -m zipfile -e <archive.zip> <fresh-results-directory>` and verify every extracted member against `ARCHIVE-MANIFEST.json`. `results/equity-bench-scoring-fixed-20261010/restoration.json` inside this ZIP pins every original PR222/190/163 input archive ID/member/hash and `restoration_command`; `planning/restore_scoring.py` records the exact restoration recipe. No input payload is duplicated. The [single end evidence review](docs/reports/hu20-equity-bench-scoring-artifacts/final-pressure-evidence-review.json) is clear. Following accepted upload and dependency review, immediate exact path-set/size/mtime/SHA256/open-handle checks pass; **only 305 own extracted copies** are removed, 3,755,888,589 logical bytes including aliases. [Cleanup receipt](docs/reports/hu20-equity-bench-scoring-artifacts/final-pressure-cleanup-receipt.json) lists every removed path with original archive ID/canonical member/size/SHA256, including logical alias paths separately. Outputs, prepared files, receipts and failure latches remain; no synced files or other PR dependencies are deleted. All earlier immutable stopped archives below remain unchanged.

## PR225 actual timing pilot stopped — October 10

Corrected source `32b126c4cf298e28b8a70e0da53fd734d1465fa3`, isolated M1
checkout `~/Local/hu20-equity-bench-scoring`, fresh ignored root
`results/equity-bench-scoring-qualified-20261010`. All three source archive
hashes, **281 members /24 aliases /three K50 tables** verify; preparation
checks the final qualified evaluator exactly. [Restoration](docs/reports/hu20-equity-bench-scoring-artifacts/qualified-restoration.json)
records every member/path/size/hash/mtime/Drive archive locator. Exact retrieval
command `python -m planning.restore_scoring` is preserved in this archive;
it verifies archives and every selected member before use.

The actual timing pilot launches, then stops after **10.8885 seconds** on
`psutil.AccessDenied(pid=7508)` at an owned-process RSS probe. All **178**
successful restoration/preparation/pilot samples pass applicable limits;
RSS at the unreadable sample is unknown. Cleanup has no error and no own
workers remain. Scores were not inspected; no complete quote, final 40-root
scoring, E/Q/bootstrap/decision, or retry. [Stopped summary](docs/reports/hu20-equity-bench-scoring-artifacts/qualified-stopped-summary.json),
[report](docs/reports/hu20-equity-bench-scoring.md). All earlier stops remain
preserved separately. The setup evaluator error is resolved, as below.

Accepted [stopped-pilot ZIP](https://drive.google.com/file/d/1PwKrWrE6Lfp1yAvAxFtn8jf6AzdZiMl1/view),
`~/Local/Research-Cloud/PR-225-hu20-equity-bench-scoring/hu20-equity-bench-scoring-qualified-pilot-stop-M1-20261010.zip`,
**217,376 bytes /40 payload members**, SHA256
`dbc5ae631691a99aa99c65ead66963aea0fb791ba37d1bd5cd6905e598dca20d`.
Embedded manifest SHA256
`67599a29922f2d6ccab625bab7cb8d39f7d901912f2fe28db4bd059c21dabe6d`.
[Local receipt](docs/reports/hu20-equity-bench-scoring-artifacts/qualified-archive-receipt.json)
and [separate native/cloud acceptance](docs/reports/hu20-equity-bench-scoring-artifacts/qualified-cloud-upload.json)
confirm all member sizes/hashes, uploaded=1/uploading=0/conflicts=0/unpaused,
cloud ID/name/size/PR225 folder parent. No remote archive bytes redownloaded.

The ZIP retains partial pilot native response/progress **without numeric
inspection**, executed pilot request, raw guard telemetry/failure/admission,
source, helper, localization and restoration provenance. No exported policies,
adapters, references or tables are duplicated. Their accepted PR222/190/163
archive IDs/member hashes are in the restoration receipt. Other localized
prepared requests reconstruct from the helper and localization receipt.
After accepted upload and the [clear final evidence review](docs/reports/hu20-equity-bench-scoring-artifacts/qualified-evidence-review.json),
immediate exact set/path/size/mtime/SHA/open-handle checks pass and **305 own
extracted copies** are removed. [Cleanup receipt](docs/reports/hu20-equity-bench-scoring-artifacts/qualified-cleanup-receipt.json)
records every removed path and source archive/member/hash; 3,755,888,589 logical
bytes include hardlink aliases and do not measure physical space reclaimed.
Outputs, prepared files, receipts and failure latch remain; no synced or other
PR files are deleted.

## PR225 preparation error resolved — October 10

The historical preparation stop below compared #222's obsolete setup pin.
The accepted archive's later `research/qualified-final-source.json` (390 bytes,
SHA256 `62bf82f01cf0c14a204d73eab2e810013cbc6f68ce055a59c48be2c5e5e35956`)
and final launcher explicitly qualify `fb32974d…8812f`, identical to the
published locator and restored evaluator. [Resolution](docs/reports/hu20-equity-bench-scoring-artifacts/evaluator-identity-resolution.json).
That erroneous setup and its archive remain preserved. Fresh ignored root
`results/equity-bench-scoring-qualified-20261010` restores the qualification
alongside the same selected scientific inputs with `python -m planning.restore_scoring`.
The one independent pre-scoring review confirms the correction. This does not
retry failed science: no scoring pass was launched by either earlier setup.

## PR225 historical setup identity stop, October 10

The owner explicitly authorized continuation after connecting AC and reducing
swap. [PR225](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/225),
preparation source `4b5de42b25869a6fe02cfbcb931e9349bc6c9add` (restoration
intent HEAD `c5786936a7615271b6e7ecb74f643e5dff31a7e2` with newly added
guard/helper files uncommitted; their bytes are pinned in the partial ZIP), M1 isolated checkout
`~/Local/hu20-equity-bench-scoring`, fresh root `results/equity-bench-scoring-20261010`.
All source archives and **280 restored members /24 aliases /three K50 tables**
verify. Preparation then stops: PR222 archived `input-pins.json` records lock
`4f22f58b…acc7792`, while its published index/restored PR190 evaluator is
`fb32974d…8812f`. Full identities and raw failure are preserved; no pilot,
scoring, result or retry. All 553 guard samples pass. Prior PR222 and first
PR225 admission stops remain unchanged. [Report](docs/reports/hu20-equity-bench-scoring.md).

Accepted [partial ZIP](https://drive.google.com/file/d/1l-F041qwoqbi0hIBi93e3LAf73wbYAmj/view),
`~/Local/Research-Cloud/PR-225-hu20-equity-bench-scoring/hu20-equity-bench-scoring-partial-M1-20261010.zip`,
**55,976 bytes /22 payload members**, SHA256
`9f4efaee91762c3ef1be50bc780bde9d7405f039fcda6a30a4cf162f20aa5112`.
Embedded `ARCHIVE-MANIFEST.json` SHA256
`f0bb7f4c643d7cbd1850e3b6893f0b3a72e86c54dc46fc967c97c43dbe62dd43`.
Same [PR225 folder](https://drive.google.com/drive/folders/1-GljAPB9ONeCPIaljdZ7p1FWAjkdM4gi),
Research-Cloud parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`.
All member sizes/hashes read back; native uploaded=1/uploading=0/conflicts=0/
unpaused plus independent cloud ID/name/size/parent accepted.
Remote archive bytes were **not downloaded**. [Local receipt](docs/reports/hu20-equity-bench-scoring-artifacts/partial-archive-receipt.json)
and [separate acceptance](docs/reports/hu20-equity-bench-scoring-artifacts/partial-cloud-upload.json).
Later terminal receipts/review remain in Git.

No policies/adapters/references/tables are duplicated into this ZIP.
[Restoration receipt](docs/reports/hu20-equity-bench-scoring-artifacts/restoration.json)
and its archived `results/equity-bench-scoring-20261010/restoration.json` pin every
member, alias, byte count, SHA256, source archive ID and extraction mtime.
Required inputs use existing PR222 model/input locators below, PR190 evaluator
archive `1LM6DGFHa56yNQHVyW2_xJVKlnWdqXNx6` and PR163 tables
`1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`; whole hashes and exact member paths are
in that receipt. Retrieval command: restore this partial ZIP by its pinned
whole SHA256, then use its `planning/restore_scoring.py` in a fresh ignored
checkout with the three indexed source archives available via Research-Cloud;
it verifies each archive and selected member. Neither retrieval nor correction
grants permission to restart this stopped attempt.

After accepted archival, independent dependency review and immediate
path/size/mtime/open-handle rechecks, **304 own extracted files** were removed
from `results/equity-bench-scoring-20261010/restored/`. The [cleanup receipt](docs/reports/hu20-equity-bench-scoring-artifacts/cleanup-receipt.json)
records every path and exact Drive archive/member/hash; 3,755,888,199 logical
bytes includes hardlink aliases and is not physical space reclaimed. Failure
latch, provenance and all synced/source archives stay retained. [Clear final evidence review](docs/reports/hu20-equity-bench-scoring-artifacts/final-evidence-review.json).
No other PR or synced files removed. Earlier admission archive/receipt below
stays authoritative for that distinct refusal.

## PR225 K50 bench scoring — M1 admission refused, October 10

[PR225](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/225),
`feature/hu20-equity-bench-scoring`, fresh M1 checkout
`~/Local/hu20-equity-bench-scoring`, source main
`ff984da9a16bf1e76e891fab239d0785188a93af`, run
`m1-hu20-equity-bench-scoring-admission-20261010`. Final admission refusal:
battery power and 4,183.62 MiB used system swap exceed frozen AC/3 GB guards.
No restoration, pilot, scoring, scientific outcome or retry. #222's original
stop and inputs remain unchanged. [Report](docs/reports/hu20-equity-bench-scoring.md).

Accepted [administrative ZIP](https://drive.google.com/file/d/1We8DP3Jbz3SPk2HbKgr5fgNJou8r46Ix/view),
`~/Local/Research-Cloud/PR-225-hu20-equity-bench-scoring/hu20-equity-bench-scoring-admission-M1-20261010.zip`,
**8,641 bytes /7 payload members**, SHA256
`b63457f5ce249bcf07400578557c7de8c8bc49362828403e803b84c5d7ea38c0`.
Embedded `ARCHIVE-MANIFEST.json` SHA256
`205aba4daf98e5c6a946da37d796ace2a8e4e49cfb5962184fb32534a7e076d3`.
[Folder](https://drive.google.com/drive/folders/1-GljAPB9ONeCPIaljdZ7p1FWAjkdM4gi)
parent Research-Cloud `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`.
All local member sizes/hashes read back; native uploaded=1/uploading=0/
conflicts=0/unpaused and independent cloud ID/name/size/parent agree.
Remote archive bytes were **not downloaded**. [Local receipt](docs/reports/hu20-equity-bench-scoring-artifacts/archive-receipt.json)
and [separate acceptance](docs/reports/hu20-equity-bench-scoring-artifacts/cloud-upload.json).
The immutable archive captures admission and the first source review; later
terminal receipts/[clear end evidence review](docs/reports/hu20-equity-bench-scoring-artifacts/evidence-review.json) remain in Git. Originals retained;
no extracted copies existed to delete and no other PR files were cleaned.

Restore by downloading that Drive ID into a fresh ignored `results/` path,
verify the whole ZIP SHA256, then `python -m zipfile -e <download.zip> <fresh-root>`
and verify named members against the embedded manifest. Scientific inputs were
**not restored**: use the already indexed PR222 model/input locators below and
PR163 table archive/pins; this ZIP duplicates neither. Restoration grants no
permission to restart this stopped attempt.

## PR222 trained K50 bench — partial/unclassified, October10

[PR222](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/222),
`feature/hu20-equity-bench`, M4 isolated root
`~/Local/overnight-equity-hu100-20261009/stage-a`. Four10M trajectories,
matched checkpoints and1M/3M deterministic prefixes complete. The scoring
pilot loses process visibility after3.24s; no final score, scientific retry or
abstraction decision. Two earlier setup failures and all interrupted files
are retained. [Report](docs/reports/hu20-equity-bench.md).
Unchanged native main source3ca6f81c064595b27e5c1fcaa665769f7c5b4ba5;
scoring code d06105afab9e4ff9c68d7dc372fa6efe2c09c12f, subsequent metadata-only
commits before the stop; reviewed archive-only sourcef51f46a. Executed
source snapshots are `research/source-code-d06105a.tar` and
`research/source-code-f51f46a.tar`, with adjacent revision/blob restoration
receipts. Grandfathered Git research payloads and full preparation source
tars stay local instead of being copied into these source snapshots.

Accepted [partial ZIP](https://drive.google.com/file/d/1CloDY_sTImLcn4lffU5OHWQAdT7RLb37/view),
`~/Local/Research-Cloud/PR-222-hu20-equity-bench/hu20-equity-bench-partial-20261010.zip`,
**535,046,681 bytes /400 verified members /29 restoration aliases**.
SHA256 `c1f305a85282330ef14deadb176a8c97a560f0976fb632e75e387da9e265a8f9`;
`ARCHIVE-MANIFEST.json` SHA256
`feec3c2212e7edc7411f4eff1cf1e73745994d8525c749e6aa9b01544dd764a4`.
Actual [folder](https://drive.google.com/drive/folders/1cRCBFxwJChv0tE4cmRuz5O3uv8Dx5FkS)
parent is the designated research root188bEt6i0RHqegCCdvpf3wPzUiRw78N2s.
All local member sizes/SHA256 read back; native uploaded/not-uploading/
no-conflict and independently fetched cloud ID/name/size/parent agree.
Remote archive bytes were **not downloaded/verified**. Originals remain;
no other-PR cleanup. [Acceptance](docs/reports/hu20-equity-bench-artifacts/archive-acceptance.json),
[model/input locators](docs/reports/hu20-equity-bench-artifacts/model-input-index.json).
The current archive guard/upload acceptance and later evidence review are
compact Git closeout receipts outside the immutable ZIP.

Restore the ZIP from its Drive URL into a fresh ignored nonsynced folder,
verify its whole SHA256, then use `python -m zipfile -e <download.zip> <fresh-root>`.
Verify every named member’s size/SHA256 against `ARCHIVE-MANIFEST.json`;
for `restoration_aliases`, copy/hardlink `same_bytes_as_member` to the named
path and verify the alias hash. All final trained policies and projected
requests/compacts have exact locators in the linked model/input index.
Three K50 table inputs remain in the already indexed PR163 archive; use
`tar -xzf ~/Local/Research-Cloud/PR-163-equity-buckets/hu20-equity-buckets-20261005.tar.gz --strip-components 1 hu20-equity-buckets-20261005/{flop,turn,river}-k50.bin`
inside a fresh ignored table directory, and verify all pinned hashes from
`native/hu20-trainer/src/cards.rs`/the linked index.
Original frozen requests come from PR149 archive1NNSkCO811USN6U9L2p6lBbti1-6Q9r2X,
SHA25620ad0f67df71464e7c06bdb1cf63451c243944c14e732b83650861f8f9bbcaed,
`campaign/prepared-03/`; per-job paths/hashes are in `research/input-pins.json`.
B/L/P reference member provenance is PR169 archive17X9Fpi1gNL0BVU24iN6xGBuoIMG8_Jpa,
SHA256198301d2c14a8abf35a1567c241e96254294c10941ebca7efc96ae92c15170c7,
`pr169-scoring-6fd63e0/references/main-06/{collect,relock}/`;
`research/reference-restoration.json` pins all120 members. This ZIP already
retains80 atomic results and40 exact completion records.
The exact lock evaluator is indexed under PR190 input archive
1LM6DGFHa56yNQHVyW2_xJVKlnWdqXNx6, SHA256
56db3a114aaa1e5273c4445c178a6e516bdcf7eacf0e9e4477dbc5786e360e49,
member `inputs/pr149/pooling-engineering-05-mac`,1,340,544bytes,
SHA256 `fb32974d9d211fa66001d1efb330ec4af2d825005d24b287dc6cf3c37fa8812f`.
Use the same ZIP extraction/member verification for that dependency.
Restoration does not authorize restarting the stopped one-use science.

## PR220 v0.5.0 HU100 candidate readiness — owner-authorized merge, October9

[PR220](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/220),
`feature/v050-release-readiness`, from current-main9b7163c. Candidate/runtime
source155356b9dc656ecdb217beba166d5ee5f4d44c34; reviewed audit/archive-only
closeout sourcebbc95f09cfad263d842c4d81cb34708aee800ae5. Final PR head carries
readiness reports and reviewed verification-tool repairs; unchanged packaged
package/API/UI assets are [hash-bound](docs/releases/v0.5.0/verification/source-binding.json).
[Readiness and owner decisions](docs/releases/v0.5.0/READINESS.md),
[plan/deviations](docs/releases/v0.5.0/SMOKE_PLAN.md),
[review](docs/releases/v0.5.0/verification/review.json).
The owner subsequently requested merge. The earlier unmerged handoff is superseded
by the PR’s current host state after renewed final-head checks. Main now includes
#218/#221; its explicit HU200 schema extension is independently reviewed for
unchanged valid-HU100 behavior. Frozen M4/package evidence still names source155;
no retained-model rerun, archive mutation or publication approval follows.

Usable HU100/internal-scripted scope; #215 FAILED overall qualification and
unproven translated pot profitability remain unchanged. #218 HU200 independent.
No tag/release/Latest/default/publication approval, merge or new strength run.

M4 pilot3/main20/browser2 complete hands plus1 paused spectator partial decision:
independent fresh policy/journal audits and independent raw/static/browser review
pass. 209 focused tests; staged/revision artifact and exact final PR head CI must
pass before review handoff. Original60-minute clock16:08:40UTC: ZIP/member
readback finishes38.34min; local sidecar handoff42.45min. 8,908 observed samples,
zero actual guard breaches,4.29GiB peak RSS; idle repair gaps263.62/255.75s
are disclosed/charged, not whole-clock continuous monitoring. M1/#218 untouched.

**Locally verified evidence, upload acceptance pending:**
[v050-readiness-M4-20261009.zip](https://drive.google.com/file/d/1l46JTqm6Ue1F-wmrJpwX2BVmNi3nsh_E/view),
Drive ID `1l46JTqm6Ue1F-wmrJpwX2BVmNi3nsh_E`, **11,582,798bytes**,
SHA256 `a5df66f6cdde85d7659cc62b4152bc198ee4de0ae57ae19470813fea245e7903`;
embedded `ARCHIVE-MANIFEST.json` SHA256
`e60e4befe3dbf0fff4395bc246be1fc9b8b18039d52373bc75a38da9e23d8852`, **61members**, each size/SHA256 locally readback-verified.
[Archive receipt](docs/releases/v0.5.0/verification/archive-receipt.json).
Designated [PR220 folder](https://drive.google.com/drive/folders/1vmo9C77ItKIF66CHCFvaGuFXV3jQezd3),
ID `1vmo9C77ItKIF66CHCFvaGuFXV3jQezd3`, Research-Cloud parent
`188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`;
native destination `~/Local/Research-Cloud/PR-220-v050-release-readiness/`.
A single immediate [direct-folder cloud listing](docs/releases/v0.5.0/verification/cloud-listing.json)
shows exact archive ID/name/size in the requested folder. **Native uploaded/no-pending/
no-conflicts acceptance remains unchecked; upload-pending cleanup handoff remains.**
No remote evidence-ZIP download/readback claim. Initial #207 dataless read initiated
hydration without completing fresh whole-ZIP verification. No upload wait/deletion.

**Post-seal lifecycle sidecars:** same native folder, `post-seal-sidecars/`,
[Drive subfolder](https://drive.google.com/drive/folders/124UdJjb1y903atEATSiiLrXsn4KfQBXQ),
ID `124UdJjb1y903atEATSiiLrXsn4KfQBXQ`.
[Size/hash/restoration paths](docs/releases/v0.5.0/verification/sidecars.json),
[local staged readback](docs/releases/v0.5.0/verification/sidecar-readback.json).
Root `SIDECAR-MANIFEST.json`: 1981bytes, SHA256
`d75824d4ac938fccbed65322265a7e7a3470e5e9ed990b92c14013b38a255c65`. Sidecars retain archive-receipt.json, failure-closeout.json,
resources-summary-closeout.json, full resources-closeout.jsonl and closeout-operation.log.
Root `LOCAL-HANDOFF.json` matches [receipt](docs/releases/v0.5.0/verification/local-handoff.json).
After ZIP integrity passed, a controller/child receipt-name collision failed
bookkeeping; normal controller completion is not claimed. Reviewed distinct
archive-process naming plus real subprocess regression fixes it. ZIP remains
immutable; no archive/model/replay rerun. Sidecars/native acceptance are pending
owner/later-agent review, not part of the immutable ZIP manifest.

**Preserved failures/partials:** initial offloaded #207 whole-ZIP interruption;
source-bound same-clock retained-input repair; extra browser start/one decision;
SCP completion file exposed empty→JSONDecodeError; reviewed audit/archive-only
continuation; post-seal receipt collision and corrected read-only final resource
probe. Initial/main/source/guard logs and private deal/sampling journals are in
ZIP or explicitly indexed sidecars. No failed play rerun or selected outcome.

**Required model dependency, not duplicated in this ZIP/Git:** original #207
seed2026100601 1B average,1,173,264,021bytes, SHA256
`47d493c2ca0a750ffec8ba5490bd8fdec0a582e0cf2fe3e4309868f6ae620fa9`.
Canonical allocated M4 path
`~/Local/hu100-1b-growth-20261008/results/hu100-1b/training/1000000000/average.gz`.
Existing [accepted #207 archive](https://drive.google.com/file/d/1iowJoQBQqB3tLRnU6GD0JcniF0qDIvgj/view),
member `research/training/1000000000/average.gz`;
whole/manifest/checkpoint hashes and restoration provenance are in
[preparation manifest](docs/releases/v0.5.0/PREPARATION_MANIFEST.json) and
[actual retrieval receipt](docs/releases/v0.5.0/verification/retrieval.json).
Use [reproducible retrieval/package/install commands](docs/releases/v0.5.0/INSTALL.md)
at exact package source155356b. Translation512states/128events is identity-bound.
Keep canonical #207 input, candidate/retrieved copies and open PR220 root
`~/Local/v050-readiness-20261009/`; do not treat them as cleanup candidates.

For evidence restoration, download the ZIP to a fresh ignored nonsynced root;
verify whole/manifest/member identities before use (no automatic relaunch):

```sh
python3.11 - <<'PYRESTORE'
import hashlib,json,shutil
from pathlib import Path
from zipfile import ZipFile
archive=Path('results/retrieved/pr220/v050-readiness-M4-20261009.zip')
destination=Path('results/retrieved/pr220/restored-evidence')
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        while chunk:=f.read(1024**2): h.update(chunk)
    return h.hexdigest()
assert digest(archive)=='a5df66f6cdde85d7659cc62b4152bc198ee4de0ae57ae19470813fea245e7903'
destination.mkdir(parents=True,exist_ok=False)
with ZipFile(archive) as z:
    raw=z.read('ARCHIVE-MANIFEST.json')
    assert hashlib.sha256(raw).hexdigest()=='e60e4befe3dbf0fff4395bc246be1fc9b8b18039d52373bc75a38da9e23d8852'
    for member in json.loads(raw)['members']:
        target=destination/member['path']
        assert target.resolve().is_relative_to(destination.resolve())
        target.parent.mkdir(parents=True,exist_ok=True)
        with z.open(member['path']) as source,target.open('xb') as out:
            shutil.copyfileobj(source,out)
        assert target.stat().st_size==member['bytes'] and digest(target)==member['sha256']
    (destination/'ARCHIVE-MANIFEST.json').write_bytes(raw)
print(destination)
PYRESTORE
```

Restore sidecars separately from their Drive subfolder into a fresh ignored path
preserving recorded relative names; verify SIDECAR-MANIFEST's pinned digest, then
each sidecar's byte count/SHA256 from the linked compact manifest. Evidence restores
journals/sources/environment/metadata, not the model; restore that independent #207
member with its pinned helper. Candidate package can be reproduced from source155
and exact model bytes; frozen/readiness sources are deliberately distinct.

Owner/later agent completes native/cloud sidecar upload acceptance and dependency
review. Originals, synced archives, active inputs and shared Git are retained;
no cleanup deletion is authorized by this open PR handoff.

## M1 inactive worktree retirement — October 9, 2026

Owner-authorized cleanup retired **57 worktrees** unused for 24 hours after active/open-PR, process, thread and dependency review. **17.428 GB measured removal-batch reclamation /30.323 GB free** immediately afterward. Source commits and branches remain in shared Git. [Receipt and accepted archives](docs/artifacts/m1-worktree-cleanup-20261009.md) · [compact restoration locators](docs/artifacts/m1-worktree-cleanup-20261009-locators.md) · [complete path/member/stat receipt](https://drive.google.com/file/d/1J1OsjpghvHUmhxSEnmdkpnzqChKSCNmb/view?usp=drivesdk) (7,561,003 bytes, SHA256 `edf33765bf1ac80faec1da8419bfbca79dca5c642078aa935c431b3e94d41379`).

Twelve merged-PR evidence roots are now retired with current native/cloud upload acceptance. New immutable snapshots preserve previously unarchived PR193 spectator and PR174 Luna-versus-Shield evidence, PR199 publication copies, and late metadata for #105/#109/#112/#166/#188/#190/#200/#201/#202. PR190/PR202 primary members reuse existing confirmed archives and manifests; changed/late records are sealed separately. Their archived failures, private journals, input/model locators and restore commands remain available through the receipt. Expired local test tokens and disposable isolated browser state are excluded; the original Luna agent rollout outside the worktree is untouched. The PR174 snapshot includes its exact model copy, independently of the historical PR171 local locator.

All new archive/member bytes passed local readback; native uploaded/not-uploading/no-conflict/not-trashed status and independent cloud ID/name/size/parent/private permissions match. Confirmed Drive uploads were trusted without remote downloads or repeated old archive/member audits. Active/recent/dirty roots, #218 and its dependencies, maintained configuration/runtime references, shared Git and synced files remain protected. Two otherwise old roots remain for maintained dependencies. Earlier campaign statements that local roots were retained or upload acceptance was pending are dated history; this receipt is the current cleanup/restore record for the selected paths. No unattended cleanup was scheduled.

## PR215 HU100 independent stages — science complete, October 9

[PR215](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/215),
`feature/hu100-independent-seed-stages`, completed from current-main base
`6e18043317817080fd38f400c5366fbf18fc6b53`. The owner subsequently requested
merge after the reviewed head passed all five checks; earlier unmerged handoff
instructions are superseded. Current host status is authoritative.
[Protocol](docs/hu100-independent-stages.md),
[results/costs/remaining questions](docs/reports/hu100-independent-stages.md).
Scientific source `1d862d6f9ea2e5e56b23c84cac94561103b5da11`; unchanged #207
binary `7650ad60bbf2437622ea3c39d37c7d56686d00bac11680e44a6e47dab509a262`,
actual native source `bd0e7a417064f736091dc2b667954b50becb4b69`.

Both fresh lineages retain fully audited recovery/current/average endpoints:
seed2026100901 at39,439,801 /1,000,000,506 nodes; seed2026100902 at
39,440,603 /1,000,001,141 nodes. Cost-only32/512-block calibration and exact
actual #211 partial resume compatibility pass. Fresh final root2026100911013,
4,096 blocks/opponent,409,600 unique primary hands; all replay/reproduction and
strict recount complete. Loose growth and pot translation repeat with practical
support in all3 fixed lineages. Tight growth for seed2026100902 is inconclusive
under the fixed adjusted interval: +32.54 [−5.11,70.20] BB/100. Eight/nine formal
contrasts pass; **recipe qualification is not established**, with no sample
extension, release or automatic continuation.

M4 clock10:34:33–12:41:15UTC, **7,602.223s /2h06m42s**, original hard deadline
16:34:33UTC. Fixed baseline and all guards unchanged; peak family5.11GiB,
maxswapgrowth592,246,210.56bytes, minfree75%, minimumdisk64.75GiB; no breach.
Preparation source-binding failure, its independently reviewed repair and
charged370.968s adjacent-stream gap remain preserved. No whole-clock continuous
sampling claim; scientific stages/packing have observed coverage. A harmless
read-only empty-telemetry probe failure is preserved separately.

**Accepted primary archive:**
[hu100-independent-stages-M4-20261009.zip](https://drive.google.com/file/d/1gNvm6C1lkaxu1M82pVfcsoaYrOlYsYT9/view),
ID `1gNvm6C1lkaxu1M82pVfcsoaYrOlYsYT9`:
`hu100-independent-stages-M4-20261009.zip`, **15,801,035,296bytes**, whole SHA256
`b0be9e7b2b7ad42b40fea6e95977f21f42c9aac4848c75f5a691448f41436edc`.
Embedded `ARCHIVE-MANIFEST.json` SHA256
`53cc1f8e058ea81e8141f50f3a111f8767908a4ee44d8728353dec4f8f44c4ad`:
**1,422 unique members locally readback-verified /30 hardlink aliases**.
Confirmed Research-Cloud [PR215 folder](https://drive.google.com/drive/folders/1hsyFliTReRUZE69hmXAotdzLwIjJpYLU),
ID `1hsyFliTReRUZE69hmXAotdzLwIjJpYLU`, parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`;
native destination `~/Local/Research-Cloud/PR-215-HU100-independent-stages/`.
[Native uploaded/no-pending/no-conflicts](docs/reports/hu100-independent-stages-artifacts/native-upload-status.json)
and [independent cloud ID/name/size/parent confirmation](docs/reports/hu100-independent-stages-artifacts/cloud-acceptance.json) agree.
Remote bytes not downloaded/verified.
[Local receipt](docs/reports/hu100-independent-stages-artifacts/archive-receipt.json),
[required asset identities](docs/reports/hu100-independent-stages-artifacts/model-index.json)
name all12 new checkpoint/current/average members, their canonical alias members,
byte counts/SHA256s, old #207 averages, #211 partial, native binary/source and
strict result. Actual new averages are canonical snapshot members; **do not
assume `zipfile -e` recreates training aliases**. Restore with the pinned helper.

Using the project Python 3.11 environment, after downloading this archive into
a fresh ignored nonsynced root, this command
verifies whole/manifest/member hashes and restores all canonical bytes plus
aliases without overwrite or automatic science:

```sh
python -m scripts.restore_hu100_staged_archive \
  --archive results/retrieved/pr215/NEW_ROOT/campaign.zip \
  --destination results/retrieved/pr215/NEW_ROOT/unpacked \
  --archive-sha256 b0be9e7b2b7ad42b40fea6e95977f21f42c9aac4848c75f5a691448f41436edc \
  --manifest-sha256 53cc1f8e058ea81e8141f50f3a111f8767908a4ee44d8728353dec4f8f44c4ad
```

For a selective recovery, add e.g.
`--member research/training/2026100902/terminal/checkpoint.gz`
and `--member research/training/2026100902/terminal/average.gz`; the helper
extracts the average's canonical snapshot and recreates the requested alias.
Use each other exact member from the asset index for its corresponding retrieval.
Source/configs retain original path identities; resolve retrieved assets by their
pinned SHA256 when adapting a separately authorized run. Never relaunch the
one-use controller or overwrite an active input automatically.

**Accepted M1 closeout metadata:**
[hu100-independent-stages-M1-metadata-20261009.zip](https://drive.google.com/file/d/1B3LqWZyeg-nRdXtIyqqK-vHTQ8j1fyKU/view),
ID `1B3LqWZyeg-nRdXtIyqqK-vHTQ8j1fyKU`, same PR215 folder/parent:
**939,179 bytes /147 readback-verified members**, whole SHA256
`7cc076f20ed95ad2d844a820ecec3698f5b1096b14b2f1a5b5b7c8c0b109f2f9`;
embedded `ARCHIVE-MANIFEST.json` SHA256
`4abec5dc49f7ec20c39728fc139ef637a9d6149a8094b82127d2c57b5e542140`.
[Local seal](docs/reports/hu100-independent-stages-artifacts/metadata-archive-receipt.json),
[native uploaded/no-pending/no-conflicts](docs/reports/hu100-independent-stages-artifacts/metadata-native-upload-status.json),
[independent cloud ID/name/size/parent](docs/reports/hu100-independent-stages-artifacts/metadata-cloud-acceptance.json).
Full closed guard stream is `research/coordinator/m4-closeout/continuous-resources.jsonl`;
full result is `research/coordinator/result.json`; scientific review and dated
report/index snapshots are under `research/closeout-snapshot/`. Exact member
bytes/hashes are in the embedded manifest. For retrieval, download into a fresh
ignored nonsynced root and use the same helper:

```sh
python -m scripts.restore_hu100_staged_archive \
  --archive results/retrieved/pr215/NEW_METADATA_ROOT/metadata.zip \
  --destination results/retrieved/pr215/NEW_METADATA_ROOT/unpacked \
  --archive-sha256 7cc076f20ed95ad2d844a820ecec3698f5b1096b14b2f1a5b5b7c8c0b109f2f9 \
  --manifest-sha256 4abec5dc49f7ec20c39728fc139ef637a9d6149a8094b82127d2c57b5e542140
```

Metadata source snapshot `4c0607dcc178bde19559928dc02bc16361cce8ce`; M4 science
remains frozen at `1d862d6f9ea2e5e56b23c84cac94561103b5da11`. M1 seal takes0.861s,
no additional M4 scientific work. Later storage acceptance/review/CI receipts
remain in Git; archived pending statements are dated snapshots. Remote bytes
not downloaded/verified. Protected:
M4/M1 `~/Local/hu100-independent-seed-stages-20261009`, ignored coordinator,
all PR207/PR211 original models/failures, PR207 native/environment dependencies,
sharedGit and other agents' inputs. All originals remain; this campaign and its
future inputs are retained after upload acceptance and merge. No cleanup or force
execution/offloading. [Final storage/evidence review](docs/reports/hu100-independent-stages-artifacts/final-storage-review.json)
passes with no blockers. Scientific and integration reviews pass; 38 focused
post-merge regressions pass. Exact final-head host CI is checked before ready
status; final statuses remain on PR215. The owner subsequently authorized merge; that
instruction supersedes the initial unmerged handoff.

## PR211 HU100 independent-seed qualification — time-capacity stop, October 9

[PR211](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/211),
`feature/hu100-seed-qualification`: [protocol](docs/hu100-seed-qualification.md),
[report](docs/reports/hu100-seed-qualification.md),
[measured quote](docs/reports/hu100-seed-qualification-artifacts/measured-quote.json).
Fixed scientific source `b51db57c402df116e3acc370b9f3247b1cea1ac2` and native
binary `7650ad60bbf2437622ea3c39d37c7d56686d00bac11680e44a6e47dab509a262`.
Guarded M4 attempt08:41:17–08:54:56UTC (819.08s), original hard deadline14:41:17.
New3,000,000,000-byte swap-growth guard retained one stable baseline; no breach.
The conservative full4096-block quote is13.47h (diskpasses), above6h;8192is20.11h
and alsofailsdisk. Valid time-capacity stop before maintraining/finalplay.
Seed2026100901:1,000,373nodes/465,321entries, fullaudit; **not39.4M or1B**.
Seed2026100902notstarted. Sixteen-block three-arm pilots replay/reproduce,
costonlyinspected. No qualification/effect estimate/training-seed variation,
changedrecipe/release/deepertraining/automaticcontinuation or merge.

**Accepted primary research archive:** [hu100-seed-qualification-M4-20261009.zip](https://drive.google.com/file/d/1MkVUkiRMZE_7UK790J7Pu6ObfPw8gMtr/view?usp=drivesdk),
ID `1MkVUkiRMZE_7UK790J7Pu6ObfPw8gMtr`, [folder](https://drive.google.com/drive/folders/1vpe-6BJBmMfX3S0HlIJaoO6plkYee5L7)
ID `1vpe-6BJBmMfX3S0HlIJaoO6plkYee5L7`: **6,655,236,484bytes/331verifiedmembers**,
wholeSHA256 `2357e9eb3e74df35ee9f4c3421812ef77bd90e0e59e7de0a2e6c087928835e5e`.
Embedded `ARCHIVE-MANIFEST.json` SHA256
`707e95387d56c1134b9f243ae1bbc10c2820965f0e15ffd746258537f2ba9783`.
[Local whole/member verification](docs/reports/hu100-seed-qualification-artifacts/archive-receipt.json),
[native uploaded/no-pending/no-conflicts](docs/reports/hu100-seed-qualification-artifacts/native-upload-status.json)
and [independent cloud ID/name/size/parent acceptance](docs/reports/hu100-seed-qualification-artifacts/cloud-acceptance.json)
agree. Remote bytes were not downloaded/verified. All originals retained;
no deletion inside or outside synced folders by this task.

|Retained new partial asset/member|Bytes|SHA256|
|---|---:|---|
|`research/training/2026100901/pilot/average.gz`|10,849,383|`25e92cab51f815f88b416d0388c6c2f7f52aedcfcddc4a6d4d355eafbd72eabc`|
|`research/training/2026100901/pilot/checkpoint.gz`|15,192,117|`3f5fbc769bf59363b7558af61b59e413cfff7b8472c02c6d4e3aa4b66f11d0ec`|
|`research/training/2026100901/pilot/current.gz`|11,309,685|`356a60a120a0fd9fe55b758e8e7b3d739e38ea5517bad450779987f3d48f74ea`|

Copied fixed #207 input averages are members `research/inputs/early/average.gz`
(193,277,097bytes,`ba62d13536120a9d549f2f3ff84bcb2a96fbd8143ac2fc8477addab368dee0c4`)
and `research/inputs/terminal/average.gz` (1,173,264,021bytes,
`47d493c2ca0a750ffec8ba5490bd8fdec0a582e0cf2fe3e4309868f6ae620fa9`).
[Retrieval receipt](docs/reports/hu100-seed-qualification-artifacts/retrieval.json)
binds exact copies of retained original averages to merged #207's model index/full
audits and unchanged old archive/member pointers. The offloaded #207 ZIP was not
read/hydrated; no restart, archival retry or evidence mutation there.
`research/source.tar`, `research/bin/hu20-trainer`, `research/environment.json`,
`research/pilot/`, `research/pilot-reproduction/`, `research/training/`,
`research/recovery-fixture/`, `research/operations/` retain source, tools, allraw
pilot actions/probabilities/replays/reproductions, RNG/recovery, audits and costs.
The prefix snapshot `research/archive-monitor-snapshot.jsonl` freezes complete
continuous-resource rows before packing; postpack/archive lifecycle, resources,
upload acceptance and evidence review stay compact in Git. Setup refusal log and
capacitystop are in `research/preparation/` and `research/capacity-stop.json`.

Restore manually into a fresh ignored nonsynced root: download the pinned Drive
ID to `results/retrieved/pr211/NEW_ROOT/campaign.zip`; run
`shasum -a 256 results/retrieved/pr211/NEW_ROOT/campaign.zip` and require the
wholehash above; use `python3 -m zipfile -e results/retrieved/pr211/NEW_ROOT/campaign.zip results/retrieved/pr211/NEW_ROOT/unpacked`;
verify embeddedmanifest hash and every required member's size/SHA256 before use.
For example hash `unpacked/research/training/2026100901/pilot/checkpoint.gz`
against the exact partialcheckpoint pin above. Restore frozen source separately;
never automatically relaunch the one-use campaign or overwrite an active input.

Protected active/local roots: M4 `~/Local/hu100-seed-qualification-20261009`,
M1 `~/Local/hu100-seed-qualification-20261009` and its ignored coordinator;
#207 `.venv`/native source/binary and sharedGit. PR211 remains open/unmerged, so
upload acceptance grants no cleanup of this root or dependencies.
Recommendation: HU100 seed qualification remains unanswered; improve measured
pipeline costs before a separately authorized complete campaign. Independent
[end evidence review](docs/reports/hu100-seed-qualification-artifacts/evidence-review.json)
passed exact1219e9a with no open findings; final-head CI is recorded on the live PR.

### Historical preparation refusals (superseded by execution above)

## HU100 independent-seed qualification preparation — October 9, 2026

**Live execution supersedes the dated preparation refusals below:** owner
authorized launch; exact source `b51db57c402df116e3acc370b9f3247b1cea1ac2`
passed independent review. M4 clock08:41–14:41UTC,301stable samples,
normalpressure/86%free/AC/about110.5GiBdisk. The bounded first-seed pilot saves
1,000,373actualnodes/465,321entries; main qualification is not yet admitted.
New root `~/Local/hu100-seed-qualification-20261009`, #207 `.venv`/binary/source
and sharedGit are active dependencies; preserve all. Old early/terminal averages
were copied with exact merged-index byte/SHA256/full-audit binding; archive
member pointers remain unchanged and the offloaded ZIP was not hydrated.
No1Bnewseed/finaloutcome/cloudarchive acceptance or recipe qualification is
claimed. Later outcome/archive receipts will replace this live snapshot.

[PR211](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/211),
`feature/hu100-seed-qualification`, [prospective protocol](docs/hu100-seed-qualification.md),
[blocked preflight report](docs/reports/hu100-seed-qualification.md) and
[compact live status receipt](docs/reports/hu100-seed-qualification-artifacts/preflight.json).
**Storage planning:** [full inventory estimate](docs/reports/hu100-seed-qualification-artifacts/storage-planning-20261009.json)
requires 110 GiB free at 4,096 blocks or 130 GiB at 8,192, versus latest
29.448 GiB free (80.552/100.552 GiB additional). Fixed snapshots and variable
raw traces are separated; originals plus archives, reserves and the floor are
included. ZIP directory/small manifest only read, pinned manifest SHA matches;
no model/raw/whole ZIP scan, extraction/copy/mutation/cleanup. This is a
conservative planning estimate, not final pilot/time admission or new evidence
archive; it supersedes the prior model-only planning target below.
**October 9 05:46 UTC refresh:** [readiness/disk reference](docs/reports/hu100-seed-qualification-artifacts/readiness-20261009.json)
confirms #207's separately reviewed local archive/failure/evidence closeout
resolved, upload acceptance owner-delegated and final dependency CI pending
at that dated snapshot. Later final green CI admitted #207 merge `6e68bc9`,
now integrated here with its restoration index and evidence preserved.
Fresh M4 free disk is 23.841 GiB; saved model originals plus one archive copy
at #207's reference sizes and the fixed floor require 32.865 GiB, **9.024 GiB
short before inputs/raw evaluation/reproduction/partials/headroom**. This is
not a full quote or a guaranteed lower bound for new seeds. No dependent
computation, model/ZIP read, copy or cleanup started; all prior evidence stays.

Historical initial refusal: #207 was open/draft with unresolved archive
swap stop and no accepted archive/final evidence closeout. Its fixed science
remains in its [PR/report](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/207).
The incomplete M4 synced ZIP remains 3,354,661,317 bytes/mtime 1791496020;
all originals and the failure latch are preserved. No copying/retry/cleanup or
new swap baseline. Brief idle-host snapshots are not stable campaign admission.

Preparation fixes fresh seeds 2026100901/2026100902 alongside #207 seed
2026100601, with prospective early/1B comparisons and one six-hour budget.
The owner's subsequent swap-growth guard is 3 GB (3,000,000,000 bytes) above
this new campaign's fixed admission baseline; #207's historical stop persists.
No new models/raw research payloads/archives were created; archive IDs, accepted
member paths/hashes, upload evidence and retrieval commands for this campaign
are **not yet available**. Do not use #207's partial ZIP as a restoration source.
Measured full quote and execution remain gated on disk capacity and fresh
stable/exclusive admission; the new PR
stays unmerged, without an automatic launch or release recommendation.

## Storage vacuum — October 9, 2026

Owner-requested cleanup removed **392 M4 paths /6.014 GB logical** and **41 M1 paths /1.098 GB logical**, after fresh merged-PR/upload acceptance and dependency checks. Measured removal-batch free gains **6.035 GB M4 /1.086 GB M1**; immediate free space **31.619 GB /35.481 GB**. Removed archived #197/#200/#203/#204 inactive pilot/per-panel copies and raw final/reproduction traces on M4; archived #165 inactive pilot/arena copies and #208 closeout staging/duplicate ZIP on M1. Canonical recovery/model inputs, shared Git, open #210–#213 roots/dependencies and **entire #207 root** remain protected.

[Cleanup/restoration guide](docs/artifacts/storage-vacuum-20261009.md) · [compact measurements](docs/artifacts/storage-vacuum-20261009.json) · [full exact-path/member/hash restoration receipt](https://drive.google.com/file/d/1KJU6cRbeHcuBv6asxGcMxZIQv79znWcx/view?usp=drivesdk). Current native uploaded/no-pending/no-conflicts/exact-size and independent cloud ID/name/size/parent agree for all eight canonical archives. Existing manifests, recorded sizes/stat/modification history and provenance were used without archive downloads or repeated payload hash audits. Receipt upload/metadata readback accepted. Historical retention notes are superseded only for these exact paths; no synced deletion/offloading, process interruption or unattended cleanup.

## PR212 retained HU100 terminal average retrieval — October 9, 2026

[PR212](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/212)
remains open and unmerged. #207's reviewed head is now
`fbe19c17f0fbd474e5ea26393cc16c9ddeafaf27`, ready for merge after CI; its repaired
closeout supersedes the earlier fixture snapshot's retrieval blocker below.
Connected Drive confirms [retry ZIP `1iowJoQBQqB3tLRnU6GD0JcniF0qDIvgj`](https://drive.google.com/file/d/1iowJoQBQqB3tLRnU6GD0JcniF0qDIvgj/view)
in [folder `1qhlOHmphBGSFfiM82S7T4B_KhdabyRUS`](https://drive.google.com/drive/folders/1qhlOHmphBGSFfiM82S7T4B_KhdabyRUS),
matching name `hu100-1b-campaign-M4-retry-20261009.zip`, **20,517,119,304 bytes**.
Current M4 Foundation status is uploaded=true/uploading=false, no reported upload
error, non-nil zero unresolved NSFileVersion conflicts. Whole archive SHA256
`ba3e82d8fa79be32d445c54eb240069c4a717cb75af9713f3eaf7ac86364fddf`
and embedded `ARCHIVE-MANIFEST.json` SHA256
`609d4899a363b384aa58b0daaef2ff85f2bcae7b135c2a4e3604813fc4182d58`
were freshly verified read-only before streaming selected member
`research/training/1000000000/average.gz` to M1. **Remote cloud bytes were not
separately downloaded**; native acceptance and independent cloud metadata checks
are distinct from the existing canonical archive's byte/member verification.

The selected **1,173,264,021-byte** model verifies SHA256
`47d493c2ca0a750ffec8ba5490bd8fdec0a582e0cf2fe3e4309868f6ae620fa9`
at `/Users/dberweger/Local/hu100-local-runtime/models/retrieved/pr207-20261009/average.gz`.
Retrieval helper, remote verification log and resource receipt are retained at
`/Users/dberweger/Local/hu100-local-runtime/results/hu100-retained-smoke/`.
Exact command from that worktree:
`/Users/dberweger/Local/deepcfr-texas-no-limit-holdem-6-players/.venv/bin/python results/hu100-retained-smoke/retrieve_pr207.py`.
The helper performs read-only SSH streaming from the fully allocated canonical
M4 Research-Cloud ZIP, checks archive/manifest/member pins, creates a fresh ignored
target and enforces total swap <3,000,000,000 bytes and a 15.5-GiB M1 disk floor.
It is retained for archival provenance; future retrieval may instead download the
same pinned Drive ZIP and verify those hashes before extracting the named member.
No original, synced partial or other campaign dependency was changed. No cleanup
or forced offloading is authorized. Runtime evidence and these active dependencies
remain protected while PR212 is open; runtime archive closeout remains pending.

Retained runtime source `8f90697c` (full revision in the
[compact verification receipt](docs/reports/hu100-runtime-retained-verification.json))
passes **80 complete 100BB hands** through HTTP: 20 human-seat plus 20 spectator
per translation setting. Four new successful HTTP workers per setting recovered
durable state; two lost-reply retries were identical across different PIDs.
Both settings cover off-menu 550 raises and all-in calls, with eight translated
witnesses in the enabled human-seat run. Translation-disabled human hands have
no all-in calls; the spectator provides that coverage. Policy-reproducing journal
audits and independent evidence review pass, with no open findings. Of 593 HTTP
responses, 589 succeeded and four were expected identity/configuration rejections.
Load took 230.97 seconds with warmed filesystem cache; one validated compact
model was inherited by workers, so this is not separate cold-CLI-start evidence.
Sampled summed fork RSS peak 2.554 GB (shared pages may be counted twice), maximum
total swap 1.606 GB, minimum disk 34.696 GB; all guards passed. A missing declared
psutil dependency and a pre-hand helper lookup defect are preserved in the same
ignored root with the stopped-load receipt; no retained hand failed. Model,
raw HTTP/private journals, helpers, resource samples and failures remain indexed
by path/size/SHA256 in the compact receipt. Final run and workers are stopped.

## PR212 HU100 local-runtime fixture verification — October 9, 2026

[PR212](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/212)
is open; retain its isolated worktree and dependencies. Source branch
`feature/hu100-local-runtime`, implementation base `a2ee720a81070f2b6b7b7c711bb5732e84aad8cf`
plus the reviewed final protocol/validation changes. The completed local browser
fixture at `/Users/dberweger/Local/hu100-local-runtime/results/hu100-runtime-smoke/`
retains generated miniature averages, its server helper and human/spectator SQLite
journals. [Compact receipt](docs/reports/hu100-runtime-fixture-verification.json)
records every file's bytes/SHA256 and independent replay of two complete 100BB
hands. It includes the initial Host rejection and corrected loopback navigation;
no hand failed. The fixture server is stopped.

This is test-fixture evidence, not retained #207 model qualification, training or
a benchmark campaign. No research binary/database is committed. Archive closeout
and an actual Research-Cloud folder/archive ID are pending while this PR remains
open; no upload, retrieval or deletion is claimed. Preserve the local root until
its owning PR permits closeout under `docs/artifact-storage.md`. The owner-approved
swap cap is 3 GB. At this earlier fixture snapshot #207 was draft/open at
`f0ff3c1ffc4f0002a0c7ab22751d212aa76cdda3`;
its unaccepted partial archive is not a retrieval source and M4 remains untouched.
The exact required policy pin and gated follow-up are in
[the local-play guide](docs/hu100-local-play.md).

## PR208 HU20 turn-search stackoff diagnosis — October 8, 2026

[PR208](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/208) · [report](docs/reports/hu20-search-stackoff-diagnosis.md). Final recorded-hand diagnosis on M1; scientific implementation/review `84b1048de1c68678451235859e4027877b771d55`, fresh main base `9da625f`, later #209 metadata integrated. All 3,072 selective hands /9,552 decisions replay exactly; nine original-request-matched offline solves reproduce recorded probabilities with error 0.0. Joint −10.35 BB/100, 13-panel adjusted interval [−22.99,+2.29]: plausible regression, not established. No large opposing late bets occur. Re-solves expose mis-modeled value callers and future folds, alongside heterogeneous missed-value/runout contributions. No new arena/sweep/training/default/native-trainer change or M4 use. One independent review clears all scientific calculations; ten focused tests pass. Fresh unchanged-search 1,024-block confirmation is [quoted on PR](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/208#issuecomment-6068694013) at 8–12 M1 hours, hard 12-hour cap, awaiting owner chat go; not run or scheduled.

Accepted [Research-Cloud folder](https://drive.google.com/drive/folders/11xBCanng_d4J8Bx5f3gNKyU2nnB6pCZP), parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`, native `~/Local/Research-Cloud/PR-208-hu20-search-stackoff/`. Primary [hu20-search-stackoff-diagnosis-M1-20261008.zip](https://drive.google.com/file/d/1-6l6MbF3pkPSWZe_9V6kJHAYp2H7lHJg/view): **38,472,050 bytes /224 member files**, SHA256 `1e98fd14cf6d5a62b05292f820b9ef2bc4b82d74b345f8da535d0cacf3c6aa71`; embedded `RESEARCH_MEMBER_HASHES.json` SHA256 `4f66b64cc0670e4cb86c17bbbc446976239eafee1671dd5275b1751defc6ea16`. Every local member and whole ZIP/native copy verifies. Current native uploaded=1/uploading=0/conflicts=0 and independent cloud ID/name/size/parent agree. **Remote derived-archive bytes were not separately downloaded.** [Archive receipt](docs/reports/hu20-search-stackoff-diagnosis/archive-receipt.json) · [separate native/cloud acceptance](docs/reports/hu20-search-stackoff-diagnosis/archive-acceptance.json).

Accepted late [hu20-search-stackoff-closeout-M1-20261008.zip](https://drive.google.com/file/d/1uFiVmE1rjIQ46YpzH6bJLKWV-xcd9DmU/view), **157,012 bytes /34 payload members**, SHA256 `ef4b3685a46a89222d57fca8c36c773b58dd829f42dd74c2494767957374fd02`; embedded `RESEARCH_MEMBER_HASHES.json` SHA256 `8e6f7e3daabc6dae63b00eb8501b68ddfc5d98a0dc3048ec192e952d7d24c31d`. Same native folder; all local members/whole ZIP/native copy verify, native uploaded=1/uploading=0/conflicts=0 and independent cloud ID/name/size/parent agree, no remote bytes downloaded. [Receipt](docs/reports/hu20-search-stackoff-diagnosis/metadata-archive-receipt.json) · [acceptance](docs/reports/hu20-search-stackoff-diagnosis/metadata-archive-acceptance.json). Preserves completed main archive/copy guards and late setup failures, primary acceptance, exact-path cleanup, compact provenance/review/report/index snapshots and operational helpers. Restore by its pinned ID/hash with the same member procedure. Own metadata creation/copy guards and self-indexing acceptance remain local/checked-in closeout receipts; no science is rerun or archive rebuilt.

Primary members include `analysis/{selective-hands,contrasts,summary,lbr-scope,native-pressure-scope}.json`, `offline/range-rows/`, all nine local `offline/solves/<id>/{request.json,profile.jsonl,response.jsonl,receipt.json,manifest.json}`, selected frozen `offline/requests/`, provenance, source/tests/report snapshots, independent review and all scientific failures/guard logs. No bulky original compressed arena traces, model files or nested original tarballs are duplicated. Archive/report snapshots precede final self-indexing acceptance/cleanup and final-head CI; the checked-in receipts and live PR state are authoritative.

Restore primary outputs: download the pinned Drive file to a fresh ignored directory, verify `shasum -a 256 <zip>` against the hash above, then extract named members with `python -m zipfile -e <zip> <fresh-results-path>` and verify sizes/SHA256 against the embedded manifest. To re-run the scientific analysis, restore the original [PR166 ZIP](https://drive.google.com/file/d/1yfRZuDep2yOnAhZGylYSB4jXshTNzXmQ/view), 5,645,638,363 bytes /SHA256 `cac0d2a766a8d0276820662112b68bb12ffe3688b8597faa0f63d43a829b3a0e`, from folder `1iVCttvjpYo8X4jD9C3tcflLyT_Y9QBqO`. It was hydrated locally and whole-ZIP verified before any member extraction. Its native uploaded/no-pending/no-conflicts status and independent cloud metadata were freshly rechecked at closeout; no second remote payload download was used for acceptance. [Exact input/request/model provenance](docs/reports/hu20-search-stackoff-diagnosis/input-provenance.json) lists all 43 selected top-level members and nine nested original requests with bytes/hashes. Run `python -m scripts.run_hu20_search_stackoff_diagnosis restore --root results/<fresh-name> --archive <original-zip>`, then `analyze`, `retrieve` (same archive), `resolve` (pinned external binary) and `tests` with the same root. The wrapper applies nice-15, M1-only, ignored/non-synced root, 4 GiB family/pressure/reserve/swap/disk guards; AC is required unless the owner explicitly supplies the documented waiver.

All models come from original ZIP member `fixed-work-bundle.tar.gz` (**563,547,890 bytes**, SHA256 `ef03a73ae1ae7d6632821e2a06436962127bb77a1a883df877d98611f929a02b`), nested members below. `retrieve` verifies the outer member; `resolve` materializes only inference files and verifies their pinned hashes. No checkpoint is needed.

| Seed | Nested member | Bytes | SHA256 |
|---|---|---:|---|
| 2026093001 | `inputs/B-2026093001-500000000.average.jsonl.gz` | 73,289,592 | `f83d250e27d45d5e12434b90fb270c0217a329bb76e19e7d73bfcefd701c0aaa` |
| 2026093002 | `inputs/B-2026093002-500000000.average.jsonl.gz` | 72,263,239 | `8829d26430e6dc0c47d5e550ae1f8fcf6e99a28619c53b54097f51a9478f445d` |
| 2026093003 | `inputs/B-2026093003-500000000.average.jsonl.gz` | 71,845,946 | `c5fa910a1211c75996773cbf280650c94f47a13f83c0fd36d64be6647d100285` |

External tool remains a protected active dependency at `~/Local/hu20-fixed50-search-tool/harness/target/release/hu20-exact-flop-tool`, binary SHA256 `a172854c88e9ef17e61b30b8dce19b5570d765ed34e2ff533d8e4395b82776b1`; frozen `harness/src/main.rs` SHA256 `accb75a62abc6c8ee7c339cfd33ef6916f8e7e7b8d9752d5cdae6ab187b71e26`. The separately archived #166 fixed-work AGPL harness/source-build provenance is indexed elsewhere in this file and described in [its proposal](docs/hu20-fixed-work-arena-proposal.md); upstream stays `9d1509fe5077d019825f833eed04b16d342dfda1`. It was reused unchanged, not rebuilt or modified. Python/engine dependencies follow [development](docs/development.md).

Failures preserved: initial hydration timeout and whole-ZIP hash-gate failure during hydration, then verified complete restoration; AC admission stopped before any native solve, corrected to the owner’s explicit power waiver; LBR rival-first attribution and unsupported-row floor-analysis assumptions corrected without new hands; one test-fixture error corrected; final metadata wrong-suffix lookup and copy-helper module-path failure occurred before mutation and are receipted separately. Completed native solves were reused only after their member hashes verified; no failed arena hand was rerun.

[Own-extracted-copy cleanup receipt](docs/reports/hu20-search-stackoff-diagnosis/cleanup-receipt.json) records every removed absolute path, size/mtime/inode and exact restoration archive/member/hash. Under the task’s specific authorization, after the derived and original archives’ current acceptance and completed reviewer dependency clearance, only this PR’s `results/stackoff-diagnosis/{inputs,offline}/` copies were removed: **2,674,293,859 logical bytes**, measured free space **34,066,780,160→36,785,741,824 bytes**. No synced file was removed/evicted; the hydrated original PR166 ZIP, external solver, shared Git, all other PR roots and local derived/staging/guard/archive copies remain. No unattended cleanup follows.

## Storage vacuum — October 8, 2026

Owner-requested cleanup removed **154 M4 paths /23.868 GB logical** and **52 M1 paths /1.545 GB logical**, after fresh merged-PR/upload acceptance and dependency checks. Measured removal-batch free-space gains: **23.884 GB M4 /1.059 GB M1**; immediate free space **77.664 GB /41.343 GB**. Eight M4 completed nonsynced ZIP copies, archived PR202/PR205 outputs, and M1 archived PR201 copies/outputs were removed. All canonical synced archives, active HU100/turn-search/bucket work, recovery checkpoints, inputs, shared Git and uncertain files remain.

[Cleanup/restoration guide](docs/artifacts/storage-vacuum-20261008.md) · [compact measurements](docs/artifacts/storage-vacuum-20261008.json) · [full exact-path/member/hash/Drive restoration receipt](https://drive.google.com/file/d/1I-5Z5G7l26h3g37YwUndSgGWalx3vy4_/view). Current native uploaded/no-pending/no-conflicts status and cloud ID/name/size/parent agree for all nine canonical archives. Existing manifests/provenance and original path/size/modification history were used without archive downloads or repeated payload hash audits. Receipt upload and metadata readback accepted. Historical original-retention notes are superseded only for these receipted paths; no synced deletion/offloading, research-process changes or unattended cleanup.

## PR205 HU100 inference action translation — October 8, 2026

[PR205](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/205) · [protocol](docs/hu100-action-translation.md) · [report](docs/reports/hu100-action-translation.md). Frozen scientific source `809cf2d7d854037d2e7e4e21f037ec2b242024e9`; integration `f227283b3fb4ac3d7fcade21ad70f134c42630b4` only declares the exact installed psutil 7.2.2 monitoring dependency. Explicit off-by-default public-only translation; no native trainer edits, training, released default/web/HU20 changes, paid compute, release or cleanup. At fixed 2,048 blocks/opponent, pot_pressure translated minus disabled **+27.59 [−6.49,61.67] BB/100**, **inconclusive**; uniform fallback 18.87%→4.87%. Random and three on-menu controls have exactly identical hands. Source review clears; every final hand replays/reproduces under the original 1,832-second cap (287.32s actual), peak 1.537 GiB/no swap growth. Independent evidence review/final-head CI are required for merge; current PR state is authoritative.

Accepted [Research-Cloud folder](https://drive.google.com/drive/folders/1JjVFABkkmEE1o6AOs8RohZsH9RuS6baR), parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`, native `~/Local/Research-Cloud/PR-205-hu100-action-translation/`. Primary [hu100-action-translation-M4-20261008.zip](https://drive.google.com/file/d/1Lkme7gGFIsiCBkquKwt0gRgUIFFbCy7G/view), **2,913,785,691 bytes /600 verified members**, SHA256 `ec64da6df8249794d79efdc81667d6cafd47dbaad47519979e2140eec467e46d`; embedded `ARCHIVE-MANIFEST.json` SHA256 `4fde48650738581171866091fe3c1df823e11d669999f85ce47e96e1902810c8`. Whole ZIP, every member and native copy hash verify. Native uploaded=1/uploading=0/conflicts=0 and independent connector ID/name/size/parent accepted; **remote archive bytes were not separately downloaded**. [Local receipt](docs/reports/hu100-action-translation-artifacts/primary-archive.json) · [native/cloud acceptance](docs/reports/hu100-action-translation-artifacts/primary-acceptance.json).

| Required asset | PR205 primary member | Bytes | SHA256 |
|---|---|---:|---|
| #204 terminal average, 39,438,279 nodes | `research/retrieved/research/terminal/average.gz` | 193,277,097 | `ba62d13536120a9d549f2f3ff84bcb2a96fbd8143ac2fc8477addab368dee0c4` |

Original restoration uses accepted PR204 Stage 1 Drive ID `12LEcZWKJCwtTCCYcMxW578Gm3rDy9emK`, whole ZIP SHA256 `9f01443ef9008aa112112ca25bee71048f74bd07e5ebb9e364ce243efac22f4b`, manifest `681ca26c9f6b7fe4c25525786595ebc6423b809f4f84b87ac3fde2f9705d27ef`, member `research/terminal/average.gz` above. `python results/action-translation/restore.py` streamed that member after whole/manifest checks; [retrieval](docs/reports/hu100-action-translation-artifacts/retrieval.json) records exact paths/hash/live MERGED check. No recovery checkpoint is needed and no training is authorized.

Restore the PR205 ZIP by its exact Drive ID to a **new ignored nonsynced** path. Run `shasum -a 256 DOWNLOADED_ZIP` and require the whole hash above, then `python3 -m zipfile -e DOWNLOADED_ZIP results/retrieved/pr205/NEW_ROOT`. Require the indexed manifest SHA256, then every needed member's byte count/SHA256 before use. Frozen source at `research/source.tar`, original reviewed correction predecessor at `research/original-source.tar`; raw final options/audits/full repeats at `research/final/`; timing-only pilots at `research/{original-pilot,pilot}/`, roots 2026100820511/2026100820521, neither outcome set inspected. Final root 2026100820512 checked against every earlier HU100 schedule. Retained setup/source-review/CI failures and correction provenance are preserved; no final retries, pooling or extensions. Full guards/environment/pinned engine copies and archive/reproduction tools retained. Main ZIP seals science; later metadata seal records acceptance/closeout and supplies portable `tools/reproduce_translation.py` (see report's exact command). Originals remain at `~/Local/hu100-action-translation-20261008/`; no synced files deleted/evicted or other PR files changed.

Accepted later metadata seal: [hu100-action-translation-closeout-20261008.zip](https://drive.google.com/file/d/10HVBiSE7GjxwjryoIPeCFiTKcGccOYpV/view), **180,430 bytes /43 verified members**, SHA256 `665372a68685a533cc10b9b6502e4600bbb7ba7b6114aea0fd76d753a41f41f6`; embedded `ARCHIVE-MANIFEST.json` SHA256 `39e178ab26cb321099df0157cb8912ac5469f005729f62bb9a20109b62ca3bc8`. Same native/folder destination; every local member/whole ZIP/native copy verifies and uploaded=1/uploading=0/conflicts=0 plus independent connector ID/name/size/parent accepted. [Archive receipt](docs/reports/hu100-action-translation-artifacts/metadata-archive.json) · [native/cloud acceptance](docs/reports/hu100-action-translation-artifacts/metadata-acceptance.json) · [independent evidence review](docs/reports/hu100-action-translation-artifacts/evidence-review.json). Includes completed primary archive guards, acceptance, reviewer scripts/checks/witnesses/provenance, compact reports/index/roadmap/protocol, scientific source/tests, integration dependency pin, dated pre-final CI and portable `tools/reproduce_translation.py`. Restore by pinned Drive ID with the same whole/manifest/member procedure. Snapshots precede this self-indexing entry, own metadata guards/acceptance and final-head checks; later checked-in receipts and PR checks are authoritative. This metadata-only seal reruns no science, changes no deadline and downloads no remote bytes. All originals retained.

Accepted late receipt appendix: [hu100-action-translation-receipts-20261008.zip](https://drive.google.com/file/d/1hTwVMoCmksTJnMEvisAp7fQntpdSRU4R/view), **10,420 bytes /10 verified members**, SHA256 `66b12a742f3602b6423291466826b7f928371ca8e691b60cb2537355abab5b1f`; `ARCHIVE-MANIFEST.json` SHA256 `946197e694d98d45b17b977094f293924052a2c3572880ebb288d1533faa2741`. Same native/folder destination, full member/whole/native-copy verification and uploaded=1/uploading=0/conflicts=0 plus independent cloud ID/name/size/parent accepted. [Acceptance](docs/reports/hu100-action-translation-artifacts/receipts-acceptance.json). Includes completed main metadata guard, native/cloud acceptance, same-review metadata addendum and updated `setup-notes.txt` (the main metadata selector used an incorrect .md suffix; primary original notes remain intact). Restore by exact ID with the same hash/member checks. Own active guard/final acceptance/self-index/CI receipts remain dated checked-in closeout evidence; no archive is rebuilt, no science rerun or originals removed.

The [final independent evidence receipt](docs/reports/hu100-action-translation-artifacts/evidence-review-complete.json) clears primary science, main metadata and late receipt appendix with no open findings. Earlier pending fields are dated snapshots. Exact final-head CI remains the standard merge gate; live PR state is authoritative.

## PR204 HU100 growth toward 50M and paired playing gains — October 8

[PR204](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/204) **open, unmerged**. [Protocol](docs/native-hu100-growth-50m.md) · [report](docs/reports/native-hu100-growth-50m.md). Base is merged #203 `8fcde776`; frozen scientific source `d3033822d865e077093809e82633a1ad7fad19ba`. Same seed/RNG/recovery/regrets/averaging/menu/abstraction/fallback. Normal audited metadata and pinned ignored runtime integration fixed with focused regressions; no exceptional reporting route. Stage 1 clean capacity stop **39,438,279 actual nodes /7,643,261 entries**, entry ceiling **7,642,767 /494 complete-iteration overshoot**. **50M not reached.** Native atomic save 24.68s, streaming exports 77.34s, full audits 170.72s; 200-ms train/save family peak 3.026 GiB. The RSS/entry coefficient rose 18.23% versus pilot; actual memory stayed below unchanged 5.63/10-GiB guards. Applying the same capacity formula afresh yields 6,464,366 planning entries, below the new parent. Native table/save measurement and engineering should precede further growth; this does not prove 50M cannot fit.

Stage 1 includes retrieval, pilot, exact pilot recovery, continuation, save, exports, audits, archive verification and native copy: **475.71 seconds** of its 1,800-second cap. Stage 2 separate **412.23 seconds** of 1,800, timing-only freeze 2,048 blocks/opponent /61,440 distinct hand evaluations. All final play fully replayed/reproduced; strict normal reporter succeeds. Primaries terminal−fixed 20M parent: tight **+22.90 [−21.05,66.85]**, inconclusive; loose **+105.68 [21.62,189.73] BB/100**, improvement, Bonferroni 97.5% intervals. Remaining opponents descriptive. Terminal loose/pot still lose; visits improve but remain sparse; support unchanged. One scripted-opponent lineage. No failures, admission refusals, retries, selection or outcome extension. [Training](docs/reports/native-hu100-growth-50m-artifacts/training-result.json) · [full audit](docs/reports/native-hu100-growth-50m-artifacts/terminal-audit.json) · [paired readout/coverage/visits](docs/reports/native-hu100-growth-50m-artifacts/playing-result.json) · [source review](docs/reports/native-hu100-growth-50m-artifacts/source-review.json). Qualification: 44 Python/9 Rust tests, release build and artifact checks. Independent [evidence review](docs/reports/native-hu100-growth-50m-artifacts/evidence-review.json) passes with explicit compact-data scope; final-head checks required for handoff.

Accepted [Research-Cloud folder](https://drive.google.com/drive/folders/10Dn15X5l9nK3h9TWYGEPZR9hKI7shfLc), parent `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`, native `~/Local/Research-Cloud/PR-204-HU100-growth-50m-playing-gains/`. Stage 1 [hu100-growth-50m-stage1-M4-20261008.zip](https://drive.google.com/file/d/12LEcZWKJCwtTCCYcMxW578Gm3rDy9emK/view), **1,641,001,686 bytes /93 verified members**, SHA256 `9f01443ef9008aa112112ca25bee71048f74bd07e5ebb9e364ce243efac22f4b`; embedded `ARCHIVE-MANIFEST.json` SHA256 `681ca26c9f6b7fe4c25525786595ebc6423b809f4f84b87ac3fde2f9705d27ef`. Whole ZIP, all members and native copy hashes verify inside the Stage 1 cap; native uploaded1/uploading0/conflicts0 and independent connector ID/name/size/parent acceptance agree. [Archive/member receipt](docs/reports/native-hu100-growth-50m-artifacts/stage1-archive.json) · [native](docs/reports/native-hu100-growth-50m-artifacts/stage1-native-upload.json) · [cloud](docs/reports/native-hu100-growth-50m-artifacts/stage1-cloud-acceptance.json). Dated local receipt preserves its original cloud-pending field; later acceptance is authoritative. No remote-byte redownload claimed.

| Required terminal asset | Stage 1 archive member | Bytes | SHA256 |
|---|---|---:|---|
| Native exact recovery | `research/terminal/checkpoint.gz` | 283,895,910 | `792a675ce6d45d4de8d1b7f3fc6d976548610810f11da8f336c3926f37f8d416` |
| Current export | `research/terminal/current.gz` | 188,020,407 | `606e8c2caa7ebffe4b7fe7d2e11410300e8b53eb61c58fab3d89f546ab42262f` |
| Average export | `research/terminal/average.gz` | 193,277,097 | `ba62d13536120a9d549f2f3ff84bcb2a96fbd8143ac2fc8477addab368dee0c4` |

Parent 20,001,470-node recovery and average restored from accepted merged #203 Stage 1 ZIP ID `1hC98K7KSU-pFEdPD7lfFMT17EcxpW_Re`, whole SHA256 `bb42f78802d552e4d790e491ca23bbf3a6970f1a233230bbcf409fd116b2a896`, manifest SHA256 `4424b8066fbf7638db09ddc8936fceae94676080e628124c05ec20da117d9a9b`. Original members `research/terminal/checkpoint.gz` (177,935,258 bytes /SHA256 `71289306fc79592847d472ef3493141e195341aa243c742cb965ab3dd86e4b0e`) and `research/terminal/average.gz` (122,119,793 bytes /SHA256 `e61e0cd0784e86e90cc7e5cf60db2fb1e4022bd7ffc124089cc98ab242a2a9f4`). New Stage 1 ZIP preserves identical bytes as `research/parent-checkpoint.gz`, `research/parent-average.gz` and `research/parent-audit.json`; [retrieval](docs/reports/native-hu100-growth-50m-artifacts/retrieval.json) pins member checks/provenance/indexed audit equality. Live #203 MERGED checked before copying, live #204 OPEN/unmerged before each seal (owner explicitly authorized archiving this open campaign). Native synced inputs may hydrate on read; no separate connector byte download claimed.

`research/pilot/checkpoint.gz` SHA256 `0d61085b47faa3fb72c8ee9d6236dafed09fa49a26289d7a58441a745d065375` preserves 20,102,306 actual nodes and fed continuation exactly. `research/source.tar` holds frozen source; `research/bin/hu20-trainer` SHA256 `b547173b838d896888973f4cf283ba66a60b61781a29a7ed719ebcbadb448f2c` pins native. Qualification logs/environment/review/admissions/200-ms and five-second resources/capacity/quote/full audits retained. No HU20 reference rerun; native/game/math unchanged. Primary seals freeze `science-closeout.json`, excluding their own mutable archive guards/state; later metadata seals those final files.

Accepted Stage 2 [hu100-growth-50m-stage2-M4-20261008.zip](https://drive.google.com/file/d/1D8BRCrV2BDAgKB8tipRYptABERZv88xt/view), **2,032,348,910 bytes /447 verified members**, SHA256 `f6f4bec282c59af1a1ba25a6be1be1a9b89daecbc5fd94ecd9ff37f0e1467d22`; `ARCHIVE-MANIFEST.json` SHA256 `2f96b81cf76b86a428d677c23cc9dc1ec0193a85099c7b678f6f6b07a169e4fd`. Same folder/native path; local whole/member/native-copy verification inside Stage 2 cap, later native uploaded1/uploading0/conflicts0 and connector ID/name/size/parent accepted. [Archive](docs/reports/native-hu100-growth-50m-artifacts/stage2-archive.json) · [native](docs/reports/native-hu100-growth-50m-artifacts/stage2-native-upload.json) · [cloud](docs/reports/native-hu100-growth-50m-artifacts/stage2-cloud-acceptance.json). No remote-byte redownload. `research/final/{20001470,39438279}/{opponent}/` holds raw panels; `research/final-reproduction/` exact repeats, plus pilot/freeze/settings/replay/readout/source/binary/resources. Required averages restore from Stage 1 above.

Restore each pinned Drive ID into a new ignored nonsynced root. `shasum -a 256 DOWNLOADED_ZIP` must match the whole hash above; `python3 -m zipfile -e DOWNLOADED_ZIP results/retrieved/pr204/NEW_ROOT`. Require manifest SHA256, then each needed member's byte count/SHA256 against the manifest before use. Record Drive ID/member/hash/retrieval commands in a restoration receipt. Do not overwrite other agents' roots. Extract frozen source into a separate checkout and adapt paths for explicit manual tools; never automatically relaunch the one-use campaign. All originals retained. M4 owned root `~/Local/hu100-growth-50m-20261008`; M1 ignored coordinator `results/hu100-growth-50m-coordinator/`. No release, model Git addition, cleanup, automatic 100M or unattended schedule.

Accepted later metadata seal: [hu100-growth-50m-closeout-20261008.zip](https://drive.google.com/file/d/1V7Zyb2MHQbIUQDENA2dGqVslzHWJSdzO/view), **189,639 bytes /37 verified members**, SHA256 `039756433edc47f72dd053edb556c8b4f3f3039dfd82e346132e48c3144e762e`; embedded `ARCHIVE-MANIFEST.json` SHA256 `71097072167649986d6995861707c8854d6f4f47f82e74b706f2559fa03f77b3`. Same native/folder destination. Seals report/protocol/index/source/tests, compact receipts, independent evidence review and dated pre-final CI/merged-PR203 proof at `eadfd84`; frozen scientific source stays `d303382`. Nested `results/hu100-growth-50m-coordinator/m4-closeout-metadata.zip` preserves **30 verified M4 qualification/environment/launch/closed-archive-guard/state/source-clean files**, SHA256 `9da193b19f006fd9058df33cd2c3dec9b9281bdef21de0b79c1e8025925a3b5c`. Whole/member/nested/native-copy hashes and uploaded/not-uploading/no-conflicts plus connector ID/name/size/parent accepted. [Archive receipt](docs/reports/native-hu100-growth-50m-artifacts/closeout-archive.json) · [native](docs/reports/native-hu100-growth-50m-artifacts/closeout-native-upload.json) · [cloud](docs/reports/native-hu100-growth-50m-artifacts/closeout-cloud-acceptance.json) · [independent evidence review](docs/reports/native-hu100-growth-50m-artifacts/evidence-review.json). Restore by pinned ID using the same manifest/member procedure, including the nested manifest. This later metadata work reran no science and changed no clock; snapshots precede this self-indexing entry and final-head checks. No remote bytes redownloaded; final checks remain authoritative on PR204, later receipts remain in Git. All originals retained.

## PR203 HU100 growth and paired playing gains — October 8

[PR203](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/203) **merged October 8 at 14:57:20 UTC**, commit `8fcde7767d0febe34e9fae9d530b5ba6136d17a3`, after independent review and all five checks passed on final head `d93c16d0268bc166cf4ed1c1771caa9a52732267`. [Protocol](docs/native-hu100-growth.md) · [report](docs/reports/native-hu100-growth.md). Stage 1 source `f5791b56f445a6f6081884a4b1074fd626568133` resumed the exact #197 recovery state to **20,001,470 actual nodes /4,937,867 entries**, with a 1,470-node complete-iteration overshoot, no entry overshoot and full current/average audits. Stage 1 local science/archive closeout completed in **305.18 seconds** of its 1,800-second cap. Stage 2 fixed 2,048 blocks/opponent /61,440 distinct final hands, fully replayed/reproduced, and verified separate postprocessing/archive closeout at **914.25 seconds** of its original separate cap. Both aggressive primaries improve: tight +65.31 [23.04, 107.58], loose +162.73 [80.93, 244.54] BB/100, Bonferroni-adjusted. Terminal loose/pot still lose; this is one scripted-opponent lineage. Initial never-started setup failure and later dirty-binary summary refusal remain preserved; original evaluation launcher remains failed, while separate exact-source-bound postprocessing is verified. No hands repeated or sample extension.

Accepted Stage 1 archive: [hu100-growth-stage1-M4-20261008.zip](https://drive.google.com/file/d/1hC98K7KSU-pFEdPD7lfFMT17EcxpW_Re/view), **1,143,009,755 bytes /78 verified members**, SHA256 `bb42f78802d552e4d790e491ca23bbf3a6970f1a233230bbcf409fd116b2a896`. Embedded `ARCHIVE-MANIFEST.json` SHA256 `4424b8066fbf7638db09ddc8936fceae94676080e628124c05ec20da117d9a9b`. Native path `~/Local/Research-Cloud/PR-203-HU100-growth-playing-gains/hu100-growth-stage1-M4-20261008.zip`; [folder](https://drive.google.com/drive/folders/1Mxo-Csujq3m-Kgkvq9qkcNvaKsz1ieWw), parent Research-Cloud `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. Local ZIP/every member/native copy hash verify; native uploaded=1/uploading=0/conflicts=0 and independent cloud ID/name/size/parent acceptance agree. Remote archive bytes were **not** redownloaded. [Archive/member receipt](docs/reports/native-hu100-growth-artifacts/stage1-archive.json) · [native status](docs/reports/native-hu100-growth-artifacts/stage1-native-upload.json) · [cloud acceptance](docs/reports/native-hu100-growth-artifacts/stage1-cloud-acceptance.json).

| Required terminal asset | Archive member | Bytes | SHA256 |
|---|---|---:|---|
| Native recovery checkpoint | `research/terminal/checkpoint.gz` | 177,935,258 | `71289306fc79592847d472ef3493141e195341aa243c742cb965ab3dd86e4b0e` |
| Current export | `research/terminal/current.gz` | 120,848,106 | `06c640273fe547e9045fc12a40ab80110e0d0fb72dcfa237093fcabd68e9e7d9` |
| Average export | `research/terminal/average.gz` | 122,119,793 | `e61e0cd0784e86e90cc7e5cf60db2fb1e4022bd7ffc124089cc98ab242a2a9f4` |

Parent restoration remains pinned to accepted merged #197 archive `1kMXJIUUB6YkYphhHSKsRp3Xacz_Oxno2`, whole SHA256 `cd2e3c197ec2adbf8e161b1aaca39eccff017fc9aaf4ff0cfe667122e186b16f`. [Fresh retrieval receipt](docs/reports/native-hu100-growth-artifacts/retrieval.json) records original members, sizes/hashes and local paths. The new Stage 1 archive includes the same exact checkpoint at `research/parent-checkpoint.gz` (114,633,184 bytes /SHA256 `234628a0390502f6b17f4bad3486c47c2a5aa7a297fc611e00287533ea1f4567`) and average at `research/parent-average.gz` (79,195,090 bytes /SHA256 `ffd53decdd4af5bffc0ae34e98144d43e27eef92a49033a7d4008615576a93be`). Live #197 merged status and embedded manifest/member equality verified before copying. Native synced input may hydrate on read; no separate connector byte download is claimed.

Restore the Stage 1 ZIP by its Drive ID into a fresh ignored nonsynced directory; require the whole SHA256 above with `shasum -a 256 DOWNLOADED_ZIP`, then `python3 -m zipfile -e DOWNLOADED_ZIP results/retrieved/pr203/NEW_ROOT`. Require manifest SHA256 and every selected member's byte count/SHA256 before use. `research/source.tar` holds frozen source; `research/bin/hu20-trainer` pins the runtime binary. `research/science-closeout.json` freezes pre-archive operation state; final archive guard/upload metadata are separate receipts. Restore the original source into a separate checkout and adapt paths for explicit manual tool commands; never automatically rerun the one-use campaign launcher. Primary archive excludes its own mutable archive supervisor files; the accepted later metadata seal preserves those separately.

Accepted Stage 2 archive: [hu100-growth-stage2-M4-20261008.zip](https://drive.google.com/file/d/1Qs_8_7YUCMccw6A44jNld_s0ksKfTM-b/view), **2,078,090,291 bytes /456 verified members**, SHA256 `752e045b67261f630e0c1be0331659a60c708ba91e6052d1548524fb7932c59c`; `ARCHIVE-MANIFEST.json` SHA256 `be3ef6bce2416f0b34f6c84211f1127dae5c7ba33dddc65212799fa8a9335ab2`. Same native folder as Stage 1; local whole/member/native-copy hashes, uploaded1/uploading0/conflicts0 and cloud ID/name/size/parent accepted. [Archive receipt](docs/reports/native-hu100-growth-artifacts/stage2-archive.json) · [native status](docs/reports/native-hu100-growth-artifacts/stage2-native-upload.json) · [cloud acceptance](docs/reports/native-hu100-growth-artifacts/stage2-cloud-acceptance.json). Remote bytes were not redownloaded. Restore by pinned Drive ID into a fresh ignored nonsynced root using the same whole-ZIP, manifest and member hash checks. Exact parent/terminal averages also restore from the Stage 1 members above. Stage 2 retains frozen evaluation source `research/original-evaluation-source.tar` (`ed9be57`), training source `research/original-training-source.tar` (`f5791b5`), controller `research/source.tar` (`ae8d9b8`), all raw `research/final/` and reproduction data, failed states/logs and separate `research/postprocessing/` summaries. Never automatically relaunch the one-use campaign.

Accepted later metadata seal: [hu100-growth-closeout-20261008.zip](https://drive.google.com/file/d/1MdEz4HOKG1sVJZDEpOv2DdFA6Bbv46RH/view), **174,960 bytes /32 verified members**, SHA256 `23cf1912849d9862ce0d91c098fee7955927f7fc1d5a48da8bd8b38f160da489`; embedded `ARCHIVE-MANIFEST.json` SHA256 `92e7ee1897393b3f5c7eb52601d3a2736fabadbf7cde0f9c7057d511034c1210`. Same native/folder destination. Includes current reports, protocol, changed source/tests, compact receipts and independent evidence review; nested `results/hu100-growth-coordinator/m4-closeout-metadata.zip` preserves **43 verified M4 log/guard/state/environment/qualification files**, SHA256 `bf64adb2776e8a6131d8751adb4e0f4e27f6bbdadbd87af3b7d0358ddb02b816`. Local whole/member/nested/native-copy hashes and native uploaded/not-uploading/no-conflicts plus cloud ID/name/size/parent accepted. [Local receipt](docs/reports/native-hu100-growth-artifacts/closeout-archive.json) · [native status](docs/reports/native-hu100-growth-artifacts/closeout-native-upload.json) · [cloud acceptance](docs/reports/native-hu100-growth-artifacts/closeout-cloud-acceptance.json) · [independent evidence review](docs/reports/native-hu100-growth-artifacts/evidence-review.json). Restore by pinned ID using the same whole-ZIP/manifest/member checks, including nested manifest before use. This metadata-only seal restarts no science; it pins `9222dfd` and dated pre-final CI/doc/index snapshots, preceding this self-indexing entry. Final checks remain on the PR; later receipt entries remain in Git; no remote-byte redownload is claimed.

M4 owned root `~/Local/hu100-growth-20261008`; M1 coordinator uses ignored `results/hu100-growth-coordinator/`. Original checkpoints/exports, raw resources, source/binary/environment, source reviews and the initial Stage 2 failed state/log remain retained. No cleanup, release, additional training or unattended schedule.

## PR202 HU100 export and audit memory (October 8)

[PR #202](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/202) completes the export/audit memory reduction; **owner-authorized merge follows green final-head checks and clear independent reviews**. Originals remain retained; any later cleanup must recheck the PR status, archive acceptance, exact hashes and dependencies under AGENTS.md. [Report](docs/reports/hu100-export-audit-memory.md) · [protocol](docs/hu100-export-audit-memory.md). Final production source `506743412fdbf7ec2cb3f4a1069b68d0effcb538`; later edits are harness admission logging, tests and documentation. Largest HU100 (11,042,440 actual nodes /3,255,387 entries): sampled whole-family export **3.172 →0.101 GiB**, audit **4.668 →0.141 GiB**, with approximately 2× time. All six inputs preserve compressed native current/average bytes, Python extraction bytes and complete audit receipts. [Equivalence](docs/reports/hu100-export-audit-memory-artifacts/final-equivalence.json) · [measurements](docs/reports/hu100-export-audit-memory-artifacts/final-measurements.json) · [resource limits/failures](docs/reports/hu100-export-audit-memory-artifacts/resources.json). Science/verification finished at 1,550.88 seconds, archive local verification/copy at 1,601.74 seconds of the original 1,800-second budget; subsequent asynchronous upload acceptance involved no new science. Initial setup failure and fresh-headroom refusal/never-started continuation remain disclosed. No training or guard increase.

**Accepted primary archive:** [hu100-export-audit-memory-M4-20261008.zip](https://drive.google.com/file/d/1-XHLJ-dM_DFMFTtXZYJZW7OmBeW2VLem/view), **4,901,349,021 bytes /309 verified members**, SHA256 `b5ae66eed7ed5e07c4fb8aa25cf3f72fa6de36a203798e568859783da380c554`. Native path `~/Local/Research-Cloud/PR-202-HU100-export-audit-memory/hu100-export-audit-memory-M4-20261008.zip`; [folder](https://drive.google.com/drive/folders/10d6DPp8i6uQrW5QaEaJEW364Dd7Vt7nv) under Research-Cloud `188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. Embedded `ARCHIVE-MANIFEST.json.gz` compressed SHA256 `f965f1e770d8738d68c5c253a6af3501b85ee872185080da0f19e79dd2ef08d3`, decompressed SHA256 `2c2193ce313c2c5a9e953b236051e5836f9685b7a8714bd267f1a33b743b0357`. [Local/member receipt](docs/reports/hu100-export-audit-memory-artifacts/archive-local-receipt.json) · [native/cloud acceptance](docs/reports/hu100-export-audit-memory-artifacts/archive-upload-acceptance.json) · [archive guard](docs/reports/hu100-export-audit-memory-artifacts/archive-guard.json). Native uploaded/not-uploading/no-conflicts and connector ID/name/size/parent match; no remote-byte download claimed.

**Accepted later metadata seal:** [hu100-export-audit-memory-closeout-20261008.zip](https://drive.google.com/file/d/1OizXJXcge0u2LtmpjsOvyIsXizPTEzDo/view), **140,594 bytes /31 verified members**, SHA256 `b36699a8803a5d3a13a7307723a1b194f05d2c815e2b2de9630c773c7c4cb30d`; embedded `ARCHIVE-MANIFEST.json` SHA256 `0e40f810fbf2dcd28659043ab82ffc6bfca19b34d49533618b278bb9ac621866`. [Local/member receipt](docs/reports/hu100-export-audit-memory-artifacts/closeout-archive-local-receipt.json) · [connector acceptance](docs/reports/hu100-export-audit-memory-artifacts/closeout-archive-upload-acceptance.json) · [independent evidence review](docs/reports/hu100-export-audit-memory-artifacts/evidence-review.json). Later reports, compact receipts, changed source modules/tests, admission fix, native upload acceptance and dated pre-final CI snapshot are sealed separately; manifest pins `6933530` and files, without changing frozen production source or primary ZIP. This M1 metadata-only work followed the scientific cap and restarted no M4 computation. Restore using the same whole-ZIP/manifest/member procedure. Its RESULTS_INDEX snapshot predates this self-indexing entry; current checked-in receipts are authoritative. No remote-byte download or final-head CI snapshot is claimed by this ZIP.

Fresh inputs were restored from the accepted merged #197 [followup ZIP](https://drive.google.com/file/d/1kMXJIUUB6YkYphhHSKsRp3Xacz_Oxno2/view) and [resource-stop ZIP](https://drive.google.com/file/d/1hNbCAU71BcYFxVBx2OSmqYtp0sXfhmcS/view), verifying whole ZIPs, embedded manifests and every selected member. [Retrieval receipt](docs/reports/hu100-export-audit-memory-artifacts/retrieval.json) pins all 18 original Drive IDs/member paths/sizes/SHA256 and local retrieval paths; it does not claim remote-byte retrieval. In the new primary ZIP these exact inputs are `results/inputs/<basename from local_path>`, including largest HU100 `hu100-11042440-checkpoint.gz` (114,633,184 bytes /SHA256 `234628a0390502f6b17f4bad3486c47c2a5aa7a297fc611e00287533ea1f4567`) and HU20 `hu20-reference-1b-checkpoint.gz` (214,220,678 bytes /SHA256 `4ee91d3977d98c0b6b462ed310396c6a7cbba48ef51716bb0fdbf6609dfbc825`). Source tar/binary identities, all before/initial/final outputs, raw 200-ms family samples, 5-second guard samples, pilots, failures and one-use continuation claims are preserved under `results/` and `bin/`.

Restore into a new ignored nonsynced directory: download the primary ZIP by its pinned Drive ID, then `shasum -a 256 DOWNLOADED_ZIP` and require the whole hash above. Run `python3 -m zipfile -e DOWNLOADED_ZIP results/retrieved/pr202/NEW_ROOT`; verify both compressed/decompressed manifest hashes and the sizes/SHA256 of every needed member against that manifest before use. Inputs additionally match the retrieval receipt. Extract each retained source tar separately; reuse frozen execution source and commands, not an automatic benchmark/training relaunch. Do not restore into another agent's root.

[Capacity estimate](docs/reports/hu100-export-audit-memory-artifacts/capacity.json) recommends a separately approved 30-minute free-M4 growth experiment toward 20M total nodes, at most 6,510,774 entries, one terminal checkpoint/audit set and unchanged guards. Training/save reserve 5.63 GiB, tools 0.62 GiB, additional disk 9.63 GiB plus retained inputs/15.5-GiB floor; fresh pilot admission required. This is advisory, limited to 2× measured HU100 entries, and gives no 1B/10B promise. Native table/save growth is the next memory bottleneck; average inference remains compact. M4 own root `~/Local/hu100-export-audit-memory-20261008` and M1 feature/baseline isolated checkouts remain intact. No cleanup, model Git addition, training or unattended work.

## PR201 HU100 coverage and aggressive-loss diagnosis — October 8

[PR201](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/201),
[concise report](docs/reports/native-hu100-diagnosis.md), [protocol](docs/native-hu100-diagnosis.md),
[compact evidence/CSV](docs/reports/native-hu100-diagnosis-artifacts/scientific-summary.json).
All five #200 average checkpoints and all **102,400 candidate hands /396,161
actions /177,171 target decisions** diagnose coverage without new arena/training
or policy changes. All actions/settlements replay; native parity has zero
mismatched hands. All cells and disjoint hand-payoff partitions independently
recount. Thirty-six focused tests, artifact checks and independent source/evidence
review pass. Five illustrative/native-witness fixtures add 33 passing decisions.
Source `16ad96c34a449cb021e004b9231e38573837421c`; exact supplemental report/example
sources and their hashes are preserved separately in the evidence archive.

Final pot_pressure has 918 missing decisions: 910 exhaustively unsupported
history/menu cases and eight supported but absent. Off-menu actions alone were
never proof; 23 alternate-menu witnesses occur across checkpoints. Tight/loose
aggressive losses concentrate in all-positive-mass hands. Full-sample associations
are descriptive, not causal benefits from adding support or more training.
Rank: action/history support, bounded training after memory work, further
averaging/abstraction investigation, encoding fixes only upon a demonstrated issue.
No unresolved cases, training, policy/rules changes, cleanup, scheduling or merge.

The fresh M1 1,800-second absolute cap includes retrieval, timing-only pilot,
fixed full-sample diagnosis, native build/parity, tests, independent verification
and complete archive readback. Scientific/archive guard closeout finished in
**838.17 seconds**, with no budget reset or resource failure. Measured M1 limits
are 4-GiB family RSS, 24.29-GiB disk floor, original swap baseline/+0.25 GiB,
normal system pressure and AC. [Final resources](docs/reports/native-hu100-diagnosis-artifacts/final-resources.json).

Accepted [Research-Cloud folder](https://drive.google.com/drive/folders/1EhGCzqqJf_pmzv5comk2jMmDpHks0QFI),
[primary ZIP](https://drive.google.com/file/d/1FBfquL5UGU3E2MGAl7WUD27e75ENfRlr/view):
`hu100-diagnosis-20261008.zip`, **477,682,546 bytes /334 verified members**, SHA256
`0142436e009aea5d5866ea62836ffb8055c812329b7aaad2fb8de6656cb4b6d4`.
`ARCHIVE-MANIFEST.json` SHA256
`e293279e9543b0d04a3b6232f754915a90f7dfec127b3057c81c2944751e935f`.
Whole ZIP/all members read back locally; native staged hash and uploaded1/
uploading0/conflicts0 plus independent connector ID/name/size/parent accepted.
[Acceptance](docs/reports/native-hu100-diagnosis-artifacts/archive-upload-acceptance.json).
Connector upload refused its100-MiB transport limit before invocation; verified
native Drive staging succeeded. This failure and subsequent receipts are retained.

Inputs were restored read-only from #200's accepted archive after live MERGED
checks for #197/#200; its whole ZIP, both manifest hashes and **205 selected
members**, including every indexed average header/checkpoint hash, verify.
The previously dataless native file hydrated on read; no independent connector
raw-byte download was performed. [Transport clarification](docs/reports/native-hu100-diagnosis-artifacts/retrieval-transport-correction.json)
corrects the original receipt's ambiguous remote-download field. Prior evidence
and open roots remain unchanged; all local originals remain retained.

Restore this new ZIP into a fresh ignored `results/retrieved/pr201/NEW_ROOT`.
Require its whole SHA256 above, read/verify `ARCHIVE-MANIFEST.json`, then stream
selected members with `zipfile.ZipFile(archive).open(member)` and require each
manifest size/SHA256. Five model members are
`inputs/research/inputs/average-{100000,1000000,5000000,10000000,11042440}.jsonl.gz`;
their exact model hashes, original Drive ID/member and restoration commands
are in `inputs/retrieval.json` → `index.models` and #200's existing model index.
Raw panels are `inputs/research/hu100-learning-curves/run-01/{pilot,final}/{actual_nodes}/{opponent}/`.
Full derived features/hand accounting/native fixtures/cells/search proofs live
under `analysis/`; `failure-examples.json` and `example-native-fixtures.jsonl`
preserve representative paths/witnesses. `source.tar`, `native-parity-binary`,
`native-binary.json`, `supplemental-source.json` and the two adjacent Python
sources pin execution; `budget.json`, `frozen-analysis.json`, `guard-*`, pilot
and original transport correction preserve timing/admission/verification.
Use the report's analysis/parity/verify commands under a separately authorized
budget; restoration does not automatically restart the one-use campaign.

Primary archive is immutable. Accepted [closeout ZIP](https://drive.google.com/file/d/17aJ_7HLb83WwXGHI_jEI8rVHuSvdX0js/view),
`hu100-diagnosis-closeout-20261008.zip`, retains **246,238 bytes /45 verified members**
of corrected report/source/index snapshots, closed seal/staging guards, resource
receipts, acceptance and ten-test verification through `adb8ff9`. SHA256
`7b8f589c87db6945445cb8e8229c1807f115de8ca46a763f3455ba1be149626e`;
`ARCHIVE-MANIFEST.json` SHA256
`5456e210e9a1bde4b6f8cbfdf4864a2b3e8cb08e7123e088c16cbefae4191616`.
Whole/member readback, connector upload and independent ID/name/size/parent
acceptance pass before the original deadline. Restore with the same fresh-root
manifest-driven procedure above. [Local receipt](docs/reports/native-hu100-diagnosis-artifacts/closeout-archive-receipt.json)
and [upload acceptance](docs/reports/native-hu100-diagnosis-artifacts/closeout-upload-acceptance.json).
Final metadata review cleared exact `adb8ff9`; subsequent receipt/index/CI records
remain in Git. No archive was rewritten. Local working root:
`~/Local/hu100-coverage-loss-diagnosis-20261008/results/hu100-diagnosis/run-01`.

## PR190 global equity-bucket validation (October 8)

**Validation complete:** global K50 passes at **0.3917 BB [0.3614, 0.4234]**, versus fitted50 0.3874 and v1 0.6567. Global K200 is descriptively worse at 0.4233 [0.3795, 0.4740]. All 120 collections/120 held-out locks/18 replays qualify; every coverage cell passes and the independent raw/bootstrap audit agrees within 4.44e-16. [Report](docs/reports/hu20-global-bucket-validation.md), [compact evidence](docs/artifacts/pr190-validation-readout.json). The original swap stop, failed storage admission and interrupted output remain preserved. Owner-authorized continuation retained the original baseline/deadline and completed on October 8 at 10:39 CEST. No training or production key change.

**Execution provenance:** final frozen study attempt `continuation-01`, source revision `b3de451a01485c46d91f333b1128040e9257cb90`; `continuation-execution-source.tar.gz` in the final evidence ZIP has SHA256 `aad8556e13c9c7e9cf3c7c2abefe5f5316294967ffa72d9095d0b7081a99ea67`. Its adjacent `.json` pins launcher, admission, authorization and original budget hashes. The original failed attempt remains separate. The prepared global schedule is `prepared/manifest.json`, 134,997 bytes, SHA256 `476d0c08e043056e2073b1b858d36c1291541c16c5a81e1b908daa8f3cdcfaf6`, in the verified input ZIP. Current main was merged only after scientific completion; this does not change the source used for the frozen run.

Exact required members in `verified-inputs-prepared-pilots.zip` (verify that ZIP's pinned SHA256, then stream/extract the member and verify the row below):

| Input/member | Bytes | SHA256 |
|---|---:|---|
| `inputs/pr149/pooling-engineering-05-mac` | 1,340,544 | `fb32974d9d211fa66001d1efb330ec4af2d825005d24b287dc6cf3c37fa8812f` |
| `inputs/pr149/prepared-03/manifest.json` | 73,912 | `037e74e7a8cd7fb713d451996c1959c35b0d8ac02410d9313bc73745d0f601cf` |
| `inputs/pr149/repo/docs/reports/hu20-board-pooling-artifacts/corpus.json` | 187,428 | `482af346e395ed27fa5ae87245ba1af4c051d8b4f0a41b0e749dc51677e4bc85` |
| `inputs/pr149/repo/docs/reports/hu20-board-pooling-artifacts/crossfit.json` | 3,822 | `ae6bd8bd9f2d049bbd8fcecaa3e41d273150479b936418881738b3c8c61daf67` |
| `inputs/tables/river-k200.bin` | 1,231,562,564 | `b0591710df149248b2feb89f0a9c808f9745be1f7e5c4eb63aa8a2d93b78864e` |
| `inputs/tables/river-k50.bin` | 1,231,562,564 | `70c1cb5ecf4cd292e4c89dc2200f7c8381100be3b0288ceeb0a12a3e83977629` |
| `inputs/tables/turn-k200.bin` | 139,600,524 | `ccec40009426fd64cac53816e6a286adec159eb2a22c479bb273029faa1b7f6c` |
| `inputs/tables/turn-k50.bin` | 139,600,524 | `c0bc6a8aa0535553118109d18a32d3b4dc6880e937c263cdc87472b1ae9f168f` |

**Canonical complete study:** [final evidence ZIP](https://drive.google.com/file/d/1_y9XnksKlahYcsuBqhmPht4M8l5HJszu/view), `~/Local/Research-Cloud/PR-190-HU20-bucket-validation/research-evidence-20261008.zip`: **881,002,949 bytes /1,551 verified members**, SHA256 `637533571613aaad53e67b846ba4d256fcf3a52be3ee9483213b164554217707`; `ARCHIVE-MANIFEST.json` SHA256 `3cbf9807f5253f2ef081124c2dbc911f837f1161c2b1db754f357351ce39c1cd`. Native uploaded/not-uploading/no-conflict and cloud ID/name/size/parent acceptance match; parent `1C0z2LwrqiUZgVwU_flkBwvxM0MV5LeDh`. [Complete receipt, prior archives and readout hashes](docs/artifacts/pr190-final-archive-receipt.json). No remote-byte redownload is claimed. Fitted-policy members are `run/crossfit-<evaluation-half>-<lineage>.json.gz` with their raw/gzip hashes in adjacent `.receipt.json` members. Full readout is `readout-20261008/summary.json` and independent arithmetic is `readout-20261008/independent-audit.json`, with exact member hashes in the receipt/manifest. All unique source versions, setup/archival failures, partials, input retrieval/admission and monitoring provenance are retained; unchanged previously archived members have exact locators in this ZIP's manifest.

All **258 native payload ZIPs** (120 collection, 120 lock, 18 replay; 5,181,180,575 total ZIP bytes) freshly pass archive/raw-member SHA256 checks, native upload acceptance and a matching Drive folder metadata listing. Each archive's exact Drive ID/URL, name, size, raw hash, ZIP hash and manifest hash is in `native-archive-inventory-20261008.json`, SHA256 `ab3d92b856eb03376b08aea0df2f159aa1d83d3f34a3e1249b80ea52462b6cc4`, inside the final evidence ZIP. Payload names are `native-<collect|relock|replay>-<spot-hash>-<lineage-index>.zip`; each has raw member `response.jsonl` and member-hashed `ARCHIVE-MANIFEST.json`. The inventory pins every job instead of relying on a filename pattern alone.

Restore into a fresh ignored local directory: verify the chosen ZIP SHA256 against this receipt/inventory, read `ARCHIVE-MANIFEST.json` with Python `zipfile.ZipFile(archive)`, and stream `archive.open(member)` to the destination; verify SHA256 and byte count against the member manifest before use. For gzip members, verify the encoded member first, then decompress and verify the raw hash in its adjacent receipt. Retrieve raw native ZIPs by their pinned Drive URLs, verify ZIP and `response.jsonl` hashes, and rebind absolute paths only inside the restored copy. Never overwrite/delete synced evidence. The final evidence manifest's `previous_archive_references` resolves unchanged inputs by exact archive/member/hash.

| Prior archive | Drive ID | ZIP SHA256 | Exact payload members |
|---|---|---|---|
| verified-inputs-prepared-pilots.zip | [1LM6DGFHa56yNQHVyW2_xJVKlnWdqXNx6](https://drive.google.com/file/d/1LM6DGFHa56yNQHVyW2_xJVKlnWdqXNx6/view?usp=drivesdk) | `56db3a114aaa1e5273c4445c178a6e516bdcf7eacf0e9e4477dbc5786e360e49` | `ARCHIVE-MANIFEST.json`; 1140 members |
| completed-derived-input-buffers.zip | [15qli8PyGl2HDK_G9sD0dS64tCQGDi4X3](https://drive.google.com/file/d/15qli8PyGl2HDK_G9sD0dS64tCQGDi4X3/view?usp=drivesdk) | `505ada0bdeb81dcc52089294bca9d7f080ecd109edb560d0324809e3b9e7f89f` | `ARCHIVE-MANIFEST.json`; 5 members |
| resource-stop-20261007.zip | [1ST9kX2SkhD_7KXVdFv0UTV_O2wokZSmA](https://drive.google.com/file/d/1ST9kX2SkhD_7KXVdFv0UTV_O2wokZSmA/view?usp=drivesdk) | `77ebc688432145e4e7cff06b69be715385ebabaa01e6e06afc76cf4d8373336e` | `ARCHIVE-MANIFEST.json`; 252 members |

The input/preparation/pilot ZIP retains the exact four full-deck table members `inputs/tables/turn-k50.bin`, `turn-k200.bin`, `river-k50.bin`, `river-k200.bin`; their raw hashes and retrieval provenance are in the embedded manifest and preparation receipts. Its qualified binary is `inputs/pr149/pooling-engineering-05-mac`, SHA256 `fb32974d9d211fa66001d1efb330ec4af2d825005d24b287dc6cf3c37fa8812f`. Restored #149 frozen corpus/split, prepared requests, original reference views and baseline atomic results retain verified #149 archive provenance; absolute paths were rebound only in this working copy. The derived-buffer ZIP retains lossless gzip encodings with raw-member locators. [Late publication ZIP](https://drive.google.com/file/d/14l4tDYB6MBQimw1KoxQIXvr9ZLa3zre7/view), `publication-evidence-20261008.zip`, retains 29 additional check/acceptance/source records: **1,014,044 bytes**, SHA256 `9809c2391ed3c040c84db7d5c1cefc680175410e7561bda0623fc4db0b0cab11`; manifest SHA256 `1cfc29e364da2a2a137a9bc4999ffad51ccd3521b3c045d784055df2604e7fef`. Every member verifies and native/cloud upload acceptance matches; [terminal receipt](docs/artifacts/pr190-publication-archive-receipt.json). Use the same manifest-driven restoration procedure. Terminal receipts are also checked into this PR; local originals remain.

[Closeout ZIP](https://drive.google.com/file/d/1VIcz4Bk60-QaZPrKGZDyS0S5FvaTQvG7/view), `closeout-evidence-20261008.zip`, retains **39 members /608,353 bytes** of late publication, upstream merge/conflict, check/review and final PR-source records at `7f79f793040a24a13786b7645ec39edf40469651`. SHA256 `b0f38cb292eb7bd7d9529d783ae41a63e5d37651cb3d3d5ca39b5c4369cef2e2`; embedded `ARCHIVE-MANIFEST.json` SHA256 `d3477d75369d07a27449dca8d3f2a7de5dc2a935db1b186859e14d3fade9a997`. Member readback and separate native uploaded/not-uploading/no-conflicts plus cloud ID/name/size/parent confirmation pass; remote bytes were not redownloaded. [Terminal acceptance receipt](docs/artifacts/pr190-closeout-archive-receipt.json) also preserves the system-Python import failure before ZIP creation and the separately named successful helper using the existing qualified environment. No scientific work was affected. Restore with `unzip -n "$ARCHIVE" '<manifest member path>' 'ARCHIVE-MANIFEST.json' -d planning/pr190-closeout-restored` in a fresh ignored directory, after verifying the whole ZIP hash, then verify the selected member hash. Receipt/index-only changes after this source snapshot remain in Git; all local originals and prior immutable archives remain retained.

Stop evidence is preserved in `~/Local/Research-Cloud/PR-190-HU20-bucket-validation/resource-stop-20261007.zip`: **36,028,458 bytes /252 verified members**, SHA256 `77ebc688432145e4e7cff06b69be715385ebabaa01e6e06afc76cf4d8373336e`; member manifest `ARCHIVE-MANIFEST.json`, SHA256 `f81a1c894a33af9ec004248a111fcc6ae2b6c6f3f8bc6b9cf1b5e7511ea01319`. [Drive copy](https://drive.google.com/file/d/1ST9kX2SkhD_7KXVdFv0UTV_O2wokZSmA/view), ID `1ST9kX2SkhD_7KXVdFv0UTV_O2wokZSmA`, parent `1C0z2LwrqiUZgVwU_flkBwvxM0MV5LeDh`: current native uploaded/not-uploading/no-conflict acceptance and cloud ID/name/size/parent metadata match; [receipt](docs/artifacts/pr190-resource-stop-archive.json). No remote byte re-download is claimed. Restore selected members into a fresh ignored directory using Python `zipfile.ZipFile(archive).open(member)`, then verify their SHA256 against the embedded manifest. Completed native payloads remain separate immutable ZIPs referenced by archived `run/collect/<job>/result.json` receipts; verify each ZIP and its `response.jsonl` member before use. No source or synced file was deleted.

Preparation and pilot evidence are retained under `~/Local/Research-Cloud/PR-190-HU20-bucket-validation/`; exact input/archive hashes and restoration references follow in final closeout. The first storage admission failed and is retained. After fresh #149 merged status, native uploaded/not-uploading/no-conflict acceptance, Drive name/size/parent readback, exact archive-member/source SHA256 checks and open #188/#190 dependency review, **83 inactive retrieval02 SQLite/compact copies /3,229,764,359 logical bytes** were removed under the existing owner authorization. Measured reclamation: **3.021 GiB**; final free space at removal: **24.067 GiB**. [Every removed path, hash, archive member and dependency record](docs/artifacts/pr190-merged-pr149-cleanup.json). Durable receipt also resides at `~/Local/storage-cleanup-receipts/PR190-merged-PR149-20261007/`. Other roots, all active inputs, shared Git/source, metadata and synced files remain intact.

Restore exact removed members from [#149's canonical archive](https://drive.google.com/file/d/1NNSkCO811USN6U9L2p6lBbti1-6Q9r2X/view), SHA256 `20ad0f67df71464e7c06bdb1cf63451c243944c14e732b83650861f8f9bbcaed`, native path `~/Local/Research-Cloud/M1-board-pooling/M4-main-06-20261005/hu20-board-pooling-m4-complete-20261005.tar.gz`. The receipt gives each `campaign/...` member and expected SHA256. Extract into a fresh ignored nonsynced directory using Python `tarfile.open(archive, "r:gz").extractfile(member)` (resolves tar hard links), then verify the member's recorded SHA256 before use. The archive and exact selected member hashes verified; no remote byte re-download is claimed. Cleanup verification, native/cloud acceptance and failed/new admission receipts will be included in PR190's final member-hashed research ZIPs.

# Research results index

## PR200 HU100 checkpoint learning curves — completed evidence, October 8, 2026

[PR200](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/200),
[protocol](docs/native-hu100-learning-curves.md), [report and exportable plots](docs/reports/native-hu100-learning-curves.md).
All five averages retained at **100,691; 1,001,382; 5,001,210; 10,001,922; 11,042,440 actual nodes**.
The last is the verified capacity stop, not its requested-1B filename. No training,
model changes, checkpoint selection or release claim. **122,880 distinct final
hands /477,296 actions**, plus 960 excluded pilot hands, all replay/reproduce.
Uniform plays once/opponent; exact rows are reused. Twenty final-minus-earlier
comparisons use Bonferroni FWER0.05: only final−100k against check_call improves,
**+75.90 [+16.79, +135.01] BB/100**; 19 inconclusive. Every checkpoint loses to
the three aggressive opponents; better coverage does not consistently improve
profit. The initial reviewed handoff left the PR unmerged; the owner subsequently
authorized merging. No further research or cleanup follows this task.

M4 isolated root `~/Local/hu100-learning-curves-20261008/`, ignored
`results/hu100-learning-curves/run-01/`. Scientific source
`51597e88706465c33dc51577890989aa303fefca`; continuation controller reviewed at
`7a23843776a98331bb604ee2f1cdbb0473dca3d5`, exact SHA256
`d7ab9e6cba5743356d54ef86ac069f1c9892368be64be1b6fb39ae7f6ae09641`.
Final root2026100820312, pilot2026100820311, 2,048blocks/opponent/policy.
An original terminal fresh-headroom refusal after four complete/reproduced
checkpoints remains immutable. A disclosed operational protocol amendment filled
only the never-started fifth panel, under the **same original absolute 30-minute
cap**, frozen count/schedule and unchanged guards; no passed science repeated.
All science closed at986.16s from the original start; primary archival verification/
copy also completed within that cap. No new scheduler or further run is scheduled.
[Combined receipts and retained failure](docs/reports/native-hu100-learning-curves-artifacts/scientific-closeout.json).

[PR200 Research-Cloud folder](https://drive.google.com/drive/folders/12azuxRTXRyEnpO-7tSb6TTOA4teHccMf),
[primary ZIP](https://drive.google.com/file/d/1aZ5HtPGEY0-qCtQkoJbbY122S6xxFISg/view),
`hu100-learning-curves-20261008.zip`: **1,224,575,891 bytes /910 verified members**,
SHA256 `ac79cc76209e95c4dc1c4a6d6903b645fdae4aeec4fd0d7b7f2cf5603ced1139`.
Embedded `ARCHIVE-MANIFEST.json.gz` decompressed SHA256
`177c4eb37a5cfe10f9d940d4a81599e6ec3e6ca560e0cae7755c42adb83cfdd9`,
compressed member SHA256
`83a3b9672b02b4bd250d5e73f5d0b37f818e1bc16e06b408f5d1524abd79d0f3`.
Every member size/SHA256 and native-copy whole hash passes. Native uploaded1/
uploading0/conflicts0 and independent connector ID/name/size/parent accepted.
Remote archive bytes **not downloaded**. [Local receipt](docs/reports/native-hu100-learning-curves-artifacts/archive-local-receipt.json)
· [upload acceptance](docs/reports/native-hu100-learning-curves-artifacts/archive-upload-acceptance.json).

All **five exact input average members, sizes/hashes/actual nodes, original
checkpoint provenance and retrieval commands**:
[model restoration index](docs/reports/native-hu100-learning-curves-artifacts/model-retrieval-index.json).
They are `research/inputs/average-{100000,1000000,5000000,10000000,11042440}.jsonl.gz`;
all snapshots also remain under `research/hu100-learning-curves/run-01/`.
The source training checkpoints restore through the unchanged [PR197 model index](docs/reports/native-recovery-hu100-artifacts/followup-model-index.json).
Input retrieval checked #197's current merged state and its accepted local synced
ZIP whole/manifest/selected-member hashes; headers independently verify actual
completed nodes. No historical originals or archives were changed.

Restore to a fresh ignored nonsynced directory: download the indexed ZIP, run
`shasum -a 256 LOCAL_DOWNLOADED_PR200_ZIP` and require the whole hash above, then
`python3 -m zipfile -e LOCAL_DOWNLOADED_PR200_ZIP results/retrieved/pr200/NEW_ROOT`.
Decompress `ARCHIVE-MANIFEST.json.gz`, verify both manifest hashes, then verify
needed member sizes/SHA256 before use. Exact source is
`research/exact-source/source-51597e8.tar`; extract it separately or check out that
pinned Git revision. Raw panel paths are
`research/hu100-learning-curves/run-01/{pilot,final,pilot-reproduction,final-reproduction}/{actual_nodes}/{opponent}/`.
Use the frozen original evaluator/auditor/reporting source, not an automatic
campaign relaunch. The immutable initial stop lives in `run-01/state.json`,
`run-01/guard/` and `run-01/closeout.json`; continuation has its own claims,
`continuation-guard/`, `continuation-complete.json` and `continuation-closeout.json`.
The exact standalone controller and review/qualification live under
`research/qualification/`. Full schedule, private streams, traces, pilot/final
stats and all source/qualification failures are retained. Originals remain and
no cleanup or synced-file eviction occurred. Later report/plots and independent
review/CI closeout are separate metadata; the primary science ZIP stays immutable.

Accepted [later metadata closeout ZIP](https://drive.google.com/file/d/1ZiaxnPine9S53FI9tOpipmxYP8sL6GIq/view),
`hu100-learning-curves-closeout-20261008.zip`: **587,007 bytes /31 verified members**,
SHA256 `ec5304e8e6d75318f673bb4717efac56b4331233eaec3e495642d9a02776a23f`;
embedded `ARCHIVE-MANIFEST.json` SHA256
`feb80cc8acc725231a6e3602165f4004c2c2c0413242b418dac49f50cbc73133`.
[Local/native receipt](docs/reports/native-hu100-learning-curves-artifacts/closeout-archive-local-receipt.json)
· [connector/native acceptance](docs/reports/native-hu100-learning-curves-artifacts/closeout-archive-upload-acceptance.json)
· [independent evidence review](docs/reports/native-hu100-learning-curves-artifacts/evidence-review.json).
Report, plots/CSVs, review receipts, primary-upload acceptance, restoration index
and dated pre-final CI snapshot are included. This metadata-only seal/copy happened
after completed science, with AC/disk/pressure admission, and restarted no science.
The final PR head's live GitHub checks are authoritative. Restore this ZIP separately
to a fresh ignored directory; verify its whole SHA256 and embedded manifest/member
sizes/hashes as above. Neither archive nor any local original was removed.

## PR197 separately authorized HU100 playing baseline — complete, October 8, 2026

[PR197](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/197),
[protocol](docs/native-hu100-playing-baseline.md), [report](docs/reports/native-hu100-playing-baseline.md),
[compact scientific receipts/diagnostics](docs/reports/native-hu100-playing-baseline-artifacts/scientific-summary.json).
New evaluation source `009b5d92529792b0db32798407cf56c25416beb5`; free isolated M4
root `~/Local/native-recovery-hu100-20261008/results/native-hu100-playing-baseline/`.
**40,960 final hands /160,425 actions**, 2,048 duplicate blocks/opponent, paired
seat rotations, average versus the same native-menu uniform reference. All final
actions/settlements independently replayed; all hands/decisions fully reproduced.
Pilot320 hands/root2026100819711 excluded from final inference; finalroot2026100819712.
Cost-only frozen counts preceded outcomes; 142.59s science plus archive within the
fresh 30-minute cap. Whole-family10GiB/pressure/originalswapbaseline+.5GiB/disk15.5/AC
guards complete; no correctness/resource failure or retry. All four old timers
disabled. No new training, checkpoint selection, cleanup, release or merge.
Per-opponent BB/100 and block95% intervals, paired differences, street/opponent
known-positive/zero/missing rates, actions and latency are in the report/CSV.
Results are a development baseline only; no general-strength or release claim.
Existing training/recovery/capacity evidence and archives below remain unchanged.

[Existing Research-Cloud folder](https://drive.google.com/drive/folders/1D2f8JkP1oZYPmeph9AexXD5ZnSLgBqfI),
[baseline ZIP](https://drive.google.com/file/d/1QEHJJ_yPJbfHYkX1Taa3wM4RnblVPdK1/view)
`native-hu100-playing-baseline-20261008.zip`: **574,958,858 bytes /227 members**,
SHA256 `a2c6f3106bdff486ece8ed1cec53521c235fe3eaf0c9debbae8b901e5ea5421d`.
Embedded `ARCHIVE-MANIFEST.json.gz`: decompressed JSON SHA256
`3ae2ec4cd2d8b5b41fc3e1f81c5bc1df9d75840a916a243d06f2259e895aee61`,
compressed member SHA256 `82d3870d094cbdec5341250d8c3ede6cefdb5115e20ef17a5868164dcc1f63ff`.
All sizes/hashes read back locally; native uploaded1/uploading0/conflicts0 plus
independent cloud ID/name/size/parent accepted. No remote-byte download.
[Local receipt](docs/reports/native-hu100-playing-baseline-artifacts/archive-local-receipt.json),
[native receipt](docs/reports/native-hu100-playing-baseline-artifacts/archive-native-upload.json),
[cloud acceptance](docs/reports/native-hu100-playing-baseline-artifacts/archive-upload-acceptance.json).

The exact audited average snapshot is
`research/run-01/final/models/ffd53decdd4af5bffc0ae34e98144d43e27eef92a49033a7d4008615576a93be.json.gz`,
**79,195,090 bytes**, SHA256
`ffd53decdd4af5bffc0ae34e98144d43e27eef92a49033a7d4008615576a93be`.
It is byte-identical to the original final average member indexed below; native
`.json.gz` snapshot suffix does not change its streaming JSONL format. Training
checkpoint/source/audit identity remains the [15-asset model index](docs/reports/native-recovery-hu100-artifacts/followup-model-index.json).
Selected evaluation source tar: `research/exact-source/source-009b5d9.tar`,
**5,242,880 bytes**, SHA256 `06590f243cb1df7726fabf3035fb1383b2615f46c963b2fb28538dd2e8bbd9ef`.
Full source restores through Git commit `009b5d92529792b0db32798407cf56c25416beb5`;
requirements and installed engine/environment fingerprints are pinned in each manifest.
Per-opponent members: `research/run-01/final/{opponent}/` contains manifest,
schedule, explicit private-action seeds, hands, decisions, timing and report;
`research/run-01/final-audit.json` and `final-reproduction/` contain full independent
replay and deterministic reproduction. Pilot/reproduction, qualified/reviewed
source receipts, findings, claims, raw resource samples and source are retained.

Download the indexed ZIP into a **fresh ignored directory**. Run
`shasum -a 256 LOCAL_DOWNLOADED_HU100_BASELINE_ZIP` and require the whole hash above;
extract with `python3 -m zipfile -e LOCAL_DOWNLOADED_HU100_BASELINE_ZIP
results/retrieved/pr197/NEW_HU100_BASELINE_ROOT`. Run `shasum -a 256
results/retrieved/pr197/NEW_HU100_BASELINE_ROOT/research/run-01/final/models/ffd53decdd4af5bffc0ae34e98144d43e27eef92a49033a7d4008615576a93be.json.gz`
and require the model hash above. Check required member sizes/hashes against the
embedded manifest before use. Configuration still names the original retained
input path; any later explicitly authorized reproduction must place verified
bytes in that path within a fresh ignored checkout, preserving active originals.
These restoration commands do not authorize another execution or consume a retry.

Prior post-integration closeout JSON also accepted after its original copy's
premature missing-item-ID failure (no copy retry):
[native-recovery-hu100-final-integration-20261008.json](https://drive.google.com/file/d/1Em7UXm-Y5ONd2561_sR6txeYCt8Cmdbw/view),
**13,870 bytes**, SHA256 `e4a260ea3ab2205ad600314c8d170ef49bece1ceea1c79bd370bf05055c39974`,
same cloud folder; native uploaded/no pending/no conflicts and independent cloud
ID/size/parent accepted. It preserves original review11/green0efeaef CI/timers;
[acceptance and retained failure](docs/reports/native-hu100-playing-baseline-artifacts/prior-integration-upload-acceptance.json).
No prior archive was changed; all open PR roots and dependencies remain retained.

[Post-seal closeout supplement](https://drive.google.com/file/d/1pTsqGGQm-rGfDPglRW1o4c2GFDLOqmI5/view)
`native-hu100-playing-baseline-closeout-20261008.json`: **50,023 bytes /18 embedded
UTF-8 members**, SHA256 `2444c12171b99af52964c7e1aaf2535b092fceb3e043daa7fb398929cd58e503`.
Embedded `member_manifest_and_content` canonical JSON (sorted keys, separators
`,`/`:`) SHA256 `8955a409d9ecd2436fbd5488ee39c67507f6c52d99f1e7ee21c682bb8d48e413`;
every member's UTF-8 byte count/SHA256 read back locally. It retains the post-seal
archive guard/resources/logs, native/cloud acceptance, exact-source green CI,
review15, disabled timers and report/PR status snapshots. Own upload acceptance
and later documentation-head CI necessarily postdate its snapshots; final Git
receipts/index and current PR checks are authoritative. Native uploaded1/
uploading0/conflicts0 plus independent cloud ID/name/size/parent accepted; no
remote-byte download. [Local receipt](docs/reports/native-hu100-playing-baseline-artifacts/closeout-local-receipt.json),
[upload acceptance](docs/reports/native-hu100-playing-baseline-artifacts/closeout-upload-acceptance.json).
Download to a fresh ignored directory; `shasum -a 256 LOCAL_DOWNLOADED_HU100_BASELINE_CLOSEOUT_JSON`
must match the whole hash above. Read `member_manifest_and_content`: each `utf8`
string restores the named member only after its encoded UTF-8 length/SHA256 match
`bytes`/`sha256`, into a fresh destination preserving active originals.
Independent evidence review15 found no actionable P1/P2 at `b22de859a4787c91bd5c84e400da96466dd191fa`;
[review and scope limits](docs/reports/native-hu100-playing-baseline-artifacts/evidence-review.json).
[Full CI passed on executed009b5d9](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/actions/runs/37755600562).
Required CI on the later final documentation head must pass before handback;
[current PR checks](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/197/checks)
record that subsequent status. No merge.

[CI clock correction supplement](https://drive.google.com/file/d/1JgPvyX4DBy3QuebjA6Ekw2NACXUNEbYf/view)
`native-hu100-playing-baseline-ci-clock-20261008.json`: **39,804 bytes /13 embedded
UTF-8 members**, SHA256 `d58561fe00cebcbf99af7947f970e64f4aaf419bad1513958a085077005c8e3f`;
canonical `member_manifest_and_content` SHA256
`c06058675b6b1b0f1ef0a6db20d28be59d3ec605e8e5a68810d802754e35edd3`.
Every member locally read back; native uploaded1/uploading0/conflicts0 and
independent cloud ID/name/size/parent accepted, no remote-byte download. Raw
failed CI log/patch, guarded 48-test M4 qualification and independent review16
are retained. Test-only source `fa84b84c6a32caaf557cd3823b885f015bb7d524` freezes
one historical fixture's clocks; production code/guards/deadlines/data remain
unchanged from executed009b5d9. [Correction and archive acceptance](docs/reports/native-hu100-playing-baseline-artifacts/ci-clock-correction.json).
Restore like the closeout JSON above: download to a fresh ignored directory,
`shasum -a 256 LOCAL_DOWNLOADED_CI_CLOCK_JSON` must match the whole hash, then
verify each UTF-8 member's bytes/SHA256 before reconstructing it. Existing primary
and closeout archives are untouched. Snapshot CI status predates later final-head
checks; current GitHub checks are authoritative. No new science or merge.

## PR197 follow-up — recovery verified / HU100 measured capacity stop, October 8, 2026

[PR197](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/197),
[owner authorization](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/197#issuecomment-6054725121),
[report](docs/reports/native-recovery-hu100.md),
[scientific receipts](docs/reports/native-recovery-hu100-artifacts/followup-scientific-closeout.json).
Final scientific source `c4058b7f14a6df85e01f8354de676091572ab1bc`; retained
HU20 training source `64318398fea423a9c43c0db8635a3724e05bd55f`, same binary.
One full comparison verified every IEEE state/current/average probability and
bounded recovery metadata. **HU100 all four pilot sets and atomic capacity stop
fully audited: 11,042,440 nodes /3,255,387 entries. No 1B milestone reached.**
Native entry ceiling followed measured 2× export/audit headroom; no hard resource
guard fired, no retry. Original failed campaign below remains unchanged.
M4 ignored root `results/native-recovery-hu100/followup-01`, separate terminal
`followup-state.json`. Qualification110 Python/7Rust/build/artifact, independent
source review9 and full CI passed; evidence review10 found no blocking P1/P2
findings at documentation source `288b3f104dd61d030dfd75b65f632fdf3a1f610a`.
[Review](docs/reports/native-recovery-hu100-artifacts/followup-evidence-review.json).

[Existing Research-Cloud folder](https://drive.google.com/drive/folders/1D2f8JkP1oZYPmeph9AexXD5ZnSLgBqfI),
[follow-up ZIP](https://drive.google.com/file/d/1kMXJIUUB6YkYphhHSKsRp3Xacz_Oxno2/view)
`native-recovery-hu100-followup-20261008.zip`: **722,130,867 bytes /164 members**,
SHA256 `cd2e3c197ec2adbf8e161b1aaca39eccff017fc9aaf4ff0cfe667122e186b16f`;
embedded `ARCHIVE-MANIFEST.json` SHA256
`84fadd58a44f8dcdbfcf157beb262797ead77767c544324d14589f151c4abfe4`. All member sizes/hashes read back
locally; native uploaded1/uploading0/conflicts0 and independent cloud ID/name/
size/parent accepted. Remote bytes not downloaded.
[Receipt](docs/reports/native-recovery-hu100-artifacts/followup-archive-receipt.json).

All **15 checkpoint/current/average member paths, sizes/SHA256 and audit status**
are in [model index](docs/reports/native-recovery-hu100-artifacts/followup-model-index.json).
Pilot checkpoints: `research/followup-01/pilot-01/training/HU100-2026100601-{nodes}.json.gz`
(nodes100000/1000000/5000000/10000000). Capacity checkpoint:
`research/followup-01/growth-01/training/HU100-2026100601-1000000000.json.gz`,
**114,633,184 bytes**, SHA256
`234628a0390502f6b17f4bad3486c47c2a5aa7a297fc611e00287533ea1f4567`;
filename/requested1B is incomplete, **actual11,042,440 nodes** verified.
Final exports/audit: `research/followup-01/final-capacity-audit/`.
Exact source tar `research/followup-01/worker-source.tar`, binary `worker/hu20-trainer`;
all logs, continuous samples, setup/operator failures, reviews, qualifications,
claims/CLOSEOUT and measured capacity receipts retained.
HU20 input/model dependencies restore from the original accepted PR197 ZIP below;
exact member hashes also appear in `research/followup-01/retrieval-and-archive-provenance.json`.
Two archival metadata fields are superseded by the
[provenance correction receipt](docs/reports/native-recovery-hu100-artifacts/followup-provenance-corrections.json).

Download into a **fresh ignored directory**; run `shasum -a 256 LOCAL_DOWNLOADED_FOLLOWUP_ZIP`
and require the whole hash above. Extract with `python3 -m zipfile -e
LOCAL_DOWNLOADED_FOLLOWUP_ZIP results/retrieved/pr197/NEW_FOLLOWUP_ROOT`; verify
required member size/SHA256 against the embedded manifest/model index before use.
Original HU20/historical #182 restoration below remains unchanged. No model enters
Git. All science exited; timers disabled; no cleanup/merge/release/arena/paid
compute.

[Follow-up closeout ZIP](https://drive.google.com/file/d/16Cye_hUW6UyEbDpk112C0NC1O20mm_GC/view)
`native-recovery-hu100-followup-closeout-20261008.zip`: **330,439 bytes /31 members**,
SHA256 `2921af44703c8c1fe8ea03278b7011f73ded1c99305c221f6753a626c7673ccc`;
embedded `ARCHIVE-MANIFEST.json` SHA256
`be42cb352154a81c2bde068118d591fa0de84550a696f5bd68c2c8f8aa3c7f6b`.
Every member read back locally; native uploaded1/uploading0/conflicts0 plus
independent cloud ID/name/size/parent accepted; no remote-byte download.
[Receipt](docs/reports/native-recovery-hu100-artifacts/followup-closeout-archive-receipt.json).
Members include `closeout/followup-evidence-review-round10.json`,
`closeout/followup-timers-final.json`, `closeout/worker-closeout.json`,
`primary-archive/followup-provenance-corrections.json` and primary archive
guard/upload metadata. Report/index/PR snapshots predate this ZIP own acceptance;
final Git receipt/index supersede them. Retrieve to a fresh ignored directory:
`shasum -a 256 LOCAL_DOWNLOADED_FOLLOWUP_CLOSEOUT_ZIP`, require the whole hash above,
then `python3 -m zipfile -e LOCAL_DOWNLOADED_FOLLOWUP_CLOSEOUT_ZIP
results/retrieved/pr197/NEW_FOLLOWUP_CLOSEOUT_ROOT`; verify needed member
size/SHA256 against the embedded manifest. No original archive was replaced.

## PR197 original campaign — native recovery / HU100 resource stop, October 8, 2026

[PR197](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/197),
[protocol](docs/native-recovery-hu100.md), [result](docs/reports/native-recovery-hu100.md).
Scientific source `64318398fea423a9c43c0db8635a3724e05bd55f`; isolated M4 checkout
`~/Local/native-recovery-hu100-20261008`, ignored campaign root
`results/native-recovery-hu100/`. Qualified build/7 Rust tests/81 Python fixtures/
artifact guard. **Reference 1B current/average fully verified and pinned; recovery
saved/exported to same endpoint, equivalence interrupted by RSS guard; HU100 NOT RUN.**
Comparator detected 5.555-GiB aggregate RSS; no retry/raised limit. All failures and
completed but unaudited files retained. No equivalence or HU100 growth claim.

[PR197 Research-Cloud folder](https://drive.google.com/drive/folders/1D2f8JkP1oZYPmeph9AexXD5ZnSLgBqfI),
[science ZIP](https://drive.google.com/file/d/1hNbCAU71BcYFxVBx2OSmqYtp0sXfhmcS/view)
`native-recovery-hu100-resource-stop-20261008.zip`: **1,380,462,715 bytes /108 members**,
SHA256 `4b4cc0e890756ee076a31737a3f5abc8af63d0f2a9065f28c3dc83baad38f88f`;
embedded `ARCHIVE-MANIFEST.json` SHA256
`b5e506be66fb68700be6332155bc726835e2dc42e19fa4b746165477327aa3d5`.
Every member size/hash verified locally. Native uploaded=1/uploading=0/no conflicts;
independent cloud ID/name/size/parent confirms acceptance. No remote-byte download.
[Receipt](docs/reports/native-recovery-hu100-artifacts/archive-receipt.json).
Exact source tar `research/worker-source.tar`, binary `worker/hu20-trainer`;
all plans/qualifications/logs/resources/failures/retrieval input retained.

Restore into a fresh ignored directory after downloading the indexed ZIP and
verifying its whole hash: `python3 -m zipfile -e LOCAL_DOWNLOADED_ZIP
results/retrieved/pr197/NEW_ROOT`; check every embedded member size/SHA256 before
use. Required models are `research/reference-02/training/HU20-2026100601-{nodes}.json.gz`
(nodes 100000000, 500000000, 1000000000) and
`research/recovery-02/training/HU20-2026100601-1000000000.json.gz`;
exact sizes/hashes/status in [milestone summary](docs/reports/native-recovery-hu100-artifacts/milestone-summary.json).
Exports: `research/{reference-02,recovery-02}/{current.json.gz,average.jsonl.gz}`;
all byte/hash pairs in the embedded manifest. Only reference 1B has full export audit.

Historical input `research/inputs/historical-500M.json.gz`: **171,794,336 bytes**,
SHA256 `a5318cd586c0b170a68334e4236111faddabaf7f686c071958757db888afab47`.
Original retrieval checked #182 MERGED, verified Drive archive ID
`1V2bbJ9kf0_MTdqwfcoo__XnCMWjAEkbi` whole SHA256
`1c71bdc9373993be071c2c231e2e2cfa24be4d506a864ffc3e86eed3bb15e16f`,
manifest `356afb24d65857560e88da09d9ba9b8cc08eee0fbf36c7830f5ec72ab77e2db1`,
member `research/inputs/O-2026100601-500000000.json.gz`.
Command: `.venv/bin/python results/native-recovery-hu100/retrieve-parent.py` on M4;
receipt now archived at `research/inputs/retrieval.json`. No cleaned #182 original
or active other-agent dependency was changed. Independent final review round 5 found no blocking evidence findings.
[Closeout supplement](https://drive.google.com/file/d/14MOuquGcYRPyeI5PUDW2Tdbmg8bPPxR9/view),
`native-recovery-hu100-closeout-20261008.zip`: **99,275 bytes /24 verified members**,
SHA256 `41534b63cb6f1aecaab0e1c9d0082f5b3c5e353c9465c49e99bd33714138b7f6`,
embedded `ARCHIVE-MANIFEST.json` SHA256
`d6c5f21ba8d1854962e6c4dbad44d76f825bd3aa8d3f520c5109e99f6522f156`.
It contains derived summaries, review/timer receipts, main archive member index,
upload evidence, archival guard records and report/index snapshots. All local
member size/hash checks passed; native upload complete/no conflicts and independent
cloud ID/name/size/parent acceptance match. No remote-byte readback.
Restore with `python3 -m zipfile -e LOCAL_DOWNLOADED_CLOSEOUT_ZIP
results/retrieved/pr197/NEW_CLOSEOUT_ROOT`, after whole hash verification; verify
embedded members. [Supplement receipt](docs/reports/native-recovery-hu100-artifacts/closeout-archive-receipt.json).
Closeout completed at 08:35 Madrid; all owned processes exited and all four
campaign timers disabled. All open PR197 originals retained; no cleanup applied.
## v0.4.2 published stable Latest — October 8, 2026

[Release PR #198](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/198), branch `feature/v042-release`; [readiness and publication sequence](docs/releases/v0.4.2/READINESS.md). The owner authorized the release PR, reviewed green-check merge, exact-source tag and stable Latest. No new research, retraining, extraction or selection. The historical #188 unpublished package below remains unchanged.

Input retrieval on M4 uses the already-synced [canonical #188 ZIP](https://drive.google.com/file/d/1ismlfD-LKQfFqAAR3O5LN_6UVmebHChH/view), `~/Local/Research-Cloud/PR-188-HU20-O-10B-LBR/hu20-v042-lbr-complete-20261008.zip`. Whole SHA256 `7a36e20f5e4560ec98d14ecaa4a6bb1fe77a7ecf1a5aa710cd1e03e586b45a80`, embedded `ARCHIVE-MANIFEST.json` SHA256 `f5354027221c0750b086c3ff2553f6acdaded38b218a37963922f5e42544b702`. After confirming #188 merged, only the six `research/package/` members were copied into ignored nonsynced `~/Local/v042-release-20261008/source/results/v042-release/preparation/`, validating member sizes/SHA256 and the original standalone verifier against source `1d80bd02c2e8acf2dc99b75f6e0349bb55a941d8`. [Retrieval receipt](docs/releases/v0.4.2/verification/retrieval-receipt.json). Remote archive bytes were not downloaded; this is fresh local archive/member verification of the accepted canonical input.

To reproduce retrieval on M4, verify the indexed ZIP and embedded manifest hashes, then run `unzip -n "$ARCHIVE" 'research/package/*' 'ARCHIVE-MANIFEST.json' -d results/retrieved/v042-release` in a fresh ignored directory and verify every selected member against that manifest. Run the extracted `verify_v042_bundle.py` with `--expect-source 1d80bd02c2e8acf2dc99b75f6e0349bb55a941d8`. Never use `research/package-attempt-01/`. Model member `research/package/O10B-HU20-opponent-sampled-average-seed-2026100601.jsonl.gz`, **249,237,403 bytes**, SHA256 `15736cc61a72baa1e6722b1566897917ffb6fdf8bea8874a82b5485fe95d4bae`.

The [M4 deterministic smoke](docs/releases/v0.4.2/verification/smoke-summary.json) and [resource/source receipts](docs/releases/v0.4.2/READINESS.md#verified-integration) pass. Release working files and runtime journals remain in the fresh M4 root above and ignored M1 `planning/v042-release/` / `results/v042-release/`. The final seven assets are published as stable Latest at [v0.4.2](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/releases/tag/v0.4.2), release ID 406532927, tagged source `a53f167fa736a481339034d1a7235202d599418c`. [Publication record, exact asset hashes and retrieval verification](docs/releases/v0.4.2/PUBLICATION.md). Publication manifest SHA256 `0257d1c3d724a0b3a81747a4868c1f236858b4fcc2c4d234797988daa618d82c` binds that exact source and preserves #188 preparation provenance. Fresh authenticated draft and unauthenticated public seven-file downloads independently verify on M4; the supported runtime loads the freshly published default and independently audits every smoke action/settlement. Latest and all older public asset URLs verify. Retrieve all seven files with `gh release download v0.4.2 --dir results/retrieved/v042-publication`, then on M4 run the downloaded `verify_v042_bundle.py` with `--expect-source a53f167fa736a481339034d1a7235202d599418c --require-publication`. Use a fresh ignored nonsynced directory. Raw receipts/journals remain in the indexed own release roots, including `merged-source/results/v042-release/public-download-01/` and `public-runtime-smoke-01/`; no heavy M4 release job remains. Existing v0.4.0/v0.4.1 release assets remain pinned and available. No evidence deletion, archive eviction, other PR root changes or post-publication cleanup is part of this task.

## PR196 — native HU100 engineering preparation, October 7, 2026

[PR196](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/196),
[protocol](docs/native-hu100-preparation.md), [validation](docs/reports/native-hu100-preparation.md).
Preparation only: no campaign checkpoint/export, resource pilot, arena/benchmark,
large artifact download or research archive was produced. Transient deterministic
fixtures remain outside Git. Future campaigns require an owning PR and the
full Research-Cloud archive/member/upload/retrieval receipts below; there is no
new restoration link or deletion authorization from this preparation.

## M1 storage vacuum and upload preference — October 7, 2026

Removed **1,185 merged PR166/PR162 research copies /7.149 GB logical** and **2,230
inactive download-cache files /0.439 GB allocated**: **7.573 GB measured reclaimed**,
**31.022 GB free** at cleanup while PR190 continues writing. Open #188/#190 roots
and dependencies, all PR185 roots, primary board-pooling inputs, shared Git, active
source/helpers/caches, credentials, personal files and synced archives remain.

[Selection and restoration](docs/artifacts/m1-vacuum-20261007.md),
[full per-path receipt/restore helper](https://drive.google.com/file/d/1rl31gm8Zem_dHI_gJL-ek9pQyFp9YqdO/view)
(467,969 bytes; SHA256 `55fd3febc6eacb0373a26acd1e708c41ed055c735681473d51dd3d437f30697c`).
The owner accepts confirmed Drive uploads for cleanup without downloading archives
or repeating hash audits. Existing manifests and original path/size/modification
history were used; changed/uncertain files remain. Exact canonical Drive IDs,
members and existing hashes are in the receipt. Run its
`restore.py --original ORIGINAL_ABSOLUTE_PATH --out results/retrieved/NEW_FILE`.
No payload download/repeated hash audit, synced deletion/eviction or unattended work.
Earlier retention claims are superseded only for the exact receipted paths.

## M4 storage vacuum — October 7, 2026

Owner-authorized removal of **279 merged PR162 duplicate inputs /4.807 GB logical**
and **4,244 inactive Chrome/Homebrew/Java cache files /2.157 GB allocated** reclaimed
**6.951 GB measured**; free space rose from **64.467 to 71.419 GB**. Open #188/#190
roots/dependencies, all PR185 files, primary board-pooling inputs, shared Git/source,
Codex runtime cache, personal files and synced archives remain protected.

[Verification and restoration](docs/artifacts/m4-vacuum-20261007.md),
[full per-path receipt and restore helper](https://drive.google.com/file/d/1YXuVlKUvNrTqWBtWIEPd_QEVWCDbBTzG/view)
(495,976 bytes; SHA256 `556b679e391026da60c82f5669f44fb1c84e89a66f5b62983d95c1a3c7cc3b79`).
The [PR162 canonical archive](https://drive.google.com/file/d/1_6dRapLReZ9-sAMPaePNX-nehXowGwki/view)
and all 2,809 members freshly verify; current native/cloud upload acceptance agrees.
Each removed research path records its exact archive member/size/SHA256 in the receipt;
run its `restore.py --original ORIGINAL_ABSOLUTE_PATH --out results/retrieved/NEW_FILE`.
Sample restoration passed. No remote-byte download, synced deletion, eviction or
unattended cleanup. Earlier retained-original statements are superseded only for
these exact receipted paths.

New entries follow the [shared storage and archive-receipt contract](docs/artifact-storage.md).
The [tracked-payload audit](docs/reports/necessary-cleaning.md) identifies retained Git evidence;
its retention list is not cloud verification or deletion approval.

## PR188 — fresh v0.4.2 LBR confirmation passes narrowly

[Predeclaration](docs/hu20-v042-lbr-confirmation.md), [PR188](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/188). M4 work root `~/Local/hu20-o-10b-lbr-20261007/`; light M1 checkout `/Users/dberweger/Local/v042-lbr-confirmation/`. All six #185 exports match their original manifest hashes; **34,826,546 keys** pass current-main `entries`/`visits`/`zero_mass` direct-JSON exactness, zero mismatches. [Per-model receipts and scientific-source hashes](docs/reports/hu20-v042-lbr-artifacts/). Only #186 compact storage differs from the unchanged #176/#185 scientific pipeline; all play/reporter/auditor files are pinned.

Excluded pilot root **202610077101**, final **202610077201**; no #185 or pilot hands pooled. Fresh **24,576 LBR blocks/model /294,912 LBR hands** give **−1.091512 [−4.965223, +2.782198] BB/100**, lower >−5 passes by 0.034777; half-width 3.873710 meets ≤5. All four v0.4.2 candidate checks pass when combined with #185. Final 299,520 plus excluded pilot 10,752 hands /**1,456,557 actions and settlements** independently replay. Zero incomplete LBR decisions. [Report](docs/reports/hu20-v042-lbr-confirmation.md), [independent audit](docs/reports/hu20-v042-lbr-artifacts/final-audit.json), [summary](docs/reports/hu20-v042-lbr-artifacts/final-summary.json).

Final completed **October 8 01:57:25 Madrid**, in 7h49m52s within the owner-approved 12-hour cap; original eight-hour admission stop and before-hands cache failure retained. At most three M4 workers, peak 1.024323 GiB, 3-GiB guard and ≥15-GiB disk floor passed. Scientific snapshot `0621302417589fc3823765e939e8ad05ff6d8391`; final bundle hash `8d9fd3ff6f17e602f495fdebaccf8eb156a6a02300312e0a102720c56c611d99`. Frozen science excludes all later main changes.

**Complete science/package archive:** [hu20-v042-lbr-complete-20261008.zip](https://drive.google.com/file/d/1ismlfD-LKQfFqAAR3O5LN_6UVmebHChH/view?usp=drivesdk) in [PR-188-HU20-O-10B-LBR](https://drive.google.com/drive/folders/1mv9v1VV2-Szfn8jNAjvpU4oWvRdqIkY2), synced native `~/Local/Research-Cloud/PR-188-HU20-O-10B-LBR/` on both Macs. **1,982,165,922 ZIP bytes /1,996 source members plus embedded manifest, all 1,997 readbacks verified**. Whole SHA256 `7a36e20f5e4560ec98d14ecaa4a6bb1fe77a7ecf1a5aa710cd1e03e586b45a80`; embedded `ARCHIVE-MANIFEST.json` SHA256 `f5354027221c0750b086c3ff2553f6acdaded38b218a37963922f5e42544b702`. [Archive receipt](docs/reports/hu20-v042-lbr-artifacts/archive-receipt.json), [current native upload acceptance](docs/reports/hu20-v042-lbr-artifacts/archive-native-upload.json), [independent cloud ID/name/size/parent](docs/reports/hu20-v042-lbr-artifacts/archive-cloud.json). Native uploaded=true, uploading=false, conflicts=false, exact bytes. Cloud metadata independently agrees. **Remote archive bytes were not downloaded**; full local archive/member readback and upload acceptance are distinct evidence.

Contains `research/pilot/` and `research/final/` raw play, plans, reports, independent audits, resource/launch logs; all frozen/current source and environment snapshots; freshness searches, control scripts, original eight-hour admission stop and before-hands cache failure; M1 coordination receipts; six exact model inputs. All input/checkpoint origin manifests and restoration dependencies remain pinned in [preflight](docs/reports/hu20-v042-lbr-artifacts/preflight.json) and #185's indexed archives. Later main changes never enter the frozen scientific source. All originals retained; no deletion, eviction or other PR root changes.

**Unpublished package:** canonical members `research/package/`, fixed first seed **2026100601** exact 10B export named `O10B-HU20-opponent-sampled-average-seed-2026100601.jsonl.gz`, **249,237,403 bytes**, SHA256 `15736cc61a72baa1e6722b1566897917ffb6fdf8bea8874a82b5485fe95d4bae`. Five checksummed assets plus SHA256SUMS verify against preparation commit `1d80bd02c2e8acf2dc99b75f6e0349bb55a941d8`; [receipt](docs/reports/hu20-v042-lbr-artifacts/package-verification.json), [readiness](docs/releases/v0.4.2/READINESS.md), [card](docs/releases/v0.4.2/MODEL_CARD.md), [notes](docs/releases/v0.4.2/RELEASE_NOTES.md). Publication approval false, approved release source null; no release/tag/default change. `research/package-attempt-01/` is retained incorrect-source-binding evidence, never the package to use. System-Python rehash failure is retained under `research/coordination/closeout-failures.json`; corrected pinned-Python closeout rechecks all 403 scientific files.

Retrieve the linked ZIP into a fresh ignored nonsynced directory on M4. Do not overwrite an active input. Verify its whole hash before extraction, then every extracted member's bytes/SHA256 against the embedded manifest:

```sh
mkdir -p results/retrieved/pr188
# Download the indexed ZIP into this directory, or use the already-synced ZIP.
shasum -a 256 results/retrieved/pr188/hu20-v042-lbr-complete-20261008.zip
unzip -n results/retrieved/pr188/hu20-v042-lbr-complete-20261008.zip 'inputs/policies/*' 'research/package/*' 'ARCHIVE-MANIFEST.json' -d results/retrieved/pr188/extracted
python3.11 results/retrieved/pr188/extracted/research/package/verify_v042_bundle.py results/retrieved/pr188/extracted/research/package --expect-source 1d80bd02c2e8acf2dc99b75f6e0349bb55a941d8
```

[All six model members, exact sizes/hashes and per-member retrieval commands](docs/reports/hu20-v042-lbr-artifacts/archive-models.json). Members under `inputs/policies/`:

| Seed | 1B member (bytes, SHA256) | 10B member (bytes, SHA256) |
| --- | --- | --- |
| 2026100601 | `O-2026100601-1000000000.average.jsonl.gz` (142,677,367, `571e198266eabc6d8bb9de2d1aa76d9a68be0b2512222ea96874168989c6b74d`) | `O-2026100601-10000000000.average.jsonl.gz` (249,237,403, `15736cc61a72baa1e6722b1566897917ffb6fdf8bea8874a82b5485fe95d4bae`) |
| 2026100602 | `O-2026100602-1000000000.average.jsonl.gz` (143,137,499, `5a994484e4cbed5146c5f0d627ee12d0f22e8fc41ebb1f3628c80b112ba8d59b`) | `O-2026100602-10000000000.average.jsonl.gz` (251,732,642, `52de62633d8a56e17019be7b8db6b5e744043a40667e2352171f67119ac6f2ce`) |
| 2026100603 | `O-2026100603-1000000000.average.jsonl.gz` (142,318,596, `52794e8b2ce1a1c660cf9cf3514baf56256368cc7b57acbe12405349fb9d42f0`) | `O-2026100603-10000000000.average.jsonl.gz` (251,815,844, `b0e514d0f46e52de32fa4e183bd5b88ed259cf147f4af661f4cba034775a3b4f`) |

**Report/receipt supplement:** [hu20-v042-lbr-report-closeout-20261008.zip](https://drive.google.com/file/d/1UKhQLDGeKK_LykrioiNNLIG-VFfRAyWs/view?usp=drivesdk), **157,065 bytes /49 source members plus manifest, all 50 readbacks verify**, SHA256 `1580762a3f42bce05ee3bea0f086dfe9ca0b7d7b7754a52c400276de2de102f5`; embedded `ARCHIVE-MANIFEST.json` SHA256 `87ae60f877a0e390198315c1f20a39d4d21a3cfdb2d72a4e952bb865ce2a4fa0`. Same PR188 folder. Contains the updated report/index snapshot, protocol, package source/tests/card/notes/readiness/manifest/checksums, scientific summaries, first archive acceptance and coordination receipts. All 49 source hashes also match the completed M1→M4 transfer. [Receipt](docs/reports/hu20-v042-lbr-artifacts/report-closeout-archive.json), [native](docs/reports/hu20-v042-lbr-artifacts/report-closeout-native-upload.json), [cloud](docs/reports/hu20-v042-lbr-artifacts/report-closeout-cloud.json) accept exact ID/name/size/parent, uploaded/no pending/no conflicts. Remote bytes not downloaded. Extract `closeout/` into a fresh ignored path and verify embedded-manifest member hashes; models come from the complete science/package ZIP above.

[Terminal CI/review/merge receipts](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/188#issuecomment-6052959257) are appended after green-check merge and sealed separately in the same folder. This dated science/package record does not claim a merge before it occurs.

## PR193 — local bot-vs-bot spectator validation

[Guide](docs/spectator.md), [compact verification](docs/reports/web-spectator-verification.json). All 25 retained spectator hands /141 decisions and 12 human hands independently replay through the pinned loaders; 102 focused tests pass. Reversed and same-model pairings, pause, step, reload and historical observations are checked. These are interface checks, not a strength comparison.

Retain the active worktree `/Users/dberweger/Local/deepcfr-web-spectator/` and its ignored `results/spectator-browser/` journals, screenshots, browser reports (including the interrupted first attempt), independent audits and the original `evidence-manifest.json` plus `integration-evidence-manifest.json`. The manifest records member sizes/SHA256, excluding the local access token and browser profiles. The owned server and isolated smoke browsers are stopped. No archival, upload acceptance or original removal is claimed; at requested cleanup, check the PR status and use `~/Local/Research-Cloud/PR-193-web-spectator/` within the [designated project folder](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s).

Models in ignored `models/` are the existing release downloads: v0.4.0 `B100M-HU20-current-seed-2026093001.json.gz`, SHA256 `4534e7db2f69bedd54098b7eaa3c9bd82450838405ae162270a3b7684db9bedf`; v0.4.1 `O1B-HU20-opponent-sampled-average-seed-2026100601.jsonl.gz`, SHA256 `571e198266eabc6d8bb9de2d1aa76d9a68be0b2512222ea96874168989c6b74d`. Retrieve with the exact `gh release download` commands in the [readme](readme.md#install-and-play), then run the two model verifiers; the checked-in pinned manifests record their published release URLs and manifest hashes. No model binaries enter Git.

## PR185 — HU20 O at 10B, audited direct gain; LBR safeguard inconclusive

**Final status (October 7):** matched-seed three-lineage 10B−1B **+3.50 [1.63, 5.37] BB/100**, better for every seed. LBR **+2.79 [−6.25, 11.83]** fails to establish lower >−5; no package, model promotion or release. All 1,022,976 final +60,672 excluded pilot hands /5,959,763 actions and 160 native metrics independently verify. [Report](docs/reports/hu20-o-10b.md), [owner packet](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6031857945), [audit/review proof](docs/reports/hu20-o-10b-artifacts/confirmation-review-validation.json). Science finished at 05:05 Madrid inside the nine-hour cap; posting timeout at 05:15 after owner-reported hotspot disconnection is preserved. Native recurring checks disabled, shell monitor terminal. No scientific restart or further samples.

**Final M4 archive:** [hu20-o-10b-confirmation-retry-02-final-9h-20261007.zip](https://drive.google.com/file/d/1o75pBJpeTsynTzMc0ZDQEDPeVk88Yopt/view?usp=drivesdk) in [PR185 Research-Cloud](https://drive.google.com/drive/folders/1uTSTXQKn19JaGWTTx_lbrANfxO01xPtL), native `~/Local/Research-Cloud/PR-185-HU20-O-10B/`: **610 member-readback-verified files /1,764,022,787 ZIP bytes**; SHA256 `30044d57b7daf4b8eb2669b3320a54ac5e087c8161f8bebb47706e9ab795e1f6`, manifest `d1452a5b265eda1807e0dbccf0fca05421b692379c18e8704b85856ad9a09231`. [Receipt](docs/reports/hu20-o-10b-artifacts/confirmation-final-archive.json), [native uploaded/no uploading/no conflicts](docs/reports/hu20-o-10b-artifacts/confirmation-final-native-upload.json), [cloud ID/name/size/parent](docs/reports/hu20-o-10b-artifacts/confirmation-final-cloud.json). Contains complete final/excluded-pilot raw traces, independent audits, all 40 native boards/160 metrics, resources, source archive/patch, model exports or exact references, controls, owner packet, original STOP/outbox and archival provenance. No remote-byte re-download claimed; originals and synced files retained.

Retrieve the pinned ZIP using Drive ID `1o75pBJpeTsynTzMc0ZDQEDPeVk88Yopt` into a fresh ignored nonsynced directory; verify whole SHA256 above, then `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-confirmation-retry-02-final-9h-20261007.zip results/retrieved/pr185/final`. Verify every `ARCHIVE-MANIFEST.json` member before replay. Member `confirmation/owner-review-packet.json` SHA256 `56ab5846cb33897f85aa54a09d04271909907b17e24596ac8324dcff9dbe3c6b`; direct traces `confirmation/final/direct/run/direct-lineage-<1..6>.hands.jsonl.gz` and arena traces `confirmation/final/arena/run/<O|R>-<seed>.hands.jsonl.gz` have exact hashes in the embedded manifest and tracked independent audits. Restore unchanged models/prepared inputs through `confirmation/FINAL-RESTORE-REFERENCES.json`, native inputs via `confirmation/native-input-restoration.json`, and scientific source via `confirmation/source-523e4a34.tar` plus exact resource patch. Release model binaries remain outside Git.

**Terminal M1 support archive:** [hu20-o-10b-agent-monitor-closeout-20261007.zip](https://drive.google.com/file/d/1IQp-ceEUpFldwnDKxuyLdeVXunltTkRq/view?usp=drivesdk), Drive ID `1IQp-ceEUpFldwnDKxuyLdeVXunltTkRq`, **126 members /182,480 ZIP bytes**, SHA256 `e04c3e21d5791c76a30dfae4d2a2274be9cda7cde361905239f75b685dd551b6`, manifest `3ed6bbec56cef597bf30af8bdbd6ed3ee089fbe1f2737033f2f7be338a1b22a6`. [Receipt](docs/reports/hu20-o-10b-artifacts/confirmation-agent-monitor-archive.json), [native acceptance](docs/reports/hu20-o-10b-artifacts/confirmation-agent-monitor-native-upload.json), [cloud metadata](docs/reports/hu20-o-10b-artifacts/confirmation-agent-monitor-cloud.json). Members below `coordination/` retain monitor snapshots/alerts, SSH failure/bridge logs, manual support recovery, owner handoff, recurring-task prompt/ID/disabled receipt, AI checks, verified metadata retrieval and manually posted packet receipt. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-agent-monitor-closeout-20261007.zip results/retrieved/pr185/monitor-final`; verify its embedded manifest. Both support processes have terminated. No deletion, eviction, ongoing run or scheduled follow-on research.

**Final publication/acceptance snapshot:** [hu20-o-10b-final-report-closeout-20261007.zip](https://drive.google.com/file/d/1D8jaVpwITDOyJe0xHqp3rnO6189gUvO2/view?usp=drivesdk), **101 verified members /401,876 ZIP bytes**, SHA256 `8e596aff209c1284245e5ee360bf7f9367436460612bde021e25808ec95ef7c9`, manifest `f18af94579ef7d23aa4dec0e4d22ca1f131f7bb43b092b8f25d2c6c828682538`. [Receipt](docs/reports/hu20-o-10b-artifacts/confirmation-report-archive.json), [native](docs/reports/hu20-o-10b-artifacts/confirmation-report-native-upload.json), [cloud](docs/reports/hu20-o-10b-artifacts/confirmation-report-cloud.json). Retains dated final report/protocol/roadmap/index, chart, audit/model/plan metadata, Drive acceptance, manual packet posting/validation and corrected handoff. Retrieve by Drive ID `1D8jaVpwITDOyJe0xHqp3rnO6189gUvO2`, verify ZIP/member hashes, then `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-final-report-closeout-20261007.zip results/retrieved/pr185/report-final`. Members use `tracked/` and `closeout/` prefixes. Snapshot predates its own index entry and final-head CI. The archived local-validation test-count typo (10) is corrected to the actual 12 passing tests in [final validation](docs/reports/hu20-o-10b-artifacts/confirmation-local-validation.json); no test was skipped. Later CI/review/merge receipts remain in the same archive folder. Originals retained.

### Earlier PR185 snapshots (superseded for current status)

**Approved final freeze archive:** same PR185 Research-Cloud folder, `hu20-o-10b-final-9h-freeze-20261006.zip`, **24 verified members /114,436 ZIP bytes**, SHA256 `c7285c922ba0fcaca25ec369b8fd3369a639e5828e95d5935e3a171ad0fdfce8`, manifest `898ebb941ed8817b685713582e469896ff7f7c2416e70ae6174c71803be53f12`. [Receipt](docs/reports/hu20-o-10b-artifacts/confirmation-final-freeze-archive.json). Exact owner instruction, frozen plans/hash, posted-before-play receipt, reverified inputs/source, admitted control scripts, coordination validation and dated tracked-doc snapshots retained. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-final-9h-freeze-20261006.zip results/retrieved/pr185/final-9h-freeze` and verify every embedded-manifest member. Upload acceptance pending; originals retained. Current final play/audit traces will be sealed separately as `hu20-o-10b-confirmation-retry-02-final-9h-20261007.zip`; future completion is not claimed.

**T3 Nightly migration handoff:** owner requested app update to enable recurring agent checks. Durable M1 handoff `~/Local/hu20-o-10b-20261006/T3-NIGHTLY-HANDOFF.md` preserves the running final worker, bridge, shell monitor, frozen experiment and remaining closeout. Static handoff/pre-update health/UI evidence sealed in the same PR185 Research-Cloud folder: `hu20-o-10b-t3-nightly-handoff-20261007.zip`, **5 verified members /9,109 bytes**, SHA256 `21f1f83b4c74c177149f30b10e018beabbc657e80fdacf182ff4839b20772f40`, manifest `78b9ea49cd6e8ed54b2fe94608bcbfb9ace2c6fa7284baf16b54c5a81bda3d49`. [Receipt](docs/reports/hu20-o-10b-artifacts/t3-nightly-handoff-archive.json). Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-t3-nightly-handoff-20261007.zip results/retrieved/pr185/t3-handoff` and verify embedded member hashes. This archive records readiness to download, not successful installation. Upload acceptance pending; originals retained. Detached M4/M1 processes verified alive before update; agent should verify after migration.

**Owner-requested 30-minute health monitor:** [single updating PR comment](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6026108250); light M1 root `~/Local/hu20-o-10b-20261006/monitor-30m/`, read-only M4 health/plan checks until terminal status or nine-hour deadline. No scheduled AI wake-up, outcome inspection or scientific changes. Static setup/verified first snapshot ZIP in the same PR185 Research-Cloud folder: `hu20-o-10b-monitor-30m-setup-20261006.zip`, **9 verified members /8616 bytes**, SHA256 `a356dda42ff5583b4da71f6f152cc8797bcc89b0ecda57fd5c28031f4aff828b`, manifest `6cfd4b1df580da69e7109049ad549f847d0c595815cb5887e4687c12279a68ff`. [Receipt/start](docs/reports/hu20-o-10b-artifacts/monitor-30m-start.json). Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-monitor-30m-setup-20261006.zip results/retrieved/pr185/monitor-setup`, verify the embedded member manifest before use. Upload acceptance pending; originals retained. Active later snapshots/failures remain in the monitor root pending terminal archival; no future monitoring completion claimed.

**Owner-approved final frozen and running:** [approval](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6025914457), [counts/time/hash posted before play](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6025946569). Exact blind-sized design retained; only final admission/cap becomes **9 hours /32,400 seconds**. Arena root 202610066801, direct 202610067001; LBR 4,608, pressure 12,288, eleven others 256, all six direct pairs 65,536. **1,022,976 final hands**; excluded pilot 60,672; all 40 native boards and full independent replays/audits. Canonical plan SHA256 `5d41ada25f9b5cd46c9405a115c2b6d1a34bdfe53a42e5062e50ee8cbd5749a1`; [bundle](docs/reports/hu20-o-10b-artifacts/confirmation-final-plan.json), [owner instruction](docs/reports/hu20-o-10b-artifacts/confirmation-owner-final-approval.json), [source/models/native reverified](docs/reports/hu20-o-10b-artifacts/confirmation-final-preflight-verification.json). Expected finish October 7 **06:49 Madrid**, nine-hour deadline **08:38**, from 23:38:40 frozen start. Storage downtime excluded; one worker/8-GiB/≥15-GiB disk and all release rules/source unchanged. Owner packet follows all audits, no publication without explicit owner go. Earlier hold snapshots below remain historical.

**Final admission hold after complete blind pilot:** six arena arms, six direct pairs and native timing complete; scores uninspected. Proposed LBR 4,608 /pressure 12,288 /eleven others 256 /six direct pairs 65,536 duplicate blocks. Forecast **5 h 44 min nominal, 7 h 10 min including 25% headroom**, exceeds the prospectively agreed three-hour gate; no final plan/hash/play yet. Storage downtime already excluded. [Quote](docs/reports/hu20-o-10b-artifacts/retry02-confirmation-quote.json), [posted admission hold](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6025818676). Waiting for owner instruction; no active compute worker remains.

**Completed retry-02 pilot archive:** same PR185 Research-Cloud folder, `hu20-o-10b-confirmation-retry-02-20261006.zip`, **242 verified members /907,275,611 ZIP bytes**, ZIP SHA256 `5430046a6ea2bb67eeea9bb9f17a99649ef10037a4dfb6e66abd8825e4273895`, manifest `5f19c6d296170c93df30d2876047506a15a786f4bb67302a017212dd35ca5642`. [Receipt](docs/reports/hu20-o-10b-artifacts/retry02-pilot-archive.json), [archive post](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6025824801). Includes complete raw pilot traces, models/audits, scientific source archive/patch, native preparation/one timing result, full source/input verification, all controls/root searches/SD-cost quote and hold status. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-confirmation-retry-02-20261006.zip results/retrieved/pr185/retry02-pilot`, verify every embedded-manifest member, then follow `confirmation/RESTORE-REFERENCES.json` and `confirmation/native-input-restoration.json` for exact canonical #165/#176/#185 source/model/reference inputs. Upload acceptance pending; originals/open roots/synced files retained. Earlier running snapshots below are historical.

**Displayed analysed results:** [PR table/chart/seat splits/training and audit status](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6025778202). All four first-lineage contrasts and descriptive seat splits are taken directly from verified independent audits; no fresh pilot means/intervals/labels inspected. Exact posted body and immutable chart/audit inputs are sealed in the same PR185 folder, `hu20-o-10b-analysed-publication-20261006.zip`, **11 verified members /120,236 ZIP bytes**, SHA256 `192272fa13e2205e15a42178cf51636bf21f7ee9df20e124fdf2afce0369babe`, manifest `09b56e4e6864741700f56b3ae8ca2e822be1686970b5c2e00182205add8e2f38`. [Archive receipt](docs/reports/hu20-o-10b-artifacts/analysed-publication-archive.json), [value/markup validation](docs/reports/hu20-o-10b-artifacts/analysed-publication-validation.json), [dated pilot progress](docs/reports/hu20-o-10b-artifacts/analysed-publication-progress.json). A sub-megabyte M1 metadata archive is light coordination; all training/evaluation stays on M4. The first archival preflight ran before transfer completed and stopped before creating a ZIP; failure/correction notes retained. SCP later returned zero. Upload acceptance pending, originals retained. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-analysed-publication-20261006.zip results/retrieved/pr185/analysed-publication` and verify every embedded-manifest member. Primary remains **+3.98 [1.35, 6.61] BB/100**, one lineage; three-lineage release confirmation pending.

**Retry-02 preflight archive:** same PR185 Research-Cloud folder, `hu20-o-10b-confirmation-retry-02-preflight-20261006.zip`, **31 verified members /352,785 bytes**, ZIP SHA256 `27aaff7ce7120b859c5d10d56f096bab039f17f2e6ffe15180447a2a23679c1d`, manifest `c30a3277cc4eefffabef2f0af07ce71f711e7fefeaac57c1c6776b0531dff295`. [Receipt](docs/reports/hu20-o-10b-artifacts/retry02-preflight-archive.json). Stores new control scripts/predeclaration, full freshness/unreadable-path proof, all 203 restored-input member hashes, model/source/storage verification and dated tracked-doc/PR-body snapshots. Source/model/native data remain pinned to the canonical prior archives; no active trace is copied into this preflight ZIP. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-confirmation-retry-02-preflight-20261006.zip results/retrieved/pr185/retry02-preflight`, verify embedded manifest, then use `confirmation-retry-02/native-input-restoration.json` and prior entries for exact native/model members. Upload acceptance pending; originals retained. Active pilot/final traces will be sealed separately at completion or stop.

**Fresh confirmation restart:** [pre-pilot declaration](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6025392668), own M4 work root `~/Local/hu20-o-10b-20261006/confirmation-retry-02/`, controls `retry-02/`. Arena pilot/final 202610066701 /202610066801; direct 202610066901 /202610067001. All old stopped outputs remain immutable/excluded; no scores inspected. Six models and all 592 scientific files reverified, 203 native inputs member-hash verified, missing 1.141 GiB restored and matching inputs reused as immutable hard links. About 27.0 GiB free after restoration, **3.24 GiB extra after native copies, policy/request estimate, 3-GiB trace/archive reserve and ≥15-GiB floor**. [Preflight receipts](docs/reports/hu20-o-10b-artifacts/retry02-retry-storage-verification.json), [additional-file estimate](docs/reports/hu20-o-10b-artifacts/retry02-native-additional-space-estimate.json), [models/source verification](docs/reports/hu20-o-10b-artifacts/retry02-retry-input-verification.json). Pilots running; no final count/quote/hash freeze yet, no new playing-strength result or release package. All original statistical/resource/time/release checks stay binding. Earlier disk-stop/current-space descriptions below are dated snapshots.

**Status closeout supplement:** same PR185 Research-Cloud folder, `hu20-o-10b-confirmation-status-closeout-20261006.zip`, **33 verified members /134,621 bytes**, ZIP SHA256 `2474e1cf724d2435516e2877272db8fadb9704c9accc3c813069e78b4af06f03`, manifest `f2ffc15bf83435a4a4c2a077707b8ec161a6174b5f97bbe3af08e7392c05ee7d`. [Receipt](docs/reports/hu20-o-10b-artifacts/confirmation-status-closeout-archive.json). Includes dated report/protocol/index/roadmap, six audit/source/storage/cleanup/upload receipts, PR body/status and validation/CI handoff for `beb9bf7`. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-confirmation-status-closeout-20261006.zip results/retrieved/pr185/status-closeout` and verify every embedded-manifest member. [Posted current status](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6024617690). Upload acceptance pending; originals retained. CI for the later indexing commit is not assumed by this snapshot.

**Current confirmation status:** all three 10B seeds complete, both new 1B checkpoint/export hashes reproduce #165 exactly, all six full accumulator/current-policy audits pass. First-lineage direct **+3.98 [1.35, 6.61] BB/100**, better, independently audited. Conditional confirmation stopped on the ≥15-GiB free-disk guard during blind arena pilot **202610066301**: three complete arms and one partial, outcomes uninspected. Direct pilot **202610066501**, final freeze/matches, turn/river scores and release gates incomplete. No other-seed strength conclusion or v0.4.2 package. [Current report](docs/reports/hu20-o-10b.md), [source verification](docs/reports/hu20-o-10b-artifacts/confirmation-source-verification.json), [STOP](docs/reports/hu20-o-10b-artifacts/confirmation-pilot-stop.json). Preserve failed roots; fresh predeclaration/roots and measured quote required for retry. About 16.7 GiB free after archive; unchanged layout needs **≥23.35 GiB plus policy/request space**. [Storage calculation](docs/reports/hu20-o-10b-artifacts/confirmation-storage-plan.json). ETA withdrawn; PR stays open.

**Confirmation disk-stop archive:** [PR185 Drive folder](https://drive.google.com/drive/folders/1uTSTXQKn19JaGWTTx_lbrANfxO01xPtL), native `~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-confirmation-disk-stop-20261006.zip`: **103 verified members /1,270,367,609 bytes**, ZIP SHA256 `c1e1bbd0603a697e94d44da4ac69961fcd1771aae74d9d1296192910b1fdb8ea`, manifest `8d08e0023fabb92df8b9d5319401b2d7958b36daabf72f9a37625b79b3d8585c`. [Receipt](docs/reports/hu20-o-10b-artifacts/confirmation-stop-archive.json). New 602/603 average/current exports, all six audits, exact #176 source archive/patch, complete/partial traces, helpers, logs, failures and cleanup evidence retained. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-confirmation-disk-stop-20261006.zip results/retrieved/pr185/confirmation-stop`; verify embedded manifest, then follow `research/confirmation/STOP-RESTORE-REFERENCES.json` for hash-pinned unchanged native/model members from canonical #176/#165/#185 archives. Native upload now accepted (exact bytes, no conflicts); independent cloud metadata acceptance pending. Originals retained; synced files untouched.

**New trained exports:** `research/confirmation/policies/O-2026100602-10000000000.average.jsonl.gz`, **251,732,642 bytes**, SHA256 `52de62633d8a56e17019be7b8db6b5e744043a40667e2352171f67119ac6f2ce`; seed 603 corresponding member **251,815,844 bytes**, SHA256 `b0e514d0f46e52de32fa4e183bd5b88ed259cf147f4af661f4cba034775a3b4f`. [Six model/checkpoint identities](docs/reports/hu20-o-10b-artifacts/confirmation-models.json), [preparation completion](docs/reports/hu20-o-10b-artifacts/confirmation-preparation.json); individual `confirmation-export-audit-<seed>-<nodes>.json` receipts record current/average/checkpoint hashes and every stored node. These are research exports, with no release approval.

**Seed 603 training complete:** **3,780.96 s (63.02 min), 1.461-GiB peak sampled RSS**, exit zero/no guard failure; [receipt](docs/reports/hu20-o-10b-artifacts/seed603-finished.json). 1B checkpoint hash `63bb2ddb5bb102be82b919b5caa0ef95c1bcd5d852fe35af1762291525db7ac8` reproduces #165. 10B checkpoint member `O-2026100603-10000000000.json.gz`, **387,869,638 bytes**, SHA256 `71e3683936e69a3b4a4b7c286b2a8526e1eedd02f68aba1b34ae04a45c5e1392`. Seven-member ZIP `O-2026100603-10000000000-milestone.zip` in the same PR185 folder, **387,875,447 bytes**, SHA256 `e259d84cb5aaad7e2aec33d797fa2e5c6275c04ef7757ff21c19f5d5f34245da`, manifest `a2f8352bb8657ddaddc6434d0d41847cb32877a85ec16f3817b221c4ec56cc70`. [Archive receipt](docs/reports/hu20-o-10b-artifacts/seed603-10b-archive.json). Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/O-2026100603-10000000000-milestone.zip results/retrieved/pr185/seed603-10B` and verify every member/checkpoint hash. All eight new milestone ZIPs and two training tails are member-verified; [completion receipt](docs/reports/hu20-o-10b-artifacts/training-archive-complete.json), [all ZIP names/bytes/SHA256/manifest hashes](docs/reports/hu20-o-10b-artifacts/training-all-archive-receipts.json). Each milestone ZIP contains the matching `O-<seed>-<nodes>.json.gz` member; restore with `python3 -m zipfile -e <receipt-archive-path> results/retrieved/pr185/<seed>-<nodes>` and verify its embedded manifest. Seed-603 2B checkpoint SHA256 `a935fc2403dafb3ca982745f23c762f2de6a226cfa2a00e4d1667c26ee4e966d`; 5B `bb08472a95b11e2dc5c06565d59f6e04df0d4dc082d0d839528ee495c769d050`. New milestone cloud acceptance not yet claimed. Older active-training snapshots below are historical.

**Preliminary publication supplement:** `hu20-o-10b-preliminary-publication-20261006.zip`, same PR185 Research-Cloud folder, **13 verified members /192,070 bytes**, ZIP SHA256 `c40c17076b044e79f8bfae93d39042b2ec1209c73a37374f37f0852c7aa82e59`; manifest `4391c76c968468729dacd4b761d2791ce1aa217d2cef105b5e3336a79451d2ac`. All member readbacks pass. Members include `research/publication/{audits.json,strength-vs-nodes.png,strength-vs-nodes.svg}`, reproducible plotting source/historical input JSON and dated report/index/roadmap/PR/CI handoff snapshots. [Published preliminary results/chart and seed-602 completion](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6021715754). Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-preliminary-publication-20261006.zip results/retrieved/pr185/publication` and verify embedded manifest. Upload acceptance pending; originals retained. Full new-head CI remains required; this snapshot does not claim future training, CI or confirmation completion.

**Seed 602 completion receipt:** seed 602 finished 10B, exit zero/no failure, **3,888.30 s (64.80 min)**, peak sampled RSS **1.330 GiB**; all 1B/2B/5B/10B milestones complete and 1B matches #165. Seed 603 subsequently completed with exact parity; see the current status above. [Finished receipt](docs/reports/hu20-o-10b-artifacts/seed602-finished.json). Seed-602 10B checkpoint member `O-2026100602-10000000000.json.gz`, **387,635,205 bytes**, SHA256 `9c7d90b1bfeda26bb81462c742a17d04450e34077b9eb3bc35039877e4ee139f`. Seven-member ZIP `O-2026100602-10000000000-milestone.zip` in [PR185 Drive folder](https://drive.google.com/drive/folders/1uTSTXQKn19JaGWTTx_lbrANfxO01xPtL), **387,641,010 bytes**, SHA256 `122c4970149f1def9dc965d65ef4a8bacaba49101dfe9dddd60b663238348b06`; embedded manifest `7c7acbbb550aaaa3687e44979cc2b54c5a3963c29083210fdc5c85f79910af9c`. [All-member receipt](docs/reports/hu20-o-10b-artifacts/seed602-10b-archive.json). Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/O-2026100602-10000000000-milestone.zip results/retrieved/pr185/seed602-10B` and verify manifest/checkpoint hashes. New milestone upload acceptance pending; subsequent complete export audits pass, with no release promotion. Earlier active-training snapshots below are historical.

**Owner-approved amendment:** evaluation/audit now uses **8 GiB and one worker at a time**; training retains its original guard. [Pre-pilot amendment](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6020980784). The complete unchanged 10B export audit passes all **7,227,377 keys** at 6.216-GiB sampled peak RSS, 71.15 seconds. [Audit](docs/reports/hu20-o-10b-artifacts/export-audit-10000000000.json), [resource](docs/reports/hu20-o-10b-artifacts/audit-10b-8gib.resource.json), [one-line RSS patch and source hashes](docs/reports/hu20-o-10b-artifacts/owner-approved-8gib-source.json). Candidate average remains SHA256 `15736cc61a72baa1e6722b1566897917ffb6fdf8bea8874a82b5485fe95d4bae`, current `af6c1755c7cb816dbdb07ccd32d2dbde82fea3c2ab0c9a8946ce8525195c9bd1`; both now verified against first-seed 10B checkpoint `54553c008231126c94ec455e89dcbcdb162aa46736c1a40161cf0d63d666ab49`. All frozen final and excluded-pilot independent audits pass. The first-lineage primary is **better**, +3.98 [1.35, 6.61] BB/100, achieved half-width 2.626. Three-lineage confirmation subsequently triggered and stopped on its disk guard; see the current status above. Earlier stopped attempts and preparation archives below remain immutable historical records; their unaudited/stopped descriptions are superseded for current status only.

**Final counts frozen before play:** four contrasts ×61,440 duplicate blocks ×two seats = **491,520 final hands**, plus 32,768 excluded pilot hands. Fresh final root 202610066201; pilot 202610066101. Canonical plan SHA256 `a242aeccb1a46214fb7014c1fd72e2d1e66d5d98df3b7e2794acf17904322ad4`; all runner plans/hash/RSS patch and exact model identities pinned. [Frozen plan](docs/reports/hu20-o-10b-artifacts/final-plan.json), [quote](docs/reports/hu20-o-10b-artifacts/quote.json), [pre-play comment](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6021112472). Primary projection ±2.610; 43.52-minute serial play/report/replay quote including 50% headroom. Final play took 14.42 minutes; all independent final and excluded-pilot audits completed within the frozen two-hour cap. All **524,288 hands /2,763,383 actions** replay and raw-chip arithmetic, intervals and labels agree. [Independent audits](docs/reports/hu20-o-10b-artifacts/audits.json), [report and updated chart](docs/reports/hu20-o-10b.md), [preliminary PR table](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6021666029). Secondary 2B−1B +3.61 [1.01, 6.22], 5B−1B +4.19 [1.56, 6.82], 10B−R1 +15.82 [12.89, 18.75], all better. One lineage only; no direct 10B−2B/5B comparison or transitive chart values.

**Completed run archive:** `hu20-o-10b-8gib-run-20261006.zip` in [PR185 Drive folder](https://drive.google.com/drive/folders/1uTSTXQKn19JaGWTTx_lbrANfxO01xPtL), native `~/Local/Research-Cloud/PR-185-HU20-O-10B/`: **134 verified members /404,635,290 ZIP bytes**, SHA256 `a8e74b482d72e171d5002dc6f88a0239d1ed59fd0b89f28be65c8f4a8be83363`; manifest SHA256 `59f65431b81368c99389f4afd4b832a37966034d36053b4a28b6b505f0222049`. [Receipt](docs/reports/hu20-o-10b-artifacts/run-archive.json). Every member readback verifies; final/pilot raw traces, plans, reports, independent audits, failure/runtime receipts and source patch retained. Unchanged checkpoint/policy/source inputs restore via hash-pinned references in `closeout/RESTORE-REFERENCES.json` to the original preparation ZIP. Native Drive reports uploaded=true/uploading=false/no conflicts/exact size; independent cloud listing acceptance pending. No remote-byte re-download claimed.

Restore to a new ignored nonsynced root: `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-8gib-run-20261006.zip results/retrieved/pr185/run`; verify `ARCHIVE-MANIFEST.json` and restoration references. Raw members `research/final/<family>/run/direct-lineage-1.hands.jsonl.gz`; exact per-family SHA256s are in [audits](docs/reports/hu20-o-10b-artifacts/audits.json). Retrieve earlier source archive and apply the exact recorded RSS-only patch before replay. Later chart/report/PR/CI receipts are sealed separately. Originals and synced archives remain; no deletion/eviction or #166 touch.

The amendment is sealed in `hu20-o-10b-8gib-amendment-20261006.zip` under the same Drive folder: **18 verified members /39,472 ZIP bytes**, SHA256 `2bac43ef001ca803ab4d340169cfaf2e919d3612ff96eff9620cecbe003cc495`; manifest SHA256 `e415906c4fdecf100441ceca42144a5ad69ff54958e79217786324037fc2c07e`. All members pass readback. It contains the resource approval/protocol comment, unchanged successful full-audit output/resource receipts, revised orchestration, exact RSS-only source patch and full source hashes, model catalog and restoration references to the original preparation ZIP. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-8gib-amendment-20261006.zip results/retrieved/pr185/amendment`, verify the manifest, restore the original source archive, then apply the recorded one-line patch. Native/cloud acceptance for this new ZIP is not yet claimed; originals and earlier stopped-attempt archives remain.

### Original preparation snapshot and archive provenance

[PR #185](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185), [protocol](docs/hu20-o-10b.md), [dated preparation report](docs/reports/hu20-o-10b.md). Strength undecided: zero pilot/final poker hands. Separate unchanged 10B average/current native exports pass, but the full unchanged accumulator audit stops at 6.059 GiB; allocator-only retry also stops at 6.072 GiB. Both retain the 6-GiB guard; all failures are archived, no audit waived. 1B/2B/5B full audits pass. Conditional confirmation and v0.4.2 package are not triggered.

M4 root `~/Local/hu20-o-10b-20261006/`; M1 light coordination root same path; feature checkout M1 `~/Local/deepcfr-o-10b/`. Main source `cdc315f00a6d077af3a4d13c438103354d1b4b5b`, match source `8bbfc457`, exact native binary SHA256 `642a9cc96dabc6d4f74acf139338e4eb4d2ac22a1643b78db875eb230fc4bfbd`. All source checkpoints for seed 601 match #182’s indexed hashes. [Input/output/resource catalog](docs/reports/hu20-o-10b-artifacts/preparation-status.json). Reserved roots 202610066101, 202610066201, 202610066301, 202610066401, 202610066501 and 202610066601 have no matches in readable searched histories; unreadable M4 paths are retained. All remain unused by this campaign.

Destination [PR-185-HU20-O-10B](https://drive.google.com/drive/folders/1uTSTXQKn19JaGWTTx_lbrANfxO01xPtL), native `~/Local/Research-Cloud/PR-185-HU20-O-10B/`. Preparation ZIP `hu20-o-10b-preparation-stop-20261006.zip`: **81 verified members /3,074,383,890 ZIP bytes**, SHA256 `1124a6503be29a03d916be44b92c10f07056a28f48ba1423cbb29a68bf1107d6`; embedded manifest SHA256 `9a14bba765a5548e05c596ab9af68376333162cfdbc4c6cc618d1972dac65f5c`. Every member passes size/SHA256 readback. It preserves exact inputs, exports, both complete Git source archives, native binary, commands/helpers, failed preparations and dated running-training snapshots. Expanded source/build caches are represented by the immutable archives and exact binary. [Receipt](docs/reports/hu20-o-10b-artifacts/preparation-archive.json). Native upload currently pending, uploaded=false/uploading=true/no conflicts; folder ID/parent verified independently. No remote archive metadata acceptance or cloud byte readback claimed.

Retrieve into a **new ignored, nonsynced** directory: `mkdir -p results/retrieved/pr185; python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/hu20-o-10b-preparation-stop-20261006.zip results/retrieved/pr185`. Verify every `research/<path>` size/SHA256 against embedded `ARCHIVE-MANIFEST.json`, then follow `research/RESTORE-README.md`. First-seed checkpoint members: `research/inputs/O-2026100601-<nodes>.json.gz`, hashes from #182 above. Average members: `research/policies/O-<nodes>.average.jsonl.gz`; current members: `research/policies/O-<nodes>.current.json.gz`. 10B average SHA256 `15736cc61a72baa1e6722b1566897917ffb6fdf8bea8874a82b5485fe95d4bae` remains **unaudited, not promoted**. Exact 1B average is released v0.4.1 hash `571e198266eabc6d8bb9de2d1aa76d9a68be0b2512222ea96874168989c6b74d`.

Training controller 72900 /initial native trainer 72901 continues sequential seed 602 then 603 on M4. **Seed 602 @1B passes byte parity**: 215,171,058 bytes, SHA256 `a0ef695d6807aa4554ba01b32d27f64c39ccdc72d03be5a21c99cf67e52ad716`; observed save 399.18 s, peak training RSS 1.330 GiB. Its archive `O-2026100602-1000000000-milestone.zip`: **7 verified members /215,176,734 bytes**, SHA256 `7c51abc6963d5a415ffa3a8a130245ee63a81d1357db11e92e685280afb9613b`; manifest SHA256 `f4048a0514380046c3189d662fec81259fad8b6b26b8819b631bf20fa648f16f`. Member `O-2026100602-1000000000.json.gz` has the matching checkpoint hash. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/O-2026100602-1000000000-milestone.zip results/retrieved/pr185/seed602-1B`, and verify its embedded manifest.

**Seed 602 @2B now archived:** checkpoint member `O-2026100602-2000000000.json.gz`, 263,087,436 bytes, SHA256 `7add3b1310374217d8844b545f4ab32b8519722b1bd509180801fe3c2ec182c9`; save observed at 796.25 s (13.27 min), peak training RSS 1.330 GiB. Seven-member ZIP `O-2026100602-2000000000-milestone.zip`, 263,093,158 bytes, SHA256 `1be8bed66ec43f8c697eaecad0c68140a2447a41bed8285bb81864ead53ebeea`, manifest SHA256 `f9ec046ae1cc8a274fdb1f69f37078378a1211d8e99920df1e5efa7888c81ebf`; all members verify. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/O-2026100602-2000000000-milestone.zip results/retrieved/pr185/seed602-2B`, then verify the embedded manifest. [Milestone note](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/185#issuecomment-6020851881). Native 1B ZIP upload acceptance now passes; independent archive cloud metadata acceptance remains pending.

**Seed 602 @5B archived:** checkpoint member `O-2026100602-5000000000.json.gz`, 333,408,609 bytes, SHA256 `14651b481fb44c968f1039f69710344973f5b54a0a75fe5395f4ee319afd85ad`; save observed at 1,956.01 s (32.60 min), peak training RSS 1.330 GiB. Seven-member ZIP `O-2026100602-5000000000-milestone.zip`, 333,414,365 bytes, SHA256 `dfe132d93873203d17f980db4fcba6d7bfbcd70cec481293677171093356689a`; manifest SHA256 `1133cb9a0a06331d0fbdc1045fa8cdf12990b17eb1eec22b51d9859f8eb29d25`; every member verifies. Restore with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-185-HU20-O-10B/O-2026100602-5000000000-milestone.zip results/retrieved/pr185/seed602-5B`, then verify the manifest. Upload acceptance for this new milestone is not yet claimed. Training continues to 10B, then seed 603.

Archive helper 74478 seals each subsequent atomic checkpoint and stable training tail for this authorized run only, then exits; future completion/upload is not claimed by this entry. Look up `<seed>/status.json`, `milestone-<nodes>.json`, `finished.json` under the active M4 `training/` root; archive/member receipts are retained beside each eventual ZIP. First-seed 10B is already canonical under #182. PR stays open; retain this active root, inputs, all originals and synced archives. No #166 touch, deletion, eviction or scheduled future research. Closeout documents/PR/CI/upload receipts are sealed separately in the same folder.

## M4 uploaded-original cleanup — October 6 evening

Merged **#166/#181** eligible originals and nonsynced archive copies removed after current Drive upload acceptance, full archive/member SHA256 and open-PR dependency checks: **6,025 paths /13.779 GB logical**, **12.198 GB measured free-space gain**, **30.173 GB free immediately after cleanup**. Open **#185/#186** roots/dependencies, shared Git, sources, prepared inputs, credentials, synced archives and unarchived evidence remain. PR181 closeout/publication originals lacking an exact M4 transfer map remain; only mapped preparation copies were removed.

[Cleanup and restoration](docs/artifacts/m4-uploaded-original-cleanup-20261006-evening.md), [compact verification](docs/artifacts/m4-uploaded-original-cleanup-20261006-evening.json), [full per-path receipt/restore helper](https://drive.google.com/file/d/1k6fw_iM91tvTfGCgocbADpt-L0Cx8dF3/view) (**2,576,866 bytes**, SHA256 `125a71d61c6f19324e1b9d1f03bf4b72e974f2f38860256f1d18662621659ed3`). Each removed path records canonical Drive ID/URL, archive hash, exact member/hash/size and restoration command. Retrieve the receipt ZIP into an ignored nonsynced directory and run its `restore.py --original ORIGINAL_ABSOLUTE_PATH --out results/retrieved/NEW_FILE`; it checks archive/member hashes. Historical retention claims are superseded only for the receipted paths. M1 originals remain. No unattended cleanup.

## PR182 — O learning curve

**Later merged-original cleanup:** after checking #182 MERGED, fresh native/cloud upload acceptance, every archive/member/original SHA256 and current dependencies, removed **23 M4 originals /3,020,460,782 logical bytes (2.81 GiB)**. [Exact removed paths, Drive URLs, archive members/hashes and restoration receipt](docs/reports/hu20-o-10b-artifacts/merged-pr182-cleanup-receipt.json), [fresh cloud metadata](docs/reports/hu20-o-10b-artifacts/merged-pr182-cloud-check.json). Canonical archives remain unchanged. Source/shared Git, plotting environment and metadata retained; #185 has verified copies of all required inputs, and all open roots including #166/#185/#186 stay protected. This supersedes earlier original-retention snapshots only. No synced deletion or eviction. Restore an individual file by downloading its receipt-pinned archive, verifying its whole SHA256, extracting the exact recorded member into a fresh ignored directory and checking the recorded member SHA256.

[PR #182](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/182), [report and chart](docs/reports/hu20-learning-curve.md), [predeclared protocol](docs/hu20-learning-curve.md). One training lineage, seed 2026100601. O@1B−500M **+5.31 [2.71, 7.91]**, 1B−100M **+14.19 [11.56, 16.81] BB/100**, both better; primary half-widths 2.597/2.627 meet ≤3. O@100M−R1 **−7.41 [−10.16, −4.67]**, worse; O@500M−R1 **+7.68 [5.05, 10.31]**, better. All **598,016 final +32,768 pilot hands /3,132,269 actions** independently replay with raw-chip estimate/interval/label agreement. Free M4 only, no release or new match authorization.

M4 research root: `/Users/dberweger/Local/hu20-learning-curve-20261006/`; light M1 publication/retrieval root: the same path on M1. Trainer main source `3776305f9e43e584a1c221c217323a609ff5db2b`; scientific tools/dependencies exactly #175 execution source `8bbfc457`, with hash checks. Excluded pilot root **202610065101**, final **202610065201**. Canonical bundled final plan SHA256 `c4be553d00115d0ebe051c9adf66d2183b1b53b0b7469badcdf1887d558ac552`. Frozen counts and 48.22-minute conservative quote precede final play; actual admission through all audits 9.91 minutes, largest externally sampled process RSS 5.235 GiB. Three workers, 6-GiB RSS and ≥15-GiB disk guards pass. Root-search unreadable paths and corrected source-transfer/probe failures are retained.

Archive destination: [PR-182-HU20-learning-curve](https://drive.google.com/drive/folders/1wNthhMPoO0XGPeEZbMZmQVIIxF4tJra9), native path `~/Local/Research-Cloud/PR-182-HU20-learning-curve/`. Complete [experiment archive](https://drive.google.com/file/d/1V2bbJ9kf0_MTdqwfcoo__XnCMWjAEkbi/view): **172 members /2,053,533,686 logical bytes**, ZIP **1,899,498,972 bytes**, SHA256 `1c71bdc9373993be071c2c231e2e2cfa24be4d506a864ffc3e86eed3bb15e16f`; manifest SHA256 `356afb24d65857560e88da09d9ba9b8cc08eee0fbf36c7830f5ec72ab77e2db1`. Every member passes size/SHA256 ZIP readback. Native Drive accepts uploaded=true/uploading=false/no conflicts/exact size; independent cloud ID/name/size/parent match. [Archive receipt](docs/reports/hu20-learning-curve-artifacts/archive-receipt.json), [upload acceptance](docs/reports/hu20-learning-curve-artifacts/drive-upload-confirmed.json). No remote byte re-download is claimed. It preserves exact input/checkpoint/current/average copies, both source archives, original native binary, environment, all raw traces, plans, reports, audits, logs, failures and `research/RESTORE-README.md`. A clearly dated snapshot covers active scaled-training metadata; subsequent atomically completed checkpoint ZIPs and closeout receipts remain in the same folder. No future training completion is claimed by the experiment snapshot.

Retrieve into an ignored fresh directory: `mkdir -p results/retrieved/pr182; python3 -m zipfile -e ~/Local/Research-Cloud/PR-182-HU20-learning-curve/hu20-learning-curve-complete-20261006.zip results/retrieved/pr182`. Verify every `research/<path>` size/SHA256 against the ZIP's `ARCHIVE-MANIFEST.json` before use. [Exact model catalog](docs/reports/hu20-learning-curve-artifacts/models.json) records all exported hashes/checkpoint provenance, including O@1B `571e198266eabc6d8bb9de2d1aa76d9a68be0b2512222ea96874168989c6b74d` and shipped R1 `4534e7db2f69bedd54098b7eaa3c9bd82450838405ae162270a3b7684db9bedf`. Average members are `research/policies/O-{100000000,500000000,1000000000}.average.jsonl.gz`; source checkpoints are `research/inputs/O-2026100601-{nodes}.json.gz`, pinned to #165's manifest and full accumulator/current audits. Extract archived `source-match-8bbfc457.tar` separately and follow RESTORE-README to rerun reporter and independent replay without changing plans.

**2B milestone landed:** [checkpoint ZIP](https://drive.google.com/file/d/11l_VCpSH35bXYRCfujSlzEmt9se11_gu/view), `O-2026100601-2000000000-milestone.zip`, **258,280,835 ZIP bytes /6 verified members**. ZIP SHA256 `b6cae8b85747cc088edf4dee06e84fa8f859592e32ff4205047cfac3eb59ae7e`; embedded manifest SHA256 `1079a5012b2119ff600c561cfbf287105ebd3da38fd890c0e9438c421011dcbb`. Member `O-2026100601-2000000000.json.gz`: **258,269,802 bytes**, SHA256 `aa91646d59614c3df1544c96bf74d0483d278d3c4e5c8e844ad0f30b1d910d5b`. Actual stdout records **2,000,000,352 nodes /4,158,342 iterations /5,101,104 entries**, 741.22 training seconds before save; complete checkpoint observed at **758.78 seconds**, sampled peak RSS **1.462 GiB**. Native Drive upload acceptance and cloud ID/name/size/parent verify; originals remain. Retrieve with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-182-HU20-learning-curve/O-2026100601-2000000000-milestone.zip results/retrieved/pr182/2B`, then verify the embedded manifest and checkpoint SHA256 before use. The unchanged CLI serializes `config.max_nodes=1B` in save metadata; actual work is pinned by the command and retained milestone stdout. [Milestone PR note](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/182#issuecomment-6018910955). The same run subsequently completed 5B/10B below; this checkpoint has not been matched or promoted.

**5B milestone complete:** [checkpoint ZIP](https://drive.google.com/file/d/1kmS7yRPee2lhA67CLX2w9yrj2EO4_Y5i/view), `O-2026100601-5000000000-milestone.zip`, **328,483,201 ZIP bytes /6 verified members**. ZIP SHA256 `d11d404eac31b3e58011e2a961e9b2c9604e415e064c682388ed759ca403c930`; manifest SHA256 `a5250834508a503c8b391f8dbc77749eb52ebb18de10e59e99b45cd1c3fe557f`. Member `O-2026100601-5000000000.json.gz`: **328,471,948 bytes**, SHA256 `2af7f04e094cc5a8975c22c230677ee65d4effff2b7dca3cfc7387b3bae14d0f`. Actual stdout: **5,000,000,043 nodes /9,971,555 iterations /6,315,718 entries**, 1,868.11 seconds before save; completed save observed at **1,890.58 seconds (31.51 minutes)**. [Member/archive receipt](docs/reports/hu20-learning-curve-artifacts/milestone-5000000000-archive.json), [PR note](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/182#issuecomment-6019270243). Retrieve with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-182-HU20-learning-curve/O-2026100601-5000000000-milestone.zip results/retrieved/pr182/5B`, then verify its embedded manifest and checkpoint SHA256.

**10B milestone complete:** [checkpoint ZIP](https://drive.google.com/file/d/1Oi26CAw3C3Y2KkBsY4GNzTgxRYL9cFkI/view), `O-2026100601-10000000000-milestone.zip`, **383,604,666 ZIP bytes /6 verified members**. ZIP SHA256 `a35a628159cc8d9810802a6f264e35c210c40e4f5fe6ce4a26594b94ad3f1433`; manifest SHA256 `b33d49ee2c63683bacd4b23d1e76a13e33e20a4f4c219105b054d0c8f942fa46`. Member `O-2026100601-10000000000.json.gz`: **383,593,179 bytes**, SHA256 `54553c008231126c94ec455e89dcbcdb162aa46736c1a40161cf0d63d666ab49`. Actual stdout: **10,000,000,355 nodes /19,538,759 iterations /7,227,377 entries**, 3,738.37 seconds before save; completed save observed at **3,765.27 seconds (62.75 minutes)**. [Member/archive receipt](docs/reports/hu20-learning-curve-artifacts/milestone-10000000000-archive.json), [PR note](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/182#issuecomment-6019888327). Retrieve with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-182-HU20-learning-curve/O-2026100601-10000000000-milestone.zip results/retrieved/pr182/10B`, then verify its embedded manifest and checkpoint SHA256.

**Scaled training finished:** `/Users/dberweger/Local/hu20-learning-curve-20261006/scaled-training/` on M4. Exact owner-requested single lineage completed 2B/5B/10B, exit code zero, no guard failure, **3,766.16 seconds (62.77 minutes)** total guarded duration and **1,569,980,416 bytes (1.462 GiB)** peak sampled RSS. Preemptive guards were 5.5-GiB sampled RSS /15.5-GiB free disk. [Final receipt](docs/reports/hu20-learning-curve-artifacts/scaled-finished.json). All three checkpoints remain research inputs: no new matches, inference-export audits or promotion; v0.4.2 is the owner's decision. The CLI's legacy `config.max_nodes=1B` save metadata does not represent actual completed work; exact command and stdout are retained.

The stable [training-tail ZIP](https://drive.google.com/file/d/1CMIGR7wugH6ttPiqlfNNYvWds9CF1vUd/view), `O-scaled-training-tail-20261006.zip`, has **23 verified members /17,098 ZIP bytes**, SHA256 `a92680a42b70816f4f95af653922994685837cd05ea0b04ba3ade30c53ceced4`, manifest SHA256 `c337c6c6c4c73292ae578cb815195e4de46d24f6c1dac6135279a308a3a3b146`. It stores complete final logs/metadata and verified references to the canonical checkpoint ZIP members. [Tail receipt](docs/reports/hu20-learning-curve-artifacts/scaled-tail-archive-receipt.json), [native/cloud upload proof for 5B/10B/tail](docs/reports/hu20-learning-curve-artifacts/scaled-upload-confirmed.json). Every member passes readback; native uploaded=true/uploading=false/no conflicts and cloud ID/name/size/parent match. No remote-byte re-download is claimed. Retrieve with `python3 -m zipfile -e ~/Local/Research-Cloud/PR-182-HU20-learning-curve/O-scaled-training-tail-20261006.zip results/retrieved/pr182/training-tail`, verify its embedded manifest, then restore checkpoint members from their separate canonical ZIPs. Originals and other agents' roots/dependencies, including #166, remain protected; no synced deletion/eviction or cleanup was performed.

## Verified local-copy cleanup — October 6, 2026

Owner-authorized merged-run cleanup removed 2,134 verified files on M1 and 1,572 on M4. Measured removal-batch reclamation: **27.88 GB M1 / 19.04 GB M4**; final free space **57.23 GB / 38.64 GB**. Streamed archive verification populated native cache while #182 training continued, so these are distinct measurements.

[Cleanup and retrieval guide](docs/artifacts/merged-research-original-cleanup-20261006.md) · [full path/member/SHA256 receipts](https://drive.google.com/file/d/1P_KUWSE-gM2SwMCCvkn6TFONBslc6qz7/view?usp=drivesdk). All six canonical archives have fresh whole-archive/member checks, native upload acceptance and matching current Drive metadata. The receipt maps every removed path to its Drive ID, archive SHA256, member, source SHA256 and retrieval command. Open #166/#182 roots, #165 original inputs/provenance, #175 historical policies, source/shared Git, changed or unarchived files and synced archives remain. Earlier retention statements are historical; this cleanup receipt records later removals. No unattended task or cache eviction.

## PR181 — v0.4.1 release preparation

[Release PR #181](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/181), [comparison/report/chart](docs/reports/v0.4.1-release.md), [readiness, screenshots and verification](docs/releases/v0.4.1/READINESS.md), [cleanup inventory](docs/releases/v0.4.1/CLEANUP.md). #176 and #179 are merged; #180's model-storage guidance is preserved. The owner selected the exact #165 first-seed O average. The owner-approved v0.4.1 default retains shipped v0.4.0 selection. All **10 real web hands / 83 actions / 37 bot distributions** independently verify, including both seats and exact 201-chip free sizing. No missing/zero-mass/unexpected fallback appears in these hands. All 92 captured final-run API responses are HTTP 200, with no browser/server errors in that checked interval. All five unpublished assets verify after a staged HTTP download from a clean checkout. **The owner gave the final chat go; [v0.4.1 release assets](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/releases/tag/v0.4.1) bind the exact O1 model to the merged source. v0.4.0 remains available.**

Original M1 evidence: `/Users/dberweger/Local/v041-release-20261006/`; M4: `/Users/dberweger/Local/v041-release-pr181-20261006/`. The **40 retrieved M4 files all match source size/SHA256**, excluding the live access credential, which is retained locally but never archived or published. Public sanitized receipts are under `docs/releases/v0.4.1/verification/`; private SQLite journals/recorded positions remain in the research archive. The model provenance is #176's unchanged prepared export, SHA256 `571e198266eabc6d8bb9de2d1aa76d9a68be0b2512222ea96874168989c6b74d`, with original checkpoint/export and Drive restoration pinned in the PR176/PR165 entries. No re-extraction, fallback replacement, training or paid compute.

Archive: `~/Local/Research-Cloud/PR-181-v0.4.1-release/v0.4.1-release-preparation-20261006.zip`, in [deepcfr-research-results](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s). **58 source members / 639,695,992 logical bytes; 636,443,857 ZIP bytes**, SHA256 `2ad0a8a92a9812a13067fce242547494a00246803cafc49ef2b983e7685e3a0e`; embedded manifest SHA256 `253e54cac9c8705b454d55886ab25795ab3e983e59579e700a4ac5cb8299abb7`. Every ZIP member passes size/SHA readback. [Archive receipt](docs/releases/v0.4.1/verification/archive-receipt.json), [native Drive acceptance](docs/releases/v0.4.1/verification/drive-native-upload.json): uploaded=true, uploading=false, no conflicts, exact size. No cloud archive byte re-download is claimed. Final owner-go, merge/tag, approved assets, GitHub download verification, release and spectator-issue receipts are preserved in a separate publication ZIP in this same folder; prior unpublished packages remain unchanged. Restore to a fresh nonsynced folder with `unzip ARCHIVE -d NEW_DIRECTORY`, verify `ARCHIVE-MANIFEST.json`, and follow `RESTORE-README.md`. Full source/environment, pinned inputs, private replay data, screenshots, guarded-resource receipts, auxiliary corrections, unpublished package and downloaded bytes are retained. Final-source/CI/PR receipts go in a separate immutable closeout ZIP in the same folder. All originals remain; no synced file is deleted/evicted and #166's open roots/dependencies are untouched. No uncertain cleanup item is removed.

## PR176 merge closeout supplement

#176 merged at `3776305f9e43e584a1c221c217323a609ff5db2b` after required checks and complete full CI on reconciled head `f19f1dc59965974043b49dd03c55374ecb44dd91`. Final run [37468322518](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/actions/runs/37468322518) is green; owner-approved comments were preserved through #179/#180 reconciliation. No bypass, history rewrite or force push. Merge supplement: `~/Local/Research-Cloud/PR-176-HU20-v041-O-confirmation/hu20-v041-O-confirmation-merge-20261006.zip`, **15 verified members / 329,786,732 ZIP bytes**, SHA256 `17e688a61107bc7c196c757339887e1f06cf1dac900e17e491f3347fe4697805`, manifest SHA256 `03945c0051889cc33724d217e7d8aee9ca52c9321d9c0bc939ca7fbd46251f27`. Native Drive acceptance rechecked: uploaded=true, uploading=false, no conflicts, exact size. Source reconciliation, validation, final checks and merge receipts are preserved; prior archives and all originals remain.

## PR176 — HU20 v0.4.1 O confirmation

[PR #176](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/176), [complete report](docs/reports/hu20-v041-o-confirmation.md), [protocol](docs/hu20-v041-o-confirmation.md), [unpublished readiness](docs/releases/v0.4.1/READINESS.md). All four prospectively declared gates pass: direct O−R1 **+10.50 [7.90, 13.10]**, bounded LBR O−R **+37.56 [27.75, 47.37]**, native pressure **+6.92 [0.39, 13.45] BB/100**, and no other panel upper bound below −20. Every O lineage beats shipped R1 individually. All **641,280 pilot/final hands / 3,517,178 actions** independently replay, and all 160 fixed-board native metrics/bootstrap arithmetic verify. O1 E **1.066 [1.002, 1.131]**, Q **0.523 [0.481, 0.577]**; shipped R1 E **2.715 [2.492, 2.932]**, Q **2.679 [2.325, 3.058]**. Free M4 only, 113.35 minutes through final evaluation/audits, no training or rental. v0.4.0 stays stable pending owner review and explicit chat publication approval.

Originals: M4 `/Users/dberweger/Local/hu20-v041-o-confirmation-pr176-20261006/`; verified M1 retrieval `/Users/dberweger/Local/hu20-v041-o-confirmation-20261006/`. Exact scientific source `523e4a347d012beb8cb523497d2e9a4cbb90035f`; candidate integration source `f23a609928bd970d6a7be6cb4053a4dff15fed36`. Arena final/pilot roots 202610062101/202610062001; direct final/pilot 202610062301/202610062201. Pressure 16,384 blocks; LBR 5,632; eleven others 256 each; direct 49,152 per pairing. Canonical bundled plan SHA256 `49a1d6a05e82eaf929c5f76a275c9e3ed90a5a99b129cbb2817dd4b69c2c9a1b`. Retrieved **770 M4 files / 7,554,372,581 bytes** all match their snapshot SHA256s; every pilot/final raw trace and native response matches its independent audit. Additional M1 documentation/helper receipts are separately included.

Archive: `~/Local/Research-Cloud/PR-176-HU20-v041-O-confirmation/hu20-v041-O-confirmation-complete-20261006.zip`. The embedded `ARCHIVE-MANIFEST.json` records member sizes/SHA256s; every member passes ZIP readback. It contains exact six policy exports/input manifests, source/environment, frozen plans, blind pilot traces, final raw actions/settlements, lock-only native requests/compact/locked policies/common references/responses/binary, all audits, resources, auxiliary failures/corrections, candidate package and restoration guide. The unpublished inference bundle excludes engine binaries and private journals. Archive receipts beside the ZIP give its hash and member count; later final PR/CI/upload/documentation receipts go in a separate member-hashed closeout ZIP. Restore to a fresh nonsynced directory and follow `RESTORE-README.md`; original absolute paths and relocation provenance are preserved. **All originals remain. No synced file is deleted or evicted.** Cloud acceptance is distinguished from local hash verification.

Verified main ZIP: **792 members / 8,038,176,698 logical bytes**, ZIP **3,389,594,093 bytes**. SHA256 `9f473aa22b16037549716e8fd938b4b47670ca89e29b398bf241b1448fe597a3`; embedded manifest SHA256 `6cd6cca672569b42c062837de823043c08d7fd8dfc1d3fb4587fe5628ec875fe`. Every member passes readback. Final documentation/PR/CI/upload receipts are retained in a separate member-hashed closeout ZIP in the same folder; original files remain.

## PR179 — HU20 zero-mass current fallback

[PR #179](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/179), [full report](docs/reports/hu20-zero-mass-fallback.md), [frozen protocol](docs/hu20-zero-mass-fallback.md). Merged #178’s optional current-policy export fallback shows **no detectable difference** against either original: T′−T **+0.18 [−2.19, +2.56]**, O′−O **−0.35 [−2.71, +2.02] BB/100**. Secondary T′−R1 **+5.46 [2.47, 8.46]** and O′−R1 **+6.48 [3.48, 9.48]** are better; T′−O **−0.99 [−3.36, 1.39]** is no detectable difference. All lineages are reported. Neither primary is better, so the conditional pressure check is not triggered. No release decision.

M1-only originals: `~/Local/hu20-zero-mass-fallback-20261006/`. Execution source `9a24fe6b43088026e14227934ec6599e017646bf`; merged native source `0a3765f34335b8ca8efea7d79e25c7fd19d94657`. Exact six checkpoints and original T/O/R1 policies match #165’s manifest. All six fresh exports (23,042,805 keys) pass full accumulator/current-policy audits. Final root `202610063501`, excluded pilot `202610063401`; five families ×36,864 paired deal blocks ×three lineages ×two seats = **1,105,920 final hands / 5,721,474 actions**. All final and **61,440 pilot hands / 318,419 actions** independently replay. Canonical final plan SHA256 `1c379fec6390931a8d5f88dbf9c0390d552ef4fa6c2f4575748dfdbfd740bd18`. All primary half-widths are **2.37–3.40**, meeting ≤4. Free compute only, no M4 jobs or RunPod, at most three workers, 6-GiB RSS guard and 8-GiB disk floor; no guard failure or deletion.

Archive: `~/Local/Research-Cloud/PR-179-HU20-zero-mass-fallback/hu20-zero-mass-fallback-complete-20261006.zip`. **272 research members / 4,581,406,376 logical bytes**, ZIP **4,581,478,163 bytes**, SHA256 `2c18809a712434865c12ae77dd4ca281f10422f77014d3534063b4b5d50ef9b1`. Embedded gzip manifest SHA256 `8b173f3d2430848534933dcd96c8e02c90cd9e09cbda2e073eec7a3dffbb3e2e`; every member passes ZIP size/SHA256 readback. The ZIP stores gzip members without redundant compression: exact checkpoint/policy inputs, all research outputs, frozen source/binary/environment, plans, raw pilot/final action/settlement traces, logs, preparation attempts, audits, protocol/comments and `RESTORE-README.md.gz`. Use the verified `source-9a24fe6-complete-verified.tar.gz`; earlier attempts are preserved losslessly with correction receipts. [Archive receipt](docs/reports/hu20-zero-mass-fallback-artifacts/archive-receipt.json.gz) records identity and retained originals. Later publication/CI/final docs are sealed in a separate member-hashed closeout ZIP in the same folder. Local ZIP/member readback is verified; remote cloud byte readback is not claimed. Never delete or evict synced files.

## PR174 Luna versus Shield — October 6, 2026

PR174 evidence remains locally retained; no archival or cleanup has been performed. The active M1 root `/Users/dberweger/Local/luna-shield-chrome/results/luna-shield-20261006/` retains isolated preflight evidence, the primary private SQLite/access token, server/resource logs, run receipt, actual final HTTP export/history, strict-reporter rejection, raw audit and native evidence builder. The independently launched player's original rollout remains in `/Users/dberweger/.codex/sessions/2026/10/06/`, session `01a11070-fb6b-7961-a30b-e904731fd0af`; do not publish its reasoning or unfiltered contents. The [sanitized report](docs/reports/luna-shield-chrome.md) records 400 replayed hands and Luna −82 BB, with the failed browser protocol and missing planned metadata retained. The [manifest](docs/reports/luna-shield-chrome/manifest.json) identifies public evidence and hashes private inputs without publishing them.

The policy hardlink at `luna-shield-chrome/models/O-2026100601.average.jsonl.gz` depends on #171's retained original `/Users/dberweger/Local/hu20-cfr-plus-pr171-20261006/policies/O-2026100601.average.jsonl.gz`. The active PR174 root and retained PR171 input dependencies remain protected. No archival, moving or cleanup was performed. Eventual cleanup destination: `PR-174-Luna-Shield/20261006/` under the [project research folder](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s), with private access controls for journals and transcripts, manifests and restoration provenance. This is a planned destination, not an upload or a deletion authorization.

## PR175 — HU20 CFR+ floor control

[PR #175](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/175), [full report](docs/reports/hu20-floor-control.md), [frozen protocol](docs/hu20-floor-control.md). Primary T−R1 **+8.12 [5.50, 10.73]**; direct shield−T **−14.26 [−16.90, −11.62]**; secondary O−R1 **+11.45 [8.83, 14.07] BB/100**. Every lineage matches its aggregate label. All 884,736 final plus 36,864 pilot hands and 4,581,025 actions independently replay, with raw-chip interval/label agreement. All primary half-widths are ≤4. Free M4 only, 10.46 minutes through final admission/play/report/audit. No training or release decision.

Research originals: M4 `/Users/dberweger/Local/hu20-floor-control-pr175-20261006/`, verified M1 retrieval `/Users/dberweger/Local/hu20-floor-control-20261006/`. Execution source `8bbfc457` (unchanged #173 direct tools); final root `202610061601`, excluded pilot `202610061501`; each family has 49,152 duplicate deal blocks. Canonical bundled plan SHA256 `7e1cf06d29b2988faf9c262f7c81bdf7c12c4c5e2b59c4da702046e9d4779036`. All ten exact input exports and all 18 retrieved raw traces match their manifest/auditor hashes.

Archive: `~/Local/Research-Cloud/PR-175-HU20-floor-control/hu20-floor-control-complete-20261006.zip`. The embedded `ARCHIVE-MANIFEST.json` pins every research member by size/SHA256, with every member verified by ZIP readback. It preserves input manifests and exact policy files, complete source, environment/native binary, pilot/final plans, raw actions/settlements, reports/audits, logs, preparation failures and `RESTORE-README.md`. The separate `archive-receipt.json` beside it records ZIP size/SHA256, manifest hash and verified member count; subsequent publication/upload receipts are closeout metadata. Restore into a fresh nonsynced folder, verify all members, extract `source-8bbfc457.tar`, and follow the archived independent-replay commands. Originals remain on both Macs; no synced file is deleted or evicted. Native upload status is recorded separately; no independent cloud byte readback is claimed.

Verified main ZIP: **147 members / 2,100,003,481 logical bytes**, ZIP **2,018,260,354 bytes**. SHA256 `f350afc81cb8090d24ca125413df8d58259e1d1787912193d13de291904a6962`; embedded manifest SHA256 `d7a4aaa73f704bdd586f32bb969d10bc88887a31647918c383e66435724af16f`. All members pass readback. Final publication/validation/upload receipts and updated report metadata are retained in a separate member-hashed closeout ZIP in the same folder.

## PR171 CFR+ / 0.4.0-shield — October 6, 2026 (audited failed release candidate)

[Implementation #171](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/171) merged at `60f516da6b24563a49e609636a31fa17ae719bde`. [Research #173](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/173), [frozen protocol](docs/hu20-cfr-plus-confirmation.md), [owner review packet](docs/reports/hu20-cfr-plus.md) and [complete diagnostics](docs/reports/hu20-cfr-plus-details.md). Three 1B-node lineages, nine 100M/500M/1B checkpoints and six native current/traverser-reach-average exports pass the floor-zero labels, complete-header, nonnegative-regret and source-hash checks. [Checkpoint/export manifest](docs/reports/hu20-cfr-plus-artifacts/checkpoints-manifest.json).

The frozen rule is not met: LBR +36.13 [17.55, 54.70], native pressure −22.82 [−31.83, −13.80] BB/100. New direct primary against shipped R1: **−8.61 [−11.69, −5.53] BB/100, worse**, all three candidate lineages individually worse; all nine secondary pairings retained. The scoped full-export turn/river comparison uses the identical pipeline and all 40 boards: E 2.715 [2.492, 2.932] → 0.916 [0.863, 0.970] BB; Q 2.679 [2.325, 3.058] → 0.326 [0.287, 0.363]. No release recommendation. **After reviewing the direct confirmation loss, the owner declined rc1 for this candidate. No release, tag or pre-release; v0.4.0 stays stable.**

Owned root on both Macs: `/Users/dberweger/Local/hu20-cfr-plus-pr171-20261006/`. Training source main `60f516d`; frozen panel/earlier direct evaluation `6c8b49a059c80bd942150f26bc25847aa830917d`; full-export native loss source `9334341c366c1d51200b9b06f03445f274966840`; fresh nine-pair direct source `c471678`. Source snapshots, native binaries, requests/references, environment, model hashes, guards, all logs and failed auxiliary attempts are retained.

| Evidence | Root / preparation | Size | Canonical plan SHA256 / verification |
| --- | --- | --- | --- |
| Frozen panels | `202610060801` | 411,648 hands | `0806a98d8d6dc1cd59125ff9d4c9d23ce8c862794777d482ad5c755b6308ee1a`; every action/settlement and interval independently verified |
| Earlier matched-pair exploratory direct | `202610060901` | 73,728 hands | `5a56af93eb25a8f99c7f9976b342de72e2c4aeb20d49f69489a3cc1b1cb9b5dd`; independently verified, kept separate |
| New shipped-R1 primary / nine-pair direct | `202610061101` | 884,736 hands | `116b6f049d687785836a8cea4d9657c3b020c83cf15839e84c8458d867bf863f`; every action/settlement and interval independently verified; maximum individual-pair half-width 3.44 BB/100 |
| Outcome-blind panel / direct pilots | `202610060701` / `202610061001` | 2,496 / 4,608 hands | Separate from confirmation; costs/variance inspected before sizing, all raw files retained |
| Scoped full-export turn/river | 40 frozen common #149 boards, fresh two-policy requests | 160 native metrics | Manifest SHA256 `6969cd3044cd852b1bcf370400064b2c7ddfec8e285b653acda9a0579d700082`; qualified binary `fb32974d9d211fa66001d1efb330ec4af2d825005d24b287dc6cf3c37fa8812f`; metrics and paired bootstrap independently verified |

Total arena/direct confirmation and retained exploratory evidence: **1,370,112 hands / 6,612,090 actions** independently replayed. M4 transfer: **715 files / 9,486,820,764 bytes**, every source and retrieved SHA256 matches; both hosts' originals remain. Native-pressure descriptive partitions reconcile exactly to the frozen contrast; no translator and zero off-menu native-pressure bet sizes. Labels and the final sample were declared before scores; no outcome-driven extension.

The owner gives the tested CFR+ production averages the **friendly model name 0.4.0-shield**, short **0.4.0-s**, for future checks. It is not a software release version or Git tag. [Model identity](docs/reports/hu20-cfr-plus-artifacts/shield-model-identity.json) pins all three seeds and export SHA256s. The name refers to lower measured weakness on the tested probes; it does not claim lower full-game exploitability. The direct confirmation remains worse.

Verified destination: `~/Local/Research-Cloud/PR-171-HU20-cfr-plus/hu20-cfr-plus-complete-20261006.zip`, in the [Drive folder](https://drive.google.com/drive/folders/1QiQiGUu5EARluoId5dV4XHbpx5JDslWx). **1,065 source files / 14,320,364,078 logical bytes; ZIP 8,077,888,199 bytes**, SHA256 `8ec9dbee5fd392b058d8a5c33e00a81a414f95189562d8dd0f9e9c66348b982c`; embedded manifest SHA256 `d213bef5423b2b3a333e1f02ae51ab7fdbe0d0cb55448edc1b4b24f29cc06840`. Every source/member SHA256, size and ZIP readback passes. [Receipt](docs/reports/hu20-cfr-plus-artifacts/archive-receipt.json), [M4 transfer proof](docs/reports/hu20-cfr-plus-artifacts/m4-transfer-verified.json). The main ZIP records the research/report snapshot at `d1acba7`; later owner naming/publication decisions and final documentation/receipts are retained as closeout metadata. **Native Drive/FileProvider reports upload complete:** uploaded=true, uploading=false, no unresolved conflict and exact 8,077,888,199-byte size. [Native status](docs/reports/hu20-cfr-plus-artifacts/drive-native-upload.json). Current October 6 Drive metadata independently confirms archive ID `1kn-i1ZhOA1sftQPC0nYek1MI1XuJBOGS`, exact name/size/parent; see the cleanup record above for current acceptance and removals. No cloud byte re-download is claimed. Before reading/copying historical #149/#162/#165/#169 dependencies, owning PRs were checked as merged. Open PR work roots, all synced files and every original remain; no deletion or eviction.

## Find recent M1 runs — October 5, 2026

M1 uses the same `~/Local/Research-Cloud` shortcut and [project Drive folder](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s) as M4. Initial free space was **13.3 GB**. The primary poker checkout is about **23.2 GB**, including **19.7 GB of shared Git data**, which remains protected alongside unclassified `planning/` files. Open #146/#166 folders, worktrees and dependencies are excluded from archival.

| Merged PR | M1 originals, under `~/Local` | Drive archive / restoration |
| --- | --- | --- |
| [#149 — board pooling](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/149) | `hu20-board-pooling-m4-retrieval-20261004`, `-02/-03/-04/-05-20261004`, compact `-06-20261005`; `hu20-board-pooling-engineering-20261004` | [M1 history folder](https://drive.google.com/drive/folders/13RWLf779O6DpKZQ2rBKuEg-PpHOH7xX8) · [310.7-MB supplement](https://drive.google.com/file/d/17woiEOQSDwHvyq6eNzLhm5U2cl0nCQan/view) plus [canonical M4 campaign](https://drive.google.com/file/d/1NNSkCO811USN6U9L2p6lBbti1-6Q9r2X/view); exact per-file restore mappings; confirmed uploaded |
| [#162 — trainer bench](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/162) | `hu20-trainer-bench-monitor-20261005` | [M1 monitor folder](https://drive.google.com/drive/folders/1Kq-JMOj5u4Rlnvevvb8QXfWRb_nCSKzT) · [305-KB supplement](https://drive.google.com/file/d/1bC5YnXxAfvsmMJwM-5eD-bukXM6BTSZb/view) plus [canonical M4 bench](https://drive.google.com/file/d/1_6dRapLReZ9-sAMPaePNX-nehXowGwki/view); confirmed uploaded |
| [#164 — native trainer parity](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/164) | `hu20-native-gate-20261005` | [M1 native gate folder](https://drive.google.com/drive/folders/1MCnYU8wXQ0y2aTkWS9NVVaJ9aBDksRp3) · [1.34-GB whole archive](https://drive.google.com/file/d/13aotv71LxwK4QQ0x3XIpP4sz4m42K9B_/view); confirmed uploaded; pre-fix failures preserved |
| [#165 — native average / frozen arena](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/165) | `hu20-native-average-20261005`, `hu20-v041-archives-20261005`, `hu20-v041-closeout-20261005` | [Existing PR-165 folder](https://drive.google.com/drive/folders/1IXMpL2f18EVb1FfoFTvAaOGIzdrRpeD2): campaign and audit/source archives already confirmed; fresh local archive hashes and cloud readbacks pass |

[Full M1 record](docs/artifacts/m1-drive-organization-20261005.md), [upload acceptance](https://drive.google.com/file/d/1JPuWeSbPIbMsHhXpyghuo0o6gaVyqKnP/view) and [retained prior Drive index](https://drive.google.com/file/d/1Zydk8goU3Hg4VUGbGPQ-pRCb1yGRpmR6/view) give exact hashes, original paths and restore commands. The three new archives preserve **14,614 source records / 42.18 GB logical bytes** using **1.65 GB of compressed archives**, with exact references to already accepted payloads. Each included payload and source hash was verified. Logical totals include repeated snapshots/hard links and do not measure reclaimable storage. Original files remain unchanged; no deletion or cache eviction.

## Find recent M4 runs — October 5, 2026

Both Macs use `~/Local/Research-Cloud` for [deepcfr-research-results](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s). The shortcut points to `~/Library/CloudStorage/GoogleDrive-dberweger2017@gmail.com/My Drive/deepcfr-research-results`. Use the same archive folders from M1 or M4; the archives preserve whole runs, member manifests, failures, source provenance and restoration instructions.

| PR / experiment | M4 originals, under `~/Local` | Drive location / exact archive | Current status |
| --- | --- | --- | --- |
| [#149 — board pooling](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/149) | `hu20-board-pooling-20261004`; `hu20-board-pooling-closeout-06-20261005` | [M1-board-pooling / M4-main-06](https://drive.google.com/drive/folders/1Ab8dBtC48zABbiO1AzDVS35GvmHxcLdz) · [16.80-GB whole archive](https://drive.google.com/file/d/1NNSkCO811USN6U9L2p6lBbti1-6Q9r2X/view) | Confirmed uploaded; staged SHA256 rechecked |
| [#162 — trainer bench](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/162) | `hu20-trainer-bench-20261005`; `hu20-trainer-bench-closeout-20261005` | [PR-162 / M4-run](https://drive.google.com/drive/folders/1mn_Qb3b_qVaFs1YR8a7f6nuytA_tX3Vq) · [1.75-GB whole archive](https://drive.google.com/file/d/1_6dRapLReZ9-sAMPaePNX-nehXowGwki/view) | Confirmed uploaded; staged SHA256 rechecked |
| [#163 — equity buckets](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/163) | `hu20-equity-buckets-20261005`; `hu20-equity-buckets-closeout-20261005` | [PR-163 folder](https://drive.google.com/drive/folders/1gwungsUq-b9uey8InGy0yOD2GbaMRhp-) · [1.99-GB whole archive](https://drive.google.com/file/d/1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T/view) | Confirmed uploaded; staged SHA256 rechecked; validation inputs retained |
| [#165 — native average / frozen arena](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/165) | `hu20-native-average-20261005` | [PR-165 folder](https://drive.google.com/drive/folders/1IXMpL2f18EVb1FfoFTvAaOGIzdrRpeD2) · [campaign](https://drive.google.com/file/d/1xenvcfa5QfhGutNe5xNtDhFLYRqKcyxI/view) · [audit/source](https://drive.google.com/file/d/1olH4RanIwqGhmPae7Pw8GtvIwRr0e14n/view) | Already confirmed; M4 raw results are preserved in the M1 campaign archive |
| [#166 — completed M4 river validation / pilots](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/166) | `hu20-turn-search-river-20261005` | [PR-166 / M4-river-validation](https://drive.google.com/drive/folders/1KPsr-sitP-pn-xNdUt-i0WJV0S2-49_e) · [1.52-GB whole snapshot](https://drive.google.com/file/d/1AcdU_6DI-F4SABL1ell4GP82oa_Lskh6/view) | Open PR protected; previously copied completed-evidence snapshot uploaded; no further writes to its work root or dependencies |

[Organization and verification record](docs/artifacts/m4-drive-organization-20261005.md), [existing-archive acceptance receipt](https://drive.google.com/file/d/1s6pTmisHaD5wkSeMH6J8Sc1QSoFIkWbM/view), [river snapshot receipt](https://drive.google.com/file/d/1_l7jszyuwKg3dP9sbgHISNKXJmCrgSUJ/view) and [retained prior Drive index](https://drive.google.com/file/d/10zDyJkQgV6Xve0pQ7nMYkzv9dIf6lsS5/view) provide exact hashes, member counts and restore paths. Before further archival changes, check the owning PR’s current status. Open PR work roots and dependencies are protected; #166’s copied snapshot is a point-in-time backup only. Original local evidence and active inputs remain; this organization does not reclaim their disk space. Existing historical pending statements below describe their original staging time; the current status is in this table.

## PR165 v0.4.1 frozen arena — October 5 closeout

[Complete result](docs/reports/hu20-v041-arena.md), [all lineage/position and street tables](docs/reports/hu20-v041-arena-details.md), [independent audit](docs/reports/hu20-v041-arena-artifacts/audit.json). The **release rule is not met**: native-pressure O−R **+0.44 [−18.47, 19.34] BB/100** is inconclusive, not a measured regression; its lower bound fails > −10. LBR O−R improves **+30.83 [14.03, 47.63]** and the severe-scenario check passes. All 165,888 hands / 850,106 actions replay; every aggregate absolute estimate and all 52 contrasts independently match raw-chip arithmetic. No follow-up arena, release, tag or deletion.

Original campaign: M1 `/Users/dberweger/Local/hu20-native-average-20261005/` and M4 `~/Local/hu20-native-average-20261005/`, with frozen M1 runtime checkout `.claude/worktrees/deepcfr-repo-access-830ea6` and M4 `repo`. Runtime source `376763af4f52a5829f7aac463750e3c501c20cff`; canonical plan SHA256 `5d096197840097b93e56aca3ccbb480ac3335e9ef546c7faac358233ac18626f`, file SHA256 `3b98e9c467371b653a47d2ed4b7348525669a4ce0cc085a49d7779fe481ac053`. Both done markers and all twelve complete model results pass. M4's eight raw/result files are copied into M1's `arena/run/` with exact size/SHA256 [transfer proof](docs/reports/hu20-v041-arena-artifacts/m4-run-transfer.json); all twelve policy hashes pass on both hosts and all six checkpoint hashes match export provenance. M4's original files remain in place.

Both whole archives are **accepted uploaded** in [PR-165-HU20-native-average](https://drive.google.com/drive/folders/1IXMpL2f18EVb1FfoFTvAaOGIzdrRpeD2), through native Drive at `~/Local/Research-Cloud/PR-165-HU20-native-average/`. Native FileProvider reports uploaded=1, uploading=0, no unresolved conflict and exact document size; cloud metadata independently matches exact name/size/parent. [Upload receipt](docs/reports/hu20-v041-arena-artifacts/drive-upload-confirmed.json) preserves IDs and archive hashes. Source files, archive members and staged archive SHA256s verify with zero mismatches; no cloud byte re-download is claimed.

| Archive | Cloud file | Compressed bytes | Source members / bytes | SHA256 |
| --- | --- | ---: | --- | --- |
| `hu20-native-average-complete-20261005.tar.gz` | [campaign](https://drive.google.com/file/d/1xenvcfa5QfhGutNe5xNtDhFLYRqKcyxI/view) | 3,166,550,740 | 123 / 3,166,550,515 | `b5b43d83cdfb9e9b25679eef94b9350c3ef4a76f8c4dad4d076090bb2c6aa898` |
| `hu20-v041-audit-closeout-20261005.tar.gz` | [audit/source snapshot](https://drive.google.com/file/d/1olH4RanIwqGhmPae7Pw8GtvIwRr0e14n/view) | 156,392,346 | 35 / 156,681,242 | `dcfd4fbc1fa360dd765f6db0481353a64646d1893497d4d71b2060b4f89083c5` |

Separate verified archives remain at M1 `/Users/dberweger/Local/hu20-v041-archives-20261005/`. The campaign archive preserves every training checkpoint/policy, pilot, timing, raw hand, tail, worker/launch log, frozen plan, merged reporter output and native binary under `M1-hu20-native-average-20261005/`. Manifest SHA256 `094953b982c8995dd3b4e17668850725d2696f42f72c169ac70eb8e74f831f3c`; [receipt](docs/reports/hu20-v041-arena-artifacts/campaign-archive.json), [member manifest](docs/reports/hu20-v041-arena-artifacts/campaign-archive-manifest.json).

The closeout snapshot preserves the exact independent audit/renderer/archival scripts, full-precision audit, logs, environment, both hosts' policy hash checks, M4 metadata/launch logs, transfer receipts, owner closeout instruction, report drafts and a complete frozen Git source archive under `M1-closeout/`. Manifest SHA256 `a7d61294d4a9f20827d9f79f811258395af51151be590d44a5b66442f2a5cdda`; [receipt](docs/reports/hu20-v041-arena-artifacts/closeout-archive.json), [member manifest](docs/reports/hu20-v041-arena-artifacts/closeout-archive-manifest.json). This snapshot precedes final upload/PR publication receipts; those compact supplements and final reports are retained beside the whole archives in Drive and in this PR.

Restore each archive into a fresh local directory with `tar -xzf <archive> -C <fresh-directory>`; verify every extracted `ARCHIVE-MANIFEST.json` member SHA256 before analysis. The embedded `RESTORE-README.txt` maps directory prefixes to original paths. To reproduce the reporter, use the preserved source with `PYTHONPATH=. python -m scripts.evaluate_hu20_v041_arena report --plan <restored>/M1-hu20-native-average-20261005/arena/plan.json --out <restored>/M1-hu20-native-average-20261005/arena/run`. To reproduce the independent audit, run preserved `M1-closeout/audit.py --plan <same-plan> --run <same-run> --out <new-audit.json>` with that source on `PYTHONPATH`. All original campaign/checkpoint/policy inputs, retrieved records, source snapshot and separate local archives remain; no eviction or deletion is authorized by this closeout.

## PR162 HU20 trainer bench — October 5 closeout

[Report](docs/reports/hu20-trainer-bench.md): both folds completed 3M iterations and all 40 held-out roots scored the 12 frozen policies. Production/opponent-sampled Q=0.9514/0.7308 classifies a poor CFR fixed point in v1 under the unchanged rule. Runtime commit `74ba3202396128a3823b654d05d0b002b3c4ceed`; no native failure, resource breach or relaunch; $0 paid compute. [Independent bootstrap verification](docs/reports/hu20-trainer-bench-artifacts/independent-summary-verification.json) reproduces every E/Q estimate and interval, and [raw verification](docs/reports/hu20-trainer-bench-artifacts/RAW-VERIFICATION.json) checks every native metric, paired #149 reference and request/response/policy hash.

M4 originals remain at `/Users/dberweger/Local/hu20-trainer-bench-20261005/`. Whole verified archive: `/Users/dberweger/Local/hu20-trainer-bench-closeout-20261005/hu20-trainer-bench-m4-complete-20261005.tar.gz`, **1,745,796,815 bytes**, SHA256 `67d51196af43202d6e2ebff5222ccfd6a264c1d9d0eb4efdc7ccfa1fa78d3dd3`. The archive verifies **2,809 file members / 5,663,368,615 logical bytes**; manifest SHA256 `62aefd4d8b9dc3e4380612f772d513384c2049e6fc708d3bba1334230cf0a049`. It preserves smoke evidence, all checkpoints and recovery states, every raw native result/log/request, frozen source, the selected lineage's #149 inputs/references, monitoring snapshots/comments and the first archival path-error attempt. Git administration and reproducible caches/environments are excluded; full upstream #149 source and other lineages remain in the separately indexed complete PR149 archive. [Archive receipt](docs/reports/hu20-trainer-bench-artifacts/ARCHIVE-RECEIPT.json).

A separate hash-verified copy is staged through M4 native Drive desktop at `~/Local/Research-Cloud/PR-162-HU20-trainer-bench/M4-run-20261005/` in the [designated research folder](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s), with `ARCHIVE-MANIFEST-20261005.json`, `ARCHIVE-RECEIPT.json`, `PROVENANCE.json`, `RAW-VERIFICATION.json` and `RESTORE-README.txt`. [Staging receipt](docs/reports/hu20-trainer-bench-artifacts/drive-staging.json): staged bytes match, M4 free disk 24.89 GiB, **cloud upload was originally unconfirmed; October 5 native acceptance, current cloud name/size/parent and staged SHA256 checks now confirm the archive**. No original or synced payload was deleted or evicted. The retained failed staging directory is `/Users/dberweger/Local/hu20-trainer-bench-closeout-20261005.partial-1791202039/`.

Restore the whole archive into a fresh directory, verify its SHA256 and every manifest member, and use `PROVENANCE.json` plus `RESTORE-README.txt` to rebind absolute input paths only in a restored working copy. The `hu20-trainer-bench-20261005/` prefix maps to the original M4 work root; `inputs/` contains copied immutable dependencies and archival/monitoring provenance. M1 reporter input/verification and the separate compressed retrieval are retained at `/Users/dberweger/Local/hu20-trainer-bench-monitor-20261005/`; the [M1 retrieval receipt](docs/reports/hu20-trainer-bench-artifacts/retrieval.json) verifies the full archive SHA256 and all 2,809 file members with zero mismatches.

## PR163 full-deck equity buckets — October 5 closeout

M4 originals: `/Users/dberweger/Local/hu20-equity-buckets-20261005/`. Frozen builder commit `4ade72cc18e512ed9f11fa6afa83c701a55069c8`; all six `{flop,turn,river}-k{50,200}.bin` tables, `summary.json`, original `SHA256SUMS`, status/host/test/memory files and complete `build.log` are retained. All 16 original files / **2,768,097,096 bytes** independently SHA256-verified on M4 before rental termination; the builder's ten manifest entries pass. `verification/` retains the exact reader, sanity/retrieval scripts and receipts, supplemental full-file hashes and complete pod MCP responses. [Report and pending validation plan](docs/reports/hu20-equity-buckets.md), [retrieval](docs/reports/hu20-equity-buckets-artifacts/retrieval.json), [sanity](docs/reports/hu20-equity-buckets-artifacts/sanity.json), [termination](docs/reports/hu20-equity-buckets-artifacts/termination.json).

Whole archive: M4 `/Users/dberweger/Local/hu20-equity-buckets-closeout-20261005/hu20-equity-buckets-20261005.tar.gz`, **1,991,949,530 bytes**, SHA256 `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`. All **29 source members / 2,768,143,080 logical bytes**, archive members and retained originals match; manifest SHA256 `a5d64a7882da34840dad53905e4a03284f822487732ce691ecc82cdf1585bdef`. Restore by extracting the archive into a fresh directory, then verify every `ARCHIVE-MANIFEST.json` member plus the original `SHA256SUMS`; `RESTORE-README.txt` records the directory prefix.

A separate APFS copy is hash-verified and staged through native Drive desktop at `~/Local/Research-Cloud/PR-163-equity-buckets/hu20-equity-buckets-20261005.tar.gz` in [the PR163 archive folder](https://drive.google.com/drive/folders/1gwungsUq-b9uey8InGy0yOD2GbaMRhp-). Manifest, restore README and [staging receipt](docs/reports/hu20-equity-buckets-artifacts/drive-staging.json) accompany it. **Upload was originally unconfirmed; October 5 native acceptance, current cloud name/size/parent and staged SHA256 checks now confirm the archive.** Original table folder and separate local archive remain; no deletion or forced cache eviction occurred. M4 free space after staging: **32.505 GiB**, above 20 GiB. These tables are active inputs for validation proposed on #163, awaiting explicit owner approval. Pod `90gceq0t9mqz6q` is gone; the four older exited pods are unchanged. Estimated compute $0.148889. No table files enter Git; no validation, training, new rental or merge has run.

## October 4 organization and native Drive uploads

[Canonical repository index](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/blob/main/RESULTS_INDEX.md). Repository-relative report links below resolve there; the Drive folder links work independently.

This is the existing research index. Its September inventory and October 2 receipts remain below; the current locations and upload states in this section supersede those earlier snapshots.

Both Macs use Google Drive desktop in streaming mode, with `~/Local/Research-Cloud` pointing to the same [research folder](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s). Those historical Mac uploads went through the desktop app. The owner's October 16 cache policy at the top of this index supersedes that route for new work; Macs are now read-only. The connector's observed 536,870,912-byte ingestion ceiling does not apply to this route; no research payload was split for the native uploads.

- **Organization verified:** 207 existing entries moved into [Historical-experiments](https://drive.google.com/drive/folders/1AIsc7LBHc7ziwrpOuwMuCPnvZpCJS1Zr), and five cleanup records into [Archive-receipts](https://drive.google.com/drive/folders/10cG2BTBZLcE7lO10TgBZ0Ud32quaf_BX). IDs and existing links are preserved. The [relocation receipt](docs/artifacts/native-drive-relocations-20261004.json) records every original parent, destination and verified item ID.
- **M4 upload queue:** nine closed scopes, **28,756 files / 96,459,366,205 logical bytes (89.83 GiB)**, hashed before relocation into the streamed folder. Includes closed training and flop/turn evidence. Local payloads remain under Drive management while uploading.
- **M1 upload queue:** four closed scopes, **24,637 files / 37,983,420,181 logical bytes (35.37 GiB)**, likewise hashed and staged. The first attempt stopped before moving any file because newly created cloud folders had not appeared locally; after those folders synchronized, staging completed. The failed attempt is retained.
- **PR136 upload queue:** the intact `hu20-500m-campaign-20261001-archive-20261002.tar.gz`, **23,509,934,825 bytes**, is uploading from M1. SHA256: `c0dbb3879eeae5f89be888ca3b29a6c571f6adb214c9d23c6095d0cab007636d`. The separate M4 originals remain until upload confirmation.
- **Already confirmed:** the 14,041,643,443-byte branching archive, the overnight archive, PR144's six archives and 18 earlier M4 archives. Their previous cloud IDs remain valid; the branching archive now lives under `Historical-experiments/`.
- **Pending means pending:** native staging is not cloud-upload confirmation. An hourly archival follow-up checks completion and remaining duplicate/input dependencies. The [compact staging receipt](docs/artifacts/native-drive-staging-20261004.json) records exact source paths, destination paths, counts and manifest names. Logical totals include separately retained evidence and do not measure unique or physical disk use.

### October 4 scheduled follow-up and cleanup

The index/organization change passed all CI and merged in [PR #151](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/151). The [cleanup progress receipt](docs/artifacts/drive-cleanup-progress-20261004.json) records the following subsequent actions:

- **M1:** removed 26 abandoned, unindexed Git temporary packs (6,362,104,120 bytes), 12 separately retained staging archives with fresh cloud ID/name/size readback and matching archive SHA256 (3,522,030,679 bytes), and four obsolete connector parts (2,097,152,000 bytes). The parts matched the corresponding bytes of the intact recovered archive. Total removed logical bytes: **11,981,286,799 (11.16 GiB)**. Valid Git packs/indexes and readable HEAD trees remain intact. Physical free-space changes also depend on APFS sharing and ongoing Drive cache activity.
- **M4:** removed **1,826 files / 6,418,060,050 bytes** from separately retained, cloud-confirmed legacy archive roots after checking each member hash, current stat identity, tracked files, symlink/input dependencies and open handles. The complete per-file restore receipt remains `~/Local/research-archive-preparation-20261002/m4-remaining-duplicate-cleanup-20261004.json`; original relative member paths and cloud archive IDs are retained. M4 had **42.54 GiB free** after this cleanup. No synced Drive payload was deleted.
- **PR136 upload incident:** Drive logs record a completed CancelUpload at `2026-10-04T08:24:40Z`; the initiating actor is unknown. The file was absent from the upload folder/cloud listing but retained intact in Drive desktop's `canceled_uploads` recovery directory. Its full 23,509,934,825 bytes rehashed to the original SHA256 above. It was moved back into the native upload folder at about `09:35 UTC`, without rebuilding research or making another archive. **Upload remains pending**, and M4 originals remain retained. The recovery receipt is included in the compact progress record; do not confuse queueing with cloud completion.

Native upload queues are still processing. The hourly follow-up remains active; no cache eviction, new science or rental was performed.

### Later October 4 cleanup

[PR #152](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/152) passed all checks and merged. Ten older blueprint experiment folders now use their existing `Historical-experiments/` cloud folders through links at the original M1 paths. Removed **149 separate local duplicate files / 3,547,485,700 logical bytes (3.30 GiB)** after exact cloud relative-name/size readback, unchanged September inventory checks, source hashes, tracked-file checks and open-handle checks. `blueprint-04-ops` code remains local. Full per-file cloud IDs/hashes are retained in Drive `Archive-receipts/M1-blueprint-duplicate-cleanup-20261004.json`; the [compact cleanup receipt](docs/artifacts/blueprint-drive-cleanup-20261004.json) records every affected scope. No synced payload was removed.

The first cleanup validation compared access time, which changed during its own hash read; it stopped before any payload change. Its receipt/helper were retained, and the corrected check uses size, modification time, inode and device. All subsequent removals completed.

At the hourly check M4 had **46.67 GiB free**. M1 had **16.36 GiB free** after cleanup while Drive was still filling its streaming cache; removed logical bytes do not promise equal physical reclamation. Both native upload queues are progressing, and PR136 remains pending with M4 originals retained. Hourly chat updates continue.

### Whole archives by PR and run — owner-approved update

The owner subsequently approved converting the pending small-file batches to **one whole `.tar.gz` per distinct run inside its existing PR/experiment folder**. This supersedes the earlier preference limited to unstaged experiments. The [archive transition receipt](docs/artifacts/run-archive-bundling-20261004.json) lists every planned archive and its original source.

- **M4:** 37 run/experiment archives are building. All nine sources passed membership/link/open-handle checks before relocation to `~/Local/research-native-originals-m4-20261004/`; old working paths point there. Their loose upload folders were withdrawn, with every original payload retained. Whole archives enter the unchanged PR parent folders only after source hashes and every archived member verify.
- **M1:** 22 archives are building from the four existing native source folders in place. The first attempt to export a large native folder blocked and appeared to hydrate it; that worker was stopped before the first rename completed. Sources remain unchanged. The replacement avoids folder export and reads only the selected members.
- **Packaging incident retained:** after verifying 26 M4 archives, the helper rejected tarfile’s automatic hardlink metadata for an existing regular hard-linked file. The resumed helper disables automatic inode encoding, applies explicit content deduplication and the same full member hash checks, skips completed archives and retains the failed partial. No source was removed.
- **One shared calibration archive:** M1 `m4-calibration-03-complete` and M4 `calibration-03` have **17,850 identical relative names/sizes/hashes / 29,491,888,105 bytes**. Upload `M4-closed-research--calibration-03-20261004.tar.gz` once from M4; preserve both source locations until upload acceptance. No second archive is made on M1. For M1 restoration, extract `M4-closed-research/calibration-03/` and point the old `m4-calibration-03-complete` run path at it; names below that prefix and all member hashes are identical.
- **Restoration:** each archive includes `ARCHIVE-MANIFEST.json` and `RESTORE-README.txt`. Extract with `tar -xzf ARCHIVE.tar.gz` into a fresh local directory, then verify member SHA256 entries. Exact duplicate contents inside an archive may use standard tar hardlinks, preserving all relative paths; treat restored evidence as read-only. Private credentials remain outside the archives.

Building or queueing an archive is **not upload confirmation**. M4 originals remain separately retained; M1 originals remain in their existing native folders pending archive acceptance and later safe reconciliation. Existing confirmed historical archives and PR136's whole upload are unchanged. Free-space guards reserve 8 GiB, and no cache is forcibly evicted. Hourly chat updates continue. [PR #153](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/153) passed all checks and merged before this update.

### October 4 12:30 UTC follow-up

[PR #154](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/154) passed all checks and merged. The [hourly progress receipt](docs/artifacts/drive-archive-progress-20261004-1230.json) distinguishes packaged files, exact cloud name/size matches and accepted native completion.

- **M1:** all **22 run archives / 1,687,920,071 compressed bytes** are built and every source/member hash verified. Originals remain in place. The earlier read stopped when FileProvider changed one timestamp by 30 ns; content SHA256, size and inode stayed identical. A retained incident proves the exact double-seconds-to-timespec conversion. The new helper permits only that exact timestamp transformation after content validation; other identity changes still stop it. The failed partial is retained. No scientific work reran.
- **M4:** **36/37 archives / 29,743,314,324 compressed bytes** are built. The last `day-paper-16k-2026091902` run waits for sufficient free disk, retaining its originals. The prepared resume helper has not launched. A separate **427,324,620-byte PR145 six-input archive** finished with all six member hashes verified; it is queued in the existing PR145 folder, with originals retained.
- **PR136:** the full **23,509,934,825-byte** archive is now visible in the correct cloud folder as [this exact item](https://drive.google.com/file/d/19mPzvR0fF1vHzr-cRMsueTlHiQtthOcB/view). Its local native item ID matches. The app still reports one pending file, and explicit native completion for this archive is unconfirmed; separate M4 originals remain protected.
- **Storage:** approximately **11–12 GiB free per Mac** during this check while native uploads/cache continue. No originals were removed. Accepted upload cleanup will provide headroom; no forced eviction or chunking is used. Hourly updates continue.

### Accepted uploads and safe cleanup — October 4 owner-requested check

This confirmation supersedes the pending states in the historical snapshots above. [PR #155](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/155) passed all checks and merged. The [accepted-upload receipt](docs/artifacts/drive-upload-confirmed-20261004.json) records every current archive ID, name, size, source hash and restore prefix.

- **All 22 M1 run archives accepted:** 1,687,920,071 compressed bytes; native desktop reports Up to date/Synced and the current cloud names/sizes match every verified archive.
- **All 38 M4 archives accepted:** the 37 run archives plus the separate six-file PR145 input archive, totaling 38,268,264,296 compressed bytes. Read-only native FileProvider metadata reports `isUploaded=1`, `isUploading=0`, no unresolved conflict and the exact document size for each item. Native item IDs match the cloud IDs and exact names/sizes. No cloud re-download was required.
- **PR136 accepted:** the intact 23,509,934,825-byte archive is [confirmed uploaded](https://drive.google.com/file/d/19mPzvR0fF1vHzr-cRMsueTlHiQtthOcB/view). Its earlier cancellation/recovery and all failed attempts remain documented. The separate M4 originals were removed only after upload acceptance and per-member/dependency checks: 1,218 files / 23,524,835,844 logical bytes.
- **M4 run originals cleaned:** 28,758 separate local files / 96,886,556,351 logical bytes removed after member SHA256, unchanged stat, tracked-file, symlink-dependency and open-handle checks. The 38 archive IDs and original paths remain in restore stubs and the [full removal journal](https://drive.google.com/file/d/1PE25ZTR-0fYepxNRn5rauhEWa16W0KOd/view). Keys, coding source, valid Git/environment data and cloud payloads were preserved.
- **M1 canceled duplicates cleaned:** five abandoned copies outside the synced folder, 84,502,367,174 logical bytes, matched already accepted PR136/branching/overnight archives by exact SHA256 and identity. Their receipts and restoration links are retained in [Archive-receipts](https://drive.google.com/drive/folders/10cG2BTBZLcE7lO10TgBZ0Ud32quaf_BX).
- **Measured physical free storage after cleanup:** M4 **106,754,224,128 bytes (99.42 GiB)**; M1 **52,697,604,096 bytes (49.08 GiB)**. Logical removed bytes can share APFS blocks, so these figures are actual filesystem measurements rather than a subtraction estimate.
- **Remaining work:** inventory smaller closed evidence outside this batch, preserve current input dependencies until restore mappings are established, and reconcile the four M1 native raw-backup folders with their accepted canonical archives. These managed cloud folders remain intact; no synced data was deleted to free cache. Hourly follow-up and chat updates continue.

### Remaining evidence and raw-backup organization — October 4 13:37 UTC follow-up

[PR #156](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/156) passed scope/full0/full1/test/GitGuardian and merged. The [remaining-evidence receipt](docs/artifacts/drive-remaining-evidence-20261004.json) records this follow-up.

The four redundant M1 raw folders now live under `Historical-experiments/`, named `PR148--M1-closed-research--raw-backup-20261004`, `PR148--M1-exact-turn-evidence--raw-backup-20261004`, `M1-board-pooling--closed-evidence--raw-backup-20261004` and `M1-alias-audit--closed-evidence--raw-backup-20261004`. IDs, sharing and contents were preserved. Cloud parent/name readback and native folder IDs verified all four moves; original working aliases now point to the new native locations. Canonical whole archives remain in their PR folders. No raw cloud payload was deleted or large folder exported. [Organization receipt](https://drive.google.com/file/d/1uIf5ZCn61A3WCXeLd9eNbcqHFzIowr5d/view).

- **PR129 parity evidence:** a verified whole archive of 91 members / 173,805,058 source bytes from the M1 platform pilot and RunPod retrieval, `PR129-platform-parity-20261004.tar.gz`, is [confirmed uploaded](https://drive.google.com/file/d/1utMZPG-zV4lMIwgI7ouw0l2EJyyjOoKC/view) in [PR-129-platform-parity](https://drive.google.com/drive/folders/1SHrAg6PQV5wdG-tV3-WEu9AeO5eil5ft). Compressed size 149,683,235 bytes; SHA256 `95f1099b2587d6002b32e08ac7aed8c67c0b1e90b93588a8f4ce4e5289580023`. Native uploaded/not-uploading/no-conflict/exact-size status and current cloud name/size confirm acceptance. Both original sources remain intact pending dependency-aware cleanup.
- **PR145 earlier retrieval snapshots:** the M1 retrieval snapshot contains 819 result files / 2,469,278,300 bytes without matching content in the newer accepted M4 result archive, spanning earlier flop and turn attempts. They remain protected. The complete intact flop run is now verified in a separate whole `PR145-flop-retained-attempts-20261004.tar.gz` (501 members / 565,822,969 source bytes; 18,600,998 compressed bytes; SHA256 `500b269afce4799d313a9c49788b367f4f49e310a8a04723ba7cc609a6b3dff6`) and queued in the existing PR145 folder; upload acceptance is pending. A separate verified `PR145-turn-retrieval-snapshot-20261004.tar.gz` preserves the earlier turn run (507 members / 1,919,529,239 source bytes; 108,091,354 compressed bytes; SHA256 `8dd3d8621d8628a1a04e01947c0abdaf3eeb136bb6c332ce4c3209b7e0374422`) and is queued with originals retained. The other 193 result files / 16,075,493 bytes match accepted archive members but also remain retained during complete restoration/dependency mapping. Tool/source, local retrieval metadata and six input files remain protected. The first shell background launch ended before its initial status or any archive/source change; the incident is retained and the detached packaging launcher succeeded.
- **Other-owner evidence and coordination incident:** PR149 had separately resumed on October 4. Its preparation stopped when archival removed the unopened third-lineage export from the shared M4 input directory. Open-handle and narrow process checks missed a future input declared in the active plan; the earlier owner statement that all science was closed was stale. Eighty board exports completed, but qualification/native solver/main jobs never started. The owning task restored all three exact average exports from the retained M1 copies into isolated M4 inputs and verified the hashes on both hosts. No file was lost and no scientific restart was performed by archival. The [incident/restoration record](docs/artifacts/shared-input-archival-incident-20261004.json) is preserved. Protect PR149 preparation, both dated retrieval folders and its declared inputs through the owning task's verified closeout. Before any further original cleanup, check active task manifests/approval/continuation state for every declared input, including files without open handles. Coding fixtures, private keys and valid Git/environments remain available.

Hourly checks continue upload acceptance, remaining inventory, restore mapping and safe separate-original cleanup. These pending archives do not change the accepted state of the earlier 22 M1 / 38 M4 / PR136 batch.

### Retrieval copies accepted and cleaned — October 4 14:37 UTC follow-up

[PR #157](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/157) passed all required checks with no findings and merged. The [retrieval cleanup receipt](docs/artifacts/drive-retrieval-cleanup-20261004.json) supersedes the pending states above.

- **PR145 snapshots accepted:** [retained flop attempts](https://drive.google.com/file/d/1jEmvLPJsmnjmh-zZSrVevA0ura17dGlK/view), 18,600,998 bytes, and [earlier turn retrieval](https://drive.google.com/file/d/1GNyipWYxTImoXI9gJpkIzMSbCeBngEOk/view), 108,091,354 bytes. Both have native uploaded/not-uploading/no-conflict/exact-size proof and current cloud name/size/parent readback. Their member manifests, SHA256 and restoration prefixes remain embedded.
- **Retrieval provenance accepted:** [whole metadata bundle](https://drive.google.com/file/d/1Z1JnP3CrveLDfVpTUsxxe-WAXBZPoJbk/view), 146,598 bytes, SHA256 `30040539276a5f57d5564de8d7c48a506b2dddf583cb6317ef8c46ff4462c355`, preserves the source inventory, verification, earlier cleanup records and build-turn log. [Validation provenance](https://drive.google.com/file/d/1ssb70KWXwUsf2qltsm8phum_leMsSjIJ/view), 1,326 bytes, SHA256 `d0e4f6c50f261f83e62516a66611b7f4c6c3ce79f6509e7fd06dc48ea5626828`, preserves four additional top-level validation/preflight logs, including the empty failed-attempt logs. Every archive member was verified; small original metadata/logs remain for restoration.
- **Local duplicate cleanup complete:** 1,099 closed PR129 parity and PR145 flop/turn files, **2,659,157,266 logical bytes (2.48 GiB)**, removed after accepted upload proof, source hash/stat, tracked-file, open-handle, external symlink and active-task future-input checks. Zero retained candidates. Each original result root has an `ARCHIVED-RESTORE-20261004.json` stub. [Compact receipt](https://drive.google.com/file/d/1wXZF-2AXJ5A7GvwdZgRJ1KePkBKN6K4E/view) and [complete per-file restoration journal](https://drive.google.com/file/d/1-qgLdo0RMbxhPovbnkymMRJEl-L7bsyD/view) identify exact source paths, member hashes and cloud archives. No synced payload was removed.
- **Measured free storage:** M1 **50,607,751,168 bytes (47.13 GiB)** after this cleanup; M4 **102,100,340,736 bytes (95.09 GiB)** at this scheduled check. Cache activity and the separate active campaign can change these figures.
- **Active PR149 remains protected:** its owning task has resumed from isolated hash-verified inputs; the third lineage is exporting. The earlier interruption/restoration record remains unchanged. Both M1 retrieval roots, original six input exports and the M4 campaign/isolated inputs remain protected through verified owning-task closeout. Archival does not launch or resume science.
- **Remaining inventory:** metadata found older result roots in the averaged-extraction worktree (1,385,757,798 bytes), postflop-replication (47,271,792), local-CFR (11,204,339), blueprint-search-followup (31,095,006) and fresh-install smoke/replay (3,163,375). Archive coverage, ownership and future dependencies must be checked before moving or removing these. Git, environments, default inputs, private credentials and unrelated projects remain available. Hourly checks/chat updates continue; the selected batch is complete, not the entire archival task.

### Older worktree evidence — October 4 15:38 UTC follow-up

[PR #158](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/158) passed all required checks with no findings and merged. The [worktree archival receipt](docs/artifacts/drive-worktree-archives-20261004.json) records the next admitted scopes and exact source/member identities.

Six previously uncovered M1 scopes are now accepted in Drive with exact cloud ID/name/size/parent readback after archive member verification:

| Whole archive | Cloud file | Bytes |
| --- | --- | ---: |
| PR105 M1 search-followup log supplement | [archive](https://drive.google.com/file/d/1x1Rzb0awwECqiDBTpu0vsft-bYiziyKO/view) | 939 |
| v0.4.0 fresh-install validation | [archive](https://drive.google.com/file/d/1NGbjkLSpOGPWlDjCFbLujCChF4vqyFbx/view) | 382,028 |
| PR116 M1 scaling supplement | [archive](https://drive.google.com/file/d/1loH7PI8KE8iVnVCEgJUKCxNRHHdd5WUi/view) | 546,185 |
| PR113 M1 TP20 resource preflight | [archive](https://drive.google.com/file/d/1XKIC3ZU_TkEuxZvpHSjVGJpAK69QyUAC/view) | 4,246 |
| PR113 M1 demo evidence | [archive](https://drive.google.com/file/d/19MasgLs-yY50TA9KsQv0xw1e4SJ53LtI/view) | 50,098,498 |
| PR112 M1 human smoke evidence | [archive](https://drive.google.com/file/d/1ydTgsD-KTrVYe5fqAt2SUIYXWnrL67oz/view) | 2,516 |

The 43-member scaling supplement and one-member search log supplement preserve M1 byte variants absent from earlier M4 archives; original failure/preflight/recovery provenance remains retained. The [accepted supplement receipt](https://drive.google.com/file/d/19VnUbGifCHbpb6ykVX_O1OmBKknLI51I/view) pins archive SHA256, parents and counts. Six separate staging archive duplicates outside Drive, 51,034,412 bytes, were removed only after accepted upload/hash/stat/open-handle checks. Demo/default and original training-parent inputs stay local for coding and future dependencies.

Cleanup removed **234 closed worktree files / 1,155,068,143 logical bytes (1.08 GiB)** from scaling, local-CFR and search-followup roots. Each matches either an already accepted historical archive member or the new exact supplement; current source hashes, stat identity, Git tracking, external symlinks, handles and PR149's future-input plan were checked. No retained candidates; restore stubs and the [complete per-file journal](https://drive.google.com/file/d/1oYI1s6iX1ktCKtbjtpmMvH4n3-8ck5_o/view) record the original namespace, SHA256 and cloud archive/member. [Cleanup receipt](https://drive.google.com/file/d/1WdO0dELyuqbhJ0PrhKPjsmukNVNO78_3/view). No synced Drive payload was removed.

Three additional M4 closed v0.4.0 validation projects are now whole member-verified archives in Historical-experiments and **accepted** by native uploaded/not-uploading/exact-size plus cloud metadata:

- [Final candidate validation](https://drive.google.com/file/d/1EvNvbDwG5eSyMIZwScOsSa16fm_9uDhE/view): 221 members / 45,748,783 source bytes; 41,553,141 compressed bytes.
- [Release validation](https://drive.google.com/file/d/1dznPFtSqhvw3arGSdaELUKi6VQ8aS2Y1/view): 303 members / 46,256,373 source bytes; 41,926,664 compressed bytes.
- [Benchmark candidate validation](https://drive.google.com/file/d/1NxYZfSkL93YqzRSPoew-oWDOonCuGsFU/view): 1,466 members / 117,258,316 source bytes; 88,929,227 compressed bytes.

All three M4 sources remain local pending closure/dependency/restore review. Reproducible browser/node/build dependencies were excluded; archived member counts differ from raw directory totals for that reason. Packaging worker 45080 has closed; do not duplicate these archives.

Measured M1 free space after worktree cleanup was **27,135,582,208 bytes (25.27 GiB)**, and M4 after release packaging **100,750,036,992 bytes (93.83 GiB)**. M1 DriveFS currently accounts for about 22.43 GiB allocated storage and the second PR149 retrieval about 4.39 GiB; automatic streaming cache reclamation remains gradual, with no forced offload.

PR149's owning task completed 120/120 exports, but lock-only qualification exceeded 5 GiB and stopped before main execution. Its 3,029 evidence files are retrieved/hash-verified; monitoring is paused awaiting memory engineering and explicit owner readmission. This is not permission for archival to delete its campaign, isolated/original inputs or any dated retrieval copy. Preserve all future dependencies through owning-task closeout. Remaining M4 inventory includes older primary blueprint roots (333,924,067 bytes, historical folders exist) and web smoke/benchmark evidence (22,238,751 bytes including browser dependencies); classify exact archive coverage and coding dependencies before further cleanup. Hourly follow-up remains active.

### Smaller M4 evidence — October 4 16:39 UTC follow-up

[PR #159](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/159) passed scope/full0/full1/test and GitGuardian with no findings and merged. The [small archive receipt](docs/artifacts/drive-m4-small-archives-20261004.json) records the new accepted files and cleanup proof.

Seven distinct pilot/web runs are now whole archives in Historical-experiments, **accepted uploaded** with native status and exact cloud ID/name/size/parent proof. They contain 991 source members / 21,973,467 source bytes and 6,390,066 compressed bytes. Browser dependencies, code, environments, private files and active research were excluded; original run files remain pending dependency/restore review.

| Whole archive | Cloud file | Bytes |
| --- | --- | ---: |
| `M4-blueprint-pilot-v1-diagnostic-evidence-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1alfEi4jF_e5W1L0hli0vESmr1QFpxRHF/view) | 60,710 |
| `M4-blueprint-pilot-v1-first-evidence-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1ukZ0ujrJj8Sws7MMg6UHRBWOoKGcETHq/view) | 41,987 |
| `M4-blueprint-pilot-v1-full-evidence-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1vWUg4DjHlXJVVDHZYbl8qmjXzK2pEwJt/view) | 60,409 |
| `M4-blueprint-pilot-v1-reproduced-evidence-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1b3vlEWLO-gZeTjSrw7_jSn1b-euy14l0/view) | 28,220 |
| `M4-blueprint-pilot-v1-resumed-evidence-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1XCNVAO5nLyXOUqixuiwl9uMaQsYEFSGz/view) | 60,460 |
| `M4-play-web-evidence-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1uFqaDsECgGfaXObsg0dNru3CLliNs81a/view) | 2,638,016 |
| `M4-play-web-benchmark-evidence-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1pp_OI0kYTBKN_xDo7qti4b99xDRj54ig/view) | 3,500,264 |

Every archive embeds `ARCHIVE-MANIFEST.json` and `RESTORE-README.txt`. Extract into a fresh directory; restore members beneath their original `Local/` project prefixes and verify the recorded SHA256. [Accepted receipt](https://drive.google.com/file/d/1aFqhov369NW_u096KjYroomLHbcQw3jp/view) and [native proof](https://drive.google.com/file/d/11bf8oPtR5fWhcDiWDiFuYyscVBi4mwzF/view) preserve all file IDs, hashes and counts. A read-only metadata helper encountered missing `os.listxattr` in macOS system Python; the retained incident uses `/usr/bin/xattr` instead, with no payload mutation.

Guarded cleanup removed **2,000 separate M4 originals / 542,265,399 bytes (0.51 GiB)**: 1,990 release-validation files matching the three previously accepted whole archives, and ten primary six-player slice files matching the existing exact Historical cloud files. No new duplicate slice archive was uploaded. Current source/member hashes, stable stat identities, Git tracking, external symlinks, open handles and current PR149 approval/future-input plans were checked before deletion. Excluded coding/browser files remain. Each root has an `ARCHIVED-RESTORE-20261004.json` stub. [Cleanup receipt](https://drive.google.com/file/d/1rTrA7DKpWWPNuTdTl3UIGMEkEEc-D4Y4/view) and [full per-file journal](https://drive.google.com/file/d/1PxmACpU9l_9V5YqMGhocEFCrOMST_cNX/view) map original paths to exact cloud IDs/members/hashes. Synced Drive payloads were untouched.

M1 measured free space is **26,401,132,544 bytes (24.59 GiB)**; M4 after the new packaging is **101,046,308,864 bytes (94.11 GiB)**. Cache reclamation remains gradual. PR149's owner-approved 7-GiB pilot now fits memory, but its forecast is at least 31.2 main hours against 17.9 available; the owning task stopped before main and awaits a compute decision. All 3,198 retrieved evidence files, its whole campaign, isolated/original inputs and every dated retrieval root remain protected. No archival-triggered science or restart is authorized.

Next: finish dependency/restore review for these small accepted originals, final closed-evidence inventory and routine documentation CI. Earlier snapshots below remain historical; hourly chat updates continue.

### Closed evidence inventory — October 4 17:39 UTC follow-up

[PR #160](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/160) passed all required checks with no findings and merged. The [inventory/closeout receipt](docs/artifacts/drive-final-inventory-20261004.json) classifies the remaining local material and preserves each new archive identity.

Four more whole files are **accepted uploaded**, with native uploaded/not-uploading/no-conflict/exact-size plus current cloud ID/name/size/parent proof:

| Whole archive | Cloud file | Bytes |
| --- | --- | ---: |
| `PR145-M1-hu20-exact-turn-report-20261003-main03-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1uF41GRo6_Jgz_HGSlVN_ljm1k8smzM4V/view) | 30,971,221 |
| `PR145-M1-hu20-exact-turn-report-20261003-main03-local-replay-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1YV3PqWObk8ZcYSKmOhgxe8GIrqSPrztT/view) | 13,287,815 |
| `M1-archival-provenance-snapshot-20261004.tar.gz` | [archive](https://drive.google.com/file/d/10Tii-_oNXmxa5jYWWvpfNdRjufxJcTdR/view) | 594,617,807 |
| `M4-archival-provenance-snapshot-20261004.tar.gz` | [archive](https://drive.google.com/file/d/1g7579f9m5wYVvBhIK_r8tMM58I7m1cnS/view) | 90,543,889 |

The two PR145 folders preserve six published main03 report files and three independent local-replay output files: 44,766,307 source bytes. Their nine source hashes were absent from the earlier native manifests. The two host-specific archival-provenance snapshots preserve 267 M1 members / 678,862,476 source bytes and 119 M4 members / 193,607,825 source bytes, including retained packaging failures/partials, helpers, catalogs and cleanup receipts. Snapshot manifests explicitly define their freeze; subsequent small receipts remain separate. All embedded source/member hashes verified. Private credentials are excluded. The intact 594,617,807-byte M1 snapshot uploaded through native Drive without chunking or the connector ingestion ceiling.

Cleanup removed **566 closed M4 pilot/web files / 15,223,811 bytes**, preserving **425 access-token/browser-profile files** for private/everyday dependencies. [Receipt](https://drive.google.com/file/d/1YZFuZPJpvot5hIFMGOy_GcsIm3MWHavC/view) and [full journal](https://drive.google.com/file/d/1qrTqWrPbrXt4FeD0UtAKmTK1lhQjaidk/view). Separately retained PR145 report copies and closed staging/partial archive bytes were removed only after accepted archive/member hash, fresh stat, tracked-file, symlink, handle and future-input checks: **13 M1 files / 625,968,177 bytes** and **one M4 partial / 75,280,207 bytes**. Every failed-partial byte remains in the accepted provenance snapshots, with original path/hash restore mappings. [M1 receipt](https://drive.google.com/file/d/1EpJ6UXK-5G8gad9e6VJjq1Om0F1RVpQS/view), [M1 journal](https://drive.google.com/file/d/1-h4G7pJY7YKoNczhNOlzieTvihVeuvoK/view), [M4 receipt](https://drive.google.com/file/d/1i4WrAv0mYUImnBKoNFw6b1JMna6DFXgO/view), [M4 journal](https://drive.google.com/file/d/1HYi1mwNNey1No6j9EsMkUZD-qSx8J1c8/view). No synced cloud payload was deleted.

The metadata-only sweep inspected 61 M1 and 35 M4 relevant scopes with zero access errors, excluding symlink payloads, Git/environments/build/browser caches, private credentials and unrelated projects. All identified **closed heavy evidence** in this inventory has accepted cloud coverage. Required A/default/C/average inputs and HU20/TP20/fresh-install fixtures remain local; source checkout reports/configs and the tracked `deepcfr-test` matrix dataset are coding material. Small current archive-management manifests/helpers/restore stubs remain available for lookup. This inventory is not permission to remove future inputs or an assertion that active research is closed.

**PR149 is now running its owner-authorized main phase** after all 61 qualification checks; its revised forecast is 15.54 hours against 16.69 available before reserve. This supersedes the earlier stopped-forecast snapshots. Its entire M4 campaign, every dated M1 retrieval root and every declared future/original input remain protected. The current inventory found about 19.3 GB logical bytes across four M1 retrieval roots; metadata counts overlap source copies and do not measure unique physical storage. Archival will not touch them before the owning task's verified closeout/canonical manifest.

After this cleanup M1 measured **27,178,016,768 bytes (25.31 GiB)** free and M4 **99,169,501,184 bytes (92.36 GiB)** free. Native cache and active PR149 writes explain changes between readings; no forced offload. Next: documentation CI and later protected-task archival only after verified closure. Hourly checks/chat updates continue while that authorized work remains.

### Current archive folders

Paths are relative to the research Drive folder. Upload status is a snapshot on October 4, not a promise of completion. The older folder manifests remain historical evidence; new whole archives embed member hashes and restoration instructions.

| Folder | Evidence / location within it | State |
| --- | --- | --- |
| [PR-113-TP20](https://drive.google.com/drive/folders/1bvceeB1paom93UQyGbbR29gXxco5_H3M) | `M4-results-20261004.tar.gz` | Confirmed uploaded |
| [PR-132-observation-reuse](https://drive.google.com/drive/folders/1l8T_GUwa2uJ8LfqmplrMglQx_3hDn1lC) | `M4-results-20261004.tar.gz`, `M4-CI-repair-results-20261004.tar.gz` | Confirmed uploaded |
| [PR-133-mature-CPU](https://drive.google.com/drive/folders/1xH2hQ8budf3n9tOhCxcMj3A4d5e9pllL) | `M4-initial-results-20261004.tar.gz`, `M4-six-lineage-results-20261004.tar.gz` | Confirmed uploaded |
| [PR-136-HU20-500M](https://drive.google.com/drive/folders/1Jjg9yvbPQ25nws_wW1IupyMYCfnNVFc_) | Whole 23.51-GB campaign archive and recovery manifest | Confirmed uploaded; separate originals cleaned |
| [PR-144-history-compression](https://drive.google.com/drive/folders/1EnCmKftt50pebTWVtu1MvTUQEaw_5hCV) | Six complete archives; `archive-manifest.json`, `SHA256SUMS` | Confirmed uploaded |
| [PR-145-exact-flop](https://drive.google.com/drive/folders/1ciOOpSaLHqvCSI8wzhWDQORtizfeCrxZ) | `M4-results-20261004.tar.gz`, including retained flop/turn attempts; `M4-exact-flop-inputs-20261004.tar.gz` | Confirmed uploaded |
| [PR-148-turn-calibration](https://drive.google.com/drive/folders/1pmu8GZww8SHQBkVgWM5a-Rn5txeERxC5) | `M4-closed-research--RUN-20261004.tar.gz`, `M1-closed-research--RUN-20261004.tar.gz`, `M1-exact-turn-evidence-20261004.tar.gz` | Confirmed uploaded; calibration03 shared once |
| [M4-closed-training](https://drive.google.com/drive/folders/1Nm2vyxf2GbEk9t30--vPluJ-IFrk-TbQ) | `results--RUN-20261004.tar.gz` from `deepcfr-training` | Confirmed uploaded |
| [M4-local-CFR-diagnostic](https://drive.google.com/drive/folders/1i9HAiFFXKTgS0FLzGUtwsrEeNLaCiQsT) | `results-20261004.tar.gz` | Confirmed uploaded |
| [M1-board-pooling](https://drive.google.com/drive/folders/13SUnP_d1ZVtcyJAp-oqRecg5Wv3SYIfy) | `closed-evidence-20261004.tar.gz` | Confirmed uploaded |
| [M1-alias-audit](https://drive.google.com/drive/folders/18cCPHR6EfXLUBGbwmNukxttySSUUj0Rf) | `closed-evidence-20261004.tar.gz` | Confirmed uploaded |
| [Historical-experiments](https://drive.google.com/drive/folders/1AIsc7LBHc7ziwrpOuwMuCPnvZpCJS1Zr) | Earlier inventory entries, retaining names and IDs | Organization verified |
| [Archive-receipts](https://drive.google.com/drive/folders/10cG2BTBZLcE7lO10TgBZ0Ud32quaf_BX) | Cleanup and restoration receipts | Organization verified |

Other existing PR/M4 archive folders remain at the research root. M4 original paths retain restore stubs after accepted-upload cleanup; restore the recorded archive into a fresh local directory before computation. M1 links resolve to their native raw-backup folders under Historical-experiments. These links are restoration conveniences, not independent backups. Private credentials, Git internals and reproducible environments/caches were excluded and retained locally. Ordinary coding checkouts and fixtures remain available.

Let streaming reclaim cache space gradually, as requested by the owner. No immediate forced offloading is needed. **Never delete within the synced folder to free local space:** that deletes the cloud copy too. Separately retained inactive originals may be removed only after the accepted desktop completion check and dependency review. Restore research into a local working directory and verify the manifest before future computation.

## Historical October 2 archive and local cleanup

The owner accepted Google Drive desktop's **Successfully uploaded / Synced** status as the upload acceptance check. Inactive copies have now been removed: **8,722 files / 41,249,100,807 logical bytes (38.42 GiB)** across the primary checkout, PR144 evidence and temporary archive staging. The full removal/restore receipt is `LOCAL-CLEANUP-20261002.json` in the research Drive folder; the [compact cleanup record](docs/artifacts/local-cleanup-20261002.json) preserves totals, archive hashes, paths and exclusions.

- **PR144:** six complete archives in [PR-144-history-compression](https://drive.google.com/drive/folders/1EnCmKftt50pebTWVtu1MvTUQEaw_5hCV). Download `archive-manifest.json` and `SHA256SUMS` from that folder; verify the selected archive, then extract its member path under a fresh restoration directory. The manifest maps every archive prefix to its original working root. Failed/partial attempts and all closed raw evidence remain in these archives. The original local retrieval paths in the [scientific report](docs/reports/dr2x2-ac-comparison.md) now require this restoration step.
- **Preserved locally:** original A inputs, six final C checkpoint/current files, six A/C average exports referenced by symlinks, working blueprint trees, tracked reports, private credentials and other agents' work.
- **Still uploading:** `branching-comparison.tar.gz` (14,041,643,443 bytes). Its original remains local until the desktop confirms completion.
- **M4:** read-only serial archival transfer started for 27 closed research result roots, including PR136, into separate PR/root folders. Uploads are **pending**, and every M4 original remains intact. Active exact-flop/turn experiment and its input root are excluded. Durable local progress: `/Users/dberweger/Local/research-archive-preparation-20261002/m4-archive-status.json`.
- **Git housekeeping:** 411 abandoned, unindexed temporary Git files were removed after checking age and open handles. All four repository HEAD trees remained readable. Free disk was about **120 GiB** immediately afterward; ongoing archive staging changes that figure. No committed Git pack, branch or scientific source was removed.

Large untracked training/evaluation artifacts are indexed here so a PR can link to their location without checking them into Git. Working files may live wherever convenient. During cleanup, archive them to the owner-designated [Google Drive folder](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s).

## Current archive state

The September 30 catalog remains the original inventory: **8,117 files / 208 top-level entries / 48,465,009,999 logical bytes**. October 2 cleanup removed completed inactive entries after owner acceptance of Drive upload completion. The [catalog](docs/artifacts/results-catalog.json) now marks each removed or retained top-level entry. The October 4 section records subsequent completed branching upload and native staging; retained input dependencies still require review before duplicate cleanup.

- Original root: `/Users/dberweger/Local/deepcfr-texas-no-limit-holdem-6-players/results`.
- Streamed destination: `/Users/dberweger/Library/CloudStorage/GoogleDrive-dberweger2017@gmail.com/My Drive/deepcfr-research-results`.
- The original inventory names are retained. Current legacy paths gain the `Historical-experiments/` prefix where recorded in the October 4 relocation receipt; existing PR folders remain at the root.
- [Machine-readable catalog](docs/artifacts/results-catalog.json) records exact bytes/files and report references. Logical sizes include duplicate retained archives/extracted copies; they do not measure physical APFS storage.

## Cleanup and retrieval policy

1. Keep active checkpoints, recovery slots and other agents’ input dependencies in their working location. Coordinate before cleanup.
2. Preserve every attempt, failed/partial output, source/config/model identity, manifest/hash and exact retrieval command. Add the PR/report and archive relative path to this index. Never replace scientific evidence with a success-only archive.
3. New uploads originate only from the bb128 cache through `research_cache.py upload`; record its MD5/member-coverage receipt and the archive/manifest SHA256s. Mac Drive is read-only. Existing campaigns may finish their current route. The owner-approved cache cron alone may evict covered idle folders through seven-day trash; NVMe/Mac originals retain the separate authorization/dependency/cleanup-receipt rules. Keep pending uploads and active dependencies.
4. Before analysis, restore the needed immutable files into a working directory, verify their hashes and source/model identities, and keep restored heavy computation on the authorized host. Do not train or audit inside a streamed folder.

## Recent work outside the initial batch

These are the original working roots, outside the initial primary-checkout batch. October 4 staging places #132/#133 evidence in the PR folders above and preserves old paths as cloud links. #134 input dependencies remain local pending review.

| PR | Retained location / evidence |
| --- | --- |
| [#149](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/149) | M1 `/Users/dberweger/Local/hu20-board-pooling-20261003`: outcome-blind census/index (400,510,976-byte SQLite), three restored checkpoint members (~390 MB) with [restoration hashes](docs/reports/hu20-board-pooling-artifacts/checkpoint-restoration.json), companion, nine Mac fixture checks, quote screenshots and original 769,095-byte and revised 771,213-byte external-source archives. External AGPL checkouts `/Users/dberweger/Local/hu20-board-pooling-tool` and `hu20-board-pooling-tool-v2`; [fingerprint](docs/reports/hu20-board-pooling-artifacts/external-tool.json). Original stored-average inputs and #145 fixtures remain under `/Users/dberweger/Local/hu20-m4-archive-20261002`; no new M4 access. [Preparation](docs/reports/hu20-board-pooling-preparation.md); $5 ceiling approved then rental deferred; revised held-out split/13 Mac gates retained; Linux qualification/main outcomes pending. Active dependencies retained, not in the primary Drive batch. |
| [#132](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/132) | M4 `/Users/dberweger/Local/trainer-observation-reuse-20260930/results/observation-reuse-m4-20260930`; manifest/retrieval in `docs/reports/trainer-observation-reuse-m4.md` on that PR. |
| [#133](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/133) | M4 `/Users/dberweger/Local/runpod-mature-cpu-six-20260930/results`; complete and failed/partial mature CPU attempts; manifests/report on that PR. Preserve active extra-control dependencies. |
| [#134](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/134) | M1 `/Users/dberweger/.codex/worktrees/main-isolated/deepcfr-texas-no-limit-holdem-6-players/results/hu20-stackoff-20260930` (~43 MiB) and `results/hu20-stackoff-inputs` (1,017,051,279 bytes); report/compact evidence on that PR. New Guy reports all owned workers closed and inputs retained. |

## Initial batch table of contents

**Historical inventory; current removed/retained states are in the machine-readable catalog and October 2 cleanup record.** Report links identify associated research. Associated PRs identify the latest report-changing PR found in main history; they do not assert which run originally produced a file. Legacy/unmapped entries are retained for later identification.

| Entry in original inventory | Logical bytes | Files | Report / associated PR |
| --- | ---: | ---: | --- |
| `.DS_Store` | 32,772 | 1 | Unmapped legacy/local evidence |
| `analyze-fitting.py` | 1,348 | 1 | Unmapped legacy/local evidence |
| `arena-dev-1` | 578,287 | 6 | Unmapped legacy/local evidence |
| `arena-final-control` | 4,320,079 | 6 | [arena-validation](docs/reports/arena-validation.md); [#44](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/44) |
| `arena-final-control-replay` | 4,319,658 | 6 | [arena-validation](docs/reports/arena-validation.md); [#44](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/44) |
| `arena-final-smoke` | 684,241 | 6 | [arena-validation](docs/reports/arena-validation.md); [#44](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/44) |
| `arena-final-smoke-replay` | 684,214 | 6 | [arena-validation](docs/reports/arena-validation.md); [#44](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/44) |
| `arena-sensitivity-20260915` | 4,323,714 | 6 | Unmapped legacy/local evidence |
| `arena-sensitivity-replay-20260915` | 4,323,594 | 6 | Unmapped legacy/local evidence |
| `audit-readiness.py` | 6,455 | 1 | Unmapped legacy/local evidence |
| `audit-representation.py` | 1,355 | 1 | Unmapped legacy/local evidence |
| `audit_snapshot_readiness.py` | 7,300 | 1 | Unmapped legacy/local evidence |
| `blueprint-04-ops` | 13,368 | 2 | Unmapped legacy/local evidence |
| `blueprint-history-fixed-coverage-m4` | 168,896,207 | 10 | Unmapped legacy/local evidence |
| `blueprint-history-summary-learning-m4` | 520,841,454 | 22 | Unmapped legacy/local evidence |
| `blueprint-history-summary-v1-m4` | 684,819,417 | 19 | Unmapped legacy/local evidence |
| `blueprint-m4-slice-v1-continued-m4` | 256,135,764 | 5 | [blueprint-m4-slice-v1](docs/reports/blueprint-m4-slice-v1.md); [#95](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/95) |
| `blueprint-m4-slice-v1-m4` | 76,866,163 | 5 | [blueprint-m4-slice-v1](docs/reports/blueprint-m4-slice-v1.md); [#95](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/95) |
| `blueprint-pilot-v1-m4` | 198,609 | 14 | [blueprint-pilot-v1](docs/reports/blueprint-pilot-v1.md); [#91](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/91) |
| `blueprint-runpod-check-v1` | 1,839,316,262 | 53 | [blueprint-runpod-sizing-v1](docs/reports/blueprint-runpod-sizing-v1.md); [#97](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/97) |
| `blueprint-search-m4-smoke-20260924` | 137,076 | 7 | Unmapped legacy/local evidence |
| `blueprint-search-m4-smoke-final-20260924` | 137,667 | 7 | [blueprint-postflop-search-m4-smoke](docs/reports/blueprint-postflop-search-m4-smoke.md); [#103](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/103) |
| `blueprint-search-m4-smoke-pinned-20260924` | 137,081 | 7 | Unmapped legacy/local evidence |
| `branching-comparison-provisional.json` | 225,760 | 1 | Unmapped legacy/local evidence |
| `branching-comparison.tar.gz` | 14,041,643,443 | 1 | [holdem-branching-online](docs/reports/holdem-branching-online.md); [#79](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/79) |
| `branching-handoff-history.md` | 9,691 | 1 | Unmapped legacy/local evidence |
| `branching-handoff.md` | 1,251 | 1 | Unmapped legacy/local evidence |
| `branching-host-gate.json` | 1,869 | 1 | Unmapped legacy/local evidence |
| `branching-operations-local` | 72,238 | 24 | Unmapped legacy/local evidence |
| `branching-pilot-first` | 59,322,226 | 20 | Unmapped legacy/local evidence |
| `branching-pilot-first-resumed` | 38,757,526 | 16 | Unmapped legacy/local evidence |
| `branching-pilot-second` | 76,793,883 | 20 | Unmapped legacy/local evidence |
| `branching-pilot-second-resumed` | 45,502,176 | 16 | Unmapped legacy/local evidence |
| `branching-pilot-verification.json` | 5,136 | 1 | [holdem-branching-pilot](docs/reports/holdem-branching-pilot.md); [#78](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/78) |
| `branching-rental.json` | 1,297 | 1 | Unmapped legacy/local evidence |
| `branching-retrieved` | 1,502,864,548 | 507 | Unmapped legacy/local evidence |
| `build-fitting-report.py` | 3,137 | 1 | Unmapped legacy/local evidence |
| `build_strategy_report.py` | 6,776 | 1 | Unmapped legacy/local evidence |
| `card-diversity` | 1,368,388 | 3 | [holdem-multistreet-preliminary](docs/reports/holdem-multistreet-preliminary.md); [holdem-card-diversity-admission](docs/reports/holdem-card-diversity-admission.md); [holdem-next-training-analysis](docs/reports/holdem-next-training-analysis.md); [holdem-card-diversity-runtime-amendment](docs/reports/holdem-card-diversity-runtime-amendment.md); [#81](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/81); [#82](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/82); [#85](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/85); [#87](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/87) |
| `card-diversity-campaign` | 127,485,011 | 29 | [holdem-card-diversity](docs/reports/holdem-card-diversity.md); [#82](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/82) |
| `card-diversity-idle-calibration` | 1,350,148 | 2 | Unmapped legacy/local evidence |
| `card-diversity-retry` | 1,368,390 | 3 | Unmapped legacy/local evidence |
| `check-fitting.py` | 796 | 1 | Unmapped legacy/local evidence |
| `collect-readiness.py` | 3,347 | 1 | Unmapped legacy/local evidence |
| `collection-performance` | 288,750 | 32 | [holdem-collection-performance](docs/reports/holdem-collection-performance.md); [holdem-sampling-comparison](docs/reports/holdem-sampling-comparison.md); [#66](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/66); [#67](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/67) |
| `collector-branching` | 16,955,607 | 4 | [holdem-collector-branching](docs/reports/holdem-collector-branching.md); [#77](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/77) |
| `core-v1-baseline` | 19,364,403 | 6 | Unmapped legacy/local evidence |
| `cpu-pilot-local-v1` | 5,827,614 | 35 | [cpu-pilot](docs/reports/cpu-pilot.md); [#49](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/49) |
| `cpu-pilot-remote-v1` | 14,166,605 | 130 | [cpu-pilot](docs/reports/cpu-pilot.md); [#49](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/49) |
| `cpu-pilot-remote-v1.tar.gz` | 2,062,422 | 1 | [cpu-pilot](docs/reports/cpu-pilot.md); [#49](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/49) |
| `cpu-pilot-rental.json` | 793 | 1 | Unmapped legacy/local evidence |
| `cpu-pilot-replays` | 3,113,433 | 6 | [cpu-pilot](docs/reports/cpu-pilot.md); [#49](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/49) |
| `cpu-pilot-replays.tar.gz` | 3,057,126 | 1 | [cpu-pilot](docs/reports/cpu-pilot.md); [#49](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/49) |
| `decision-errors` | 18,943,875 | 2 | Unmapped legacy/local evidence |
| `frozen-fitting` | 1,440,341,426 | 86 | [holdem-persistent-critic](docs/reports/holdem-persistent-critic.md); [holdem-frozen-fitting](docs/reports/holdem-frozen-fitting.md); [holdem-next-training-analysis](docs/reports/holdem-next-training-analysis.md); [holdem-policy-comparison](docs/reports/holdem-policy-comparison.md); [#72](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/72); [#74](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/74); [#76](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/76); [#87](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/87) |
| `frozen-fitting-supervisor.log` | 0 | 1 | Unmapped legacy/local evidence |
| `historical-validation` | 3,734,237 | 8 | Unmapped legacy/local evidence |
| `historical-validation-replay` | 3,734,238 | 8 | Unmapped legacy/local evidence |
| `holdem-baseline-resumed-v1` | 67,894,936 | 73 | [holdem-baseline](docs/reports/holdem-baseline.md); [#61](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/61) |
| `holdem-baseline-v1` | 94,276,325 | 93 | [holdem-collection-performance](docs/reports/holdem-collection-performance.md); [holdem-variance](docs/reports/holdem-variance.md); [holdem-sampling-comparison](docs/reports/holdem-sampling-comparison.md); [holdem-baseline](docs/reports/holdem-baseline.md); [#61](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/61); [#66](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/66); [#67](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/67); [#68](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/68) |
| `launch-fitting.sh` | 1,229 | 1 | Unmapped legacy/local evidence |
| `launch-readiness.sh` | 926 | 1 | Unmapped legacy/local evidence |
| `local-training-proposal-20260918` | 133,431,692 | 23 | Unmapped legacy/local evidence |
| `longer-05-handoff.md` | 24,044 | 1 | Unmapped legacy/local evidence |
| `longer-05-integrity-second.log` | 318 | 1 | Unmapped legacy/local evidence |
| `longer-05-integrity.json` | 310 | 1 | Unmapped legacy/local evidence |
| `longer-05-integrity.log` | 369 | 1 | Unmapped legacy/local evidence |
| `longer-05-rental.json` | 732 | 1 | Unmapped legacy/local evidence |
| `longer-05-retrieved` | 992,906,569 | 231 | Unmapped legacy/local evidence |
| `longer-05-summary.json` | 82,825 | 1 | Unmapped legacy/local evidence |
| `longer-05-verification.tar.gz` | 10,578,536 | 1 | [holdem-longer-training](docs/reports/holdem-longer-training.md); [#73](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/73) |
| `longer-05.tar.gz` | 6,623,622,300 | 1 | [holdem-longer-training](docs/reports/holdem-longer-training.md); [#73](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/73) |
| `longer-05.tar.gz.sha256` | 94 | 1 | Unmapped legacy/local evidence |
| `longer-calibration` | 49,494,973 | 25 | [holdem-longer-calibration](docs/reports/holdem-longer-calibration.md); [#70](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/70) |
| `longer-calibration-tests.log` | 672 | 1 | Unmapped legacy/local evidence |
| `longer-calibration-verification.json` | 1,570 | 1 | Unmapped legacy/local evidence |
| `longer-calibration-verification.log` | 49 | 1 | Unmapped legacy/local evidence |
| `longer-calibration-verified` | 49,493,734 | 24 | Unmapped legacy/local evidence |
| `longer-calibration.log` | 826 | 1 | Unmapped legacy/local evidence |
| `longer-calibration.tar.gz` | 16,997,428 | 1 | [holdem-longer-calibration](docs/reports/holdem-longer-calibration.md); [#70](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/70) |
| `m4-overnight-20260919` | 1,014,177,619 | 459 | [holdem-continuous-m4](docs/reports/holdem-continuous-m4.md); [#88](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/88) |
| `m4-overnight-20260919.tar.zst` | 9,399,210,638 | 1 | [holdem-continuous-m4](docs/reports/holdem-continuous-m4.md); [#88](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/88) |
| `m4-overnight-20260919.tar.zst.sha256` | 144 | 1 | Unmapped legacy/local evidence |
| `m4-review` | 3,676 | 1 | Unmapped legacy/local evidence |
| `multistreet-calibration-optimized` | 422,056 | 3 | Unmapped legacy/local evidence |
| `multistreet-calibration-original` | 421,467 | 2 | Unmapped legacy/local evidence |
| `multistreet-campaign.tar.gz` | 20,793,652 | 1 | [holdem-multistreet-campaign](docs/reports/holdem-multistreet-campaign.md); [#85](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/85) |
| `multistreet-handoff.md` | 14,085 | 1 | Unmapped legacy/local evidence |
| `multistreet-integration` | 1,303,943 | 11 | [holdem-multistreet-pilot](docs/reports/holdem-multistreet-pilot.md); [#83](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/83) |
| `multistreet-integration-plan.json` | 6,322 | 1 | [holdem-multistreet-pilot](docs/reports/holdem-multistreet-pilot.md); [#83](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/83) |
| `multistreet-integration.log` | 52,967 | 1 | Unmapped legacy/local evidence |
| `multistreet-operations-local` | 46,882 | 23 | Unmapped legacy/local evidence |
| `multistreet-pilot` | 9,796 | 2 | [holdem-multistreet-pilot](docs/reports/holdem-multistreet-pilot.md); [#83](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/83) |
| `multistreet-process-smoke-1` | 19,758 | 12 | Unmapped legacy/local evidence |
| `multistreet-process-smoke-1.json` | 486 | 1 | Unmapped legacy/local evidence |
| `multistreet-process-smoke-4` | 19,754 | 12 | Unmapped legacy/local evidence |
| `multistreet-process-smoke-4.json` | 486 | 1 | Unmapped legacy/local evidence |
| `multistreet-reference-stability.json` | 378,831 | 1 | [holdem-multistreet-campaign](docs/reports/holdem-multistreet-campaign.md); [#85](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/85) |
| `multistreet-retrieved` | 87,765,231 | 2713 | [holdem-multistreet-campaign](docs/reports/holdem-multistreet-campaign.md); [#85](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/85) |
| `multistreet-source-310258a.tar.gz` | 2,321,096 | 1 | [holdem-multistreet-pilot](docs/reports/holdem-multistreet-pilot.md); [#83](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/83) |
| `neural-convergence-kuhn-11` | 33,130,869 | 11 | Unmapped legacy/local evidence |
| `neural-convergence-kuhn-29` | 33,205,100 | 11 | Unmapped legacy/local evidence |
| `neural-convergence-kuhn-47` | 33,201,917 | 11 | Unmapped legacy/local evidence |
| `neural-convergence-kuhn-summary` | 36,210 | 2 | Unmapped legacy/local evidence |
| `neural-convergence-leduc-11` | 50,966,099 | 9 | Unmapped legacy/local evidence |
| `neural-convergence-leduc-11-paused` | 41,587,271 | 8 | Unmapped legacy/local evidence |
| `neural-convergence-leduc-29` | 92,894,296 | 12 | Unmapped legacy/local evidence |
| `neural-convergence-leduc-47` | 93,137,412 | 12 | Unmapped legacy/local evidence |
| `neural-convergence-leduc-summary` | 36,387 | 2 | Unmapped legacy/local evidence |
| `neural-fitting-v1` | 4,121 | 2 | Unmapped legacy/local evidence |
| `neural-kuhn-v1` | 68,573 | 3 | [neural-validation](docs/reports/neural-validation.md); [#47](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/47) |
| `neural-leduc-refit-v1` | 4,771 | 2 | Unmapped legacy/local evidence |
| `neural-leduc-v1` | 60,300 | 3 | [neural-validation](docs/reports/neural-validation.md); [#47](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/47) |
| `neural-readiness-handoff.md` | 1,598 | 1 | Unmapped legacy/local evidence |
| `neural-readiness-retrieved` | 818,445,367 | 312 | [neural-readiness](docs/reports/neural-readiness.md); [#55](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/55) |
| `neural-readiness.tar.gz` | 138,850,141 | 1 | [neural-readiness](docs/reports/neural-readiness.md); [#55](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/55) |
| `neural-strategy-refit-v1` | 9,785 | 2 | [neural-convergence](docs/reports/neural-convergence.md); [#48](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/48) |
| `opponents-validation` | 850,470 | 6 | Unmapped legacy/local evidence |
| `opponents-validation-replay` | 850,531 | 6 | Unmapped legacy/local evidence |
| `persistent-critic` | 515,168,017 | 29 | [holdem-persistent-critic](docs/reports/holdem-persistent-critic.md); [holdem-next-training-analysis](docs/reports/holdem-next-training-analysis.md); [holdem-river-reference](docs/reports/holdem-river-reference.md); [#75](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/75); [#76](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/76); [#87](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/87) |
| `plot_strategy_report.py` | 3,400 | 1 | Unmapped legacy/local evidence |
| `policy-comparison` | 45,668,305 | 46 | [holdem-multistreet-preliminary](docs/reports/holdem-multistreet-preliminary.md); [holdem-next-training-analysis](docs/reports/holdem-next-training-analysis.md); [holdem-policy-comparison](docs/reports/holdem-policy-comparison.md); [#74](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/74); [#85](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/85); [#87](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/87) |
| `policy-comparison-supervisor.log` | 0 | 1 | Unmapped legacy/local evidence |
| `readiness-audit.json` | 9,881 | 1 | Unmapped legacy/local evidence |
| `readiness-cleanup.json` | 470 | 1 | Unmapped legacy/local evidence |
| `readiness-collector.json` | 342 | 1 | Unmapped legacy/local evidence |
| `readiness-collector.log` | 0 | 1 | Unmapped legacy/local evidence |
| `readiness-collector.pid` | 6 | 1 | Unmapped legacy/local evidence |
| `readiness-launch-manifest.json` | 9,712 | 1 | Unmapped legacy/local evidence |
| `readiness-provider-stop.py` | 2,062 | 1 | Unmapped legacy/local evidence |
| `readiness-runtime.json` | 3,813 | 1 | Unmapped legacy/local evidence |
| `representation` | 49,446,619 | 23 | [hu20-native-reopening-preliminary](docs/reports/hu20-native-reopening-preliminary.md); [holdem-multistreet-preliminary](docs/reports/holdem-multistreet-preliminary.md); [holdem-longer-training](docs/reports/holdem-longer-training.md); [strategy-fitting](docs/reports/strategy-fitting.md); [#52](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/52); [#73](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/73); [#85](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/85); [#115](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/115) |
| `representation-run.log` | 833 | 1 | Unmapped legacy/local evidence |
| `river-reference` | 17,154,184 | 12 | [holdem-river-reference](docs/reports/holdem-river-reference.md); [#75](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/75) |
| `river-reference.log` | 3,306 | 1 | Unmapped legacy/local evidence |
| `sampled-full-tests.log` | 672 | 1 | Unmapped legacy/local evidence |
| `sampled-pilot` | 310,756,128 | 159 | [holdem-sampled-pilot](docs/reports/holdem-sampled-pilot.md); [#69](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/69) |
| `sampled-pilot-run.log` | 827 | 1 | Unmapped legacy/local evidence |
| `sampled-pilot-verification-initial` | 3,515,806 | 5 | Unmapped legacy/local evidence |
| `sampled-pilot-verification-initial.log` | 240 | 1 | Unmapped legacy/local evidence |
| `sampled-pilot-verification.log` | 68 | 1 | Unmapped legacy/local evidence |
| `sampled-pilot-verified` | 60,962,178 | 49 | Unmapped legacy/local evidence |
| `sampled-pilot.tar.gz` | 138,909,769 | 1 | [holdem-sampled-pilot](docs/reports/holdem-sampled-pilot.md); [#69](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/69) |
| `sampling-comparison` | 909,657 | 18 | [holdem-sampling-comparison](docs/reports/holdem-sampling-comparison.md); [#67](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/67) |
| `sampling-comparison.tar.gz` | 73,982 | 1 | [holdem-sampling-comparison](docs/reports/holdem-sampling-comparison.md); [#67](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/67) |
| `sampling-variance` | 2,527,826 | 33 | [holdem-variance](docs/reports/holdem-variance.md); [#68](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/68) |
| `sampling-variance.tar.gz` | 450,685 | 1 | [holdem-variance](docs/reports/holdem-variance.md); [#68](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/68) |
| `selfplay_from_3000_eval_3500_to_6000.csv` | 1,927 | 1 | Unmapped legacy/local evidence |
| `selfplay_from_3000_eval_3500_to_6000.json` | 4,504 | 1 | Unmapped legacy/local evidence |
| `setup-fitting.sh` | 590 | 1 | Unmapped legacy/local evidence |
| `snapshot-operations-local` | 2,316 | 5 | Unmapped legacy/local evidence |
| `snapshot-preview-manifest.json` | 10,444 | 1 | Unmapped legacy/local evidence |
| `snapshot-preview-report.json` | 265,099 | 1 | Unmapped legacy/local evidence |
| `snapshot-readiness-audit.json` | 30,993 | 1 | Unmapped legacy/local evidence |
| `snapshot-readiness-handoff.md` | 1,563 | 1 | Unmapped legacy/local evidence |
| `snapshot-readiness-retrieved` | 3,202,663,274 | 360 | [snapshot-readiness](docs/reports/snapshot-readiness.md); [#65](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/65) |
| `snapshot-readiness.sha256` | 103 | 1 | Unmapped legacy/local evidence |
| `snapshot-readiness.tar.gz` | 1,869,868,238 | 1 | [snapshot-readiness](docs/reports/snapshot-readiness.md); [#65](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/65) |
| `snapshot-smoke-v1` | 1,218,915 | 85 | Unmapped legacy/local evidence |
| `standard_phase1.csv` | 2,575 | 1 | Unmapped legacy/local evidence |
| `standard_phase1.json` | 7,180 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_20k_1500_4000.csv` | 1,794 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_20k_1500_4000.json` | 4,371 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_20k_2500_3000.csv` | 1,787 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_20k_2500_3000.json` | 4,364 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_20k_2500_5000.csv` | 1,794 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_20k_2500_5000.json` | 4,371 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_20k_early.csv` | 1,350 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_20k_early.json` | 2,913 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_top.csv` | 1,545 | 1 | Unmapped legacy/local evidence |
| `standard_phase1_top.json` | 3,615 | 1 | Unmapped legacy/local evidence |
| `strategy-capacity-calibration-copy` | 370,183 | 2 | Unmapped legacy/local evidence |
| `strategy-capacity-handoff.md` | 8,389 | 1 | Unmapped legacy/local evidence |
| `strategy-capacity-remote-v1` | 947,223,673 | 584 | [strategy-capacity](docs/reports/strategy-capacity.md) |
| `strategy-capacity-remote-v1.tar.gz` | 180,879,752 | 1 | [strategy-capacity](docs/reports/strategy-capacity.md) |
| `strategy-capacity-rental.json` | 1,027 | 1 | Unmapped legacy/local evidence |
| `strategy-capacity-summary.json` | 11,356 | 1 | Unmapped legacy/local evidence |
| `strategy-capacity.png` | 169,765 | 1 | Unmapped legacy/local evidence |
| `strategy-fitting-handoff.md` | 5,328 | 1 | Unmapped legacy/local evidence |
| `strategy-fitting-input-audit.json` | 5,398 | 1 | Unmapped legacy/local evidence |
| `strategy-fitting-inputs` | 13,644,908 | 37 | [strategy-fitting](docs/reports/strategy-fitting.md); [#52](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/52) |
| `strategy-fitting-inputs.tar.gz` | 13,361,710 | 1 | Unmapped legacy/local evidence |
| `strategy-fitting-remote.tar.gz` | 41,128,008 | 1 | [strategy-fitting](docs/reports/strategy-fitting.md); [#52](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/52) |
| `strategy-fitting-rental.json` | 1,413 | 1 | Unmapped legacy/local evidence |
| `strategy-fitting-retrieved` | 123,573,053 | 1194 | Unmapped legacy/local evidence |
| `strategy-fitting-smoke` | 1,333,925 | 27 | Unmapped legacy/local evidence |
| `summarize-representation.py` | 2,435 | 1 | Unmapped legacy/local evidence |
| `summarize-sampled-pilot.py` | 3,165 | 1 | Unmapped legacy/local evidence |
| `tabular-reference-v1` | 596,913 | 10 | [tabular-validation](docs/reports/tabular-validation.md); [#46](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/46) |
| `tabular-reference-v1-replay` | 596,916 | 10 | [tabular-validation](docs/reports/tabular-validation.md); [#46](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/46) |
| `tensorboard-calibration-check` | 8,676 | 1 | Unmapped legacy/local evidence |
| `tournament_phase1_20k_1500_to_4000_step500` | 2,446,589 | 6 | Unmapped legacy/local evidence |
| `tournament_phase1_20k_2500_3000` | 2,209,823 | 6 | Unmapped legacy/local evidence |
| `tournament_phase1_20k_2500_to_5000_step500` | 2,265,302 | 6 | Unmapped legacy/local evidence |
| `tournament_phase1_20k_2500_to_5000_step500_10k` | 5,925,211 | 6 | Unmapped legacy/local evidence |
| `tournament_phase1_20k_500_to_3000_step500` | 2,227,387 | 6 | Unmapped legacy/local evidence |
| `tournament_phase1_20k_early` | 2,305,659 | 6 | Unmapped legacy/local evidence |
| `tournament_selfplay_from_3000_3500_to_6000_100` | 1,218,995 | 6 | Unmapped legacy/local evidence |
| `tournament_selfplay_from_3000_3500_to_6000_10k` | 5,460,669 | 6 | Unmapped legacy/local evidence |
| `update-readiness-docs.py` | 5,786 | 1 | Unmapped legacy/local evidence |
| `update_snapshot_docs.py` | 6,681 | 1 | Unmapped legacy/local evidence |
| `verify-longer-archive.py` | 2,795 | 1 | Unmapped legacy/local evidence |
| `verify-sampled-pilot-initial.py` | 2,520 | 1 | Unmapped legacy/local evidence |
| `verify-sampled-pilot.py` | 2,544 | 1 | Unmapped legacy/local evidence |
| `write-readiness-report.py` | 11,093 | 1 | Unmapped legacy/local evidence |
| `write-representation-report.py` | 5,622 | 1 | Unmapped legacy/local evidence |
| `write_snapshot_report.py` | 11,092 | 1 | Unmapped legacy/local evidence |
| `write_strategy_summary.py` | 11,610 | 1 | Unmapped legacy/local evidence |

## HU20 turn-search development (PR #148)

- External AGPL play/quality harness: `/Users/dberweger/Local/hu20-turn-search-tool`; upstream is a symlink to the unchanged pinned `/Users/dberweger/Local/hu20-exact-flop-tool/upstream`. Restore with commit 9d1509fe5077d019825f833eed04b16d342dfda1. Source/binary fingerprints: `docs/reports/hu20-turn-search-artifacts/external-inventory.json`. Never vendor these sources into MIT.
- M1 references, requests, responses, logs, profiles and receipts: `/Users/dberweger/Local/hu20-turn-search-20261002/m1-parity-reference-01` through `-08`; `-04` retains the failed inserted-wager fixture. Current reference is `-08`; thread comparisons are `m1-thread-parity-t1`, `-t4`, `-t6` under the same parent. Compact counts/hashes: `docs/reports/hu20-turn-search-artifacts/m1-parity.json`. Full profiles, the parent `status.md`, old references and both build logs remain retained. The M4 phase is indexed below; no rental has started.
- Inputs remain the preserved six exports in `/Users/dberweger/Local/hu20-m4-archive-20261002/hu20-exact-flop-check-inputs`; they remain other agents' dependencies.
- Keep all originals and failed builds/requests. Archive to the existing designated Drive destination with complete manifests and symlink retrieval provenance at cleanup. No local deletion is authorized.

- HU20 #148 M4 admission/pilot and future Part A: `/Users/dberweger/Local/hu20-turn-search-20261003` on M4; isolated MIT checkout `repo`, source 75cbda7 for the 156-hand pilot. Includes immutable admission, six input hashes, published #145 report copy, cumulative `budget.json`, initial helper startup failure, pilot log/launch, complete `pilot-01` hand archives/manifests and independent `pilot-01-verification.json`. Local transfer-verified copies: `/Users/dberweger/Local/hu20-turn-search-20261002/m4-pilot-01` and `m4-pilot-metadata-01`; helper/report provenance is retained in the same parent. Compact prospective count/power proof: `docs/reports/hu20-turn-search-artifacts/part-a-timing-freeze.json`. No artifact deletion or paid allocation is authorized by this entry.

- HU20 #148 final Part A: M4 `/Users/dberweger/Local/hu20-turn-search-20261003/part-a-01`, pushed source 5e4de63, 77,052 complete hands. Local full transfer-verified copy `/Users/dberweger/Local/hu20-turn-search-20261002/m4-part-a-01` includes original summary/manifest, replay, post-replay console failure and selection verification. Compact publication: `docs/reports/hu20-turn-search-part-a.md` and `hu20-turn-search-artifacts/part-a-result.json`. Preserve the original journal and attempts. External M4 harness uses a dedicated pinned upstream clone; build setup symlink failure/relocation and build/parity evidence remain at the same M4 root. No cleanup, paid allocation or original #145 binary replacement.

- HU20 #148 reference-bound calibration: full immutable ranges `/Users/dberweger/Local/hu20-turn-search-20261003/calibration-references-01.json` (19,002,241 bytes), proof `reference-freeze-proof-01.json`, external native sources/build logs/failures and `m4-parity-01` remain under the same M4 root. Compact index/settings are committed; all 144 selected-base references and original report/range/result hashes remain retrievable. Original #145 bytes/binary remain unchanged. No evidence eviction is authorized.

- HU20 #148 stopped calibration-01: M4 `/Users/dberweger/Local/hu20-turn-search-20261003/calibration-01` and full M1 copy `/Users/dberweger/Local/hu20-turn-search-20261002/m4-calibration-01`. All 94 manifest members (46,619,321 bytes) independently size/SHA verified. Guard/admission/launch/clock snapshots, 17 timeout rows, interrupted eighteenth request, logs and TensorBoard remain retained. Publication: [stopped curve](docs/reports/hu20-turn-search-calibration.md) and `docs/reports/hu20-turn-search-artifacts/calibration-01-stopped.json`. Family RSS guard stopped at 4.341 GiB against 4.25 GiB; processes exited, no swap growth, cumulative journal 5740.47 seconds. Recurring continuation is paused; [proposed readmission](docs/hu20-turn-search-resource-readmission.md) requires owner restart approval. No qualified setting, evidence eviction, automatic restart or rental.

- HU20 #148 owner-approved calibration-02: prospective settings `configs/diagnostics/hu20-turn-search-calibration-readmission-02.json`, source 2d761ca, fresh admission `docs/reports/hu20-turn-search-artifacts/calibration-02-admission.json`. Raw/preliminary admission and launch helpers retained at M4 `/Users/dberweger/Local/hu20-turn-search-20261003`; no new outcomes precede this freeze. Original stopped calibration-01 is retained separately, with no timing stitching or budget reset.

- HU20 calibration-02 is running from tested source 4105419, worker 18889/sidecar 18890. Final fresh admission snapshot was pushed at a5f4d48 before outcomes; preliminary snapshot is retained. Compact source/settings/admission/PID/clock provenance: [launch evidence](docs/reports/hu20-turn-search-artifacts/calibration-02-launch.json). Complete requests/responses/curve/status/TensorBoard/clock remain at M4 root `calibration-02`; local launch/helper/admission/validation evidence in `/Users/dberweger/Local/hu20-turn-search-20261002`. Original calibration-01 and #145 evidence stay untouched; no cleanup or paid allocation.

- HU20 #148 owner-approved clean stop of calibration-02: M4 `/Users/dberweger/Local/hu20-turn-search-20261003/calibration-02`, complete M1 copy `/Users/dberweger/Local/hu20-turn-search-20261002/m4-calibration-02-owner-stop`. All 1,752 manifest members / 1,614,849,743 bytes independently size/SHA verified. The full 238-row curve, requests/responses/receipts/manifests, TensorBoard, original incomplete summary, SIGTERM reason, owner stop request and append-preserving journal are retained. [Budget report](docs/reports/hu20-turn-search-calibration-02-budget.md), complete committed screen curve, stop/verification and timing-only forecast identify zero final rows, 18 unattempted reduced screen rows and no selected setting. Processes exited, swap unchanged, cumulative 12,053.465 seconds charged. The forecast-blocked settings proposal cannot launch; heartbeat PAUSED pending owner budget/scope decision. No calibration-01 stitching, evidence eviction or paid allocation. Earlier running/launch entries are historical.

- HU20 #148 approved retained-screen final preparation: `configs/diagnostics/hu20-turn-search-calibration-final-30-only-03.json` and `docs/reports/hu20-turn-search-artifacts/calibration-03-approved-forecast.json` prospectively bind the original 238-row screen hash, all six timing-selected configurations and 1,728 final coordinates. Three-hour river reserve enforced; 120-second continuation requires separate approval. Original calibration-02 remains immutable; new final evidence will use M4 `calibration-03`. No launch or cleanup is implied by this preparation entry.

- HU20 #148 calibration-03 resumed final: M4 `/Users/dberweger/Local/hu20-turn-search-20261003/calibration-03`, actual source 93d55eb (full CI passed), worker 87830/sidecar 87831. Fresh admission 70e445d preceded final outcomes. [Launch provenance](docs/reports/hu20-turn-search-artifacts/calibration-03-launch.json) pins settings/binary/source/admission/clock; full launch/helpers, charged preflight, CI proof and local status retained at `/Users/dberweger/Local/hu20-turn-search-20261002`. All 238 prior screen rows are copied with provenance; no screen rerun, no calibration-01 stitching or evidence cleanup. Expected 1,728 final coordinates, three-hour river reserve enforced. Preserve full raw requests/responses/shared receipts/curve/TensorBoard and original append-preserving journal. No paid allocation or automatic 120-second fallback.

- HU20 #148 completed calibration-03: all 1,728 final coordinates, no strict/relaxed thirty-second qualifier, all workers exited without guard failure. [Complete report](docs/reports/hu20-turn-search-calibration-03.md), [all 1,966 final/retained-screen rows](docs/reports/hu20-turn-search-artifacts/calibration-03-full-curve.jsonl) and [result/verification/journal](docs/reports/hu20-turn-search-artifacts/calibration-03-result.json) preserve every coordinate, law, receipt, timeout and exclusion. Raw M4 `/Users/dberweger/Local/hu20-turn-search-20261003/calibration-03`: 15,292 manifest members / 29,486,803,777 bytes independently size/SHA verified. Complete M1 retrieval `/Users/dberweger/Local/hu20-turn-search-20261002/m4-calibration-03-complete`, all 15,292 members independently size/SHA verified on M1; [retrieval proof](docs/reports/hu20-turn-search-artifacts/calibration-03-retrieval-verification.json) records final cumulative 42,294.351 seconds and retained TensorBoard hashes. The local publication/verifier helpers, admission, original journal snapshots and TensorBoard remain indexed there. Heartbeat PAUSED for owner decision; separate 120-second proposal/quote remains unapproved. Preserve originals and prior attempts; no eviction, rental, automatic restart or budget reset. Earlier running entries are historical.

PR149 revision 3 active M4 evidence: `/Users/dberweger/Local/hu20-board-pooling-20261004`, own checkout and external hash-verified Mac tool. Retrieve to M1 with member manifest/hash verification at closeout; retain in the dated folder for the existing PR149 Drive archive destination. No deletion or CloudStorage manipulation; no RunPod rented, $5 unused.

PR149 M4 revision-3 mandatory disk stop, October 4: verified M1 copy `/Users/dberweger/Local/hu20-board-pooling-m4-retrieval-20261004`, 2,418 files / 1,084,490,993 bytes, zero member mismatches; [retrieval receipt](docs/reports/hu20-board-pooling-artifacts/m4-stop-retrieval.json). M4 dated original remains untouched, including nine complete exports, tenth partial, clock/failure and separate AGPL sources/binaries. Archive both to the existing PR149 Drive destination after dependency review; no cloud completion is claimed and no deletion is authorized. No solver values or paid cost. Original average inputs are still active dependencies for owner-authorized continuation.

PR149 second preparation stop, October 4: verified M1 copy `/Users/dberweger/Local/hu20-board-pooling-m4-retrieval-02-20261004`, 2,623 files / 4,697,713,515 bytes, zero mismatches; [receipt and isolated input restoration](docs/reports/hu20-board-pooling-artifacts/m4-stop-02-retrieval.json). Preserve the first immutable verified copy/receipt too. All 80 complete exports, both clocks/failures, separate AGPL sources/tools and restored source inputs are retained in the dated M4 campaign. **Active dependency: `/Users/dberweger/Local/hu20-board-pooling-20261004/inputs-restored-02` contains all three frozen average exports; retain it for owner-authorized resumption.** The shared original input alias was archived during preparation; it remains a restoration pointer and was not modified by this task. Restore provenance uses the retained M1 `hu20-m4-archive-20261002` copy; all original source hashes match on both Macs. Archive to the existing PR149 Drive destination after dependency review; no cloud completion or deletion authorization is claimed. Qualification/main unrun; heartbeat paused; $0 paid compute.

PR149 qualification RSS stop, October 4: third verified M1 copy `/Users/dberweger/Local/hu20-board-pooling-m4-retrieval-03-20261004`, **3,029 files / 10,125,291,134 logical bytes / 7,296,037,751 unique-inode bytes**, 82 verified hard-link groups, zero mismatches; [receipt](docs/reports/hu20-board-pooling-artifacts/m4-stop-03-retrieval.json). Preserve both older verified copies and immutable receipts. Dated M4 campaign retains all 120 complete compact exports, prepared-02 recovery dependencies, isolated source inputs, every failed attempt and external AGPL tools. First real V4 and converged pilot are descriptive qualification evidence; fresh lock-only failed the 5-GiB RSS ceiling and main never started. Heartbeat paused, $0 paid cost, no hypothesis decision. Archive to the existing PR149 destination only after dependency review; no cloud completion or deletion authorization is claimed. All source/recovery dependencies remain valuable for separately admitted bounded-memory continuation.

PR149 owner-approved 7-GiB worker readmission retains `prepared-03` and all three old retrieval copies as active dependencies. [Readmission-04 receipt](docs/reports/hu20-board-pooling-artifacts/m4-resume-04.json) rechecks 253 preparation/source members and all 120 native request/compact pairs; no solver result reuse. New `qualification-04`, `guard-qualify-04`, per-pilot resource records and approval/clock append remain in the dated M4 campaign for fresh hash-verified retrieval at closeout. No archiving, deletion, cloud completion or additional resource waiver is implied.

PR149 readmission-04 forecast stop: fresh M1 `/Users/dberweger/Local/hu20-board-pooling-m4-retrieval-04-20261004`, **3,198 files / 10,473,469,109 logical bytes / 7,644,215,726 unique-inode bytes**, 82 verified hard-link groups, zero mismatches; [receipt](docs/reports/hu20-board-pooling-artifacts/m4-stop-04-retrieval.json). All three older copies' manifest members reverified. The new copy uses rsync `--link-dest` for unchanged third-copy members, without changing their contents; preserve all copies/receipts and M4 originals. First fresh solve/lock fit 7 GiB, but forecast lower bound 31.182 hours exceeds 17.899 available before reserve; first replay interrupted, other pilots/main unattempted. Retain all 120 exports, isolated inputs, prepared-02/-03 recovery dependencies, new approval/resource/forecast-stop records and partial replay. Heartbeat paused; no inference, deletion/cloud completion or additional budget authorization; $0 paid cost. Existing PR149 Drive destination remains the eventual archive target after dependency review.

PR149 engineering amendment: external M1 `/Users/dberweger/Local/hu20-board-pooling-engineering-20261004` retains the fresh AGPL source/build, zero-CFR tests, parsing benchmark and copied compact M4 receipts. New M4 binary `pooling-engineering-05-mac`, source archive, exact pilot-0 reruns in `engineering-parity-05`, approval/clock append and `qualification-05` remain in the dated campaign. [Fingerprint](docs/reports/hu20-board-pooling-artifacts/engineering-amendment-05.json); [exact parity](docs/reports/hu20-board-pooling-artifacts/engineering-parity-05.json). Preserve all four prior verified copies/receipts and original binaries, prepared exports and isolated inputs. Compact new receipts are locally retained; full fresh retrieval is pending closeout. No cloud completion, deletion, extended allowance or rental is implied; eventual archive remains the existing PR149 destination.

PR149 engineering-05/main preemptive memory stop: fifth verified M1 copy
`/Users/dberweger/Local/hu20-board-pooling-m4-retrieval-05-20261004`, **3,476 files /
12,124,413,687 logical bytes / 9,295,160,304 unique-inode bytes**, 82 hard-link
groups, zero mismatches; [verification](docs/reports/hu20-board-pooling-artifacts/m4-stop-05-retrieval.json).
All four older immutable copies and manifest members reverified; retain them
and the dated M4 original unchanged. New qualification-05 passes 61 gates;
main-05 retains one atomic collect and one partial, zero common boards.
External M1 `hu20-board-pooling-engineering-20261004/real-pool-preflight` holds
three data-only statistics fixtures, eager/streamed byte-identical policy files
and capacity receipts; synthetic split metadata is engineering-only. New
bounded driver repair remains on M1, not deployed/readmitted to M4. Native
engineering source/binary, archive, prepared exports, isolated inputs and
clock/stop/admission receipts remain valuable dependencies. Heartbeat PAUSED,
owned work stopped, $0 paid cost. Existing PR149 Drive destination remains the
eventual archive target after dependency review; no upload/cloud completion,
delete authorization, automatic restart or extra allowance is implied.

PR149 main-06 completed October 5: **120 solves, 120 locked evaluations, 18 replay checks and all 40 common boards**, no main exclusions or failures. [Frozen report](docs/reports/hu20-board-pooling.md) and [resource/response verification](docs/reports/hu20-board-pooling-artifacts/m4-main-06/resources.json) retain D=0.1943 [0.1550, 0.2359] and passing 5% missing-key coverage. The complete raw campaign has **5,740 file members / 56,262,193,754 logical bytes / 53,432,940,371 unique-inode bytes**, plus symlink/hard-link provenance. Git administration alone is excluded; every working source and exact runtime commit e0c91d25 are retained. It is packed losslessly at M4 `/Users/dberweger/Local/hu20-board-pooling-closeout-06-20261005/hu20-board-pooling-m4-complete-20261005.tar.gz` (**16,802,192,861 bytes**, SHA256 `20ad0f67df71464e7c06bdb1cf63451c243944c14e732b83650861f8f9bbcaed`); manifest SHA256 `d5608ba75a785dfc5633f96dc27246d1b0c7781e478e67bc31972163565fca65`.

A separate APFS clone is hash-verified and staged through native Drive desktop at `M1-board-pooling/M4-main-06-20261005/` in the [existing PR149 archive folder](https://drive.google.com/drive/folders/13SUnP_d1ZVtcyJAp-oqRecg5Wv3SYIfy); **cloud upload was originally pending; October 5 native acceptance, current cloud name/size/parent and staged SHA256 checks now confirm the archive**. Fresh M1 `/Users/dberweger/Local/hu20-board-pooling-m4-retrieval-06-20261005` contains the hash-verified 240-record compact reporter input and exact scientific reporter replay; the full compressed archive and **all 5,740 file members now hash-verify with zero mismatches**, preserving 82 hard-link groups. [Closeout receipt](docs/reports/hu20-board-pooling-artifacts/m4-main-06/retrieval.json) records every member/archive check, all five prior-copy checks and the recovered transport interruption. Verification streamed the lossless archive without expanding the 56-GB campaign. All five older immutable M1 retrieval copies reverify with zero mismatches. Preserve every original, isolated input, prepared-02/-03 recovery dependency, old stop receipt and the external AGPL tools; no deletion/eviction authorization. $0 paid, no rental, no training or merge.

PR149 final compact report, resource/replay checks, independently verified retrieval receipt, reporter replay and current roadmap/index are also staged as nine hash-verified documents under `M1-board-pooling/M4-main-06-20261005/report-closeout/`; [staging manifest](docs/reports/hu20-board-pooling-artifacts/m4-main-06/closeout-staging.json). This supplements the immutable whole raw archive; it does not claim cloud completion or authorize deletion.

- HU20 #166 stages 1–3, October 5: river evidence remains on M4 `~/Local/hu20-turn-search-river-20261005/river-01`; terminated pilot evidence (parity, every solver request, timing hands, manifests and failures) remains on M1 `~/Local/hu20-turn-search-pilot-20261005/evidence`. Formal quote preparation, raw authenticated MCP catalog/billing replies and local read helper are retained at M1 `~/Local/hu20-turn-search-quote-20261005`; no credentials are written there. Compact [quote/report/reproduction](docs/reports/hu20-turn-search-arena-quote.md) is committed with all timing-input sizes/hashes. The $18.25 three-pod 3090 proposal remains unapproved; CPU5 exceeds the $25 ceiling. No production allocation, archival/cleanup authorization, or changes to the four old exited pods.

- HU20 #166 quote revision 2: [revised report](docs/reports/hu20-turn-search-arena-quote-02.md), quote/profile inventory and immutable MCP/compression reads bind the fixed request-SHA lowest-1% sampling policy. Local measurement helpers/raw replies remain at M1 `~/Local/hu20-turn-search-quote-20261005/revision-02`. No existing profile body was deleted: revision measurements only read the original pilot; compression streamed to a byte counter. Future new production pods retain every hand/request/receipt/response plus SHA/size of every generated profile, and only sampled bodies; user-requested unsampled deletion follows durable hashing on those pods. Lossless compressed chunks preserve exact member bytes/hashes without raw expansion on the Macs. The new $6.03 mean/$16.25 maximum proposal remains unapproved and stock-conditional. Original quote and all original evidence remain retained; no general Mac cleanup authorization.

- HU20 #166 owner-approved launch preparation: M1 `~/Local/hu20-turn-search-arena-20261005` retains the explicit chat approval record, approved plan/quote, fresh catalog reads and an immutable 434 MiB copy of the M4 pilot transfer bundle. Approved evaluator/solver source remains `6a5ff44`; separate operational scripts add fail-closed checkpoint admission, actual-host preflight and streaming evidence verification. No original Mac evidence is changed. Every paid creation/readback and provisioning-clock charge will be recorded before dependent work.

- HU20 #166 first admission rejection: `m589v6gr99fdab` (two RTX 3070s, $0.26/hour) had 37.4 quota CPUs but only 48,999,997,440 cgroup RAM bytes. No solver/arena ran. Compressed admission evidence/member manifest/stream verification/termination/readback are retained at M1 `~/Local/hu20-turn-search-arena-20261005/retrieved/m589v6gr99fdab`; creation/catalog/quote receipts, ledger and the new rental-plan request are in its parent. Newly owned pod terminated; old exited pods untouched. Owner now requires the exact next rental plan before any further allocation.

- HU20 #166 stage-4 mixed-fleet handoff/cost gate: M1 `~/Local/hu20-turn-search-arena-20261005/stage-4-mixed` retains owner-named pod readbacks, raw v1/v2 SSH measurement transcripts, actual admission records, empty initial billing response, sleep-charge exclusion, ownership handoff and actual-fleet quote. CPU quotas 17.85/18.7/18.7/13.6/10.2 require eight slots; full five-pod maximum $26.14 exceeds $25. Alternative four-pod/six-slot quote $21.22 awaits owner approval. No solver, parity or arena outcomes exist from this attempt. All five named transferred pods remain active pending decision; old exited pods unchanged.

- HU20 #166 stage-4 approved mixed-fleet execution: [launch record](docs/reports/hu20-turn-search-arena-stage-4.md). M1 `~/Local/hu20-turn-search-arena-20261005/stage-4-mixed` retains the owner handoff/approvals, 5080 termination and 404, actual v1/v2 admissions, immutable input/operations hashes, fresh quote/ledger and PR status comments. M4 `~/Local/hu20-turn-search-arena-20261005/stage-4-mixed` owns the durable supervisor, one-time per-pod dispatch receipts, authenticated remote-controller snapshots and complete actual-host gates; future retained chunks and stream/member verification belong under `retrieved/<pod-id>`. Coordinates 0–3 began at 16:14 UTC after both 3070s passed checker and 96/96 exact replay; coordinates 4–5 are reserved for separately admitted 3080 Ti hosts. Full worker-count remains six. Science source/green CI is `6a5ff44`; evaluation is in progress, with no strength or completion claim. No scientific restarts, new rentals, original Mac evidence changes, or historical-pod mutations.

- HU20 #166 stage-4 stopped closeout (October 5): [final report](docs/reports/hu20-turn-search-arena-stage-4.md) supersedes the historical running entries above. M4 `~/Local/hu20-turn-search-arena-20261005/stage-4-mixed/retrieved/<pod-id>` retains every compressed evidence chunk, archive/member SHA and size manifest, sealed stream-verification receipt and termination/readback. Its parent retains exact 500-decision controller counts (86 timeout fallbacks), partial 13,560-hand summary, spend estimate, raw posted billing, final list-pods and closeout/report receipts. M1 retains copied final metadata at the same relative path. All five owned pods terminated; protected historical pods and original Mac evidence unchanged. Frozen protocol incomplete; no full strength contrast or restart. Posted billing $0.957235 through 16:00 UTC; full provisioning estimate $1.587550 gross/$1.068661 cap-counted after sleep exclusion, final invoice pending. No destructive local evidence cleanup.

- HU20 #166 stage-4 archive/posted-billing refresh: `~/Local/Research-Cloud/PR-166-HU20-turn-search-arena/stage-4-closed-M4-20261005.zip` (541,375,924 bytes, SHA-256 `d4ff034cd19d6e6fd8db39313ceba16ff76031d86bc5bc8b74dfea87a87defc6`) and `stage-4-closed-M1-20261005.zip` (6,372,654 bytes, SHA-256 `aee43e7c031cf5b2cac8b7f67b6ee6367e95fc196d11227fb4dbf11482de8777`) contain the raw chunks, sealed manifests, all partial evidence, original report failure and successful closeout. Embedded archive inventories and destination/member verification receipts accompany the ZIPs. Credentials/caches excluded; originals preserved. New read-only MCP billing: $1.170743 posted gross/$0.651854 after owner sleep exclusion, including final bucket through 17:00 UTC. Hardware-independent proposal metadata and billing refresh will be retained in a separate research ZIP. No stopped-run hand is reused.

- HU20 #166 prospective fixed-work revision 3: [protocol/quote](docs/hu20-fixed-work-arena-proposal.md) and compact [timing, proposed plan and quote](docs/reports/hu20-fixed-work-arena/) retain the full 464-request stage-4 timing index, immutable 24-request completed/censored sample, six-thread cost-only CPU measurements, exact macOS scientific-profile comparison, latest MCP offers and posted-billing refresh. Full request/profile/log bodies, excluded default-thread diagnostic and original RSS-only raw-hash comparison failure are zipped as `~/Local/Research-Cloud/PR-166-HU20-turn-search-arena/fixed-work-proposal-M4-20261005.zip` (353,579,275 bytes, SHA-256 `e4987d936053eb8276120eff235e21c42356cee33ab181590408e7ef2031fc0b`, 1,768 verified members). A separate M1 proposal ZIP retains the source snapshot, isolated AGPL harness bundle/build, MCP replies, approval proposal and publication receipts. Originals remain preserved; no stage-4 hand is reused. No paid host allocated; owner chat approval and each actual-host parity/retention/cost gate remain pending.

- HU20 #166 revision-3 publication/archive seal: [approval comment 6000059021](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/166#issuecomment-6000059021) binds source `249a79b`, proposed plan canonical SHA256 `8a4e939f7058e0a85d281ef1a069e90bf0b63465f3f115c0f095ac888216e42e` and quote-file SHA256 `ffea2f314a39a1d6372e37feb6c0b0b42f6cb26df5418faf7cef5d7d2fce5a95`. Final M1 proposal ZIP is `~/Local/Research-Cloud/PR-166-HU20-turn-search-arena/fixed-work-proposal-M1-final-20261005.zip` (1,644,611 bytes, SHA256 `8b2ea740094ef8cd9453cf8eb8acfe05a776ff3a9f209718293536ce468d556b`, 35 verified members), containing source snapshot, AGPL source bundle/build identity, raw MCP offers/billing, quote, plan, PR comment/body and publication/CI receipts. The prior preliminary M1 proposal ZIP remains preserved. Both M4 ZIPs were copied and every archive/member reverified at this destination; originals preserved. [Linux CI](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/actions/runs/37352006086) is in progress on the exact proposed scientific source. Await chat approval; no rental or arena launched.

- HU20 #166 revision-3 approved stock attempt: [report](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/166#issuecomment-6000829086) supersedes the prior pending-approval status. Owner chat approval, green scientific/operational CI, 120 exact macOS references and sealed source-bound bundle are retained on both Macs at `~/Local/hu20-turn-search-arena-20261005/revision-3-run-01/`. RunPod rejected both approved-shape placement attempts; zero pods created/$0 new spend/no arena started. Every request/error receipt and fresh empty list-pods are retained. `~/Local/Research-Cloud/PR-166-HU20-turn-search-arena/fixed-work-approved-stock-attempt-M4-20261005.zip` is 1,479,190,279 bytes/SHA256 `af02f9c59ac85b9741cf1fbc69ff98c98c883757e675c0cc36a48082a49f7f32`, 2,303 verified members; corresponding M1 ZIP is 155,949 bytes/SHA256 `de12d548a8e61c31a45eead05501e2a430e913727fdc0cc63394e1c123a273ae`, 74 verified members. Embedded manifests and verification receipts accompany both, with originals preserved and credentials excluded. The M4 ZIP's relative source `.` means the exact M4 run root above. No stock guarantees, Linux parity claim, automatic retry, alternate fleet or old-hand reuse.

- HU20 #166 equivalent-search owner closeout: [handoff](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/166#issuecomment-6001549575), [compact seal](docs/reports/hu20-fixed-work-arena/owner-closeout-20261005.json). Owner requested all work closed until tomorrow. All large budget-qualified placements failed without creation; admission-only 3070 `hewb8i6o4eji98` was the sole new pod. Before resource admission/build/parity/arena began, its controller/setup evidence was retrieved as a lossless compressed chunk and every member hash verified, then deletion/404 and fully paginated empty list-pods confirmed. No new hands/decisions; provisioning-clock new upper charge $0.004278, cumulative cap spend $0.670942 pending posted billing. The $20 ceiling/$16 dispatch rule and fixed-50/zero-fallback science persist; newest operational CI was cancelled on closeout and must be green before future dispatch. Both Macs retain `~/Local/hu20-turn-search-arena-20261005/revision-3-run-02/` provenance and compact closeout; M4 also retains frozen bundles/references. Originals preserved, credentials/caches excluded, all four historical protected pods untouched. Research ZIPs, each verified against every member and accompanying embedded manifest, are in `~/Local/Research-Cloud/PR-166-HU20-turn-search-arena/`:
  - `fixed-work-equivalent-closeout-M1-20261005.zip`: 217,363 bytes, SHA256 `5257f0e723cbda3013a898f551ee7ae32ccd0db18c7dcb9e08f510bd6bd2f625`, 114 verified members.
  - `fixed-work-equivalent-closeout-M4-20261005.zip`: 1,699,648,752 bytes, SHA256 `e1243c2cb6a98f6ebf32a79122cc22aa15665ad1b34c85c908d0ba78add51517`, 1,653 verified members.
  No automatic retry, schedule, background evaluation, merge or promotion. Fresh stock/quote, current source CI and actual-host exact parity/retention/cost admission are prerequisites for an owner-resumed attempt.

- HU20 #166 completed attempt 2: [frozen report](docs/reports/hu20-fixed-work-arena/attempt-2-closeout.md), [compact primary/sensitivity results](docs/reports/hu20-fixed-work-arena/attempt-2-results.json) and [archive seal](docs/reports/hu20-fixed-work-arena/attempt-2-archive.json). All 82,944 hands / 20,736 complete lineage pairs independently native-replayed; one defect-affected LBR pair excluded only in sensitivity, five guarded automatic partition restarts, zero missing final pairs. Full evidence from all three pods verified on M1 before MCP deletion/404/all list pages; all pods gone. Whole research root `~/Local/hu20-turn-search-arena-20261005/revision-3-run-03/` archived without deleting originals: `~/Local/Research-Cloud/PR-166-HU20-turn-search-arena/attempt-2-full-closeout-M1-20261006.zip`, **5,645,638,363 bytes**, SHA256 `cac0d2a766a8d0276820662112b68bb12ffe3688b8597faa0f63d43a829b3a0e`, **1,433 member files** all verified against the embedded manifest. Nested pod archives preserve 125,156 independently verified members, solver inputs/profiles, controller histories, failures, interrupted streams and resume logs. Exact approved/launched/closeout source snapshots and the frozen input bundle are included. Authentication files excluded. A separate `attempt-2-publication-seal-M1-20261006.zip` (**250,264 bytes**, SHA256 `32fe458e412c3a1500165f0900cb40e446b0e3e07cd5e66bf7d22c291dc76c12`, **23 verified members**) and adjacent verification receipt retain subsequent report publication/CI/timer-disable metadata; its files overlay the earlier snapshot. Native Drive upload confirmation remains pending; no local evidence removal, synced-folder deletion, eviction or unrelated PR cleanup is authorized. Earlier stage-4 and attempt-1 evidence remain archived/excluded.

## M4 originals removed after verified upload — October 5, 2026

Owner-authorized cleanup removed 3,399 hash-verified merged #149/#162/#163 original result files and separate local compressed archive copies. M4 free space rose from 19.2 to **69.3 GB**, approximately **50.0 GB reclaimed**. Canonical Drive archives remain; #149 preparation/input/source/tool folders, #162 input/source folders, shared Git and open #166/#169 work remain protected. M1 and #165 originals were unchanged. Historical retention entries are superseded only for the exact removed paths in the [cleanup receipt](https://drive.google.com/file/d/1nldLqO9B2Ln4E-jCLfE3UseCqK2G7exX/view). [Report and restore details](docs/artifacts/m4-original-cleanup-20261005.md); [receipts and previous index](https://drive.google.com/drive/folders/1fI2S4LaPJqMTlxEfSgA5SBX_43G5ZJFF).

Future merged research originals may be removed under the owner's authorization once matching Drive uploads verify and dependency review passes. Open PR roots and dependencies remain protected; no synced file deletion, forced offloading or unattended cleanup is authorized by this record.

## PR169 M4 scoring originals removed — October 6, 2026

PR169 is **merged**. Its completed [scoring archive](https://drive.google.com/file/d/17X9Fpi1gNL0BVU24iN6xGBuoIMG8_Jpa/view) preserves all 54 exports, 40 held-out roots, input/reference copies, raw outputs, failures, plots and pinned source 6fd63e0. ZIP size 1,869,797,825 bytes; SHA256 `198301d2c14a8abf35a1567c241e96254294c10941ebca7efc96ae92c15170c7`. Current native upload acceptance, cloud name/size/parent and fresh local archive/member/source hashes verify. [Archive folder](https://drive.google.com/drive/folders/1j9i0_HYXfiDjJYmwqvIxdkicPowWcYhT).

Under the owner's cleanup authorization, 676 exact manifested M4 files and the separate local ZIP were removed: **4.84 GB reclaimed; 51.0 GB free** at cleanup. Open #166/#171, shared inputs, M1 originals and all synced archives remain untouched. Historical originals-retained claims are superseded for the exact removed paths in the [cleanup receipt](https://drive.google.com/file/d/1S5wkafKgADZvhsR3cOBDjYGy9njIhfvG/view). [Report and restore details](docs/artifacts/pr169-original-cleanup-20261006.md); [receipt folder and prior shared index](https://drive.google.com/drive/folders/1xeOUW53rNxh2_op2-CYjUEwSi6989cJZ).

### October 6: research models excluded from Git and forensic duplicates cleaned

The owner requested that unreleased model binaries live in Research-Cloud and be retrieved only when needed. `.gitignore` now covers local planning, serialized model formats and research archive bundles. AGENTS.md requires hash-verified retrieval into ignored working directories and explicit owner approval for exact-path release model exceptions. Source, reports and retrieval manifests remain available in the repository.

The M1 forensic copies `planning/forensics/scratch/c4k.pt` and `c16k.pt` were created locally on September 20, 2026, after merged [PR #89](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/89). Neither path has commits in the checked branch/tag/remote/T3-ref history. T3 checkpoint staging repeatedly read the unignored files, hit its 30-second VCS timeout and left partial packs. Equivalent staging with local exclusions now completes in 1.4 seconds.

| Former local copy | Canonical Drive archive | Member below archive root | Bytes | Model SHA256 |
| --- | --- | --- | ---: | --- |
| `planning/forensics/scratch/c4k.pt` | [results--day-current-4k-2026091902-20261004.tar.gz](https://drive.google.com/file/d/1s-D-48RWoLx1RfO6ES38QRCyfDfU2Ues/view) | `results/day-current-4k-2026091902/scenario-0-seed-2026091902/pinned/1024/training-1024.pt` | 688,892,004 | `634af5aeb746c6d945f23a19c99af83113a0c2973a4af298abe4715c62b4cc87` |
| `planning/forensics/scratch/c16k.pt` | [results--day-current-16k-2026091902-20261004.tar.gz](https://drive.google.com/file/d/1d9ynZM5Ssx-hcHQM9VPRQye9GoT6V-1R/view) | `results/day-current-16k-2026091902/scenario-0-seed-2026091902/pinned/1024/training-1024.pt` | 783,479,055 | `96a96cc9ab9a7769ad676616c44cf0b9fde99a493b71247a52cb2ec9d57eba1f` |

Both canonical archives and the selected members were freshly rehashed, their embedded manifest entries matched, native Drive reported uploaded/no uploading/no conflicts, and cloud ID/name/size/parent checks passed. PR #89 was rechecked as merged. No tracked references were found across 46 registered worktrees, no selected model was open, and the only local filename references were historical forensic output JSON. Two local duplicates (1,472,371,059 bytes) were removed; the accepted archives and historical analysis files remain available.

Removed 82 additional Git-reported garbage packs (33,710,801,880 bytes), each older than two minutes, unchanged and without open handles. Full Git integrity and reachable-object checks passed before and after cleanup. No valid packs, refs, primary index, active PR roots or synced payloads were deleted. Temporary pack count is zero; M1 measured about 51 GB free after both cleanups. Matching local model exclusions protect existing project checkouts on both Macs while the repository rules land; other repositories retain their prior settings.

[Model cleanup receipt and original-path restoration commands](https://drive.google.com/file/d/1XgRadPHdyCnp17SUg-9t7zDIZa5P-TjB/view), [temporary-pack cleanup receipt](https://drive.google.com/file/d/11pRy40cfqt38Q781JyLO1rAsFoc_yHaa/view). [Retrieval commands and archive hashes](docs/artifacts/research-model-storage-20261006.md) show how to fetch the models into ignored `results/retrieved/pr89/` and verify them. The shared index retains the same Drive ID. This does not schedule cleanup or offload synced files.

## PR207 HU100 1B: verified science and local archive; owner upload handoff — October 9

Final scientific evidence, frozen source **bd0e7a417064f736091dc2b667954b50becb4b69**, fresh seed 2026100601, isolated M4 root ~/Local/hu100-1b-growth-20261008, feature/hu100-1b-growth. [PR207](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/207), [report](docs/reports/native-hu100-growth-1b.md), [audited model index](docs/reports/native-hu100-growth-1b-artifacts/model-index.json).

Training reached 1,000,002,065 nodes /41,010,014 entries; all five checkpoint/current/average sets audit. Fixed 143,360 distinct final hands fully replay/reproduce. Loose gain +214.39 [122.28,306.51] improves; tight +37.05 [−15.00,89.10] inconclusive, 97.5% each. Separate pot translation gain +62.45 [17.15,107.76], 95%. No model default/release change.

Existing Research-Cloud [PR-207-hu100-1b folder](https://drive.google.com/drive/folders/1qhlOHmphBGSFfiM82S7T4B_KhdabyRUS), parent **188bEt6i0RHqegCCdvpf3wPzUiRw78N2s**. New local ZIP **hu100-1b-campaign-M4-retry-20261009.zip**, **20,517,119,304 bytes**, whole SHA256 **ba3e82d8fa79be32d445c54eb240069c4a717cb75af9713f3eaf7ac86364fddf**. Embedded **ARCHIVE-MANIFEST.json**, SHA256 **609d4899a363b384aa58b0daaef2ff85f2bcae7b135c2a4e3604813fc4182d58**. All **948 member files** read back and match size/SHA256, including the 15 required model members below. [Local verification receipt](docs/reports/native-hu100-growth-1b-artifacts/archive-receipt.json). Archive-only packing source **211cfdc590d77da1f8f4bf4440d38a858dafa26b**; scientific source remains unchanged.

**Upload started; cloud acceptance is pending and delegated to the owner.** At 05:31:26 UTC, native provider reports isUploading=1 /isUploaded=0, matching ZIP name/size; supported Foundation NSFileVersion query reports zero unresolved versions, with no reported native upload error. **Actual cloud archive ID is not yet registered/claimed; independent cloud ID/name/size/parent acceptance and remote byte verification are not claimed.** [Dated native handoff](docs/reports/native-hu100-growth-1b-artifacts/native-upload-status.json). The owner explicitly instructed: “You just have to start the drive upload, don’t wait for it to finish I will delete the originals as soon as it’s uploaded not before making sure the hashes match”. All originals remain; the agent does not delete them or wait for upload. The accepted cloud restoration pointer must be recorded after the owner's upload/hash verification; current commands use the fully verified local M4 ZIP, or the same archive downloaded after acceptance.

Retained failures: duplicate historical-root setup refusal before pilot hands; initial excessive storage forecast that block-scaled fixed snapshots; locked-keychain/SSH push provenance; **original archive +829.38 MiB swap-growth guard breach** and subsequent cleanup PermissionError. Original failure latch/baseline and logs are in the new ZIP. The **3,354,661,317-byte original partial** remains untouched at ~/Local/Research-Cloud/PR-207-hu100-1b/hu100-1b-campaign-M4-20261008.zip, SHA256 **92fba1a9ab9ab720fc667850d4570a2f427f2c602dc5e2c0deac78a5ed589004**; external partial provenance is embedded in the new manifest. It has no accepted final manifest/upload and must not be used for restoration. Owner-authorized pack retry capped total swap at **3,000,000,000 bytes**, preserved the original baseline and all other guards, and passed in120.42s. A later read-only upload waiter was stopped before acceptance after review found an unsupported conflict-field inference; supported Foundation query and one-shot pending handoff repaired it. [Original stop](docs/reports/native-hu100-growth-1b-artifacts/archive-stop-readback.json), [archive-only resources](docs/reports/native-hu100-growth-1b-artifacts/archive-resources.json).

The new ZIP retains gates, timing-only pilot, every main save/current/average, raw final/reproduction hands/decisions, runtime/source/environment/build/tests, frozen schedules, scientific resource streams and earlier failure logs. Current archive/upload/evidence-review lifecycle receipts are compact Git records; there is no extra metadata seal. All originals, shared Git, open-PR dependencies and synced partials stay intact; no cleanup or forced offload. Restoration depends on the archived native binary, scientific source and environment requirements; it does not restart the campaign.

| Actual nodes | Kind | Local ZIP member | Bytes | SHA256 |
| --- | --- | --- | --- | --- |
| 39438279 | checkpoint | research/gate/checkpoint.gz | 283895910 | 792a675ce6d45d4de8d1b7f3fc6d976548610810f11da8f336c3926f37f8d416 |
| 39438279 | current | research/gate/current.gz | 188020407 | 606e8c2caa7ebffe4b7fe7d2e11410300e8b53eb61c58fab3d89f546ab42262f |
| 39438279 | average | research/gate/average.gz | 193277097 | ba62d13536120a9d549f2f3ff84bcb2a96fbd8143ac2fc8477addab368dee0c4 |
| 100001959 | checkpoint | research/training/100000000/checkpoint.gz | 516364002 | 2b3a09871183247523dd5413c8b39253e9742ac001d39476cd67916e48162bae |
| 100001959 | current | research/training/100000000/current.gz | 329495095 | ec6d6af81b802f6a6eb9ca6d9baa00655e9f19ade0d9589cecd9481cf5589cd7 |
| 100001959 | average | research/training/100000000/average.gz | 347314759 | 9a0ea8aaa71d3af9d7f1a63f806bbe1ca4e1b36efdbca9f28e8b79677a488303 |
| 250000540 | checkpoint | research/training/250000000/checkpoint.gz | 877459108 | be9f13a29d6a89445e48661ae0f30ab875f46e63c035578eb22b1cb92ac28595 |
| 250000540 | current | research/training/250000000/current.gz | 538130483 | 229c71dcf05d0eeb23da8daad0358b16996e08392a2a4c3ffbc32b58e13a1507 |
| 250000540 | average | research/training/250000000/average.gz | 584032704 | 77d9fb66513a83f427ab9b2d1c60fc20d22e533f394aa76f4118f534a801420a |
| 500000323 | checkpoint | research/training/500000000/checkpoint.gz | 1266489098 | 35f4b46e6c490573b2cf3ebe4953c269a7793845f425dd53e296fc64be439788 |
| 500000323 | current | research/training/500000000/current.gz | 753589994 | 24ce60451708a7b0ace7bfad7873f2f17b0b5a27af8bade73d0f175163441edb |
| 500000323 | average | research/training/500000000/average.gz | 836277172 | f2accc2af458850d394cc3c3e18cbcb42d8959a7fb050cadc94297a1159af3ca |
| 1000002065 | checkpoint | research/training/1000000000/checkpoint.gz | 1789504352 | cca0b54a609f47c60b29e9fe5a920475a91ec641df2ff0e3ea48fdac615147ec |
| 1000002065 | current | research/training/1000000000/current.gz | 1033507823 | 979c18a46d7cfcbfbdaa316e9804ba0547cffe53b3fda11012312d5529699c21 |
| 1000002065 | average | research/training/1000000000/average.gz | 1173264021 | 47d493c2ca0a750ffec8ba5490bd8fdec0a582e0cf2fe3e4309868f6ae620fa9 |

Restore into a new ignored path. This default selects the terminal average; set PR207_NODES and PR207_KINDS to any listed nodes/kinds (comma separated), or all of them if space permits. Read the existing verified native ZIP without creating an extra ZIP copy. After owner cloud acceptance, the same checks work on a fresh downloaded ZIP by changing PR207_ARCHIVE. Never overwrite an active model.

~~~sh
pr207_restore="results/restored-pr207-$(date +%Y%m%d-%H%M%S)"
mkdir "$pr207_restore"
# Change nodes/kinds to select any rows above; the script checks available space.
PR207_RESTORE="$pr207_restore" PR207_NODES="1000002065" PR207_KINDS="average" \
PR207_ARCHIVE="$HOME/Local/Research-Cloud/PR-207-hu100-1b/hu100-1b-campaign-M4-retry-20261009.zip" \
.venv/bin/python - <<'PY'
import hashlib, json, os, shutil
from pathlib import Path
from zipfile import ZipFile
root = Path(os.environ["PR207_RESTORE"])
archive = Path(os.environ["PR207_ARCHIVE"])
nodes = {int(n) for n in os.environ["PR207_NODES"].split(",")}
kinds = set(os.environ["PR207_KINDS"].split(","))
index = json.loads(Path("docs/reports/native-hu100-growth-1b-artifacts/model-index.json").read_text())
assert kinds <= {"checkpoint", "current", "average"} and kinds
assert nodes <= {m["spec"]["actual_nodes"] for m in index["models"]} and nodes
selected = []
for model in index["models"]:
    if model["spec"]["actual_nodes"] not in nodes:
        continue
    source_dir = Path(model["spec"]["path"]).parent
    for kind in sorted(kinds):
        expected = model["audit"]["files"][str(source_dir / (kind + ".gz"))]
        selected.append((model["spec"]["actual_nodes"], kind, model["archive_members"][kind], expected))
assert shutil.disk_usage(root).free > sum(e["bytes"] for _, _, _, e in selected) + int(15.5 * 1024**3)
def sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(8 * 1024**2):
            digest.update(chunk)
    return digest.hexdigest()
assert archive.stat().st_size == 20517119304
assert sha(archive) == "ba3e82d8fa79be32d445c54eb240069c4a717cb75af9713f3eaf7ac86364fddf"
with ZipFile(archive) as z:
    encoded = z.read("ARCHIVE-MANIFEST.json")
    assert hashlib.sha256(encoded).hexdigest() == "609d4899a363b384aa58b0daaef2ff85f2bcae7b135c2a4e3604813fc4182d58"
    members = {m["path"]: m for m in json.loads(encoded)["members"]}
    for n, kind, member, expected in selected:
        assert members[member]["bytes"] == expected["bytes"]
        assert members[member]["sha256"] == expected["sha256"]
        target = root / str(n) / (kind + ".gz")
        target.parent.mkdir(parents=True, exist_ok=True)
        with z.open(member) as src, target.open("xb") as dst:
            while chunk := src.read(8 * 1024**2):
                dst.write(chunk)
        assert target.stat().st_size == expected["bytes"]
        assert sha(target) == expected["sha256"]
print("Verified the local/downloaded ZIP and each selected model member")
PY
~~~

## PR216 HU200 M1 feasibility — October 9, 2026

Final bounded scientific run, source **02e4ddebf37674d2fa32cb494d440347fd5b59a9**, fresh HU200 seed **2026100905**, isolated M1 root `/Users/dberweger/Local/deepcfr-hu200-slumbot/results/hu200-pilot-20261009`, branch `feature/hu200-slumbot-preparation`, base `6e18043317817080fd38f400c5366fbf18fc6b53`. [PR216](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/216): the owner subsequently authorized merge after review/CI and will finish cleanup; this user explicitly authorized archival of its own open evidence. Live status was checked before qualification copies, archive creation and report receipt copies. [Report](docs/reports/hu200-feasibility.md), [model/dependency index](docs/reports/hu200-feasibility-artifacts/model-index.json), [resources](docs/reports/hu200-feasibility-artifacts/resources.json).

Fresh 200BB training retains **20,002,716** and **100,000,034** actual-node endpoints, plus the 1,001,231-node admission measurement. All nine checkpoint/current/average files fully audit; 320 fixed offline scripted hands replay/reproduce. Local computation including source snapshot, training/save/export/audit/smoke/archive/readback/closeout ends in **1,433.43s /23.89min** under the single 60-minute clock. No resource breach, stop, failed pilot operation or retry. Review rounds 1/2's source defects and their corrections are retained; round 3 cleared exact source before training. These are single-seed feasibility records, not strength or Slumbot qualification. M4 untouched; no release/live/paid/1B/10B campaign.

Actual Research-Cloud [PR-216-HU200-Slumbot-feasibility folder](https://drive.google.com/drive/folders/1kYRrnIdXkx3hm_2YcUZENTxh65KPTquh), parent **188bEt6i0RHqegCCdvpf3wPzUiRw78N2s**. Archive [HU200-M1-feasibility-20261009.zip](https://drive.google.com/file/d/1_DurWi5ox9jcVYsJw2fYGAhdqB-JUapR/view), ID **1_DurWi5ox9jcVYsJw2fYGAhdqB-JUapR**, **2,414,034,193 bytes**, whole SHA256 **643e064ec7effd35b86251dd345d9292017d38c537f8bd90a5ca12c95df23574**. Embedded **ARCHIVE-MANIFEST.json**, SHA256 **33377337a080b66a4ecd4e276082782c855169f2f10cb38f0088772d655a1c60**. All **447 member files** passed local size/SHA256 readback. [Local archive receipt](docs/reports/hu200-feasibility-artifacts/archive-receipt.json). The ZIP includes raw stage logs/resources, smoke actions/seeds, qualification/parity/review fixtures, source snapshot and runtime. Post-archive operation/closeout/upload/final-review lifecycle receipts remain compact Git records; no second evidence ZIP was produced.

Native Drive reports **uploaded /not uploading /not paused**, stable name/size/mtime, no reported upload error and **zero unresolved conflicts** through the supported Foundation query. Independent Drive metadata confirms archive ID **1_DurWi5ox9jcVYsJw2fYGAhdqB-JUapR**, exact name/2,414,034,193-byte size and parent folder. [Upload acceptance](docs/reports/hu200-feasibility-artifacts/archive-upload-acceptance.json). **No remote archive bytes were downloaded or verified**; complete member/whole hashes are local verification. The owner requested upload-only handoff and will finish cleanup; the one-shot handoff check was already uploaded. No upload waiter, cleanup or monitoring remains. The post-pilot reviewer’s terminated 3.82GiB single-line header-read attempt is preserved separately in [review round4](docs/reports/hu200-feasibility-artifacts/evidence-review-4.json); excluded from validation and not a pilot guard breach.

All local originals and synced archive remain. No deletion, forced offload, M4 use or cleanup of another PR occurred. The recorded native runtime has SHA256 **c72e900bc6e47e1c2ae78f7b16d87afbd2e9397adb946a86149e6ab4160a6878**; restore its `runtime/hu20-trainer` member and selected `source.tar` snapshot using the exact member hashes in the model index. Full repository source is the pinned Git revision. Later CLI help/report integration does not relabel the execution source or archived binary. Supported reproduction environment is Python 3.11.15 with pinned pokers 0.2.0 and the archived requirement files. Do not restart training through a retrieval command.

| Actual nodes | Kind | Archive member | Bytes | SHA256 |
|---|---|---|---:|---|
| 1001231 | average | `HU200-1000000.gz.average.gz` | 11,544,752 | `b84c061258a3e7df692a8a258c832decc7b3f8992ff7f52a07f27eb872a29208` |
| 1001231 | checkpoint | `HU200-1000000.gz` | 16,171,067 | `c413072a81c28f1968a90cf03eba9b7ba65a586f34ec0af43351ff988fec0fb9` |
| 1001231 | current | `HU200-1000000.gz.current.gz` | 12,281,122 | `70be313e84ce6cf9060e12b0f9c22062afb3e245eb6cb1553f5d1d3f5b04c59d` |
| 20002716 | average | `HU200-20000000.gz.average.gz` | 155,600,064 | `0498592f16510aad41df562666a07b2728b360ba2f6f664c0b69278b4faab270` |
| 20002716 | checkpoint | `HU200-20000000.gz` | 227,595,997 | `d4ff4375eba70f48f67252452de76c9300d211e208ba78f03a9dac0e43b90217` |
| 20002716 | current | `HU200-20000000.gz.current.gz` | 158,531,649 | `92c41810afc8fe53c121def320114fc575e9b149ecc0d0e99eaf70635d8b0ba7` |
| 100000034 | average | `HU200-100000000.gz.average.gz` | 510,277,592 | `1e9613547ad6721f2559e419caf296a781a914a4e92ecd4ef35f4b483c66060b` |
| 100000034 | checkpoint | `HU200-100000000.gz` | 762,445,567 | `dd530f3cbdccaa3655f32433b98bfec92354e78743bfbc05df05a29bf91fd641` |
| 100000034 | current | `HU200-100000000.gz.current.gz` | 503,817,680 | `9229d04e0e9d4d4eedc6f3d507804e2ea7013119d26b7acbafaa506dcd7cea88` |

Restore selected model members into a fresh ignored directory. Download the linked archive into a fresh ignored path and set `PR216_ARCHIVE` accordingly, or read the existing verified Research-Cloud ZIP without creating another local ZIP. Select any target `1000000`, `20000000` or `100000000`, and comma-separated kinds `checkpoint,current,average`. This default restores only the terminal average. The command verifies the whole local/downloaded archive, embedded manifest and each selected member; it makes no remote byte claim until a remote download actually occurs.

~~~sh
pr216_restore="results/restored-pr216-$(date +%Y%m%d-%H%M%S)"
mkdir "$pr216_restore"
PR216_RESTORE="$pr216_restore" PR216_TARGET="100000000" PR216_KINDS="average" \
PR216_ARCHIVE="$HOME/Local/Research-Cloud/PR-216-HU200-Slumbot-feasibility/HU200-M1-feasibility-20261009.zip" \
python - <<'PY'
import hashlib, json, os, shutil
from pathlib import Path
from zipfile import ZipFile
root = Path(os.environ['PR216_RESTORE'])
archive = Path(os.environ['PR216_ARCHIVE'])
index = json.loads(Path('docs/reports/hu200-feasibility-artifacts/model-index.json').read_text())
model = next(m for m in index['models'] if m['target'] == int(os.environ['PR216_TARGET']))
kinds = set(os.environ['PR216_KINDS'].split(','))
assert kinds and kinds <= {'checkpoint','current','average'}
selected = [model['files'][k] for k in sorted(kinds)]
assert shutil.disk_usage(root).free > sum(m['bytes'] for m in selected) + int(15.5*1024**3)
def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as f:
        while chunk := f.read(8*1024**2): digest.update(chunk)
    return digest.hexdigest()
assert archive.stat().st_size == index['archive']['bytes']
assert sha(archive) == index['archive']['sha256']
with ZipFile(archive) as z:
    encoded = z.read(index['archive']['manifest_path'])
    assert hashlib.sha256(encoded).hexdigest() == index['archive']['manifest_sha256']
    members = {m['path']:m for m in json.loads(encoded)['members']}
    for m in selected:
        expected = members[m['path']]
        assert (m['bytes'],m['sha256']) == (expected['bytes'],expected['sha256'])
        target = root/Path(m['path']).name
        with z.open(m['path']) as source, target.open('xb') as output:
            while chunk := source.read(8*1024**2): output.write(chunk)
        assert target.stat().st_size == m['bytes'] and sha(target) == m['sha256']
print('Verified archive, manifest and selected HU200 model members')
PY
~~~

## PR217 HU200 paired playing diagnosis — October 9, 2026

Final fresh comparison, **owner-authorized merge of [PR217](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/217)**, branch `feature/hu200-playing-diagnosis`, base `4c4e04c`, scientific source **57d9705de423e70370ba59243d9f398b62104207**. M1 root `/Users/dberweger/Local/hu200-playing-diagnosis-20261009/results/run-01`; single locked worker, final root **2026100906**, excluded timing root **2026100907**. [Protocol](docs/hu200-playing-diagnosis.md), [report](docs/reports/hu200-playing-diagnosis.md), [frozen plan/input identities](docs/reports/hu200-playing-diagnosis-artifacts/frozen-plan.json). #216's live status was confirmed **MERGED** before immutable input reads; own PR was **OPEN** before the explicitly owner-authorized archive creation. No other open root, shared Git, model or M4 dependency was copied/moved/cleaned.

**2,048 fixed paired blocks/opponent /40,960 hands /155,954 actions /71,482 candidate decisions** complete; all actions/events/settlements replay and both policies' actions reproduce. Independent native full-sample actor/legal/menu/key/settlement parity has zero mismatches. Five Bonferroni primary gains: loose **+278.58 [77.12,480.03] BB/100** improves, others inconclusive. Terminal still loses to loose/pot; unsupported pot histories and sparse covered late streets remain distinct diagnostic priorities, without causal loss attribution. Source/final review is primary-agent review, not independent reviewer approval. No new training, recipe change, live service, release, retry or evaluation failure; all valid calibration/final raw evidence retained. Science includes hash/header/snapshot/calibration/evaluation/replay/primary report/local ZIP/readback/closeout in **361.63s /6.03min** under 60 minutes, no guard breach. Compact post-closeout tabulation and independent recount are administrative report work (2.08s /3.96s), with no new hands/inference. [Resources/costs](docs/reports/hu200-playing-diagnosis-artifacts/resources.json), [review](docs/reports/hu200-playing-diagnosis-artifacts/final-review.json).

Archive at `/Users/dberweger/Local/Research-Cloud/PR-217-HU200-playing-diagnosis/HU200-playing-diagnosis-M1-20261009.zip`, **31,933,966 bytes**, SHA256 **d109861dda08a410c7bc356709c15f836cd3c8a4d7d55bb64153e3959ea7b8ce**. Embedded `ARCHIVE-MANIFEST.json` SHA256 **238709f951943ebc08d2888e671ad7c2a2cd405ccc02f4f8d0b0611014bfa800**; all **63 member files** locally read back for exact size/SHA256. [Local receipt](docs/reports/hu200-playing-diagnosis-artifacts/archive-receipt.json). Archive contains `source.tar`, `timing-plan.json`, `frozen-plan.json`, `timing/<target>/` and `final/<target>/hands.jsonl.gz`, `native-fixtures.jsonl`, `costs.json`, primary/coverage/representative outputs, pre-archive operation resources/logs/receipts, parent/current-PR statuses and science closeout. No failed run was replaced or omitted. Mutable archive-operation samples/logs and its final receipt/closeout are separate compact Git lifecycle records; later compact tables/recount and deduplicated representative index are reproducible from the archived raw inputs with the committed report helper.

One-time Drive metadata discovers actual folder [PR-217-HU200-playing-diagnosis](https://drive.google.com/drive/folders/1yBymLKissQIjA3QVSmvyW4nzafO_Slqo), ID **1yBymLKissQIjA3QVSmvyW4nzafO_Slqo**, parent Research-Cloud **188bEt6i0RHqegCCdvpf3wPzUiRw78N2s**, and [ZIP metadata](https://drive.google.com/file/d/1SZJo6T59vTB3GdZaQEP8zS7sQwLWTJor/view?usp=drivesdk), ID **1SZJo6T59vTB3GdZaQEP8zS7sQwLWTJor**, matching name/listed size. **Upload-pending owner/later-agent handoff:** no native uploaded/no-pending/no-conflict status read and no cloud acceptance claimed; no remote ZIP bytes downloaded or verified. Local ZIP readback is local integrity only. The owner's updated instruction overrides old upload-wait requirements: no waiting, original deletion, synced-folder deletion or forced offloading. All originals remain. [Handoff](docs/reports/hu200-playing-diagnosis-artifacts/drive-handoff.json).

Inputs reuse [PR216's indexed archive/model/runtime restoration](#pr216-hu200-m1-feasibility--october-9-2026), Drive archive **1_DurWi5ox9jcVYsJw2fYGAhdqB-JUapR** and its full member manifest. No duplicate model or runtime copy enters this ZIP or Git.

| Input | Existing direct-read local path below `deepcfr-hu200-slumbot/` | PR216 archive member | Bytes | SHA256 |
|---|---|---|---:|---|
| 20M average, actual 20,002,716 | `results/hu200-pilot-20261009/HU200-20000000.gz.average.gz` | `HU200-20000000.gz.average.gz` | 155,600,064 | `0498592f16510aad41df562666a07b2728b360ba2f6f664c0b69278b4faab270` |
| 100M average, actual 100,000,034 | `results/hu200-pilot-20261009/HU200-100000000.gz.average.gz` | `HU200-100000000.gz.average.gz` | 510,277,592 | `1e9613547ad6721f2559e419caf296a781a914a4e92ecd4ef35f4b483c66060b` |
| Native replay runtime | `native/hu20-trainer/target/release/hu20-trainer` | `runtime/hu20-trainer` | 1,351,680 | `c72e900bc6e47e1c2ae78f7b16d87afbd2e9397adb946a86149e6ab4160a6878` |

Use PR216's restoration command with `PR216_TARGET=20000000` then `100000000`, each `PR216_KINDS=average`, in separate fresh ignored destinations. It verifies archive, manifest and selected members. Restore the native runtime from that manifest only when needed; accepted full training audits are not repeated here. The input verification receipt/headers are in the frozen plan and original worker costs; supported environment is Python **3.11.15**, pinned pokers **0.2.0**, NumPy/SciPy and original requirements.

Restore this evidence ZIP without creating a redundant ZIP copy when the indexed local Research-Cloud file is present:

```sh
PR217_ARCHIVE="$HOME/Local/Research-Cloud/PR-217-HU200-playing-diagnosis/HU200-playing-diagnosis-M1-20261009.zip" \
PR217_RESTORE="results/restored-pr217-$(date +%Y%m%d-%H%M%S)" \
python - <<'PY'
import hashlib, json, os, shutil
from pathlib import Path
from zipfile import ZipFile
archive=Path(os.environ['PR217_ARCHIVE']); destination=Path(os.environ['PR217_RESTORE'])
destination.parent.mkdir(parents=True,exist_ok=True)
def hash_file(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        while chunk:=f.read(1024**2): h.update(chunk)
    return h.hexdigest()
assert archive.stat().st_size == 31933966
assert hash_file(archive) == 'd109861dda08a410c7bc356709c15f836cd3c8a4d7d55bb64153e3959ea7b8ce'
with ZipFile(archive) as z:
    raw=z.read('ARCHIVE-MANIFEST.json')
    assert hashlib.sha256(raw).hexdigest() == '238709f951943ebc08d2888e671ad7c2a2cd405ccc02f4f8d0b0611014bfa800'
    members=json.loads(raw)['members']
    assert shutil.disk_usage(destination.parent).free > sum(m['bytes'] for m in members)+int(15.5*1024**3)
    destination.mkdir(parents=True,exist_ok=False)
    for m in members:
        path=destination/m['path']; assert path.resolve().is_relative_to(destination.resolve())
        path.parent.mkdir(parents=True,exist_ok=True)
        with z.open(m['path']) as source, path.open('xb') as target: shutil.copyfileobj(source,target)
        assert path.stat().st_size==m['bytes'] and hash_file(path)==m['sha256']
    (destination/'ARCHIVE-MANIFEST.json').write_bytes(raw)
print(destination)
PY
```

To regenerate compact exploratory tables after restoring, use the committed `python -m scripts.report_hu200_diagnosis --root RESTORED --out NEW_IGNORED_OUTPUT`; it performs an independent full raw-record/count/paired-gain recount before tabulation. The archived frozen scientific source runs `scripts.evaluate_hu200_diagnosis` workers/report and the pinned native parity command. Relocated input paths require a recorded relocated plan/new plan digest; model bytes, roots, schedule and behavioral settings must remain exact. Fresh reruns require separately admitted budgets, not this one-use controller. Review, PR administration and later upload acceptance do not modify this sealed scientific run or authorize cleanup.

## PR218 HU200 action translation calibration stop — October 9, 2026

**Partial, terminal scientific attempt; no final comparison.** [PR218](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/218), branch `feature/hu200-action-translation`, base current main `a3358fc`, scientific source **734b4f1093c963d15a81d12b3e5de209f95ba613**. M1 worktree `/Users/dberweger/Local/hu200-action-translation-20261009`, run root `results/run-01`. #216/#217 live statuses were **MERGED** before input use; PR218 **OPEN** before explicitly owner-authorized own-evidence archival. Independent source reviews clear explicit HU200 support and unchanged HU100 translation. [Protocol](docs/hu200-action-translation.md), [report](docs/reports/hu200-action-translation.md), [authoritative final partial receipt](docs/reports/hu200-action-translation-artifacts/final-partial-summary.json).

Fresh normal-pressure/AC admission passed at 15:44:44 UTC with 24.827GiB disk and 4.214GiB available RAM. The owner retained **15.5GiB** disk floor. Calibration pressure changed `1→2` at 123.48s, sampled family peak **1,629,061,120 bytes**, zero swap growth; guard killed its worker and latched science off. **439 recoverable timing-only records**: off 320/on 119 (on gzip footer interrupted), actions 1195/592, candidate decisions 557/286, native fixtures 320/118. No calibration payoffs inspected, no costs receipt, sample freeze, native parity, final hand, gain/uncertainty or performance/adoption claim. Original archive admission also refused pressure before any ZIP started. Normal-pressure archive-only continuation retained original swap/disk/time baseline and terminal science latch; no science restart or hand regeneration. Local closeout **339.77s /5.66min**, within original 60min. No training/live match/release, M4 use, other-agent root change, cleanup or deletion. Retain translation experimental; future owner-directed repeat needs idle memory headroom and fresh admission. [Failure/resources/costs](docs/reports/hu200-action-translation-artifacts/resources.json).

**ZIP:** `/Users/dberweger/Local/Research-Cloud/PR-218-HU200-action-translation/HU200-action-translation-M1-20261009.zip`, **1,728,155 bytes**, SHA256 **93469e766ff8227fc601aa2e618ed4323134df24718999f2b5391ab994628987**. Embedded `ARCHIVE-MANIFEST.json`, SHA256 **d8991862c8d72466b6168dc4a3f590044c48bc6730356946db58b550f7e5d1d6**; all **27 member files** locally size/SHA256 verified, including exact interrupted bytes. Manifest records original path/bytes/mtime/SHA256. [Local receipt](docs/reports/hu200-action-translation-artifacts/archive-receipt.json).

Actual folder [PR-218-HU200-action-translation](https://drive.google.com/drive/folders/1LrrpXK2BWB52WNOUYICBg6ctOuc3K3sb), ID **1LrrpXK2BWB52WNOUYICBg6ctOuc3K3sb**, parent Research-Cloud **188bEt6i0RHqegCCdvpf3wPzUiRw78N2s**. One-time folder listing discovers [ZIP metadata](https://drive.google.com/file/d/1tcn_MOh7Kxb85K66kU_v2vFnRP5vagUN/view?usp=drivesdk), ID **1tcn_MOh7Kxb85K66kU_v2vFnRP5vagUN**, matching name/listed bytes. **Upload-pending owner/later-agent handoff**: metadata is not native upload acceptance or remote-byte verification. No native uploaded/no-pending/no-conflict status read, upload waiter, cloud acceptance claim, remote ZIP download, original deletion or forced offload. Originals and sealed bytes retained. [Handoff](docs/reports/hu200-action-translation-artifacts/drive-handoff.json).

Archive members: `source.tar` (reviewed source/protocol/dependencies/source reviews), `timing-plan.json` (input hashes/headers/restoration), `timing/off/` and `timing/on/hands.jsonl.gz`, `native-fixtures.jsonl`, completed off hashes, pre-archive operation resource/log/intent/receipt files, original failure/closeout, count-only partial summaries and archive-only continuation. Archived `partial-summary.json` incorrectly inferred no calibration records; archived `partial-summary-corrected.json` corrected counts but retained the inaccurate “during loading” label and ambiguously named final-zero counts. **The Git final partial receipt/report supersede both**: loading completed, 439 complete calibration records and 0 final hands; interrupted worker duration 117.40s is not isolated loading or per-hand cost. These mistaken snapshots remain preserved, not silently overwritten. Archive-operation mutable logs/final receipt, local closeout completion, final correction/report/review and Drive handoff are compact Git lifecycle receipts after sealing. No incomplete calibration is substituted for the predeclared final sample.

**Inputs:** reuse [PR216's indexed archive/model/runtime restoration](#pr216-hu200-m1-feasibility--october-9-2026), Drive archive **1_DurWi5ox9jcVYsJw2fYGAhdqB-JUapR**. No duplicate model/runtime enters this ZIP or Git. Terminal average member **`HU200-100000000.gz.average.gz`**, **510,277,592 bytes**, SHA256 **1e9613547ad6721f2559e419caf296a781a914a4e92ecd4ef35f4b483c66060b**; direct local path `/Users/dberweger/Local/deepcfr-hu200-slumbot/results/hu200-pilot-20261009/HU200-100000000.gz.average.gz`. Runtime member **`runtime/hu20-trainer`**, **1,351,680 bytes**, SHA256 **c72e900bc6e47e1c2ae78f7b16d87afbd2e9397adb946a86149e6ab4160a6878**, direct path `/Users/dberweger/Local/deepcfr-hu200-slumbot/native/hu20-trainer/target/release/hu20-trainer`. Use PR216's exact restoration command with `PR216_TARGET=100000000` and `PR216_KINDS=average` in a fresh ignored destination; it verifies archive/manifest/selected member. Existing full training audits are reused, not repeated. Current source/tests require Python 3.11 and pinned engine/NumPy/SciPy/monitoring dependencies.

Restore this exact partial evidence into a fresh ignored directory without duplicating its local ZIP:

```sh
PR218_ARCHIVE="$HOME/Local/Research-Cloud/PR-218-HU200-action-translation/HU200-action-translation-M1-20261009.zip" \
PR218_RESTORE="results/restored-pr218-$(date +%Y%m%d-%H%M%S)" \
python - <<'PY'
import hashlib,json,os
from pathlib import Path
from zipfile import ZipFile
archive=Path(os.environ['PR218_ARCHIVE']);dest=Path(os.environ['PR218_RESTORE'])
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        while b:=f.read(1024**2):h.update(b)
    return h.hexdigest()
assert archive.stat().st_size==1728155
assert sha(archive)=='93469e766ff8227fc601aa2e618ed4323134df24718999f2b5391ab994628987'
dest.mkdir(parents=True,exist_ok=False)
with ZipFile(archive) as z:
    raw=z.read('ARCHIVE-MANIFEST.json')
    assert hashlib.sha256(raw).hexdigest()=='d8991862c8d72466b6168dc4a3f590044c48bc6730356946db58b550f7e5d1d6'
    for m in json.loads(raw)['members']:
        member=Path(m['path']);assert not member.is_absolute() and '..' not in member.parts
        z.extract(m['path'],dest);path=dest/member
        assert path.stat().st_size==m['bytes'] and sha(path)==m['sha256']
    (dest/'ARCHIVE-MANIFEST.json').write_bytes(raw)
print(dest)
PY
```

The original on gzip intentionally fails its final-footer integrity check. For forensic count/hash readback only, stream `gzip.open(...,'rt')`, parse complete JSON lines until the documented EOFError, and validate each row's canonical SHA256; keep original bytes. There is no frozen final plan or complete worker cost receipt. Restoration does not authorize another experiment, missing-coordinate completion, reuse as final data or removal. Independent final review and required checks accompanied the initial unmerged handoff. The owner subsequently requested merge after all five checks passed on reviewed head `14de46b215e2f34b2beb320902d679868999f415`; PR218 merged as `31cf2490144581992d0d334d5132daeebfa7918d` at 18:29:15 UTC on October 9, 2026. That authorization supersedes the earlier unmerged instruction. The original playing-comparison goal remains incomplete, translation stays experimental/off by default, and upload acceptance/dependency review/cleanup remains a pending owner/later-agent handoff. No archive bytes, originals or inputs changed for merge.

## PR232 fresh all-40 M4 frozen K50 scoring

The owner requests [PR232](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/232), a separate fresh attempt in branch
`feature/hu20-equity-bench-scoring-m4`, isolated M4 workdir
`/Users/dberweger/Local/hu20-equity-bench-scoring-m4`, fresh main
`5875ecd36bf0b35abeeb718dba2e7b7f4b6765c4`.
[Protocol](docs/hu20-equity-bench-scoring-m4.md),
[final report](docs/reports/hu20-equity-bench-scoring-m4.md).
PR226 explicitly released M4 at 01:09 Madrid October11; own clear admission,
exact restoration and the once-only timing pilot preceded all-40 scoring.
Executed source **d39ece2b00933dd7584daf9ff1ede82773f08241** preserves 23 reviewed
scientific hashes. All 40 roots were newly scored; the nine previously inspected
M1 outcomes are disclosed, so this is not outcome-blind or independent confirmation.
All previous stops and archives remain intact.

Inputs were restored after release into ignored non-synced
`results/equity-bench-scoring-m4-20261010/restored/` with
`python -m scripts.restore_hu20_equity_scoring --base results/equity-bench-scoring-m4-20261010`,
under the explicit M4 operation guard. This command verifies every whole
archive and selected member/alias size and SHA256. It writes exact source
member locators, hashes, restored paths and original modification times into
`BASE/restoration.json`. Input archives are not duplicated in new score bundles:

- #222 exports/adapters/references: Drive `1CloDY_sTImLcn4lffU5OHWQAdT7RLb37`,
  archive SHA256 `c1f305a85282330ef14deadb176a8c97a560f0976fb632e75e387da9e265a8f9`,
  manifest `ARCHIVE-MANIFEST.json` SHA256
  `feec3c2212e7edc7411f4eff1cf1e73745994d8525c749e6aa9b01544dd764a4`.
  Every required model/prepared input and hardlink alias is pinned by
  [the existing member index](docs/reports/hu20-equity-bench-artifacts/model-input-index.json);
  selected `research/references/` and metadata members are verified against the
  accepted manifest. Scoring requires the original corpus/fold hashes.
- #190 qualified lock evaluator: Drive `1LM6DGFHa56yNQHVyW2_xJVKlnWdqXNx6`,
  archive SHA256 `56db3a114aaa1e5273c4445c178a6e516bdcf7eacf0e9e4477dbc5786e360e49`,
  member `inputs/pr149/pooling-engineering-05-mac`, 1,340,544 bytes,
  SHA256 `fb32974d9d211fa66001d1efb330ec4af2d825005d24b287dc6cf3c37fa8812f`.
- #163 K50 tables: Drive `1Gl1JYWN0F7KFJbwoKtcA0zB_rUsWWZ6T`, archive
  `PR-163-equity-buckets/hu20-equity-buckets-20261005.tar.gz`, SHA256
  `03d4828f030082f213c8ce82e29fa0fa8fd97288bd8035ad0056de85bc0816ca`;
  members `hu20-equity-buckets-20261005/{flop,turn,river}-k50.bin`, respectively
  12,867,944 /139,600,524 /1,231,562,564 bytes. Full member hashes remain pinned
  in the existing member index and [key report](docs/reports/native-equity-bucket-keys.md).

**Final scoring: pass**, matched K50 − v1 **−0.2038 [−0.2836, −0.1274] BB** and negative 10M point **−0.1853 BB**. Scientific pilot/evaluation/report guards all complete clear; 40 fresh roots, zero reused. The full timing quote was posted before evaluation. A later M4 GitHub HTTP401 stopped the initial archival helper before ZIP creation; its worker-exit log/receipt/latch/helper remain preserved. Separate archival-only closeout used fresh live M1 PR metadata and completed clear; no science retry.

Archive: [hu20-equity-bench-scoring-M4-20261011.zip](https://drive.google.com/file/d/14uWTt_Cw09qT9EkTuxaEcwC6TOuDt7dL/view), Drive ID **14uWTt_Cw09qT9EkTuxaEcwC6TOuDt7dL**, **7,051,373 bytes**, SHA256 **f8995df62bf466afc2b025e545183bb1b37de68bdcfd5338ae8fd70eed4e3882**. Native path `~/Local/Research-Cloud/PR-232-hu20-equity-bench-scoring/hu20-equity-bench-scoring-M4-20261011.zip`; actual [folder](https://drive.google.com/drive/folders/10XNX5y9s7UK4H-WV8ukE8OZSPyprnhN9), ID **10XNX5y9s7UK4H-WV8ukE8OZSPyprnhN9**, parent Research-Cloud **188bEt6i0RHqegCCdvpf3wPzUiRw78N2s**. Embedded `ARCHIVE-MANIFEST.json`, SHA256 **7e0549bb9924756bd12852ea260143c2ae77c3bc8dbfa1c1bdec77d08e09d38e**; all **430 payload members** locally size/SHA256 read back, independently reviewed. [Archive receipt](docs/reports/hu20-equity-bench-scoring-m4-artifacts/final-archive-receipt.json).

[Acceptance](docs/reports/hu20-equity-bench-scoring-m4-artifacts/final-cloud-upload.json) records native uploaded1/uploading0/paused0/trashed0/conflicts0 with exact size, plus independent Drive ID/name/size/parent and folder-parent confirmation. Remote ZIP bytes were **not downloaded or verified**. No accepted #222 policies/adapters/references, #190 evaluator or #163 tables are duplicated; all 40 canonical prepared request copies are also omitted. `results/equity-bench-scoring-m4-20261010/restoration.json` pins every restored member/alias path, size, SHA256, original mtime and accepted input archive locator. `localization.json` pins compact-path-only replacements; reconstruct them with the indexed restorer plus `python -m scripts.score_restored_hu20_equity_bench prepare --base BASE`. New runtime scoring requests/native outputs remain in the ZIP.

The full frozen summary is archive member `results/equity-bench-scoring-m4-20261010/work/summary.json`; all final raw results/requests/native outputs are under `results/equity-bench-scoring-m4-20261010/work/eval/`. Scientific and administrative failures are retained; final upload/review/cleanup/merge lifecycle records remain compact Git receipts, after the packed report snapshot. Only **305 own extracted input copies** were removed after accepted upload and independent dependency clearance, with immediate exact set/path/size/mtime/SHA256/lsof checks. [Every removed path and restoration locator](docs/reports/hu20-equity-bench-scoring-m4-artifacts/final-cleanup-receipt.json). Score originals, work roots, prior archives and all synced files are retained; historical own symlinks require exact input restoration before reuse.

Restore scores to a **fresh ignored directory**, using the existing synced ZIP without duplicating it, or download the linked archive there first:

```sh
PR232_ARCHIVE="$HOME/Local/Research-Cloud/PR-232-hu20-equity-bench-scoring/hu20-equity-bench-scoring-M4-20261011.zip" \
python - <<'PY'
import hashlib,json,os,zipfile
from pathlib import Path
archive=Path(os.environ['PR232_ARCHIVE'])
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='f8995df62bf466afc2b025e545183bb1b37de68bdcfd5338ae8fd70eed4e3882'
dest=Path('results/hu20-equity-bench-scoring-m4-restored-20261011');dest.mkdir(exist_ok=False)
prefix='results/equity-bench-scoring-m4-20261010/'
with zipfile.ZipFile(archive) as z:
    body=z.read('ARCHIVE-MANIFEST.json')
    assert hashlib.sha256(body).hexdigest()=='7e0549bb9924756bd12852ea260143c2ae77c3bc8dbfa1c1bdec77d08e09d38e'
    manifest=json.loads(body)
    selected=[m for m in manifest['members'] if m['path']==prefix+'work/summary.json' or m['path']==prefix+'restoration.json' or m['path'].startswith(prefix+'work/eval/')]
    assert selected
    for m in selected:
        data=z.read(m['path']);assert len(data)==m['bytes'] and hashlib.sha256(data).hexdigest()==m['sha256']
        relative=Path(m['path']);assert not relative.is_absolute() and '..' not in relative.parts
        p=dest/relative;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
print(dest)
PY
```

Restoring this evidence does not authorize another scientific run. Own extracted-copy cleanup is complete as indexed above. The [single final end evidence review](docs/reports/hu20-equity-bench-scoring-m4-artifacts/final-evidence-review.json) is clear, with no open findings. M4 was released at 06:46 Madrid October11; green exact-head merge remains pending. No cleanup of other PRs or synced folders occurred.

### PR238 completed supplemental repair and cleanup authorization

The owner permitted the archival exception, then explicitly authorized finishing everything needed to close PR238 and correct cleanup. Both metadata failures remain preserved; no scientific retry or changed guards/budget. [Closeout ZIP](https://drive.google.com/file/d/1JOStfz0GZVdMF5FZ85mSon_LkzYNzxP0/view?usp=drivesdk), ID 1JOStfz0GZVdMF5FZ85mSon_LkzYNzxP0, same PR238 folder: **80,534 bytes /27 members**, SHA256 **281cf1677bf441dc913cd40601c55394b3f9636fab219e21620a7ea94a67e88e**, manifest SHA256 **0aa41a6f04f081d047f45f6ad4f384aa44d56c63944c0ffe42ebaaa8b75075b5**. All local member readbacks pass; current native uploaded1/uploading0/conflicts0/not-paused/not-excluded/not-trashed and independent ID/name/size/parent agree. Remote bytes not downloaded. [Acceptance receipt](docs/reports/hu20-k50-5b-first-pass-artifacts/closeout-archive-acceptance.json).

The supplemental archive seals both startup failures, original latch, closed archive guard, owner exception, corrected worker and review provenance. Locally preserved too. Existing indexed input copies have current native+independent archive acceptance, or current pinned release size/digest, without repeated large archive/member audits. [Input cleanup provenance](docs/reports/hu20-k50-5b-first-pass-artifacts/cleanup-input-acceptance.json). After reviewed green-check merge, cleanup targets41 unchanged own payloads /7,514,485,775 bytes; fresh dependency/stat/upload checks remain mandatory. A measured receipt will record every removed path and exact archive/member/hash restoration. Shared Git, guard/budget/failure history, source/environment, compact/changed/unarchived files and synced/other-PR files are protected. The earlier draft hold is superseded by accepted repair and owner authorization; merge awaits final exact-head checks.

## PR250 inactive checkpoint-copy cleanup during PR251 setup — October 13

Current merged PR250, current native full-archive uploaded/no-pending/no-conflicts and independent cloud ID/name/size/parent acceptance admitted removal of six unchanged, singly linked M4 local files after dependency review: **8,983,554,470 bytes**. Each original still matched its recorded path, size and modification history. Terminal average, all tables, code/receipts, shared Git, other PR roots and every synced file remain. PR246 root/uploads are unchanged. [Exact removed paths and restoration](docs/reports/hu100-pot-pressure-artifacts/c-cleanup-receipt.json). Restore each named member from PR250 full archive `1Lrsw5tYJ6lQExmBJpZEQ6xILqOcsVvKW`, whole SHA256 `3cc16676c4c61b896560f463f01617427fa452502ff0a771dfe7985a1e9f2a69`, then require the receipt's member size/SHA256. No remote download or repeat archive/member hash audit was performed. This supersedes originals-retained statements for only the six receipt paths.

## PR251 — HU100 pot-pressure diagnosis (M4, complete)

- Owner: [PR251](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/251), Stage A, scientific source `ff2e0521098a8b4a32b29da903c02dd7c84e077b`; six exposures ×16,384 duplicate blocks, all196,608 hands independently replayed/reproduced before readout. [Report](docs/reports/hu100-pot-pressure-diagnosis.md), [compact model/input index](docs/reports/hu100-pot-pressure-artifacts/model-index.json).
- Full archive: `~/Local/Research-Cloud/PR-251-hu100-pot-pressure/hu100-pot-pressure-full-M4-20261013.zip`; 5,840,867,521 bytes, SHA256 `919cafe99427b8872d93027643cc115dc4f291bb57927f9559118bafa674bc95`. [Drive archive](https://drive.google.com/file/d/1imrhELH1CJl-6Kc8qumxHtS1MWYlDfcp/view), [folder](https://drive.google.com/drive/folders/1EchpSQHK6VHdArU_WX90T-YdsHDHH-63).
- Embedded `ARCHIVE-MANIFEST.json`, SHA256 `830c7b948ee1776a8c5e62d08f0819bb183688065420cdb1f7011468e15d8502`: all201 members passed local size/SHA256 readback. Original working paths/mtime are in the manifest. Local originals retained at this closeout.
- Acceptance: [native uploaded1/uploading0/no-conflicts receipt](docs/reports/hu100-pot-pressure-artifacts/native-upload-004.json) plus [independent cloud ID/name/size/direct-folder-membership confirmation](docs/reports/hu100-pot-pressure-artifacts/cloud-acceptance.json). Remote archive bytes were **not downloaded or independently hashed**; metadata acceptance and local integrity are separate claims.
- Restore: download the named archive to a fresh ignored nonsynced path as `ARCHIVE.zip`; `shasum -a 256 ARCHIVE.zip` must match the whole hash above. Then `python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract(sys.argv[2],sys.argv[3])' ARCHIVE.zip MEMBER RESTORE_ROOT`; `shasum -a 256 RESTORE_ROOT/MEMBER` must match the full member hash in the linked model index/manifest.
- Required models: `research/releases/v0.5.2/O4B-HU100-opponent-sampled-average-seed-2026100601.jsonl.gz` (2,121,415,396 bytes, SHA256 `0ed7f9512996bb3e9535a7258a5d0e4bc8c00f22734d511c642c0e5b95cbd3c0`); `research/releases/v0.5.1/O2B-HU100-opponent-sampled-average-seed-2026100601.jsonl.gz` (1,603,422,956 bytes, SHA256 `e6f79ccac39a651352424e05382681f4d1994bb570b025f692556d170f87e9ae`); `research/k50/average.gz` (2,004,530,099 bytes, SHA256 `dbc6772a1f3a2b5d39dea7b01af163d508211cc5c593a2b8e6fba2ceaab828d8`). Each has an exact usable extraction/hash command in the linked model index. Bundled release verifiers/publication records are also members.
- K50 provenance: PR246 averages archive SHA256 `278e2b004cd883f47a6742415c29c12a4712b51380ab79745ba245908babd82c`, [Drive ID `14qFPvcNiJYorBapxb7QW9bxOyn1mxbIn`](https://drive.google.com/file/d/14qFPvcNiJYorBapxb7QW9bxOyn1mxbIn/view), actual small member `averages/2000000000.average.gz`. Whole/member hashes passed read-only restoration into A’s own root after current merged-owner check; PR246 root/uploads unmodified.
- Tables excluded from this ZIP: exact PR163 three-table archive/retrieval record in this index and [native-equity-bucket-keys](docs/reports/native-equity-bucket-keys.md); all full hashes verified in [A inputs](docs/reports/hu100-pot-pressure-artifacts/inputs.json).
- All timing/final traces, reproductions, replay details, canonical plan/comment readback, raw resources and two **zero-hand** preparation/publication admission failures/corrections are archived. No failed-hand retry or outcome extension. [Final safety summary](docs/reports/hu100-pot-pressure-artifacts/resource-summary-final.json): 453 readings, peak3.316GiB, free≥86%, swap growth≤0.044GB, disk≥27.61GiB; no over-line sample.

### PR251 local model cleanup recorded in PR252

After current merged-owner status and current native plus independent Drive acceptance of PR251’s full archive were checked, three singly linked unchanged local model copies (path/size/recorded mtime matched manifest) were removed from `~/Local/hu100-pot-pressure-20261013/`: v0.5.2 average, v0.5.1 average and restored K50 average, **5,729,368,451 bytes**. No live A cwd/selected-file dependency existed; B uses its own freshly verified v0.5.0 download. [Receipt and exact member restoration](docs/reports/hu100-roots-per-seat-artifacts/a-cleanup-receipt.json), [dependency wording clarification](docs/reports/hu100-roots-per-seat-artifacts/a-cleanup-clarification.json). Native and independent cloud acceptance was current; remote bytes/downloads and member/hash audits were not repeated for cleanup. A tables/traces/source/receipts, C average/tables, shared Git, PR246 roots/uploads and every synced file were retained. Restore each removed member from PR251’s indexed full ZIP, with exact hashes/commands in the receipt and PR251 model index above.

### PR250 local terminal-average cleanup recorded in PR252

Current merged-owner status, current native accepted upload/no-pending/no-conflicts and independent direct-folder ID/name/size confirmation of PR250’s small averages ZIP permitted removing its unchanged singly linked local terminal average, **2,221,370,011 bytes**, after original path/size/recorded mtime and live-dependency checks. [Cleanup/restoration receipt](docs/reports/hu100-roots-per-seat-artifacts/c-average-cleanup-receipt.json). The file was `~/Local/hu200-k50-first-20261013/results/hu200-k50-first/training/1000000000.average.gz`; it is **752,593,175-node terminal**, not a reached 1B model. Restore `research/training/1000000000.average.gz` from [small ZIP ID `1DMz8kmY4DIQfO-NSIdEiOu9k-tl1hzrB`](https://drive.google.com/file/d/1DMz8kmY4DIQfO-NSIdEiOu9k-tl1hzrB/view), whole SHA256 `4e6fc9f34b93f8a4e08628e31ba72ebe0b13f08605c02adc62d6354127c33165`; the linked receipt gives full member SHA256 and exact extraction/hash commands. This supersedes C’s dated local-average retention snapshot. Tables, source/receipts, shared Git, PR246 roots/uploads, other worktrees and all synced files remain; no active B input or open PR249 tracked C-model dependency existed. No remote bytes were downloaded or archive/member hash audits repeated for cleanup. Future HU200 evaluation retrieves the accepted small ZIP.

## PR252 — HU100 roots per seat (M4, complete)

- Owner: [PR252](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/pull/252), Stage B; scientific source `f2115d717a96f5c876a5cb3b7c963d6094abd38c`, native main base `7b0090242767bfe93e24a7501a4a87664bef7f9d`. Fresh R=4 and R=8 seed2026100601 reach1B; each 131,072 duplicate blocks against publication-verified v0.5.0 with translation off. All524,288 final hands replay/reproduce before nominal95 readout. [Report](docs/reports/hu100-roots-per-seat.md), [full model/member retrieval index](docs/reports/hu100-roots-per-seat-artifacts/model-index.json).
- Full ZIP: `~/Local/Research-Cloud/PR-252-hu100-roots-per-seat/hu100-roots-per-seat-full-M4-20261013.zip`, **11,077,001,012 bytes**, SHA256 `ec9509a237a387bd888cf612ab1ce3e43a22e9baa88b354c0f0879de4e735e3c`; [archive ID `15tR8XDQYQBiGnrUWEiKNVmsQZTH9sMP7`](https://drive.google.com/file/d/15tR8XDQYQBiGnrUWEiKNVmsQZTH9sMP7/view), [folder ID `1LlouorCRi7j694cs-yIruLHOJbGBY5yR`](https://drive.google.com/drive/folders/1LlouorCRi7j694cs-yIruLHOJbGBY5yR).
- Embedded `ARCHIVE-MANIFEST.json`, SHA256 `548e66df99cb5cdcc54cb23525f4d868657144cf0e1619773942156e4fff38a5`; **all182 members** passed local size/SHA256 readback. Native executable/checkpoints/current+average exports, released reference/verifier/publication record, cost-only100M CPs, full pilot/final traces/reproductions, audits, canonical plan/comment readback, closed scientific-operation resources and cleanup records are preserved.
- Separate upload evidence: [native uploaded1/uploading0/no-conflicts](docs/reports/hu100-roots-per-seat-artifacts/native-upload-accepted.json) and [independent cloud ID/name/size/direct-folder-membership confirmation](docs/reports/hu100-roots-per-seat-artifacts/cloud-acceptance.json). Remote archive bytes were **not downloaded/hashed**. Local integrity and current upload acceptance are separate claims.
- Restore: download the named archive to a fresh ignored nonsynced path as `ARCHIVE.zip`, then `shasum -a 256 ARCHIVE.zip` must match the whole hash above. Extract with `python -c 'import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extract(sys.argv[2],sys.argv[3])' ARCHIVE.zip MEMBER RESTORE_ROOT`, then `shasum -a 256 RESTORE_ROOT/MEMBER` must match the member’s full SHA256. Exact commands, bytes, original path/mtime, nodes/iterations/entries and full SHA256s for all **10 model/checkpoint inputs** are in the linked model index.
- R4 members: `research/training/4/checkpoint.gz`, `research/training/4/current.gz`, `research/training/4/average.gz`; average SHA256 `db5104eb8c1d0f73fb1cbb50374e76b8add1b36ff27e3554b07ccc46e32c1c29`, actual1,000,002,794 nodes /40,858,142 entries. R8 corresponding `research/training/8/` members; average SHA256 `ef4002afa076f2f1c687ecb5d82b31127b3b64d872a546c75b35cddc345b8f30`, actual1,000,009,152 nodes /41,049,696 entries. All current/average rows audited before play.
- Reference member: `research/releases/v0.5.0/O1B-HU100-opponent-sampled-average-seed-2026100601.jsonl.gz`, 1,173,264,021 bytes, SHA256 `47d493c2ca0a750ffec8ba5490bd8fdec0a582e0cf2fe3e4309868f6ae620fa9`; verified bundled source `b9c9bd161422e87371a2641ae4c60304c66eed79` with `--require-publication`. [Pinned GitHub release](https://github.com/dberweger2017/deepcfr-texas-no-limit-holdem-6-players/releases/tag/v0.5.0) remains an alternative retrieval path. Timing-only checkpoint members: `research/timing/1/checkpoint.gz`, `research/timing/4/checkpoint.gz`, `research/timing/8/checkpoint.gz`, all full hashes/retrieval commands in index.
- No failed-hand reruns, outcome extensions or stage resource stops. [Final safety summary including archive/upload wait](docs/reports/hu100-roots-per-seat-artifacts/resource-summary-final-upload.json) retains all observed margins; the archive’s own live guard/upload-wait streams were excluded while mutable, with closed raw originals retained locally and compact receipts/summary in Git. All B local originals remain; no cleanup inside synced folders or eviction. Earlier C/A cleanup receipts/restoration links are indexed above, based on current accepted merged archives and unchanged original path/size/mtime/dependencies, without repeated remote downloads/hash audits. PR246 roots/uploads remain unchanged.

## PR301 — HU200 capacity on cygnus-x1 (owner-approved export recovery running, October 17, 2026)

October17,15:45:19UTC export-only restart under new owner approval: no training
or completed1421/1422 audit repeat. [Source/process/closed trace pins](docs/reports/hu200-capacity-cygnus-artifacts/export-recovery-startup-20261017.json)
verify clean immutable57c63314071f0337afb38d0ce230297066c7ac52,
74checksPASS/guardedfreshreadmission, supervisor79721/worker79744(CPU6,1thread)/
observer79742. Newoutput`results-export-recovery-20261017/2026101302/20000000000/`
keeps native checkpoint at its original verified NVMe path until final audit.
[Closed downtime ledger](docs/reports/hu200-capacity-cygnus-artifacts/export-recovery-20261017/export-recovery-20261017/deadline.json)
credits4,809.848438s once,14:25:09.233853→15:45:19.082291UTC; all earlier clocks
unchanged. CurrentdeadlineOct19 06:04:59UTC /08:04:59Madrid; eval24h notstarted.
[ETA](docs/reports/hu200-capacity-cygnus-artifacts/eta-after-export-recovery-20261017.json)
nowtonight22:45–23:45Madrid finalexport/audit, fullMon19evening/Tue20uploadcontingency.

**Additional inactive-file storage COMPLETE:**21files/**70,431,280,579 bytes**,
sourceSHA/fsync/independent full destinationreadback/identity/journalbeforeunlink.
[Exact every-file NVMeoriginal/HDDlocation/size/mtime/SHA and removal receipt](docs/reports/hu200-capacity-cygnus-artifacts/export-recovery-20261017/storage-export-recovery-20261017/receipt.json).
HDDroot`/mnt/data2tb/research/PR-301-hu200-capacity-cygnus/inactive-before-export-recovery-20261017/`
mirrors each original owned-root relative path. Includes1421/1422 20B recovery and
average files,1302 10B recovery, gate/memory models, all old1302exportpartialbytes.
These NVMe originals are now absent; old audit receipts retain their originalpaths.
All original bytes remain recoverable onHDD; no partial promoted to admittedmodel.
Restoration, only after fresh admission and for an inactive absent NVMe destination:
`rsync -a --ignore-existing /mnt/data2tb/research/PR-301-hu200-capacity-cygnus/inactive-before-export-recovery-20261017/results-recovery-20261016/2026101421/20000000000/checkpoint.average.gz /home/dberweger/hu200-capacity-20261015/results-recovery-20261016/2026101421/20000000000/checkpoint.average.gz`
then `sha256sum` that destination; expectedSHA
`c6a4a09ed3402fbb77ce5f89e5e1fac6010e690aa0ce292a2267a812089383be`.
Use each receipt row's exact hash/bytes/mtime for other files; retain HDD copy.
Active compute/caches stayNVMe. Stage only needed averages/twins, keeping full
prospective output reservations and50GBfloor; re-admit actual cache/evaluation
cost before final hands. Source/Git/shared dependencies/otherPRs untouched.

Raw storage metadata and journal atowned`storage-export-recovery-20261017/`;
closed guards`guards/{storage-export-recovery-20261017,storage-export-recovery-20261017-r3,export-recovery-checks-20261017,export-readmission-20261017}/`
are pinned instartupreceipt; exactplan/result/relocation copies under
`export-recovery-20261017/`. Currentguard`guards/export-recovery-20261017/`
resources/utilization remain unsealed live cuts; controller/observer logs ownedroot.
[Setup failures retained](docs/reports/hu200-capacity-cygnus-artifacts/export-recovery-setup-failures-20261017.json).
Earlier failuremetadata Driveacceptance remains valid; no new modelbundle/cloud
acceptance/finalunpackedcopy claimed. Final archival must include these rawtraces,
all 21 relocated files using originalmemberhierarchy, helper/plans/sourcebundles,
ignored local preparation/launch/collection/publication/handoff/readback metadata,
existingeventtask scope update receipt, and old/new failure logs/partials. Private
webhook/signeddownload URLfiles excluded. Existingeventtask only, no new schedule;
completecloseout pending. No final hands/outcomes or merge/release/defaultchange.

October17,14:25UTC NEW continuation `training_failed` event, failureSHA
`fe8b88f140d523772d3b43f31b44a979e202716159816294bcfb744896cfe50b`,
deduplicated from historical rootSHAcdb382… and committedf10c2a71 running snapshot.
[Failure assessment/source copies](docs/reports/hu200-capacity-cygnus-artifacts/training-continuation-failure-20261017.json)
plus `continuation-failure-20261017/` pin exact failure/stop/model/clock/guard
receipts and closed raw traces. All9 owned PIDs absent; no automatic retry.
1302 intact20B checkpoint/full save verification retained, final export scratch
files3,124,811,357 bytes retained/unaudited.1421/1422 full audits unchanged.
50GB prospective floor failed(69.821free−19.875reservation≈49.946GB); physical
free66.600GB atcollection. No heat stop or newHDD/otherPR use. No clock reset.
[ETA withdrawn](docs/reports/hu200-capacity-cygnus-artifacts/eta-after-continuation-failure-20261017.json).

Partial failure-evidence ZIP **PR301-continuation-failure-20261017.zip** accepted
in [existing PR301 Drive folder](https://drive.google.com/drive/folders/159JoTfd8HUyblui5QgSMc6w1JNz-z7px):
[file1fck0GZA1p_Il8apHPF8lkW4W-4JrlCRJ](https://drive.google.com/file/d/1fck0GZA1p_Il8apHPF8lkW4W-4JrlCRJ/view),
**1,410,443 bytes**,SHA256`2a863212d38771cb88d2314cbef27ffacab18bd5a5ffbb1919587c5fd4b9eb58`,
MD5`885a0fdb267fd03cf25527c1d7ac0b09`,61 members; manifest`MANIFEST.json`
SHA256`5a269f75ccd99596b4bb6cc6ca785d745c18070a93eae1e00f8a48d173b26d11`.
Full local AND independently downloaded cloud whole/member readback pass.
[Native upload/independent metadata/readback receipt](docs/reports/hu200-capacity-cygnus-artifacts/continuation-failure-archive-20261017.json).
BB original archive/manifest/readback at owned `archives/continuation-failure-20261017/`;
original member paths preserved. Fetch this exactDriveID to fresh ignored storage,
check wholeSHA above, then verify size/SHA for each MANIFEST member before use.
Models/partial model bytes are excluded and remain at indexed NVMe/HDD locations;
this is partial evidence acceptance, not complete model archival or final retention.
No original/transport cleanup; no newHDD copy. Archiveguard rawplan/result/readings
at `guards/failure-evidence-archive-20261017/`; worker/plan inownedplanning.
Local ignored collection/publication helpers, all collection/readback/connector
receipts in `planning/failure-evidence-archive-20261017/` and new coordinator
metadata require final archival. Exclude private endpoint/download URLs. Full
campaign closeout incomplete; eventtask retained,terminalobserver exited,no newtask.

October17,14:09UTC update: all3 native20B endpoints saved;1421/1422 final full-row
audits and verified HDD relocations pass.1302 native save SHA
`b27092a197083f031bf3e83e12f1715cd28cc8ddac01a172972e342e63ef1d93`,
14,414,526,873 bytes, full gzip/row/hash readback verified; policy export/full
current-average audit still running. No final hands or Drive acceptance.
[Snapshot, source pins and exact receipt copies](docs/reports/hu200-capacity-cygnus-artifacts/progress-20261017-1408.json)
index closed audit/result/offload/journal records under
`progress-20261017-1408/` with original owned-root relative paths. Raw live
resources/utilization remain unsealed cuts in `guards/continuation-20261017/`.
Four relocated files39,111,722,256 bytes retain original relative paths below
`/mnt/data2tb/research/PR-301-hu200-capacity-cygnus/inactive-models-after-20b-20261017/`;
per-seed `continuation-20261017/offloads/SEED/receipt.json` gives each original,
destination, bytes, mtime and SHA256, with durable `journal.jsonl` and independent
all-byte readback. Current source absence and destination size were rechecked.
Restore selected files only after admission, copying back to the exact original
NVMe path and verifying recorded size/SHA/mtime; retain the HDD original.
Twins/5B averages remain in the earlier separately indexed HDD location. Latest
20B recovery/averages remain NVMe. Include local ignored `planning/collect_status_20261017_1408.py`,
`status-20261017-1408-collected.json`, publication/readback/activity metadata and
all raw closed/live phase traces in final archives; private webhook URL excluded.

[PR301](https://github.com/dberweger2017/CFR-NLHE-6max/pull/301), base main
`f949b930`, [protocol](docs/hu200-capacity-cygnus-protocol.md),
[report](docs/reports/hu200-capacity-cygnus.md). All fresh/normalized500M full audits, exact twin parity and memory gates pass. All twins restored; all three5B saves pass every-row audits and required5B averages remain. Accidental power-off interrupted10B; the owner-approved common5B recovery is running on all three seeds with a single one-hour extension. No final hands yet.
Owned nonsynced host root: `/home/dberweger/hu200-capacity-20261015/` on bb128.
Open PR292 root/archives/upload processes/shared inputs remain protected.

Canonical destination: [PR-301-hu200-capacity-cygnus](https://drive.google.com/drive/folders/159JoTfd8HUyblui5QgSMc6w1JNz-z7px),
folder ID `159JoTfd8HUyblui5QgSMc6w1JNz-z7px`, under the existing research project
`188bEt6i0RHqegCCdvpf3wPzUiRw78N2s`. No archive uploaded or accepted yet.
Future archive receipts must supply whole/member hashes, local readback,
Drive piece/archive IDs and separate upload/metadata acceptance.

Owner October16 additionally requires an **unpacked retained copy** of the final
uploaded evidence under `/mnt/data2tb/research/PR-301-hu200-capacity-cygnus/`
on bb128, matching archive member hierarchy/manifests. This copy is pending;
[retention plan](docs/reports/hu200-capacity-cygnus-artifacts/local-retention-plan.json)
records the observed2TB mount and required member size/SHA256 receipt. Scientific
training/evaluation/cache/scratch remain on NVMe under the unchanged budgets.

The three fixed twins are restored from their already indexed #265/#278
accepted Drive archives through read-only synced archive I/O and SSH; no model
work runs on the coordinator. [Exact archive IDs, hashes, members and model pins](docs/reports/hu200-capacity-cygnus-artifacts/drive-inputs.json).
Restoration on bb128 verifies whole archive/manifest/member hashes and all three pinned20B model hashes. For retrieval, download the
named accepted archive to ignored `inputs/archives/`, verify its whole SHA256
and embedded `ARCHIVE-MANIFEST.json` hash, extract the named member to fresh
`inputs/seed-SEED/`, then verify its exact model SHA256. Original restoration
commands: [#265](docs/reports/hu200-k50-frozen-artifacts/model-index.json),
[#278 seed1421](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101421-model-index.json),
[#278 seed1422](docs/reports/hu200-v055-confirmation-artifacts/seed-2026101422-model-index.json).

Qualified input dependencies remain read-only at
`/home/dberweger/cygnus-qualification-20261014/`: `trainer-first` SHA256
`d7049a7a024f142d1a82f75d3c673e427a80c516afd9c00b7769265dfad16436`,
`benchmark-results/500m.gz` SHA256
`2c4c1484b7e4ebefca2bb364223d6cd12e886f98b20784b51ff6ac6678f4312d`,
and three #163 tables under `tables/`. All four input hashes have been freshly
verified on bb128 before the guarded no-step memory calibration. Existing
[qualified archive/restoration pins](docs/reports/cygnus-x1-artifacts/archive-main.json)
and [#163 table provenance](docs/reports/cygnus-x1-artifacts/input-restoration.json)
remain authoritative. No original removed or altered. Memory calibration output
and full thermal/resource stream await completion and archival; no result yet.
[Administrative failures](docs/reports/hu200-capacity-cygnus-artifacts/admin-failures.json)
include connector413 and the corrected source-transfer prerequisite race.

PR301 post-BIOS continuation: [500M every-row identity](docs/reports/hu200-capacity-cygnus-artifacts/memory-row-identity.json),
[full69,084,815-row current/average audit with file hashes](docs/reports/hu200-capacity-cygnus-artifacts/memory-postbios-audit.json),
[thermal/resource summary and raw trace hashes](docs/reports/hu200-capacity-cygnus-artifacts/memory-resource-summary.json),
[owner-interruption clock](docs/reports/hu200-capacity-cygnus-artifacts/owner-interruption-restart.json),
[21 post-BIOS test receipt](docs/reports/hu200-capacity-cygnus-artifacts/postbios-tests.json).
Raw evidence/partials remain under the owned bb128 root; not yet archived or uploaded.
4,734.229/5,400 active preliminary seconds used. At that preliminary receipt the72h clock was unstarted; its subsequently started fixed clock is indexed below.
New2TB disk excluded from scientific work; owner-authorized final unpacked
retention copy pending as declared above. Open#292 and unrelated preservation data protected.

PR301 admitted source3f6eb6cb; [resource admission](docs/reports/hu200-capacity-cygnus-artifacts/admission.json),
[active72h clock](docs/reports/hu200-capacity-cygnus-artifacts/training-clock.json),
[three exact fresh/resumed20M identities](docs/reports/hu200-capacity-cygnus-artifacts/resume-gates.json).
Training/audit deadline October19,02:29:18UTC; evaluation allowance unchanged24h.
All fresh500M full audits pass; normalized1302 full audit passes, with1421/1422 underway. Global twin-prefix/mature-memory gates remain pending; no strength claim.
Initial evaluation-fixture failure retained; three corrected barrier checks pass.

PR301 continued-task [delivery verification](docs/reports/hu200-capacity-cygnus-artifacts/continuation-delivery.json)
and [bounded metadata observer](docs/reports/hu200-capacity-cygnus-artifacts/event-observer-launch-v2.json).
Private endpoint files are excluded from all archives/Git; task removed at closeout.
All three input transports are complete by expected byte size; whole SHA/member restoration remains pending on bb128. No model verification is inferred from transport completion.
No restoration/hash acceptance or final-hand result is yet claimed.

PR301 input transport receipts: [1302](docs/reports/hu200-capacity-cygnus-artifacts/transport-complete-2026101302.json), [1421](docs/reports/hu200-capacity-cygnus-artifacts/transport-complete-2026101421.json), [1422](docs/reports/hu200-capacity-cygnus-artifacts/transport-complete-2026101422.json). All files remain at the indexed owned `inputs/archives/` paths; no source/archive cleanup has occurred.
[Approved scheduling amendment](docs/hu200-capacity-scheduling-amendment.md), [36-check validation](docs/reports/hu200-capacity-cygnus-artifacts/scheduling-validation.json), [successful07:52UTC handoff](docs/reports/hu200-capacity-cygnus-artifacts/scheduling-handoff.json) and [two-audit08:19UTC snapshot](docs/reports/hu200-capacity-cygnus-artifacts/parallel-audits-live-20261016.json). Live source94b84b3255f16daa529eae8250ca9a391249b2ac at owned `repo-scheduling`; original clock SHA/deadline unchanged. Retain that source, old source dependencies, raw traces, fixtures/failures and logs through campaign archival. No third audit admission or measured ETA re-quote before first-batch completion.

PR301 [first parallel batch](docs/reports/hu200-capacity-cygnus-artifacts/parallel-audit-batch.json) and [independent verification](docs/reports/hu200-capacity-cygnus-artifacts/parallel-batch-verification.json):1.7943x throughput, peak CPU/VRM61/61C; an upper limit of three audits is admitted within existing resource/output reservations. [Exact twin gates](docs/reports/hu200-capacity-cygnus-artifacts/twin-gates.json), [mature-memory admission](docs/reports/hu200-capacity-cygnus-artifacts/prefix-memory-admission.json), [actual trainer worker observation](docs/reports/hu200-capacity-cygnus-artifacts/trainer-thread-observation.json) and [re-quoted ETA](docs/reports/hu200-capacity-cygnus-artifacts/eta-after-parallel-batch.json). Original deadlines unchanged.

PR301 [verified twin restoration](docs/reports/hu200-capacity-cygnus-artifacts/twins-restored.json) binds original Drive IDs/member paths to the retained models under `/home/dberweger/hu200-capacity-20261015/inputs/seed-SEED/final.average.gz`. All three SHA256s match the fixed user pins. [Cleanup receipt](docs/reports/hu200-capacity-cygnus-artifacts/transport-copy-retirements.json):12,245,806,798B of unchanged owned `inputs/archives/*.zip` transport replicas retired only after all restorations pass; their original Drive files and9,489,299,657B restored models remain. The receipt provides each exact removed path, bytes/mtime/hash, Drive restoration URL/member and retained model. PR265/278 currently MERGED verified; PR301 OPEN, so model originals/source/partials stay retained. To repeat retrieval after transport retirement, re-materialize the indexed accepted Drive ZIP via the read-only synced-file/SSH route into a fresh ignored directory, verify `drive-inputs.json` whole SHA and embedded manifest SHA, extract its exact named member and verify its listed model SHA before use. No cleanup in synced folders or other roots. New campaign output archives/upload acceptance still pending.

Actual guarded input restoration command (already completed; existing verified destinations must not be reused):
```
cd /home/dberweger/hu200-capacity-20261015/repo-scheduling
.venv/bin/python -m scripts.restore_hu200_capacity_twins --base /home/dberweger/hu200-capacity-20261015
```
For a fresh recovery, stage all three indexed ZIPs under a fresh ignored owned base's `inputs/archives/` and run that same pinned module against the fresh base; preserve existing verified models. Source paths, exact IDs/hashes/members and per-model spec/lineage are recorded in the linked restoration receipt.

PR301 October16,12:05UTC: [independently verified2B milestone](docs/reports/hu200-capacity-cygnus-artifacts/milestone-2b-verification.json)
indexes byte-identical owned source receipts under `save-2b/`, including every
seed's audit/header/checkpoint hashes, exit0 job results, retirements and5B parent
admission. Tables contain135.43–135.89M entries and remain unfrozen. Retained
recoveries still match recorded size/mtime; disposable exports/old prefixes retire
only with exact receipt-backed paths. [Per-street/role interval coverage](docs/reports/hu200-capacity-cygnus-artifacts/coverage-2b.csv).
Three actual audits overlap2h03m; CPU/VRM peak65/74°C, no stop or swap growth.
Raw resource/utilization traces remain active on bb128; the verification records
fixed byte cuts, nominal sampling overhead/gaps and CPU/I/O limitations.
[Re-quoted ETA](docs/reports/hu200-capacity-cygnus-artifacts/eta-after-2b.json)
keeps October19 evening Madrid/October20 upload contingency, original deadlines
unchanged. No final hands/outcomes or new output archive acceptance yet; final
unpacked HDD retention remains required at closeout.

PR301 October16,16:40UTC: [verified5B milestone](docs/reports/hu200-capacity-cygnus-artifacts/milestone-5b-verification.json)
indexes byte-identical owned5B source receipts, all22 source size/SHA pins,
exit0 jobs, exact retirements and10B parent admissions. All three required5B
averages remain at their indexed owned paths (16,526,079,059B total), with full
SHA256s, sizes/mtimes and source checkpoint hashes. Tables remain unfrozen at
197.91–200.36M entries. [Per-street/role2B→5B coverage](docs/reports/hu200-capacity-cygnus-artifacts/coverage-5b.csv).
Three audits overlap3h05m; peak CPU/VRM75/88°C, no threshold stop, swap growth
0.75MiB within guard.83°C admission holds are distinguished from95°C/30s running
VRM stops. Raw mutable trace byte cuts and sample-gap limitations are recorded.
[Re-quoted ETA](docs/reports/hu200-capacity-cygnus-artifacts/eta-after-5b.json)
keeps October19 evening Madrid/October20 upload contingency, original limits
unchanged. No final hands, outcomes, output archive acceptance or HDD copy yet.

PR301 accidental power-off, October16: [damage assessment](docs/reports/hu200-capacity-cygnus-artifacts/power-off-assessment.json),
[full post-boot byte readback](docs/reports/hu200-capacity-cygnus-artifacts/power-off-byte-readback.json),
[readback guard plan/result](docs/reports/hu200-capacity-cygnus-artifacts/power-off-readback-result.json).
All11 checked complete files /76.175GB match pre-shutdown SHA256s. Seed1302's
10B temporary checkpoint is incomplete;1421/1422 native10B hashes match but
their every-row audits were interrupted. All audited5B recoveries/averages and
twins remain intact. Old files, scratch and the truncated trace stay preserved.
[Owner-review recovery proposal](docs/hu200-capacity-power-loss-recovery.md):
common5B restart, about15B repeated physical nodes, exactly+3600s once proposed
for the main deadline, unchanged fixed evaluation/guards/storage budget.
No restart, retry, deadline change, new archive acceptance or HDD copy performed.

PR301 owner-approved recovery: [authorization](docs/reports/hu200-capacity-cygnus-artifacts/recovery-approval.json),
[single fixed deadline ledger](docs/reports/hu200-capacity-cygnus-artifacts/training-deadline-amendment-20261016.json),
[53 guarded validation checks and preserved setup/test failures](docs/reports/hu200-capacity-cygnus-artifacts/recovery-validation.json),
[fresh hash/resource admission](docs/reports/hu200-capacity-cygnus-artifacts/recovery-admission-20261016.json).
Pinned sourcec48e64ce, three original5B parents, new results-recovery-20261016 paths.
Original clock bytes unchanged; effective deadline Oct19 03:29:18UTC; evaluation
still24h, no further automatic retries. Rebuilt1421/1422 must equal old10B hashes.
[Launch ETA](docs/reports/hu200-capacity-cygnus-artifacts/eta-at-recovery-launch.json)
retains Monday19 evening target/Tuesday20 contingency. Launch receipts pending;
no recovery trainer or final hands started at the admission snapshot.

PR301 recovery launched October16,19:43UTC: [startup command/parent/process proof](docs/reports/hu200-capacity-cygnus-artifacts/recovery-startup-verification.json).
Supervisor4325, native trainers4337/4338/4339, observer4367; immutable sourcec48e64ce.
All three use original5B recoveries and fresh results-recovery-20261016 paths.
Actual native flags match interrupted attempts except time/output/log/stop paths.
At19:45UTC CPU/VRM63/61°C, swap0, no stop. Existing webhook task enabled and
deduplicated; no new schedule. Old interrupted evidence remains untouched.
Original clock unchanged; effective approved deadline Oct19 03:29:18UTC.
No final evaluation or archive/HDD closeout yet.

PR301 October17 morning: [status/source receipt pins](docs/reports/hu200-capacity-cygnus-artifacts/status-20261017-morning.json).
1421/1422 reproduced old10B compressed SHA256s and pass full10B audits; both
saved20B and await final audits.1302 is finishing its10B audit. Native20B table
counts301,153,954/301,153,964 reflect unchanged complete-iteration freezing.
No terminal20B audit or final playing result claimed. Original disk reservations
limit new admissions; no failure/stop/limit change. Deadline and ETA unchanged.

PR301 October17,05:53UTC: [all three rebuilt10B audits verified](docs/reports/hu200-capacity-cygnus-artifacts/milestone-10b-verification.json),
with byte-identical owned source metadata under `save-10b/`, native/checkpoint/export
hashes, CRC/EOF/order/every-row validation, exit0 jobs and exact retirement paths.
1421/1422 match pre-shutdown compressed hashes;1302 matches known nodes/iteration.
[Every-street/role interval coverage](docs/reports/hu200-capacity-cygnus-artifacts/coverage-10b.csv).
Approved redundant-file retirement totals68,083,458,565B;5B averages/current10B
recoveries and all interrupted attempts remain. Two final20B audits are active,
1302 continuation awaits original prospective disk reservations. CPU/VRM59/63°C,
no stop/failure; clock/source unchanged. [Re-quoted ETA](docs/reports/hu200-capacity-cygnus-artifacts/eta-after-10b.json)
expects training/audits Saturday17evening–Sunday18morning, Sunday18evening contingency;
report/archive target Monday19evening Madrid/Tuesday20upload contingency.
Ignored coordinator `planning/{collect_status_20261017_10b.py,status-20261017-10b-collected.json,verify_10b_event.py,10b-event-source-collection.json,publish_10b_event.py}`
are metadata evidence for final archival, excluding private endpoint files.
No final hands/outcomes, new cloud archive acceptance or final unpacked retention
copy yet. Existing bounded event task remains until complete closeout.

PR301 October17,09:21UTC: [terminal storage-guard assessment/source receipts](docs/reports/hu200-capacity-cygnus-artifacts/training-failure-20261017.json)
records the new `training_failed` event and byte-identical failure/stop/header/plan
copies under `failure-20261017/`. All15 recorded owned PIDs are absent. Last
free62.767GB minus remaining reserved12.898GB leaves49.869GB below50GB floor;
logical owned+reservations+growth+floor still248.518GB within259GB. No heat stop.
Owned growth30.299GB versus free-space drop121.401GB since05:53 is disclosed
without attributing other roots. PR292 and unrelated files/processes untouched.
All3 verified10B checkpoints remain;1421/1422 native20B saves and byte-readback
receipts exist but final audits interrupted,1302 never started20B. Preserve both
20B exports/stop files and all old partial/scratch/model/source/dependency bytes.
Closed recovery resource/utilization/controller/observer trace sizes/hashes are
pinned in the assessment; no new archive uploaded/accepted or HDD copy performed.
Current free58.237GB does not admit declared41GB archive staging above50GB floor.
[ETA withdrawn](docs/reports/hu200-capacity-cygnus-artifacts/eta-after-failure-20261017.json);
no reliable completion ETA/retry/evaluation admission. Original limits unchanged.
Ignored `planning/{collect_training_failure_20261017.py,training-failure-20261017-collected.json,publish_failure_20261017.py}`
require later archival along with current coordinator metadata; private endpoint
files excluded. Event task retained until full closeout, terminal observer exited,
no new task. No final hands/outcomes; owner decides any recovery and merge.

PR301 October17,09:56UTC: [verified inactive model relocation](docs/reports/hu200-capacity-cygnus-artifacts/inactive-model-storage-20261017.json),
[byte-identical manifest](docs/reports/hu200-capacity-cygnus-artifacts/inactive-model-storage-20261017/relocation-manifest.json),
[storage amendment and continuing placement authority](docs/hu200-capacity-storage-amendment.md).
The owner specifically authorizes moving inactive models/evidence and managing
placement/staging/retrieval between NVMe and2TB HDD within this bounded PR301.
All11 files /56,691,594,602B pass source SHA and independent destination every-byte
readback, eight intact-model pinned hashes, source identity checks and durable
pre-unlink journaling. Original NVMe copies are removed only after verification;
all bytes remain unpacked at `/mnt/data2tb/research/PR-301-hu200-capacity-cygnus/inactive-models-20261017/<original-relative-path>`.
The exact source/destination/bytes/SHA/mtime/removal state for every file is in the
manifest. Three twins/three5B averages and the old interrupted10B model/partial
files are there. Current3 audited10B recoveries and both pending20B checkpoint/
current/average sets remain at `results-recovery-20261016/` on NVMe, metadata intact.
Unique partial evidence is preserved rather than discarded; all original audit
statuses remain unchanged.

The HDD's `/dev/sda1` ext4 rw mount is verified. Guard passes in879.015s; CPU/VRM
max58/63.5°C, RSS31.42MB, swap growth128.0625MiB below256MiB, NVMe minimum56.394GB.
Final collected free NVMe111.180GB/HDD1.754TB. Manifest/journal/helper/closed guard
trace pins and final source-absence/destination metadata checks are in the receipt.
No cloud upload/acceptance, scientific retry, final hands or outcome read occurred.
HDD archive staging is now authorized, removing the prior staging-space blocker;
scientific recovery remains unapproved and the old finishETA remains withdrawn.

Retrieval recipe (after required NVMe space/dependency admission and under the
same watchdog): select one `relative_path` from the manifest, copy back while
preserving its recorded mtime, verify its exact `bytes` and `sha256`, and retain
the HDD copy. Example paths and command for1302's5B average:

```sh
# On bb128; do not overwrite an existing or active model.
rel=results/2026101302/5000000000/checkpoint.average.gz
from=/mnt/data2tb/research/PR-301-hu200-capacity-cygnus/inactive-models-20261017
back=/home/dberweger/hu200-capacity-20261015
cp --no-clobber --preserve=timestamps "$from/$rel" "$back/$rel"
sha256sum "$back/$rel"
# Expected:19b2723dff161d10c063e191c9b4fc10f61a2f85687b33009f1b4509441580a5
```

Source metadata/raw storage worker/journal/resource traces remain in bb128 owned
`planning/`, `guards/inactive-model-offload-20261017/` and the HDD destination;
coordinator ignored `planning/{offload_inactive_models_20261017.py,offload-inactive-models-20261017-launch.json,monitor_offload_20261017.py,collect_offload_receipts_20261017.py,offload-inactive-models-20261017-completion-collected.json,publish_offload_completion_20261017.py}`
plus updated handoff/history need final archival. Exclude all private endpoint files.
No PR292/source/dependency cleanup or new schedule; event task remains until full
closeout. Future bundle manifests must use the relocation ledger for missing
original NVMe member paths; never silently omit relocated evidence.

PR301 owner-authorized post-storage continuation, October17,10:36:53UTC:
[protocol](docs/hu200-capacity-storage-stop-continuation.md),
[owner approval](docs/reports/hu200-capacity-cygnus-artifacts/storage-stop-restart-approval-20261017.json),
[69-check validation with preserved fixture failure](docs/reports/hu200-capacity-cygnus-artifacts/storage-continuation-validation-20261017.json),
[startup/resource/source/actual-command proof](docs/reports/hu200-capacity-cygnus-artifacts/storage-continuation-startup-20261017.json).
Clean live source2f138ecd at owned `repo-continuation-20261017`; supervisor36848,
observer36870, native1302 PID36875 on0–1/two workers, read-only validators1421/1422
PIDs36877/36878 on6/7. Qualified trainer/exporter/auditor bytes/math unchanged.
1302 uses audited10B parent and new `results-continuation-20261017/2026101302/20000000000/`;
1421/1422 retain current `results-recovery-20261016/` models, exports never rewritten.
Audit proof directories and stop files are fresh under `continuation-20261017/`.

[Exact stopped-interval ledger](docs/reports/hu200-capacity-cygnus-artifacts/storage-continuation-20261017/continuation-20261017/deadline.json)
credits4,531.262598s once,09:21:22.269998→10:36:53.532596UTC. Original clock/previous
one-hour ledger and failure record stay byte-identical. New fixed deadline
1792385089.2587068=October19 04:44:49UTC/06:44:49Madrid; evaluation24h unchanged.
No further automatic retry/credit. [Re-quoted ETA](docs/reports/hu200-capacity-cygnus-artifacts/eta-after-storage-restart-20261017.json).
[Coordinator activity log](docs/reports/hu200-capacity-cygnus-artifacts/work-activity.json)
records returns/handbacks and background state; older exact turn-end times unknown.

Readmission rehashes all3 retained10B checkpoints/binary/#163 tables and adopts
unchanged original gates. Single-run/helper/floor memory requirement49.124GB fits;
at10:38CPU/VRM60/71°C,free105.885GB,swap growth128.8125MiB within256MiB,no stop.
Default20GB/native23GB/full-audit outputs unchanged; reused-input audits/storage
reserve64MiB metadata and never repeat a native export. Max8CPUs/3helpers/other guards
unchanged. After each fully verified20B audit, new source+target readback receipts
relocate inactive own10B recovery/20B current to HDD
`/mnt/data2tb/research/PR-301-hu200-capacity-cygnus/inactive-models-after-20b-20261017/<original-relative-path>`.
Keep latest20B recovery/averageNVMe; first56.69GB HDD relocation remains intact.
No PR292/shared dependency touched, no new Drive acceptance/final retention closeout.

Current-attempt terminal receipts: `/home/dberweger/hu200-capacity-20261015/continuation-20261017/{training-failed.json,training-complete.json}`.
Original root failure remains historical; deduplicate against the active attempt.
New root completion explicitly supersedes old failure only when all3 final audits
and storage moves finish. Existing webhook task reused/attempt-local delivery receipt,
no new schedule. No final hands or playing outcome. Preserve live source unchanged.

Raw BB `guards/{storage-continuation-tests-20261017,storage-continuation-tests-r2-20261017,continuation-readmission-20261017,continuation-20261017}/`,
`planning/` bundles/plans/test fixtures and controller/observer logs, plus coordinator
`planning/{collect_continuation_startup_20261017.py,continuation-startup-20261017-collected.json,publish_continuation_startup_20261017.py,pr-continuation-declaration-readback-20261017.json}`
are required final evidence; closed-source pins indexed in startup/validation.
Mutable new trace byte cuts are snapshots, not sealed hashes. Exclude privateURLs.
Delete the existing event task only at complete closeout; owner decides merge.

PR301 training completion, October17,20:11:35UTC: all three final every-row audits pass.
[Attempt-specific completion/deduplication and closed-trace pins](docs/reports/hu200-capacity-cygnus-artifacts/training-complete-verification-20261017.json),
[exact completion/offload/audit receipts](docs/reports/hu200-capacity-cygnus-artifacts/training-complete-20261017/),
[ETA](docs/reports/hu200-capacity-cygnus-artifacts/eta-training-complete-20261017.json).
Final1302 checkpoint/current relocated with full independent readback under
`/mnt/data2tb/research/PR-301-hu200-capacity-cygnus/after-export-recovery-20261017/`
mirroring original owned-relative paths. Average f69c6f3e… staysNVMe; all hashes,
bytes and original paths are in the receipts. Restore selected required inputs toNVMe
with SHA256 verification, retainingHDD originals. Raw closed guards/export-recovery-20261017,
controller/observer logs and planning/collect_training_complete_20261017.py plus
publication/readback helpers require final archives. No complete model archive or
final unpackedHDD bundle exists yet. No final hands/outcomes, no source/trainer change.

PR301 first cost-only evaluation procedure: [protocol](docs/hu200-capacity-evaluation-first-pilot.md),
[config](docs/reports/hu200-capacity-cygnus-artifacts/evaluation-first-pilot-config-20261017.json)
SHA256`99f694ab42b67a5f9db67a42c701c59a7a0c92c375c62f80def095a94924f7ea`, immutable source`2d2ec4a17d20d586b8563dc656ed339b7fba218f`.
[Fresh roots](docs/reports/hu200-capacity-cygnus-artifacts/evaluation-roots-prepilot-20261017.json).
BB source repo-evaluation-first-pilot-20261017, guards/evaluation-first-pilot-{checks,restore}-20261017,
evaluation-first-pilot-20261017/config/roots/receipts plus evaluation-cache-20261017 and evaluation/
are required final evidence. First cache seals evaluation-clock.json; no automatic restart.
Keep all partial caches/receipts/logs, no global outcome read before six-group barrier.

PR301 first cost pilot launchedOctober17 20:22:34.560486UTC, deadline`2026-10-18T20:22:34.560486+00:00`.
[Startup/closed checks/restoration/live source process proof](docs/reports/hu200-capacity-cygnus-artifacts/evaluation-first-pilot-startup-20261017.json),
[exact clock/restore/config/PR-readback/guard plans](docs/reports/hu200-capacity-cygnus-artifacts/evaluation-first-pilot-startup-20261017/),
[setup/event-task scope](docs/reports/hu200-capacity-cygnus-artifacts/evaluation-first-pilot-setup-record-20261017.json).
Twin restored to original NVMe path with full SHA/fync/readback;HDD source retained.
Cache and output are activeNVMe; do not move them or edit immutable2d2ec4a1 source.
Archive closed raw tests/restore guards and active evaluation guard after completion,
all local planning/*first_pilot* helpers/configs/readbacks/bundle/handoff. Clock cannot reset.
No final hand admission/outcomes. Coordinator return/handback is in the activity ledger.

PR301 October18 status: first cost pilot complete23:33:58Madrid October17,
all3840pilot hands replay/reproduce; no final hands.
[Closed metadata](docs/reports/hu200-capacity-cygnus-artifacts/evaluation-first-pilot-complete-20261018/),
[33 closed hashes/pins](docs/reports/hu200-capacity-cygnus-artifacts/evaluation-first-pilot-complete-pins-20261018.json),
[status/cost/missed callback](docs/reports/hu200-capacity-cygnus-artifacts/status-20261018-0730.json).
Raw completed guard and all pilot raw hand/decision traces remain ownedNVMe and
require final archives/readback. Pilot caches are inactive, build-once and retained;
owner-authorized HDD relocation needs full manifests/readback before NVMe removal.
Notification HTTPError and7.94h idle disclosed; no clock credit/retry.
Local planning/status-*-20261018.json and collect_cost_pilot_complete_20261018.py,
publish_status_20261018.py plus PR readbacks require final archival.

PR301 owner one-seed amendmentOctober18: [approval/procedure](docs/hu200-capacity-single-seed-amendment.md),
[20Bconfig](docs/reports/hu200-capacity-cygnus-artifacts/single-seed-config-20B-20261018.json),
[5Bconfig](docs/reports/hu200-capacity-cygnus-artifacts/single-seed-config-5B-20261018.json),
[fresh roots](docs/reports/hu200-capacity-cygnus-artifacts/single-seed-final-roots-20261018.json).
Owned repo-evaluation-single-seed-20261018 source42acb483, original source dependencies
read-only/preserved; new checkout alternates flattened only after nesting failure.
All setup failures indexed; archive planning/*single_seed* helpers/bundle/logs/PRreadbacks,
raw guards/single-seed-{checks,preflight}-20261018 and later evaluation-single-seed-20261018.
Only1302 final evaluation; others retained with later proposal, no new experiment.
Inactive20Bcache/average will move with manifests/fsync/fullreadback/journal to
/mnt/data2tb/research/PR-301-hu200-capacity-cygnus/evaluation-single-seed-20261018/
mirroring original relative paths; active twin and5B computation remainsNVMe.

PR301 selected final evaluation launchedOctober18 05:45:48.571862UTC.
[Startup/admission/closed checks/preflight/source identity](docs/reports/hu200-capacity-cygnus-artifacts/single-seed-startup-20261018.json),
[exact receipts](docs/reports/hu200-capacity-cygnus-artifacts/single-seed-startup-20261018/),
[bounded existing event scope](docs/reports/hu200-capacity-cygnus-artifacts/single-seed-event-scope-20261018.json).
18checks+positive two-group synthetic barrier/readout pass; all33oldpilot pins,
actual selected model/cache/5Bcold/binary/cards hashes fresh under guard.
Active source42acb483 immutable, supervisor187170; all live guard/resource/utilization,
controller, selected match hand/decision files and final receipts must archive at closeout.
Do not move active models/caches. Owner-authorized inactive20B relocation is recorded
by evaluation-single-seed-20261018/offload-20B.json and offload-journal.jsonl only after success.
[Deferred two-seed proposal](docs/hu200-capacity-deferred-seeds-follow-up.md) is unstarted;
retain all three trained lineages/old failed artifacts. No future schedule/execution.
Original evaluation deadline unchanged; selected forecast2026-10-18T09:49:15.571861+00:00.

PR301 selected progressOctober18,09:38Madrid:
[closed20B/full raw verification/inactive relocation/5B restoration + live guards](docs/reports/hu200-capacity-cygnus-artifacts/single-seed-progress-20261018-0938.json),
[exact receipts](docs/reports/hu200-capacity-cygnus-artifacts/single-seed-progress-20261018-0938/).
720896final20B direct/panel hands replay/reproduce;5Bcache building, no globalbarrier or outcomes.
The17.899GB20Bcache plus8.835GBaverage now verifiedHDD under
/mnt/data2tb/research/PR-301-hu200-capacity-cygnus/evaluation-single-seed-20261018/<original-relative-path>.
OriginalNVMe20Bcache/average paths now absent; source/query metadata remains.
5Baverage restoredNVMe with full SHA, retained originalHDD source; active twin/cache/5B stayNVMe.
Do not move active sources. No new cloud acceptance/cleanup; all raw traces/finals need finalarchive.
Local planning/status-return-single-20261018.json,status-single-live-20261018.json,
publish_progress_single_20261018_0938.py and PR-readback/handoff must archive.

PR301 owner next-agent compute planningOctober18:
[held mutex, completed5B play and current replay/timing receipt](docs/reports/hu200-capacity-cygnus-artifacts/compute-availability-20261018.json).
Estimated release11:00–11:50Madrid, not confirmed; archival I/O/Drive closeout separate.
Verify owned workers/supervisor exit and free machine mutex before release.
Archive local planning/compute-availability-{return,live,cost}-20261018.json and
publish_compute_availability_20261018.py plus PR-readback/handoff.

PR301 October18,10:38Madrid:
[all983040primary/replay complete, final reproduction active, mutex held](docs/reports/hu200-capacity-cygnus-artifacts/single-seed-status-20261018-1038.json).
No final outcomes/global barrier/release yet. Raw final hand/decision files and closed
stage receipts remain required archive evidence; preserve activeNVMe files/source.
Archive planning/status-latest-{return,live}-20261018.json,
publish_status_single_20261018_1038.py and PR readback/handoff.

PR301 TERMINAL owner-stopped evaluation failureOctober18:
[owner no-retry/config diagnosis/corrected counts/compute release](docs/reports/hu200-capacity-cygnus-artifacts/terminal-owner-closeout-20261018.json),
[closed artifacts/pins](docs/reports/hu200-capacity-cygnus-artifacts/terminal-evaluation-failure-20261018.json).
Wrong5Bkind20B caused wrong menu/reused roots; globalbarrier refused; no outcomes.
Actual1441792primaryhands, not983040; all raw failuredata remain required evidence.
All3training models valid/retained. Compute released08:55:43UTC17worker identities
absent/supervisor absent/mutexfree. Source42acb483/oldshareddependencies retained.
Cleanup/archive/readback/Drive/unpackedHDD/index receipts pending; no scientificretry.

PR301 owner cleanupOctober18:
[25678670740B reclaimed /removed paths, retainedHDD input hashes, regeneration](docs/reports/hu200-capacity-cygnus-artifacts/cleanup-terminal-nvme-20261018.json).
No unique model/evidence bytes deleted; freeNVMe102.584GB; source/dependencies retained.
[Archive source/member plan](docs/reports/hu200-capacity-cygnus-artifacts/closeout-archive-plan-20261018.json),
[bounded cleanup-only queue](docs/reports/hu200-capacity-cygnus-artifacts/cleanup-only-archive-queue-20261018.json).
New ZIPsHDD/final-archives-20261018; matching unpackedHDD/final-research-20261018.
Model members86.242GB +raw interrupted partials10.920GB +all actual hands/guards/source/failures.
Cloud acceptance/final retention pending; ordered64MiB partSHA/MD5/local readback planned.
Old cold intermediate recoveries/current/gates/memory/twins retained unchanged. External twins
and#163cards retain their already indexed accepted Drive dependencies. No scientific retry.

PR301 partial terminal summary/cleanup archive acceptedOctober18:
[receipt](docs/reports/hu200-capacity-cygnus-artifacts/terminal-summary-archive-acceptance-20261018.json),
Drive file1DAuNxA3noGm93Lk0lkH3zKzPTbEjt8UR in159JoTfd8HUyblui5QgSMc6w1JNz-z7px,
PR301-terminal-summary-and-cleanup-20261018.zip,87136bytes,
SHA2562589bd1521b1796de8bf5df84fc4dd74b03df3101eb8470c3a54f41c8c261387,
manifest MANIFEST.json SHAe97ddf1d3287a395d175f2c34ce29e6cd95ec5ccab4a0934cfded43788b816c1.
Full local whole/member readback passes63members; native upload success plus separate
ID/name/size/parent acceptance. Cloud bytes not downloaded; MD5 not exposed by metadata.
Matching unpackedHDD copy underfinal-research-20261018/terminal-summary passes member hashes.
Retrieval: download indexed Drive file to ignored path; verify archiveSHA, extractMANIFEST.json
and named members, verify each size/SHA. This partial ZIP contains no bulk model/raw bytes;
bulk archive acceptance and final event-task removal are still pending, not claimed complete.


PR301 local archive verificationOctober18,11:48UTC (bulk cloud acceptance pending):
Five archives,98,428,284,869bytes/1468ordered64MiB transport parts, full every-member
local readback and matching unpackedHDD members pass; all five archival guards pass.
Source42acb48339b9347e19eab3754a5c26f145d7291b. Exact whole archive hashes,
manifest hashes, nine model member paths/sizes/hashes and local destinations:
`docs/reports/hu200-capacity-cygnus-artifacts/archive-local-verification-20261018.json`.
Raw outcome bytes are preserved without reading final playing outcomes; scientific
work is owner-stopped, no retry. PR301 holds no compute lock after archiver exit.
As of12:03UTC,44parts/2.944GB accepted through native upload+independent metadata;
all19evidence parts accepted, full reconstruction/index receipts pending.
Remote bytes not downloaded; no remote hash-verification claim. Original files retained.


PR301 first complete model archive acceptedOctober18,14:31UTC:
Seed2026101302:429parts,28,766,826,829bytes, wholeSHA256
`c06fd34c7f98530cacdb8c320407674abb20caa186f901e10f0830a5fa60c1c1`.
Reconstruction manifest DriveID`1sGO5HlDCENvqavDDl1TNPApqGMxZzGFH`,
251003bytes/SHA256`f224333b46f9d5acc22d4bfdff0134b5b502044d5a51004fbac65bbe84400ea0`.
All part IDs/offsets/sizes/hashes/native confirmations and three model member pins:
`docs/reports/hu200-capacity-cygnus-artifacts/drive-seed-2026101302-archive-acceptance-20261018.json`.
Evidence archive19parts/1,266,666,621bytes likewise accepted:
`docs/reports/hu200-capacity-cygnus-artifacts/drive-evidence-archive-acceptance-20261018.json`;
reconstruction DriveID`13oulY17sB06P9prye55WKMlRtajJJGgh`,12255bytes,
SHA256`70b948b4658b14c6dc43c415f01737c24339100525e999f54f506ab16b60cfb3`.
Download the exact listed part IDs into a fresh ignored folder preserving names;
concatenate zero-padded part numbers in order, verify wholeSHA256, extract embedded
manifest and verify its pinnedSHA256, then verify each named model/member size/SHA256.
Native uploads plus separate cloud ID/name/size/parent acceptance pass; remote bytes
were not downloaded and no remote content-hash verification is claimed.
All source models/unpackedHDD members remain retained. Two unselected interrupted
cloud transport copies are retained and excluded from canonical reconstruction;
exactIDs/status in`transfer-scheduling-20261018.json`. The transient403 and bounded
successful same-part upload after backoff are in`drive-upload-rate-limit-20261018.json`.
Other model archives, final metadata/unpacked-copy receipts and task retirement pending.


## PR398 — final frozen river assessment: defer

[PR398](https://github.com/dberweger2017/CFR-NLHE-6max/pull/398), [proposal397](https://github.com/dberweger2017/CFR-NLHE-6max/issues/397), [report](docs/reports/river-three-lineage-assessment/results.md), [unchanged readout](docs/reports/river-three-lineage-assessment/results.json), [proof/source/model provenance](docs/reports/river-three-lineage-assessment/provenance.json), [costs](docs/reports/river-three-lineage-assessment/costs.json). Three frozen100BB10B policies,2,048 peer and4,096 call-pressure blocks each;221,184 initial hands independently replay and221,184 fresh byte-identical reproductions. All21,261 root values/profiles/work reproduce, zero exclusions/extra solves/reconstructions. All9 stages0, no scientific retry/failure. Separate one-sided three-test families: peer+2.75/+1.36/+5.69, adjusted lower−1.85/−2.93/+1.40; script−3.41/−0.73/−2.18, lower−8.05/−5.14/−7.02BB/100. One peer gate, zero scripted safeguards; no material harm established. Agreed project decision: defer candidate/resume blueprint progress, no extension/tuning/default change. Preserve prior adverse panels357/388/391/396.

Executed source930843ba019f067cf64343b1bdd6cea7b0040199; bundleSHA25610c437522a0eb6efaf05d8b279d77fa3815912f88affb40f17927e2340e8db4e; count-limit-only native rebuildSHA256d3c9047aa449f14ac5a341443239d714709183d70ed1409e8fc1937db3bff0f3. SoleCLIupperbound1,024→4,096; all other native bytes unchanged.120native tests/known-deal and alias qualification pass. Owner budget waiver preserved; prepared27b76d2a continuation never launched (`not-needed-original-complete`). All models/earlier inputs read-only and protected.08:13:40–13:06:59UTC Oct22,4h53m19 total; finalmeasurement/readout3h34m29, loading23m41, play/write3h08m27including16.600sinline evaluation;111.59sproof. Preparation+mainchildCPU7h24m31; sampled27.70GiB, CPU68/T1570°C, swapgrowth10.25MiBoverall. [All36tail blocks](docs/reports/river-three-lineage-assessment/tails.csv), [18physical-seat diagnostics](docs/reports/river-three-lineage-assessment/per-seat.csv); heavy tails/limited fixed-lineage inference retained.

**Archive pending/blocked before copying**, because `gh` is missing onbb128; [exact status/failure](docs/reports/river-three-lineage-assessment/archive.json). No verified cache, ZIP, member hashes, DriveID/receipt or cloud acceptance exists. Originals retained at `/home/dberweger/river-three-lineage-assessment-20261022`; use this original path for now. Intended cache `/research/PR-398-river-three-lineage-assessment/`, intended Drive `gdrive:PR-398-river-three-lineage-assessment/` are future destinations, not completed restore paths. No deletion or other PR-root copy. Source/config/pins/proofs/compact costs are public Git metadata; raw traces/models remainbb128.30-minute owner monitor ends at completed handoff; no merge authority398.

## PR400 — fixed three-player200BB feasibility complete

[PR400](https://github.com/dberweger2017/CFR-NLHE-6max/pull/400), [proposal399](https://github.com/dberweger2017/CFR-NLHE-6max/issues/399), [protocol](docs/nplayer-bb200-feasibility.md), [analysis](docs/reports/nplayer-bb200-feasibility/results.md), [unchanged readout](docs/reports/nplayer-bb200-feasibility/results.json), [all receipts/pins](docs/reports/nplayer-bb200-feasibility/provenance.json), [costs](docs/reports/nplayer-bb200-feasibility/costs.json), [post-completion readback](docs/reports/nplayer-bb200-feasibility/verified-readback.json). Owner accepted90minute pilot allocation; it completes16:56:09–17:19:49UTC Oct22 in1,420s/6,528.50childCPU-s. Frozen execution735e3d3b5f32de5913f50686cb3a861c18734037; sourcebundle40b8343cbd3225f48434cbd8f8685489c0a2a2558d537a695e01f122da488536, config36c4e69cd780dcdcac61279ca3eceea2603230b7f4fe9182857efc88b2e57b28. Three-player200BB freshseed2026102240001, unprunedfast16/eightroots/K50/fullaverages/parallelwriter/250Mfreeze recipe. Actual endpoints100,017,787/200,021,099/500,027,427 nodes,44,585,102/79,266,287/159,384,070entries, nofreeze/discards. Lastinterval4.77Mnodes/s; traversal102.28s/saves138.90s/threeprocesswall433.15s; export246.54s/audit252.50s; coverageprocesses324.82s including276.59sload and0.1261splay. [EndpointsCSV](docs/reports/nplayer-bb200-feasibility/endpoints.csv), [streetcoverageCSV](docs/reports/nplayer-bb200-feasibility/coverage.csv).

All121nativelib/200BBarenaexample/realK50qualification pass:1/16thread checkpoint and fresh/resumedcheckpoint/export/keyset identity; full-rowaudit; expectedcrossdepthrefusal exits2 with no forbiddenoutput (not a failure). All otherstages0; no scientific failure/retry/extension. Final159,384,070rows audit,3,072initial hands independentlyreplay and3,072byteidenticalreproduction; additional48+48fixturehandsverify. FinalCPSHA704e35dd04d8290fc49c9d4505f6371bf0e8a50200e185c8881807ce727af625,5,457,867,989B; averageSHAff5e74b1ee6b8171f9207d44ad44b600a31c2cc6446c5f770b6ce6d13846b97e,3,281,260,304B; keyset9eb7365e89f8877630f081a6267531be325098125584cf1a94c5dc4cf4b5466a. Sampled19.13GiBoverall/13.31GiBtraining; CPU74/T1586°C, whole swapgrowth9.75MiB; no wall/RSS/disk/swap cutoff. Keys still grow0.267/node;33.15%rows zeroaveragemass and check-callriver42.3%missing are descriptive, no strength/readiness claim.

Next[fixed500M→1B mature-table proposal](docs/reports/nplayer-bb200-feasibility/next-allocation.md)/[arithmetic](docs/reports/nplayer-bb200-feasibility/next-allocation.json) is31m27scentral/**69m39s corrected reserve**,90minallocation. The original65m39s omitted the doubled120smetadata allowance; no measured result changes. Owner subsequently approves the fixed continuation inPR402 below. No full training/extra seeds/search/default/release/mergeauthority. All rawmodels/exports/massfiles/traces/source/build/resources retained at `/home/dberweger/nplayer-bb200-feasibility-20261022`; prior398sourceobjects/venv andK50protected asread-onlydependencies. No archivecopy/upload/Driveacceptance/deletion. Intended futurecache `/research/PR-400-nplayer-bb200-feasibility/`, intended Drive `gdrive:PR-400-nplayer-bb200-feasibility/` are not completedrestorepaths; use originalroot until verifiedarchival. No newtimer; passivecompletionobserverfinished.


## PR402 — approved fixed 200 BB 500M→1B continuation running

[PR402](https://github.com/dberweger2017/CFR-NLHE-6max/pull/402), [proposal401](https://github.com/dberweger2017/CFR-NLHE-6max/issues/401), [protocol](docs/nplayer-bb200-maturity.md), [status](docs/reports/nplayer-bb200-maturity/status.md), [exact launch/source/config/authorization/test/resource receipts](docs/reports/nplayer-bb200-maturity/launch.json).
Owner accepts one fixed90minute continuation; corrected69m39sreserve includes all metadata, central31m27s. Sourceb0af16114d1e608159ed2a17118860e4a9414fe4/config4c5b60e14c87dae33689b9ff7364ca183609c4dcd9382ce5bda5f221a6059b65, supervisor842044 launches18:22:56UTC Oct22. Seed2026102240001 continues exact verified PR400parentSHA704e35dd04d8290fc49c9d4505f6371bf0e8a50200e185c8881807ce727af625 from500,027,427nodes to1B only. Same16threads/eightroots/unprunedK50/fullaverages/250Mfreeze/qualified binaries; no native rebuild or repeated500Mscience.11focusedtests pass onbb128; all native/source/input/readback pins pass.18:23:26UTC loadingparent; CPU56/T1544°C, nofailure orobservedswapgrowth. No result or strength claim yet.

Four fresh128-block script fields/3,072initial+3,072reproduced hands, allinitialindependentlyreplayed, one export/full-rowaudit. Report freeze/discards/keymass/streetcoverage and completecosts, then judge250Mcapacity for a declared campaign; no more automatic cost pilots/fulltraining/seeds/search/default/release/merge. Thermal-only90CPU/100T15/missingfinite sensors; no wall/RSS/disk/swap cutoff. Passive completionobserver only, no timer. Originals at `/home/dberweger/nplayer-bb200-maturity-20261022`; PR400checkpoint/binaries/venv and398objects/K50 protected. Archivecopy/upload/acceptancepending, no deletion.


PR402 correction after successful training: [full preserved failure/training/resource/freeze and completion-source receipts](docs/reports/nplayer-bb200-maturity/training-and-correction.json). Nativeprocess0 reaches1,000,008,098nodes,250,002,537entries,freezeiteration38,253;100-iterationtelemetrybrackets959.895M–962.122Mnodes,all19frozenobservationssameentries.114.80sactive/129.26ssave/467.20swall,20.73GiBsampledRSS,CPU73/T1584°C,noswapgrowth. Newcontroller exact-cap assertion was wrong: nativeapply freezesafterwholeiteration>=threshold and nativecheckpointreaderaccepts>=cap. Originalfailure/source/checkpoint/status remainunchanged. Completion-onlysourcea6ff4cce162c1a5a04322475cce11177f7131215,13focusedtests pass onbb128; exactsavedCPSHA55d89c553ba1756eac1af117847b30e8b18e4f901afba942ee5a906bc00249ad revalidated. One-useclaim/unchangedcounts/roots/nativeplayer/inputpins gateonlyoriginalunstartedexport/audit/coverage/proofs, no training invocation/retry. Outputcompletion-v1/supervisor842477 launched18:35:04UTC;18:35:32exportactive,CPU51/T1549°C,nofailure. Finalcoverage/capacitydecisionpending; originalarchivepending/protectedinputsretained.


## PR402 — completed fixed 200 BB maturity; capacity candidate, not strength

[Final analysis](docs/reports/nplayer-bb200-maturity/results.md), [unchanged precomputed results](docs/reports/nplayer-bb200-maturity/results.json), [compact receipts](docs/reports/nplayer-bb200-maturity/receipts.json), [source/input/failure provenance](docs/reports/nplayer-bb200-maturity/provenance.json), [closed SHA256/replay/reproduction proofs](docs/reports/nplayer-bb200-maturity/verified-readback.json), [costs/resources](docs/reports/nplayer-bb200-maturity/costs.json), [32 coverage rows](docs/reports/nplayer-bb200-maturity/coverage.csv), [table audit](docs/reports/nplayer-bb200-maturity/table-audit.csv), [fixed campaign proposal](docs/reports/nplayer-bb200-maturity/campaign-proposal.md)/[arithmetic](docs/reports/nplayer-bb200-maturity/campaign-proposal.json).

Science sourceb0af16114d1e608159ed2a17118860e4a9414fe4; completion sourcea6ff4cce162c1a5a04322475cce11177f7131215; originalconfig4c5b60e14c87dae33689b9ff7364ca183609c4dcd9382ce5bda5f221a6059b65. Final18:56:37UTC Oct22:1,000,008,098nodes/250,002,537entries; native whole-iteration freeze38,253 bracketed959.895M–962.122Mnodes. Original exact-cap controller failure/status/source preserved; one-use completion of unstarted stages, no training repeat. All9 scientific stages0, all250,002,537 rows audit;3,072initial hands independently replay and3,072reproduce byte-identically. CPSHA55d89c553ba1756eac1af117847b30e8b18e4f901afba942ee5a906bc00249ad (8,788,049,377B), averageSHA1f745e803c7dd00d1a32a11b35532780ab27091c163df0f26a9fcf3b26ec5dc2 (5,191,429,099B), keysetc37fdf1c6d0a2e92d6193ae285db4c990e5fbecd859c734a33268ae34d41bb11. No strength readout.

4.355Maddednodes/s;114.80sactive/129.26ssave/467.20strainprocess,396.02sexport/375.73saudit/504.32scoverage (424.92sload,0.1238splay),8.06sreplay. Disjoint stage sum1,751.34s; launch-to-complete2,020.66s includes269.33scontrollercorrection/handoff/validation/interstage overhead. ChildCPU7,751.34s once, excludes setup/publication/archive. Peak33.68GiB (training20.73), CPU74/T1587.5°C, no observed swapgrowth. Check-callriver134/490=27.3%missing vs prior214/506=42.3%, but different deals/policies/descriptiveonly; random15/45=33.3%,TAG0/40,pressure0/44 retained.33.42%rowszeroaveragemass is not playedfallbackfrequency; keygrowth censoredafterfreeze.250M defensible boundedresearchcandidate, not release-capacity proof. Propose fixed3B/10B across existing+twofreshlineages, no furthercostpilot;3h50mcentral/9h35mreserve model-only estimate excludes acceptance/conversion.30-gate200BBcount/root/effect/variance/power/budget declaration remains before confirming deals. No followup launched or mergeauthorized.

All originals/rawtraces/failure/checkpoints/sources remain `/home/dberweger/nplayer-bb200-maturity-20261022`; source snapshots archived without external Git alternates. PR400/398/checkpoint/binary/environment/K50 dependencies protected/read-only and not copied. [Owned archival state](docs/reports/nplayer-bb200-maturity/archive-status.json): currentown/openPR inventory checked, freshcache `/research/PR-402-nplayer-bb200-maturity/` copy/memberSHA/ZIP/deployedupload closeout underway, cloudacceptance pending receipt. Intended `gdrive:PR-402-nplayer-bb200-maturity/evidence.zip` not yet an acceptedrestorepath. No deletion or otherjobs/cachetools/settings changes. Passive science observer finished; no timer.

PR402 owned local archive now verifies: `/research/PR-402-nplayer-bb200-maturity/evidence.zip`,15,900,815,323B,SHA2566f927e16d5144f284ac7e710465351400aeee5f64514aca547790402aa777b52; embeddedARCHIVE-MANIFEST.jsonSHA2563fe335344719d06954c06ad72a4f861c111d640acf15a5e47a5e63c201c5da5d; all11,478membersSHA256readbackmatch. Uncompressedfilesatcachememberpaths; owningPR402open andopenPR371/344checkedbeforecopy. ExternalPR400/398/K50inputsnotcopied. OriginalNVMefilesretained,nodeletion. Deployedtoolupload/DriveobjectID+MD5receiptpending; `gdrive:PR-402-nplayer-bb200-maturity/evidence.zip` remains intended, not yet acceptedfallback. No remoteSHA/memberauditclaim.


## PR404 — accepted 200 BB model campaign qualified; main waits for storage

[PR404](https://github.com/dberweger2017/CFR-NLHE-6max/pull/404), proposal403, [protocol](docs/nplayer-bb200-model-campaign.md), [qualification/admission](docs/reports/nplayer-bb200-model-campaign/qualification.md), [receipt](docs/reports/nplayer-bb200-model-campaign/qualification.json). Owner accepts the complete 18-hour fixed allocation/counts; vacuum-cleaner agent will prepare 360 GiB free NVMe. At20:13:39UTC October22 actualfree206.40GiB; main has not started and no confirming hand is played. 28 focused Python tests,121 native library and6example tests pass (one existing ignored). All51 fixture stages returnzero;36real200BBcases432initial+432byteidenticalreproduction, all independently replayed; six full-row export/binary audits and checkpoint thread/resume/member parity pass. Sourcef11edfe5227882980f57925ab0ca93b3a2f790a7,855filepins,bundleSHA9ad072eb1aa04c1afd8277da5963a740b0b7e7f87fc52c9e224de10b5aef6b8d; exact config/build/proof/endpoint hashes inreceipt. No strength/capacity/release claim from tinyfixtures. Hostroot `/home/dberweger/nplayer-bb200-model-campaign-20261022`, source-v2/build-v1/qualification-v1 retained;PR400/402parent/binaries/environment/K50 protectedread-only. Fixedmain3B/10Bexisting+twofreshseeds and30gates10543104initial+repro stayaccepted. Mainreadyafteractualstorageadmission; no newtimer/cleanup/staging/upload/deletion fromthisagent. Owner-managed cloudcloseout pending; originalhostroot is current retrieval path, no completedDrivefallback claimed.


### PR404 main launched after owner storage-sequencing amendment

Owner authorizes "you can start now, the vacume cleaner is removing files as we speak" after successful qualification, superseding360GiBfree-before-start. Main launches October22 20:24:20UTC/22:24:20Madrid with206.40GiBfree, root `/home/dberweger/nplayer-bb200-model-campaign-20261022/main-v1`, supervisor847775. [Launch/amendment](docs/reports/nplayer-bb200-model-campaign/launch.md), [operator receipt](docs/reports/nplayer-bb200-model-campaign/launch.json), [initial process/resource snapshot](docs/reports/nplayer-bb200-model-campaign/launch-snapshot.json). Sourcef11edfe5227882980f57925ab0ca93b3a2f790a7, mainconfigSHA256cd6c47f9b13f5384f68f953f615aeae8310b6b1739b0cf1958c7388552a1b7ca, one-use amendedlauncherSHA25649cc8da32d7e0004822b34e29e5b5ffb150c385aac2198aec743e0b96680b617. First existingseed3B continuation loads verified1B parent; nofailure at20:25,CPU50/T1543.5C, startupRSS1.29GiB, no strengthoutcome. Allscientificcounts/targets/roots/threads/recipe/thermalstops unchanged. Mainadvancesautomatically; no duplicates/retries/extra hands/tuning. Owner-vacuumcleans/stages/uploads; protecteddependencies/originalsretained. Cloudcloseoutpending/noDriveclaim. Full7h51central/17h33reserve remains conditional completeworkflow estimate, no18hkill/default/release/mergeauthority.


## PR404 — completed three-lineage200BB family passes all30 acceptance gates

[PR404](https://github.com/dberweger2017/CFR-NLHE-6max/pull/404), [proposal403](https://github.com/dberweger2017/CFR-NLHE-6max/issues/403), [analysis](docs/reports/nplayer-bb200-model-campaign/results.md), [lossless settled readout](docs/reports/nplayer-bb200-model-campaign/results.json), [30gatesCSV](docs/reports/nplayer-bb200-model-campaign/gates.csv), [endpoint CSV](docs/reports/nplayer-bb200-model-campaign/endpoints.csv), [costs](docs/reports/nplayer-bb200-model-campaign/costs.json), [provenance/proof SHA256s](docs/reports/nplayer-bb200-model-campaign/provenance.json). Exact same accepted sourcef11edfe5227882980f57925ab0ca93b3a2f790a7/855pins, sourcebundle9ad072eb1aa04c1afd8277da5963a740b0b7e7f87fc52c9e224de10b5aef6b8d, mainconfigcd6c47f9b13f5384f68f953f615aeae8310b6b1739b0cf1958c7388552a1b7ca; original settled resultSHA6909662e4b2372c13981467723759ba5a37ffde7daa3899514e8d52c72c969b8. Committed JSON is lossless metadata reserialization, not the original file byte stream.

Three fixed seeds2026102240001/2026102261001/2026102261002 each3B/10B, K50/200BB/current menu/unprunedfast16/eightroots/fullfloat64averages/250Mfreeze. Six full-row export and binary audits, exact within-seed keysets. All49mainRC0, nine verified jobs,36cases,10,543,104initial+10,543,104byteidenticalreproduction, every initial independently replayed. All30 one-sided simultaneous95 Student-t/Bonferroni gates pass:24scriptprofit; three reciprocal mean oriented singleton improvements +79.66/+69.75/+78.25, adjustedlower+69.06/+56.94/+67.63; cyclic10B-minus-own3B vs fixedother3Bpair+77.02/+67.99/+66.06, lower+59.87/+58.57/+52.54 (margin−5, nohalving). No10B-v10Btournament/Nash/human/external/universal claim, oldPR357 adverse relative panels retained; absoluteprofit is a different criterion.

Main2026-10-22 20:24:20→2026-10-23 02:49:31UTC (04:49Madrid finish),23,110.69s/6h25m,stagewall22,936.32s/childCPU110,035.96s. Sixtrainingprocesses142.63min,exports43.67,audits41.17,conversion32.95,binaryparity32.57,native45.09,replay26.19,globalreadout17.99. Native load2,191.52s/play-write292.93s included in nativewall,63,096,974,958tracebytes. Peak27.95GiB,CPU75/T1592.5°C,minimumavailable94.39GiB/freeNVMe125.19GiB,swap362.66→437.41MiB. Hostcleanup concurrent/owner-only; no storage delta attribution. Prior build/fixture/report/archive excluded from main elapsed; original accepted18h allowance unchanged, no timekill. No failure/retry/extension/additionalhands/tuning.

[Seat/position intervals](docs/reports/nplayer-bb200-model-campaign/seats-positions.csv), [matched own-lineage positive/zero/missing lookup counts](docs/reports/nplayer-bb200-model-campaign/coverage.csv), [all-case policy misses](docs/reports/nplayer-bb200-model-campaign/policy-misses.csv). Check-call10Brivermissing16.75–17.09%,tablezeroaveragemass26.16–26.23% distinct quantities; cap remains real. Cross summaries omit positive/zero split; frozen readout lacks top-block/tailconcentration diagnostics, raw blocks retained/no tailrobustness claim. Onehost/threefixedseeds/cappedmembership/oneabstraction/menu and Student-t/rare-tail limitations.

All models/checkpoints/exports/binaries/mass files/proofs/rawtraces/source/qualification/partialhistory retained at `/home/dberweger/nplayer-bb200-model-campaign-20261022/main-v1` and parentroot; model and protectedPR400/402/K50/build/environment paths/SHA256s inJSON. Reuse exact originals read-only; no one-use controller restart. Owner vacuum-cleaner owns archival/staging/uploads; **pending, originals retained, no cache/Drive acceptance or deletion claimed**. No release/default/merge authorization inferred. No follow-up compute launched.
## PR406 — bounded four-player100BB M4 feasibility complete

[PR406](https://github.com/dberweger2017/CFR-NLHE-6max/pull/406), [proposal405](https://github.com/dberweger2017/CFR-NLHE-6max/issues/405), [protocol](docs/nplayer-four-player-feasibility.md), [analysis](docs/reports/nplayer-four-player-feasibility/results.md), [unchanged results](docs/reports/nplayer-four-player-feasibility/results.json), [qualification](docs/reports/nplayer-four-player-feasibility/qualification.json), [prospective quote](docs/reports/nplayer-four-player-feasibility/quote.json), [launch](docs/reports/nplayer-four-player-feasibility/launch.json), [resource/hash/proof readback](docs/reports/nplayer-four-player-feasibility/resource-summary.json), [freeze/lock release](docs/reports/nplayer-four-player-feasibility/freeze-and-release.json), [endpointCSV](docs/reports/nplayer-four-player-feasibility/endpoints.csv), [streetCSV](docs/reports/nplayer-four-player-feasibility/street-coverage.csv). Owner proposed roughly1h subjectqualification; measured17m46central/33m56reserve and4.47GiBforecastvs6.85GiBavailable admitted the unchanged fixed25M/50Mscope. No unquoted large run.

Frozen source6637a70e28a7349067f7ea8291c72264b0986c92/bundleSHAb07b40d50782f153d5ca300501e523bfc4c0b4ed0aab0d1d9308b7a12a0c4ef3, mainconfigSHAa9507ef317ab546cd72d539d198ea6e6c3b750867ff1b01108eab6d614130bf5, source/binary/engine/K50 pins inreceipts. Main freshseed2026102240601,4players100BB/currentK50/unprunedfast10/eightroots/fullfloat64averages/parallelgzip/20Mfreeze.25,010,502nodes/13,691,524keys then50,020,943/20,007,998;freezeiteration1933 bracket37,032,026–38,990,087nodes,wholeiterationovershoot7998valid. All12mainstagesRC0/no failure; main21:36:31–21:39:23UTC October22,171.42selapsed/169.42sstages;qualification95.89sstages/~97.88scontroller. Sampledpeak3.208GiB,nominalthermal/pressure1/zeroswapgrowth. Active3.54/3.80s,7.07/6.58Maddednodes/s; shortsmalltable/cappedratesnotmature orbb128 estimates.

Sixfocusedcontroller+121nativelibtests,128independent4-playerenginefixtures,thread1/10andfresh/resumecheckpointbyteparity,fullrowexportaudits PASS. All33,699,522mainexportrowsaudited;128initial4-playerhands+128byteidenticalrepeat independentlyreplayed,one sharedweighttable/fourpolicyinstances/allbuttonpositions;72+72qualificationhandsalsoverified. No strengthreadout, payoffselection or longercontinuation. Riverlookupcoverage uses tiny9/18decisionpanels,differingdeals; no trendclaim.20Mcapcensorsgrowth/notnatural saturation; no matched3-playercontrol. Exactsource/CP/policy/tracehashreadbackpasses; finalresultSHA7e0f51220a34b547719e06d7af72727c9c02e195f070dc0a4f95881d98cefa61.

Allrawmodels/exports/mass/traces/source/build/qualification retained on M4 `/Users/dberweger/Local/nplayer-four-player-feasibility-20261022` (source-v1/qualification-v1/main-v1). This is the current retrieval path. Bothnormal `~/Local/.hu20-m4-research.lock` andowned `/tmp/cfr-four-player-feasibility.lock` verifiedfree; PID14634exited. No otherjobs/PR404/371/environments changed. Owner-managed staging/archive/Driveacceptance pending; no transfer/deletion/newtimer or completedcloudfallback claimed. No merge/release/default authority or automaticfollowup.

## PR408 — combined five/six-player 100 BB M4 feasibility complete

[PR408](https://github.com/dberweger2017/CFR-NLHE-6max/pull/408), [proposal407](https://github.com/dberweger2017/CFR-NLHE-6max/issues/407), [protocol](docs/nplayer-five-six-feasibility.md), [analysis](docs/reports/nplayer-five-six-feasibility/results.md), [unchanged results](docs/reports/nplayer-five-six-feasibility/results.json), [qualification/source/binary/engine pins](docs/reports/nplayer-five-six-feasibility/qualification.json), [prospective quote](docs/reports/nplayer-five-six-feasibility/quote.json), [launch](docs/reports/nplayer-five-six-feasibility/launch.json), [resource/file/hash/lock proofs](docs/reports/nplayer-five-six-feasibility/proofs-and-resources.json), [pre-freeze/censored progress](docs/reports/nplayer-five-six-feasibility/training-progress.json), [endpoint CSV](docs/reports/nplayer-five-six-feasibility/endpoints.csv), [street CSV](docs/reports/nplayer-five-six-feasibility/street-coverage.csv).

Fixed fresh seeds2026102305001/2026102306001, sequential five then six,100BB/K50/unprunedfast10/eightroots/fullfloat64averages/parallelgzip/20Mfreeze. Source37cf758f6b8bb1d246a09863c3d5dd54f4f8361a, bundleSHAf220108d5c41dc761bd060d0b1022992882738a1e406ca0fe8d501db6ec4ed44, combined finalreadoutSHAdba1591a66a4feadccb25ff79bff7d7ae7506162e54b1c97c8d4379e2202f70b. Qualification198.28s; shown-before-main combined quote1450.87scentral/2703.45sreserve fits3600s. Main supervisor18794,22:35:29–22:41:29UTC October22,359.46selapsed/354.25sstages/1107.07childCPU-s. All24main/46qualification stagesRC0, no scientific failure/retry/extension. Read-only collector's initial older-Python error corrected with pinned3.11; no science reran.

Five-player25,000,508nodes/14,753,432keys then50,007,287/20,006,770; freezeiteration1829 bracket33,837,795–35,713,752nodes. Six-player25,010,759/15,520,261 then50,015,901/20,002,527; freezeiteration1959 bracket31,442,336–33,214,235. Whole-iteration overshoot valid, capped growth censored/not saturation. Main peaks3.04/3.06GiB; nominal thermal state, pressure1, no observed swap growth. Active windows3.84/3.99 and4.19/4.26s are small-table, not mature/bb128 estimates. Full70,282,990main rows audited,240initial+240byte-identical reproduced policy hands independently replayed;180+180qualification hands,256engine fixtures,121native tests perbuild and1/10thread/fresh-resume checkpoint bytes pass. Tiny river misses7/8 and4/4 at50M are descriptive, no strength/coverage-adequacy claim. Table-wide zero-average mass is not played zero-mass fallback; the latter is not separately instrumented.

Raw files retained on M4 `/Users/dberweger/Local/nplayer-five-six-feasibility-20261023` (source-v1/qualification-v1/main-v1); use this original path for retrieval. Both research locks verifiedfree/sourceclean, all retained CP/export/trace file SHA256s readbackmatch. Source clone's shared Git store `~/Local/hu200-river-search`, read-only engine venv and K50 remain protected until standalone source archival. Cleanup/staging/uploads/Driveacceptance owner-managed pending; no accepted cache/ZIP/cloud retrieval path or deletion claimed. PR404 and all other jobs untouched. [Four-player candidate campaign draft](docs/nplayer-four-player-campaign-plan.md) is preparation only, not a launch/default/release/merge authorization.

## PR412 — v0.6.1 release preparation qualified; publication pending

[PR412](https://github.com/dberweger2017/CFR-NLHE-6max/pull/412), based on actual
PR404 merge `bbb71f408db6b1964541e22978628f8c60105313`.
[Qualified preparation](docs/releases/v0.6.1/verification/qualification.md),
[compact source/build/model/part/runtime/resource receipt](docs/releases/v0.6.1/verification/qualification.json),
[exact prepared manifests](docs/releases/v0.6.1/manifests/),
[42 part SHA256s](docs/releases/v0.6.1/PART_SHA256SUMS),
[model/dependency/research provenance](docs/releases/v0.6.1/MODEL_MANIFEST.json).

Frozen implementation `61585713154124802de9b434b04797e05f8a54e8`; all three qualified
PR404 10B binaries retained byte-identically. One-pass splitting and independent
ordered-stream reconstruction match all whole-model hashes, followed by native
loading of the pinned originals. No redundant whole-file copies or conversions.
All 36 integration hands pass restricted sizing, privacy, chip conservation and
replay before/after restart; one shared weight table per seed. Eleven stages RC0,
12m49.94s wall, sampled14.66GiB, CPU56°C/VRM59°C, unchanged swap, no failure/retry.
This adds no strength evaluation to PR404's 30-gate acceptance.

Active original output/retrieval path:
`bb128:/home/dberweger/v061-release-preparation-pr412-20261023/qualification-v1/`.
Model parts/manifests/checksums are `bundles/SEED/`; private journals `runtime/SEED/`;
raw measurements/resources/build/result and a hypothetical empty-release asset
plan remain there. Separate self-contained source checkout `../source`, controller
`../qualify-v1.py`, exact controller/build/result hashes in the compact receipt.
42 parts total42,918,983,478B; 52 planned GitHub assets total42,919,046,577B, excluding
existing hash-pinned v0.5.3 K50 dependencies. Rebuild only into fresh paths using
`scripts.build_v061_bundle` with the pinned source and PR404 original model paths
in the manifest; no training/conversion is required. This original host path is
the current restoration source; no accepted Drive fallback exists for this output.

PR412 is open: protect its source/output root and PR404 candidate binaries/mass/
checkpoint/export/trace/source/build dependencies, PR400/402 parent/environment,
K50 and existing PR369/371 release work. No research original moved/deleted,
no HDD staging, release-asset upload, archive or Drive acceptance claimed. Owner
vacuum-cleaner owns future research archival/storage receipts. Release-asset
upload remains a separate explicit owner decision. Do not tag/publish/merge or
replace defaults automatically. Both compute mutexes are released.

## PR410 — paired arena engineering; final-source qualification pending

[PR410](https://github.com/dberweger2017/CFR-NLHE-6max/pull/410), proposal409,
[protocol](docs/nplayer-paired-arena.md), [report/readiness](docs/reports/nplayer-paired-arena/results.md),
[initial results](docs/reports/nplayer-paired-arena/initial-results.json),
[initial source/model configuration](docs/reports/nplayer-paired-arena/initial-configuration.json),
[proof/resource/failure provenance](docs/reports/nplayer-paired-arena/initial-proof-summary.json).
Initial source5b09752e/native857437a7 qualifies all53stages in303.38s,600initial+
600reproduced hands,480serial, six self cases exactly zero/byte-identical,
3326independently audited model lookup tags,36legacy three-player hands matching
base and independently replaying. Peak5.60GiB, nominal thermal/no swap growth.
Final native source6287b619 passes121library/8paired-example tests; latest
orchestration sourcef6cfa7a5 is prepared but not fully fixture-qualified. Test
naming collision/build-dev-v2 and conservative prelaunch admission decline/
qualification-v2 retained; qualification-v3 prepared before two SSH timeouts.
No final launch assumed, no training/strength/release/default/merge claim.

All originals at M4 `/Users/dberweger/Local/nplayer-paired-arena-20261023`;
existing PR406/408 models/mass/source, engine venv, K50 and shared Git dependencies
remain protected. Archive/staging/Drive acceptance owner-managed pending; no
completed cloud fallback or deletion. PR404/bb128 unchanged. Reconnect, inspect
launch/status before any one-use execution, complete final proof barriers and
publish final-source receipts before ready-for-review.


## Four-player100BB candidate preparation — no main run yet

[Proposal411](https://github.com/dberweger2017/CFR-NLHE-6max/issues/411), [protocol](docs/nplayer-four-player-candidate.md), [reproducible full quote](configs/research/nplayer-four-player-candidate.json). Freshseed2026102341001,fixed3B/10B,currentK50/v1/unprunedfast16/eightroots/fullfloat64averages/250Mfreeze. Eightfixedfields4,096blocks/all24permutations,1,572,864initial+same reproduction; focal-only3Bvs10B againstfixedthree3Bprimary plusscripts/mixed. One eight-test one-sided95family, primarylower>0/scriptslower>−5. Development, not v0.7 release acceptance. Counts/roots/margins/power scenarios prospective. 4h14central/9h34reserve/proposed10h includes models/conversion/arena/replay/readout/report.147.13GiBfree scenario vslast125.19GiB; ownercleanerowns space/staging/upload. Qualification relocatedtobb128becauseM4offline, freshtinyfixtures/sourcebinding required; original PR410 M4 evidence/failures remain unchanged. Local19tests pass; build/real-engine preflight pending. Main not launched/budget-admitted; protected400/402/404models/build/environment/K50 readonly, originals retained, no archive/Drive claim. No new training-strength result, merge/default/release or follow-up authority inferred.


PR413 preflight admission: [readiness](docs/reports/nplayer-four-player-candidate/readiness.md)/[receipt](docs/reports/nplayer-four-player-candidate/readiness.json). Frozen6adc28ce/bundle9a6db8efe7107b42566753d17120de6f6eae906f78b23406bde1c29c354b4b2b;10:25:27UTC dispatch refuses normal research mutex held by v0.6.1 qualifier864834. No build/qualification/main directory or model/arena/training work created. Original source/driver/admissionfailure retained at `/home/dberweger/nplayer-four-player-candidate-20261023`; no automatic retry or lock bypass. Local19+8regressiontests pass, real bb128 fixture pending. Proposed10h/main147.13GiB storage not admitted, owner cleaner responsible. No M4 wait, no archival/Drive/deletion claim.


### PR413 qualified and main launched under owner storage amendment

Owner "approvfed" accepts complete10h planning allocation; "sotrage is beling cleared out, but you can get started" supersedes147.13GiBbeforelaunch. [Launch/forecast](docs/reports/nplayer-four-player-candidate/launch.md), [operatorreceipt](docs/reports/nplayer-four-player-candidate/launch.json), [source/config/firstsnapshot](docs/reports/nplayer-four-player-candidate/launch-snapshot.json), [qualification](docs/reports/nplayer-four-player-candidate/qualification.json), [amendment](docs/reports/nplayer-four-player-candidate/owner-amendment.json). Samefrozen6adc28cea5fe29008766142ae5b9af01ef1e0067/864pins/bundle9a6db8efe7107b42566753d17120de6f6eae906f78b23406bde1c29c354b4b2b. Build54.49s/native121lib+8paired+1legacy(oneexistingignored)/19Python;56qualificationstagesRC0,155.20childstagewall plusvalidationoverhead,768initial+768repeat allfieldhandsreplay; full-row export/binary/keyset/1-16thread/fresh-resume/serial/gzip-binarypayload/selfzero/mass/legacy20-100-200proofs pass. Source tag sample2950decisions/10positive/0zero/1161missingdistinctkeys; no playedzeroexample claim. QualificationresultSHA0602825a7d3d27ebb27584a5bc83c2f6c9b06f9f46f77eeec4927debf25267c0. Initialmutexblockedfailure/source/logs retained; no science duplicated.

Main root `/home/dberweger/nplayer-four-player-candidate-20261023/main-v1`, supervisor872177,launch11:04:42UTC/13:04Madrid October23,83.98GiBfree actual. ConfigSHAf3be3047b3c1b5fb781fa5d3e8c41e43ba7a57cf54a74672f8a5125b2f03cd9c. First13:06Madrid snapshot390,823,903nodes/146,140,094entries/80.798active seconds,prefreeze,CPU61/T1570°C,11.49GiBRSS/no failure. Counts/targets/roots/seed/recipe/threads/thermalstops unchanged. Healthyonecompactstatuscheck/nooutcomesbeforeglobalproofbarrier; no restart/extra hands/tuning. Initial17:00–17:30Madrid resultforecast conditional; approved10hincludesalreadyspentbuild/qualification/report, notreset and nottimekill. No timer/observer/cleanup/upload created. Owner cleaner alone stages/uploads; all source/models/rawtraces/protected400/402/404/K50/venv/binaries retained, cloudacceptancepending/noDriveclaim. No release/default/merge or automatic next-player allocation.


### PR413 four-player100BB development campaign complete — primary passes, safeguards unpassed

[Report](docs/reports/nplayer-four-player-candidate/results.md), [compact result/provenance/costs](docs/reports/nplayer-four-player-candidate/results.json), [panels](docs/reports/nplayer-four-player-candidate/panels.csv), [coverage](docs/reports/nplayer-four-player-candidate/coverage.csv), [seat/position](docs/reports/nplayer-four-player-candidate/seats.csv), [tails](docs/reports/nplayer-four-player-candidate/tails.csv), [costs](docs/reports/nplayer-four-player-candidate/costs.csv). Main-v1 completes October23 13:05:16UTC/15:05Madrid,2h00m34s,37stageRC0/no failure/no retry. Freshseed2026102341001, fixed3B/10B,250,003,053 identical keys/freeze40389 near824Mnodes. Eight4,096block/all24permutation fields,1,572,864initial hand instances independently replayed plus byte-identical reproduction. Trained primary+53.85BB/100, family95lower+25.35; allseven scripted/mixed safeguards unpassed, random−56.03/random+TAG−35.07 adverse, not seven demonstrated losses. One seed/development only, no release acceptance/extension/default change. Focal10B check-callriver miss96.19% versus trained3.36%; table-wide zero mass24.75%, distinct from played fallback.

Frozen source6adc28cea5fe29008766142ae5b9af01ef1e0067/864pins, bundle9a6db8efe7107b42566753d17120de6f6eae906f78b23406bde1c29c354b4b2b, configf3be3047b3c1b5fb781fa5d3e8c41e43ba7a57cf54a74672f8a5125b2f03cd9c. Complete hostresultsSHAef35893dc09968c2b9212ef3dd20df7e290ffe94b3d592a5a160583ae1271cc0; GitJSON is a documented compact derivative, raw block arrays remainhost. BaselineCPfee9cc669a5401a54de7d8b901066233b049505f001ddabd6f74724aade07676; candidateCP2071d1e7fcbf3294942a978cc01ca8c817b4174f3bdedda072758d68c08bd2a1. Full model/export/binary/mass/keyset/environment/K50/proof pins in compactJSON. Initialmanifest6baf0cf39f681bd6898deb71aaf2a320058d4a780a616e4db1b4a56bb8b0719b, repeatmanifestb5e0ced463f5c148de7db56d3948bc5dae9864ab84189644a65178fab5ddb190. Existing qualification and failed pre-build admission retained; source unchanged by reporting.

Retrieval `bb128:/home/dberweger/nplayer-four-player-candidate-20261023/` withsource-v1/build-v1/qualification-v1/main-v1; endpointsmain-v1/baseline-train.gz,candidate-train.gz, initial/repeattracesunderarena-initial/arena-repeat. Logical traces13,613,967,004bytes. All originals/partials/source/dependencies protected, including400/402/404/K50/build/venv. Archive/cache/Drive acceptance **owner-managed pending**; no verified alternative retrieval path/DriveID/receipt, no deletion/upload/move or remote audit claim. At13:06:24UTC normal mutex free/originalsupervisorexited,112.46GiBNVMe notreserved; owner cleaner notified, release priority over heavy cleanup. Read-only one-time completion notifier finished/collected, no new schedule. PR413 ready for owner review over PR410; no merge authority or automatic next experiment.


### PR415 fixed five-player candidate main launched

[Protocol](docs/nplayer-five-player-candidate.md), [componentquote](configs/research/nplayer-five-player-candidate.json), [56stage exact-source qualification](docs/reports/nplayer-five-player-candidate/qualification.json), [launch and coordination](docs/reports/nplayer-five-player-candidate/launch.md), [source/owner/config/progress receipt](docs/reports/nplayer-five-player-candidate/main-launch.json), [remaining-growth storage ledger](docs/reports/nplayer-five-player-candidate/storage-ledger.json). Owner"Start with the training, we are cleaning up while you do" authorizes fixed6hcompleteallocation/startat111.54GiBfree, superseding133.13GiBbeforelaunchwait. Main14:16:17UTC/16:16MadridOctober23, scientificPID888459/wrapper888364, exactsource6a01b327eb56c7678cb702e1c9106c98ba614699/874pins/bundle26b83becea886eb02c087e8b802f5f0a12b7ff7214ad7845518babf0bfb90024, mainconfigaafa94da23019db594cc305e6a96d735f2f04178fc5f171d52395dc4d345fe22. Seed2026102351001/5P100BB/unprunedK50/v1/fast16/eightroots/fullaverage/250Mfreeze, fixed3B/10B,8fields4096blocks10balancedseatings/655360initial+repeat/allinitialreplay. First51.009Mnodes/29.134Mentries/10.616active s,CPU51/T1544.5,nofailure; no interimstrengthoutcome. One lineage/development only, no extension/tuning/release/default/search/replication/merge.

Ownercleaner alone manages specificallyauthorizedthreePR404baselinecheckpointcopied-first/SHAverified/HDDlink relocation;415doesnotreadtheseolder3Bbytes. Allfinal10B/models/exports/K50/runtime/source/proofs andwhole415rootprotected. Remaininggrowthscenario subtractsalreadyretainedmainpayload; release scratch separate,133.13GiBnotlivefloor; manualheadroomnotnewguard. OnlyCPU90/T15100/missingnonfinite/ownerSTOP/mutex/correctnessstops, no time/RSS/disk/swapkill. Archivependingoriginalsretained/noDriveclaim; no copy/move/delete/uploadbythisagent. No timer/poller/observer/newmachine/scienceretry; allstagesautomatic. Initial19:00–19:30Madridcompleteforecastconditional, accepted6hincludespriorqualification/report/notreset. All bootstrap/admission/qualificationhistoryretained. Rawretrievalbb128:/home/dberweger/nplayer-five-player-candidate-20261023/{source-v1,build-v1,qualification-v1,main-v1}, verifiedalternateretrieval/cloudreceiptpending.


### PR415 — verified five-player development closeout

[All eight panels and analysis](docs/reports/nplayer-five-player-candidate/results.md),
[compact provenance/result](docs/reports/nplayer-five-player-candidate/results.json),
[panels](docs/reports/nplayer-five-player-candidate/panels.csv),
[seats/positions](docs/reports/nplayer-five-player-candidate/seats.csv),
[full lookup counts](docs/reports/nplayer-five-player-candidate/coverage.csv),
[street support](docs/reports/nplayer-five-player-candidate/support.csv),
[tails](docs/reports/nplayer-five-player-candidate/tails.csv),
[costs](docs/reports/nplayer-five-player-candidate/costs.csv),
[release-overlap final context](docs/reports/nplayer-five-player-candidate/release-cost-context.json).
Completed2026-10-23 16:10:16UTC/18:10:16Madrid;37mainstagesRC0,
655,360initialhands independentlyreplayed +samebyte-identicalreproduction,
8fields4096blocks/10balancedseatings. Primary+74.0483/lower+31.3530 passes;
pressure+44.1459/lower+11.1031 passes relative−5 safeguard; sixothersunpassed.
Random−84.1070/random+TAG−37.4573 adverse; pressureabsolute−10.2501 imprecise.
No release acceptance; frozen direction review-scripted-exploitation-tradeoff-before-replication.
One seed/ancestorfield/twocircularorders, noNash/generalstrength/causalcapacityclaim.

Source6a01b327eb56c7678cb702e1c9106c98ba614699/874pins,
bundle26b83becea886eb02c087e8b802f5f0a12b7ff7214ad7845518babf0bfb90024,
mainconfigaafa94da23019db594cc305e6a96d735f2f04178fc5f171d52395dc4d345fe22,
fullhostresultcdf3d1430b216afdbe28f4d9728f8668f76cd6e42932cb7f6f2e25902a3306be.
GitJSONcompactderivative omitsblockarrays, addsmetadata; notbyte-identicalhostcopy.
Exactkeyset07d7d3bc561ac8f0991ba41b45efd0f9800c5e31bd05d7719eb252e7df584a6f,
250,000,979keys/freezeiteration26597/~576Mnodes. Endpoint3BcheckpointSHA
71e3a59c2e94deef67f4d95861694a4340c8d593b6abb72be7619bc2f029c3bd;
10B61e5dc20a493ad28418beabb03936c1d53f59e05944716fd7d83a75978ab09ef.
Allmodel/export/binary/mass/K50/env/manifests/replay/sourcepins incompactJSON.
10Bcheck-callriver16,726/16,728missing; additionalnodesdonotexpandmembership.

Retrievaloriginalrootbb128:/home/dberweger/nplayer-five-player-candidate-20261023/
(source-v1/build-v1/qualification-v1/main-v1). Endpointsbaseline-train.gz/candidate-train.gz;
rawtracesmain-v1/arena-initial/,arena-repeat/;7,200,574,062logicalbytes combined.
Keepalloriginals/failures/partials/source/protected400/402/404/413/K50/sharedvenv.
Archive/cache/Drive acceptance **owner-managed pending**; no accepted alternate
retrieval path/DriveID/receipt/deletion/upload claimed. Owner cleaner's separate
three oldPR4043Brelocations begin after maincompletion, receiptpending.

Actualmain6839.30s,childCPU39019.61s,workerRSS27.74GiB/CPU74/T1591°C.
Owner-approved release overlap883.067s at15:44:54–15:59:37UTC recorded separately;
PUBLICATION-RECEIPT SHA101f9fc52c268a3ce81858ac397b3e4543f9dbc2f8b101cba57d96c5f180e11a
independently verified. No causal speed correction; notisolatedbenchmark.
One-use releaseexceptionconsumed/finished, no remainingbypass.
Original415PIDexited,normalmutexinode46/noholders; release/cleaner notified.
No timer/observer/extra experiment. PR415readyforreview; no mergeauthority exercised.


### PR417 — six-player trajectory launched after exact qualification

[PR417](https://github.com/dberweger2017/CFR-NLHE-6max/pull/417),proposal416,
[protocol](docs/nplayer-six-player-candidate.md),[mainlaunch](docs/reports/nplayer-six-player-candidate/main-launch.json),
[139stagequal](docs/reports/nplayer-six-player-candidate/qualification.json),
[old five-player diagnosis](docs/reports/nplayer-six-player-candidate/five-player-diagnosis.md),
[diagnosticaggregates](docs/reports/nplayer-six-player-candidate/five-player-diagnosis.json),
[contributions](docs/reports/nplayer-six-player-candidate/diagnosis-contributions.csv),
[reachedactions](docs/reports/nplayer-six-player-candidate/diagnosis-actions.csv).
Source128f021b8abb5c237574aeec9522592ec77a63d5/879pins/81nativefilesidentical415,
bundlecfa805bc44bb3feb9edb797205e5c7811e4dbb3c387acba1405417027341d70c.
Qualificationb96779d51160eaaf8a7534581160b15bd7dc75dc2432be1be679ff21e9732de7,
139RC0/1152physicalinitial+repeat/768distinct/5contrasts/8fields,
thread-resume/fullrow/binary/keyset/mass/serial/gzip/selfzero/legacy/additivity pass.
Main2026-10-23 18:37:07UTC/20:37Madrid,PID905725/controller899936,
configb7289278d33eb938694a56e7c275404b0b2c648fbb705aa208f961ba50b6b881.
Owner"you can start and I will organize the extra space" accepts12h planning
and startbelow240GiBfree scenario,actual119532957696Badmission. No livefreefloor,
no time/RSS/disk/swapkill; mainthermalCPU90/T15100/missingnonfinite unchanged.
Fresh6P100BBseed2026102361001/3B6B10B15B/unprunedK50v1fast16/250Mfreeze;
all5contrasts×8fields/4096blocks/12balancedseatings,40adjusteddevelopmentbounds.
2,359,296physicalinitial+same reproduce/1,572,864distinctinstances;
no six-player outcomes inspected, no release acceptance or automatic extension.

Diagnosis of EXISTING415initialtraces completes69.42s,allhashes/returns/coverage
reconcile: SHA f168de277f7af665137144299cb486d6dcd565c43a5438b0bd6cdc5e49590f5c.
First differences mainly at supportedpreflopstates; matched-state action changes
have different downstreamcontinuations, whole-hand contributions not causalvalues.
No newhands/rollouts/model loads; no changed six-player recipe following readout.

Retrievalbb128:/home/dberweger/nplayer-six-player-candidate-20261023/
source-v1/build-v1/diagnosis-v1/qualification-v1/main-v1. Preserve allpartials/
failures/sources/models/rawtraces/sharedK50/envlink+target/interpreter/legacy400
binary/404config. Ownercleaner manages approved storage actions and receipts;
no copy/deletion/upload bythisagent. Archive/Drive researchpayload acceptance pending,
no verifiedalternatepath/cloudreceipt claimed. Old413/415rawtraces/3Bcheckpoints
remain working original-path HDDlinks under ownerverifiedcleanercopies.
Newmainactive, normalcompute mutexheld; no timer/observer/subagent/newmachine.


### PR417 — verified six-player four-checkpoint trajectory

[Final report](docs/reports/nplayer-six-player-candidate/results.md),
[compact results](docs/reports/nplayer-six-player-candidate/results.json),
[all40 contrasts/gates](docs/reports/nplayer-six-player-candidate/comparisons.csv),
[absolute returns](docs/reports/nplayer-six-player-candidate/absolute-returns.csv),
[models/paths/SHA256](docs/reports/nplayer-six-player-candidate/models.csv),
[proof/completion](docs/reports/nplayer-six-player-candidate/completion.json),
[costs/resources](docs/reports/nplayer-six-player-candidate/costs.json),
[cleanup overlap](docs/reports/nplayer-six-player-candidate/cleanup-cost-context.json).
Main complete **2026-10-23 22:42:24 UTC /October24 00:42 Madrid**, 4h05m17s,
115/115 stages RC0. Source `128f021b8abb5c237574aeec9522592ec77a63d5`,
879 source/config pins; bundle
`cfa805bc44bb3feb9edb797205e5c7811e4dbb3c387acba1405417027341d70c`;
config `b7289278d33eb938694a56e7c275404b0b2c648fbb705aa208f961ba50b6b881`.
Raw settled result SHA256
`361e40b70f195d578592d1155738340917d753fdd2cbd3866236adee3bd3e5c1`.
All2,359,296 physical initial hand instances independently replay and reproduce;
1,572,864 distinct checkpoint/deal/seating instances. All48 initial trace files,
cross-job3B identity, full-row binary/mass/keyset parity and adjacent/direct
block-delta additivity pass. One seed2026102361001 /six-player100BB;
3B/6B/10B/15B /250,001,554 fixed keys, cap reached by~486M nodes.

3B→10B trained +46.19 BB/100 ordinary95%[+7.99,+84.38], adjusted lower−12.75;
3B→15B +44.00[+3.45,+84.56], lower−18.57; neither clears trained margin0.
10B→15B −2.19[−27.42,+23.04]. Six of40 gates pass, none of the five trained
contrasts. No release winner, Nash/seed reliability claim or automatic extension.
Retain all four checkpoints; support/exploitation review precedes more nodes or
release-lineage replication. All20,936 15B check-call river decisions miss;
trained river misses24.23%. Fixed membership, changed visitation and one seed
prevent causal capacity conclusions. Prior adverse panels remain.

Lookup positive/zero/missing distinctions are in
[128 focal rows](docs/reports/nplayer-six-player-candidate/lookup-coverage.csv),
[all identity/seat/position counters](docs/reports/nplayer-six-player-candidate/coverage.json),
[480 positional contrasts](docs/reports/nplayer-six-player-candidate/seats-and-positions.csv)
and [retained visits](docs/reports/nplayer-six-player-candidate/retained-support.csv).
Peak sampled family27.69GiB, CPU75/Thermistor15 93°C. Active traversal2739.87s;
loading/resume/save/export/auditing/replay/global costs separately reported.
Not isolated runtime: cleanup journal worker overlap5587.843s/payload5505.894s
includes waits/throttling/guards, not CPU or causal slowdown. Cleanup's final two
approved files ran23:05:38–23:08:59UTC, zero main overlap. All12 original paths
remain verified HDD links, 87duplicategroups complete, net129.559GiB NVMe recovery;
PR417 inputs unchanged. Final storage98.720GiB NVMe /19.248GiB HDD per cleaner.

**Archive pending, originals retained:** read-only original
`bb128:/home/dberweger/nplayer-six-player-candidate-20261023/main-v1/results.json`
(verify above SHA256; contains block arrays). Source/build/diagnosis/qualification/main
roots, all models/traces/partials/proofs, protected K50/env/interpreter/legacy400/
404config remain retained. No payload moved/deleted/uploaded by this task.
Cleaner metadata-only pass1 receipt accepted Drive ID
`1m4Yo17eexVc3oVfwEufa5MDzymz7Snmm`, 1,493,969bytes,
SHA256 `171f15a36976d9d0bc750e4ae25bfe08413e2898689797df0aef905b149e5dba`.
Final184-member metadata ZIP SHA256
`be9af8df6f5d906f9aa0ef538eecc31e9204efa0b73a2374897e2bca8fb7933d`
retained at `/research/.storage-receipts/approved-reclaim-PR417-20261023-final.zip`;
final metadata acceptance pending after two bounded API per-minute/project
rate-limit failures, not storage-capacity evidence. Research-payload Drive
acceptance is **not claimed**. Normal/study locks unheld; existing cleaner thread
notified at natural completion, no new observer/timer. PR417 owner review only;
no merge/default/release authority exercised.

## PR438 — fixed six-player conditional-action panel complete

[Report](docs/reports/six-player-counterfactual-m4/results.md) ·
[36 roots](docs/reports/six-player-counterfactual-m4/roots.csv) ·
[129 actions](docs/reports/six-player-counterfactual-m4/actions.csv) ·
[full readout](docs/reports/six-player-counterfactual-m4/results.json) ·
[verification](docs/reports/six-player-counterfactual-m4/verification.json) ·
[costs](docs/reports/six-player-counterfactual-m4/costs.json) ·
[provenance/retrieval](docs/reports/six-player-counterfactual-m4/provenance.json).
Frozen PR431 live-order10B against five check-call scripts; no player changes.
All36 roots ×64 discovery+2,048 held-out worlds, initial/repeat;544,896 branch
rollouts. Seven discovery-selected gains clear family95, all at missing rows;
none of22 positive-mass roots clears. All14 missing roots and129 action values
retained. No population-weighted strength or causal whole-regression verdict.

Owner accepted900s; measured qualification/main/recovery wrappers52.76s,
native model/K50 load11.710s, repeated continuation1.307s, sampled peak3.326GiB,
nominal thermals, swap1MiB. Producer source9709d9ae; native/repeat SHA256
`904f52bc28402e4c6cd83dba2cb6d90ae045ca8b6b9bb094022dc7f1ab61b768`.
Native main passed once. Original reporting-directory collision/failure retained;
reviewed/tested recovery source8fcfff6d ran only unchanged postprocessing.
Definitive M4 root `~/Local/six-player-counterfactual-m4-20261026/completion-v1/`;
original `main-v1/` and every partial/input/source preserved. Full results SHA256
`26658294d43ec372af08a4be52b5ce2221f2c6665a4acbc9383f01bb15d225da`.
[Historical qualification/quote](docs/reports/six-player-counterfactual-m4/qualification.md),
[calibration](docs/reports/six-player-counterfactual-m4/calibration.json) and all
three review receipts remain. Read ordinary evidence from retained M4 paths and
verify provenance before use; bb128/Drive cleaner archival pending. No payload
ZIP/Drive acceptance claim, extra worlds, automatic follow-up or PR434 outcomes.

## PR441 — three-player variable-stack qualification and fixed pilot

[Qualification report](docs/reports/nplayer-variable-stack-feasibility/results.md) ·
[pilot analysis](docs/reports/nplayer-variable-stack-feasibility/pilot.md) ·
[pilot results/proofs](docs/reports/nplayer-variable-stack-feasibility/pilot-results.json) ·
[all endpoint/tuple summaries](docs/reports/nplayer-variable-stack-feasibility/pilot-tuples.csv) ·
[all common-panel cells](docs/reports/nplayer-variable-stack-feasibility/pilot-common-panel.csv) ·
[all learning cells](docs/reports/nplayer-variable-stack-feasibility/pilot-learning-cells.csv) ·
[played support](docs/reports/nplayer-variable-stack-feasibility/pilot-played-support.csv) ·
[complete costs](docs/reports/nplayer-variable-stack-feasibility/pilot-costs.json) ·
[review](docs/reports/nplayer-variable-stack-feasibility/review.json) ·
[admission](docs/reports/nplayer-variable-stack-feasibility/pilot-admission.json) ·
[retention/proof pins](docs/reports/nplayer-variable-stack-feasibility/pilot-provenance.json).

Native source `4f3a9183`, supervisor snapshot `f76e42d0`, legacy baseline
`2474309d`; one 27-tuple 20/50/100 BB law and stack-owner key. Guarded qualification
81.04s, sampled peak 1.316 GiB; 160 library tests and all example builds pass,
four guard tests independently pass. Thread/resume/observer and legacy history/
live-order checkpoint AND average byte parity, all-row float64 and fixture replay
proofs pass. Owner then accepted the fixed 60-minute M4 allocation.

One fresh seed reached 5,001,133 /25,004,642 /100,008,602 nodes; 2,876,747 /
10,003,912 /10,003,912 retained rows. Pilot wall **141.45s**, guarded stage CPU
209.37s, sampled peak 2.76 GiB, nominal thermals, swap 1 MiB unchanged; main
retained bytes 2,559,581,416. Every row audited, 243 initial+243 repeated hands
independently replayed; all six replay barriers and seven guarded stages pass.
No scientific retry. Postscience collector system-Python incompatibility retained;
corrected metadata collection took 1.04s, no science repeated.

At 100M the same 3,074-observation panel has 1,541 positive /30 zero /1,503 missing
lookups; river 5/2/503 of 510. Cap freezes at iteration 2,029, between recorded
18.061M and 18.952M samples. Post-cap growth is censored; attempted watch deltas
include declined rows. No population coverage, mature speed, strength, release or
adoption claim. [Conditional next quote](docs/reports/nplayer-variable-stack-feasibility/next-allocation.json)
requires a selected/reviewed representation and explicit approval; nothing launched.

Entire M4 `~/Local/nplayer-variable-stack-20261026/` retains sources, baseline,
models, traces, watch data, logs and proofs. Original completion/config receipts
unchanged. Verify pinned payload/source/runtime files to restore; do not rerun
science for retrieval. Cleaner-owned bb128 staging/ZIP/Drive pending, no payload
acceptance or deletion claimed. Locks released; defaults and bb128 untouched.
