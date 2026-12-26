_Created: 15-05-2026 · Last updated: 26-12-2026_

# Contributing

## Submitting a Sanskrit Dictionary Correction

Please do **not** file new dictionary corrections here — this repository is the historical **2014–2019 archive**.

- Use the active pipeline in **[`sanskrit-lexicon/csl-corrections`](https://github.com/sanskrit-lexicon/csl-corrections)** (follow its `docs/correction-workflow.md` and `docs/BATCH_RUNBOOK.md`), or open an issue on the relevant dictionary repository.
- For live headword lists, use **[`sanskrit-lexicon/hwnorm1`](https://github.com/sanskrit-lexicon/hwnorm1)**.

## Contributing to `CORRECTIONS`

1. Fork the repository or create a feature branch off `main`.
2. Keep historical data snapshots (`cfr.tsv`, `correctionform.txt`, `history.txt`, `sanhw1/sanhw1.txt`, `sanhw2/sanhw2.txt`) intact unless the change is an explicit maintainer-approved migration.
3. Run the local checks before opening a pull request:
   ```sh
   python3 -m unittest discover -s tests -v
   python3 scripts/check_repo_hygiene.py
   python3 scripts/changelog_duplicate_bullets.py
   ```
4. Submit a pull request describing what changed, why, and how you verified it.

_Dr. Mārcis Gasūns_
