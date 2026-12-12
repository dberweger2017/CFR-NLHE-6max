# Which script should I run?

Run modules from the repository root with Python 3.11. Start with the
[development setup](../docs/development.md#install-and-check). For published
models use the matching release guide, which includes the required data,
version pins and verification steps.

| Task | Entry point | Instructions |
| --- | --- | --- |
| Play or watch heads-up | `python -m src.play_api.server` | [Choose a stack and model](../readme.md#install-and-play) |
| Play three-handed at 100 BB | `scripts.play_v060` | [v0.6.0](../docs/releases/v0.6.0/INSTALL.md) |
| Download and play three-handed at 200 BB | `scripts.download_v061`, `scripts.play_v061` | [v0.6.1](../docs/releases/v0.6.1/INSTALL.md) |
| Check a staged change | `python -m scripts.check_repository_artifacts` | [Storage rules](../docs/artifact-storage.md) |
| Check legal observations and changing lineups | `scripts.check_game`, `scripts.check_session` | [Smoke commands](../docs/development.md#install-and-check) |
| Build the Rust trainer | `python -m scripts.build_native_trainer` | [Build and parity](../docs/development.md#research-versus-reusable-code) |
| Evaluate and reproduce a match | `scripts.run_arena` | [Small arena plan](../configs/arena/smoke.json) |
| Check the small-game solvers | `scripts.check_solver`, `scripts.check_deep_cfr` | [CI examples](../.github/workflows/tests.yml) |

## Reproducing an experiment

Find the study in the [results index](../RESULTS_INDEX.md) and follow its
protocol at the recorded revision. For example, the [Deep CFR run 3
protocol](../docs/neural-deep-cfr-run3.md) defines a specific training run.
The small-game check above exercises a different solver.

Campaign controllers, rental setup scripts and machine qualification tools
can depend on fixed paths, hardware, budgets and recovery files. Keep their
module paths stable for replay. Check the [research process](../CONTRIBUTING.md)
before starting a new campaign.
