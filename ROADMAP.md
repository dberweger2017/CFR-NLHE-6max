# Roadmap

## Goal

Build a strong no-limit Texas Hold'em agent that plays by the selected table rules and sees exactly what a human in its seat would see. Six-handed play is the main target; four- and five-handed tables, changing lineups and unequal stacks are part of the design.

Playing strength is the measure of progress. A finished training run, a lower loss or a win against random opponents is useful evidence, but none of them shows the agent plays good poker.

Anything can be replaced: engine integration, algorithm, models, scripts, file formats. Keep useful regression scenarios and experiment records.

Earlier plans and results are in [docs/roadmap-history.md](docs/roadmap-history.md) and [docs/research-history.md](docs/research-history.md).

## Current position

**Published through [v0.6.1](https://github.com/dberweger2017/CFR-NLHE-6max/releases/tag/v0.6.1)** on October 23, 2026.
The [play guide](readme.md#install-and-play) lists the available tables.
The [December review](docs/reports/six-max-review/README.md) connects the
historical results with new M4 diagnostics. No player or release changed.

### What the experiments established

- **Four and five players.** Both 100 BB candidates improved over earlier
  checkpoints. The [four-player safeguards](docs/reports/nplayer-four-player-candidate/results.md)
  and [five-player support review](https://github.com/dberweger2017/CFR-NLHE-6max/pull/415) leave v0.7 open.
- **Six players.** With one short stack and five deep stacks, the lookup table
  still lacked a strategy for about half of postflop decisions and two thirds
  of river decisions. [Coverage study](docs/reports/openpoker-short-coverage/results.md).
- **Neural imitation.** A [fallback for missing entries](docs/reports/neural-policy-fallback/results.md)
  gained 15–34 BB/100 at deep six-player tables against uniform fallback.
  [Replacing the table outright](docs/reports/neural-policy-everywhere/results.md)
  lost 27–29 BB/100 at six players and 100 BB. Even [training on matching hands](docs/reports/neural-six-imitation/results.md)
  failed to establish non-inferiority.
- **Deep CFR.** [Run 1](docs/reports/neural-deep-cfr-scratch/results.md) showed
  promise on unequal stacks with one seed. At six seats and 100 BB it won
  398 BB/100 against random opponents, 229 less than the imitation model. [Run 3](docs/reports/neural-deep-cfr-run3/results.md)
  reduced prediction error with a larger network and lost 72 BB/100 to run 1
  in the final six-player 100 BB comparison. Keep the 0.5M-parameter advantage
  network as the research baseline. Release defaults are unchanged.
- **M4 diagnostics.** Per million nodes, fixed 100 BB sampling produced
  7.8 times as many deep six-seat advantage records. The one-update fits
  lost less than broad fits in complete hands but [trailed check-fold](docs/reports/six-max-review/m4.md#would-we-have-done-better-by-simply-checking-or-folding).
  In the [24-update pilot](docs/reports/six-max-review/pilot/results.md),
  the narrow band beat original in both fields and all seeds but trailed
  check-fold by 92 and 69 BB/100. Both preflop and postflop substitutions
  hurt the reference. [Replaying the saved policies](docs/reports/policy-mixtures/README.md)
  failed to recover the band’s gap to current play. Its opening swings
  persist on identical cards. In the [opening-value test](docs/reports/advantage-values/README.md)
  the band networks' assessment shifted 3.30 BB per opening opportunity
  while paired self-play returns shifted −0.06 BB. In [342 isolated fits](docs/reports/replay-sensitivity/README.md)
  replay retention had the largest pooled effect in the band, but no
  source dominated across seeds. In the [four-update experiment](docs/reports/multi-update-forks/README.md)
  self-play increased final opening disagreement in all three band histories
  relative to fixed streams. [Delaying self-play updates](docs/reports/delayed-self-play/README.md)
  increased order sensitivity in all three histories and gave no clear
  payoff gain. Keep immediate updates. [Facing a lone opening raise](docs/reports/facing-open/README.md)
  explained 5.32 of the 39.14 BB/100 deficit to check-fold on fresh
  adv1375 deals. [Replacing the first minimum raise](docs/reports/minimum-raise/README.md)
  with fold or check gained 27.80 and 15.78 BB/100 in the two fields but
  hurt strategy800. Keep the action available.
- **[Run 4](docs/reports/run4/README.md).** A 25% preflop quota improved
  mean returns by 27.44 and 14.00 BB/100 but missed the seed agreement
  requirement. Both averages lost to check-fold.
- **[Run 5](docs/reports/run5/README.md).** Separate advantage networks
  gained 16.40 and 26.52 BB/100 over a fresh shared baseline, improving
  four of five seeds per field. Both averages still lost to check-fold.
  Keep the split learner for research and prioritize postflop play
  before scaling. Trainer and release defaults stay unchanged.

### Open questions

Why did play deteriorate after roughly 1,200 iterations in run 3? Can the
smaller network hold up across independent seeds and opponent types?
[Target noise](https://github.com/dberweger2017/CFR-NLHE-6max/pull/490) is one hypothesis. New campaigns need a
proposal and budget under [the contribution process](CONTRIBUTING.md).

For the full sequence of experiments, see the [October–November research notes](https://github.com/dberweger2017/CFR-NLHE-6max/blob/ef7bb5c3c0a6a6d679c0a9499fc1fef70691284e/ROADMAP.md)
or run `git show ef7bb5c3:ROADMAP.md` in a full clone. Those notes include
superseded plans, river-search results and the original release criteria.

## Release milestones

The [readme](readme.md#limits-and-release-plan) summarizes the evidence behind the releases.

| Release | What it means |
|---|---|
| v0.4.0–v0.4.2 | Released for heads-up 20 BB. [v0.4.2 verification](docs/releases/v0.4.2/PUBLICATION.md) |
| v0.5.0–v0.5.3 | Released for heads-up 100 BB. [v0.5.3 verification](docs/releases/v0.5.3/PUBLICATION.md) |
| v0.5.5 | Released for heads-up 200 BB. The [original recipe](docs/reports/hu200-v055-slumbot-confirmation.md) failed on one seed. The [three-seed blend](docs/reports/hu200-v055-blend-confirmation.md) cleared the revised −50 BB/100 threshold against Slumbot. |
| **[v0.6.0](https://github.com/dberweger2017/CFR-NLHE-6max/releases/tag/v0.6.0)** (released) | Three-player blueprint play at **100 BB**. Search is not required. **Acceptance (owner-approved October 20):** three independently trained models, each confirmed on fresh held-out deals, must pass all three gates. **(1) Beats every scripted opponent:** the 95% lower bound is above zero against every scripted lineup, both two copies of one script and the mixed lineups. **(2) Beats its own earlier checkpoint:** lower bound above zero. **(3) Consistent across seeds:** cyclic cross-seed comparisons clear a non-inferiority margin. Improvement over the earlier checkpoint against each scripted opponent is not required. A protocol fixes the lineups, counts, roots, margin and pass chances before any confirming hand. |
| **[v0.6.1](https://github.com/dberweger2017/CFR-NLHE-6max/releases/tag/v0.6.1)** (released) | Three-player blueprint play at **200 BB**, with the same evidence requirements. |
| **v0.6.2–v0.6.4** | Room for validated three-player blueprint, training, inference and usability improvements before search. Each release keeps the existing evidence requirements. |
| **v0.6.5** | Three-player search on top of the blueprint, with a predeclared paired strength comparison and regression safeguards before adoption. |
| **v0.7** | Four and five players: a blueprint for each table size. |
| **v0.8** | Six players at 100 BB with basic playing strength: reliable profit against the existing scripted opponent pool (no rake). Confirmed on fresh held-out deals with at least two training seeds, fixed final checkpoints, and a 95% interval above zero for each seed; evaluation size and any multiple-comparison adjustment are declared beforehand. Requires a usable train/resume/export/evaluate workflow, correct rules, legal observations and verified recovery. |
| **v0.9** | The full table: four to six players, changing lineups, unequal stacks, 20–200 BB, opponent adaptation and a decision inspector. |
| **v1.0** | Lower-end professional standard, as defined in the [readme](readme.md#what-10-means), with independent seeds and a credible professional reference. |

From v0.5 on, every milestone is confirmed on fresh held-out deals with several independent training seeds and a declared evaluation size. No release relaxes a later milestone's criteria.

## Ground rules

- **Information:** the agent receives an immutable observation of what its seat legitimately knows — its cards, the board, every observed action and amount, legal action bounds, revealed cards and its own history with each player. It never sees other players' hidden cards, the deck, seeds, future outcomes or evaluator data. Training may use simulated payoffs and counterfactual branches as targets, never as inputs; search samples hidden worlds from legal beliefs, never from the real deal. Details: [observations](docs/observations.md).
- **Rules:** cash-game no-limit Hold'em under the profile in [docs/rules.md](docs/rules.md). Tournament rules, ICM, straddles, rake and multiple runouts are separate scope decisions, never silent approximations.
- **Architecture:** rules engine, session manager, agent (observation in, legal action out), solver/trainer, evaluation arena, search/adaptation — small explicit boundaries. Native code where profiling justifies it.
- **Evaluation:** paired deals, rotated seats, uncertainty over independent blocks, and fresh confirmation data. Approximate best responses (LBR) are weakness probes, not exploitability certificates.
- **Strength gate:** a change of default model or a claim of stronger play needs a predeclared paired comparison whose 95% interval clears zero on the primary benchmark, with scenario regression limits written down in advance and both statistical and practical effect sizes reported. Don't re-inspect one test set until something passes; multi-seed claims include training-seed variation.
- **Experiments:** each campaign declares its hypothesis, opponents, seeds, maximum cost and runtime, evaluation schedule, stopping conditions and decision rule before the main run. Numerical failures, information leaks, broken accounting, invalid play and resource exhaustion stop a run. Weak or inconclusive results are kept as evidence, never a reason to keep extending the budget. A positive poker result is not required before longer, budgeted training.

## How we work

[CONTRIBUTING.md](CONTRIBUTING.md) defines the branch, commit, PR, review and code conventions, the research-proposal process and the decisions kept by the maintainer. They apply to everyone, including the maintainer's own work.

Update the release milestones and Current position when work lands, keeping each entry short and moving detail into reports. This roadmap doesn't schedule unattended work.

## Help wanted

Open tasks for contributors, grouped by the compute they need. Comment on or open an issue before starting, so work isn't duplicated; [CONTRIBUTING.md](CONTRIBUTING.md) explains setup and the research process.

**No large compute**

- **Glossary.** A `docs/glossary.md` that explains the project's terms in plain language (BB/100, HU20/HU100/HU200, nodes, card buckets and K50, betting menus, translation, LBR, paired blocks, opponent-sampled average) and is linked from the readme.
- **Quick first check.** A documented test selection a newcomer can run in a few minutes, with its measured runtime, alongside the full suite.
- **Packaging.** A `pyproject.toml` with play and development extras. `requirements.txt` must keep its exact bytes, because historical opponent freezes pin them.
- **Web table.** Usability, accessibility and hand-history review in `apps/poker-web/` and `src/play_api/` ([play guide](docs/play-web.md)), without changing what a player can see.
- **Scripted opponents.** New tested styles in `src/arena/heuristics.py` that widen the evaluation panel.
- **Native trainer speed.** Faster training in `native/hu20-trainer/` with byte-identical checkpoints and parity tests.
- **External 100 BB benchmark.** No suitable free public heads-up 100 BB opponent has been found; propose one, with its API and terms.
- **Issue triage.** Reproduce and answer open issues, such as [#33](https://github.com/dberweger2017/CFR-NLHE-6max/issues/33) on bet rounding with the `pokers` engine ([rules](docs/rules.md#amounts-and-actions)).

**Laptop-scale experiments**

- **Reproductions.** Rerun a small published check (small-game solvers, `scripts.check_game`, a short arena) on other hardware or operating systems and report any difference.

**Research proposal first**

- **Search.** Turn and flop search at 100 BB, building on the [HU20 turn-search diagnosis](docs/reports/hu20-search-stackoff-diagnosis.md).
- **Three-player search (v0.6.5).** Multiway search on top of the [Phase 2 blueprints](docs/reports/nplayer-blueprint-phase2.md).
