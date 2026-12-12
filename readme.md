# CFR poker bot for no-limit Texas Hold’em

Play against a trained bot or watch bots play each other in a local web app.
The published models play heads-up or three-handed cash games with fresh stacks
each hand, no rake and no ante. They learn from simulated self-play using
counterfactual regret minimization (CFR), grouping similar hands and choosing
from a fixed set of bet sizes.

## Install and play

**Start with the [20 BB quick start](#quick-start)** for the smallest table.
BB means big blinds. The latest release is [v0.6.1](https://github.com/dberweger2017/CFR-NLHE-6max/releases/tag/v0.6.1)
for three players at 200 BB. It requires a separate launcher and an explicit
choice of training seed. Allow at least 32 GB RAM and 35 GB free disk for either
three-player release.

| Players | Starting stack | Model and setup | Evidence |
| --- | --- | --- | --- |
| 2 | 20 BB | [v0.4.2 (default)](#quick-start) | [Model card](docs/releases/v0.4.2/MODEL_CARD.md) |
| 2 | 100 BB | [v0.5.3](docs/releases/v0.5.3/INSTALL.md) | [Model card](docs/releases/v0.5.3/MODEL_CARD.md) |
| 2 | 200 BB | [v0.5.5](docs/releases/v0.5.5/INSTALL.md) | [Slumbot match](docs/reports/hu200-v055-blend-confirmation.md) |
| 3 | 100 BB | [v0.6.0](docs/releases/v0.6.0/INSTALL.md) | [Model card](docs/releases/v0.6.0/MODEL_CARD.md) |
| 3 | 200 BB | [v0.6.1](docs/releases/v0.6.1/INSTALL.md) | [Model card](docs/releases/v0.6.1/MODEL_CARD.md) |

## Quick start

Use Python 3.11, Git and the GitHub CLI. From a fresh checkout:

```sh
git clone https://github.com/dberweger2017/CFR-NLHE-6max.git
cd CFR-NLHE-6max
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-play.txt
mkdir models
gh release download v0.4.2 --pattern 'O10B-HU20-opponent-sampled-average-seed-2026100601.jsonl.gz' --dir models
gh release download v0.4.1 --pattern 'O1B-HU20-opponent-sampled-average-seed-2026100601.jsonl.gz' --dir models
gh release download v0.4.0 --pattern 'B100M-HU20-current-seed-2026093001.json.gz' --dir models
python -m scripts.verify_v042_model models/O10B-HU20-opponent-sampled-average-seed-2026100601.jsonl.gz
python -m scripts.verify_v041_model models/O1B-HU20-opponent-sampled-average-seed-2026100601.jsonl.gz
python -m scripts.verify_v04_model models/B100M-HU20-current-seed-2026093001.json.gz
python -m src.play_api.server --models-dir models
```

`mkdir models` and downloads fail rather than overwrite existing artifacts. If the directory exists, inspect it or use a fresh destination. Installation builds the pinned native `pokers` engine; follow its build error instructions if your platform needs a Rust toolchain.

Open **http://127.0.0.1:8765/** and enter the token from `results/play-web/access.token` locally. Keep tokens out of URLs and screenshots. Choose **v0.4.2** (default), **v0.4.1** or **v0.4.0**, choose bet sizing, create a session and deal. Seats alternate each hand. Model choice is frozen for that session; refresh resumes it, including after server restart. Use a new session to change models. All three pinned files are required for model selection; a missing or corrupt default causes an error, never a silent replacement. The average readers use compact storage; the M4 runtime/replay smoke peaked at 2.76 GiB with all three releases. Allow at least 3 GiB of RAM.

Restricted mode uses the concrete training menu. Free sizing executes any native-legal integer-chip human wager exactly; the bot keeps its trained menu and unchanged uniform fallback on missing/zero-mass keys. This does not solve off-tree strategy. [Play/replay guide](docs/play-web.md), [human benchmark guide](docs/play-web-benchmark.md). For 2–6 seats with n-player models and scripted bots, see the [multi-seat table guide](docs/play-web-tables.md).

## Watch two bots

In the local web app, choose **Bot-vs-bot spectator**, select two pinned models, then use **Play**, **Pause** or **Step**. Each decision shows its exact policy probabilities, selected action, lookup status and acting bot's legal perspective. Sessions retain both release/model/manifest identities and replayable hand history; v0.4.0 and v0.4.1 remain selectable. See the [spectator guide and independent audit command](docs/spectator.md).

## Limits and release plan

- At 200 BB heads-up, v0.5.5 lost to Slumbot by 19.67 BB/100 over 30,000 fresh
  hands (95% interval for our result −38.57 to −0.76). This met the preset
  [benchmark threshold](docs/hu200-v055-acceptance-protocol-v2.md).
- Each three-player release passed 30 checks across three training seeds,
  covering scripted lineups, earlier checkpoints and consistency across seeds.
  Strength against human players remains unknown.
- Four to six players, variable stacks, neural policies and real-time search
  remain experimental. See the [roadmap](ROADMAP.md) for results and milestones.

### What 1.0 means

A credible professional reference, predeclared multi-seed confirmation, legal information-safe play and reproducible evidence. Later milestones keep their own acceptance checks.

## Research archive

The [research archive on Google Drive](https://drive.google.com/drive/folders/188bEt6i0RHqegCCdvpf3wPzUiRw78N2s?usp=sharing) contains archived training checkpoints, policy exports, raw evaluation evidence, logs and campaign provenance, organized mainly by pull request. Access to the Drive archives may require permission. Released HU200 seed rebuild inputs are available directly from GitHub.

Start with the repository's [research results index](RESULTS_INDEX.md) for current campaign records, exact archive and member locations, SHA256 hashes and restoration instructions. The archive includes experimental, partial and failed runs; read each campaign's linked report for its results and limits. Published models and their installation instructions remain available through [GitHub Releases](https://github.com/dberweger2017/CFR-NLHE-6max/releases).

For the individual HU200 policies and raw checkpoints, see the
[frozen-seed rebuild guide](docs/releases/hu200-frozen-20b-seeds/INSTALL.md).

## Contributing

Help is welcome, from fixing a doc to running a research campaign. [CONTRIBUTING.md](CONTRIBUTING.md) explains setup, the kinds of contribution that need no large compute, and how research proposals work; the [roadmap's Help wanted list](ROADMAP.md#help-wanted) names open tasks.

## Developers and licenses

[Script guide](scripts/README.md), [repository map and commands](docs/development.md), [artifact storage](docs/artifact-storage.md),
and [maintenance audit](docs/reports/necessary-cleaning.md).

The play-only installation excludes neural research dependencies. For the full
research and test environment, install `requirements-dev.txt`, then run `python -m pytest -q`. [CI](.github/workflows/tests.yml) also checks observations, sessions, arenas, solvers and recovery. Read the [rules](docs/rules.md) and the [observation contract](docs/observations.md) before changing behavior.

Repository code is [MIT](LICENSE.txt). The pinned `pokers` upstream has no verified license grant in its repository/package metadata; the owner licenses their changes to that fork under MIT, while the original authors' terms remain unresolved. [License audit](docs/releases/v0.4.0/LICENSE_AUDIT.md). Playable releases contain inference artifacts; the separate frozen-seed research pre-release also contains raw checkpoints. No engine binary or private journal is included; reports and referenced papers retain their own rights.
