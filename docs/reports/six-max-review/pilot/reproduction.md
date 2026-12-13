# Reproduce the 24-update pilot

Use the [A–G input instructions](../reproduction.md#inputs) for the M4 environment, three pinned networks and three K50 assets. H needs no noise runs. Use assertions, the locked Rust dependencies, an AC-powered machine and a fresh output directory with at least 70 GiB initially free. Run from the repository root with the Python environment activated.

```sh
mkdir -p results
d=docs/reports/six-max-review/pilot
bash "$d/reproduce.sh" results/review-h "$NETS" "$K50"
```

The runner assembles the steps used on M4. A private native build uses the same root sampler and traversal hook as A–G. Production files stay untouched. Each short run covers the three arms of the first seed, two updates, 10k nodes per update, 5k replay slots per kind and eight steps per fit. Compare the entire two output trees before starting full training. The first 32 original starts of each update must match native production traversal rewards, counts and record bytes. Verify all first-update strategy targets are legal uniform distributions. Apply the [protocol](protocol.md) for all main sizes and seeds.

- `train.py` pipes native records to the reservoir sampler. Parallel chunks commit in index order through the first traversal reaching the target. Each receipt in `train/<seed>/<arm>/<update>.json` records the ordered stream digest, entering and outgoing model hashes, counts and loss means by quarter of the fit. Raw streams are transient. Models, reservoirs and receipts stay local. The replay columns ending in `_new` count records from that update still present immediately after insertion.
- `evaluate.py` runs the two fields and all focal policies, then repeats the final games with identical inputs. The arena enforces legal probability mass and zero-sum settlement. Playing the field against itself across all six rotations of each of the first 32 blocks must net zero in each block. Each final replay must match its original CSV by SHA256.
- `report.py` checks the network chain, replay accounting, field and position coverage, passive play, substitution identities and evaluation hashes. `audit.py` and `opening.py` read only already retained strategy records for descriptive diagnostics. The runner compares all six aggregate CSVs with Git. `verify.py` independently regroups raw payouts by block and recomputes all eight primary comparisons and their decisions using only the standard library.

Exact floating-point and file comparisons are environment-sensitive. Review differing hashes before interpreting a changed result. Preserve incomplete runs separately. The [results index](../../../../RESULTS_INDEX.md) identifies the original evidence.
