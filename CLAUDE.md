_Created: 15-05-2026 · Last updated: 26-12-2026_

# CLAUDE.md

Guidance for AI agents and contributors working in `sanskrit-lexicon/CORRECTIONS`.

## Repository Role & Boundaries

- **This repo (`CORRECTIONS`)** is the **2014–2019 historical corrections archive** (24,441 records in `cfr.tsv`, `history.txt` through July 2019, 2019 `sanhw1`/`sanhw2` snapshots) and early anomaly-detection scripts (`abnormending/`, `afem/`, `dhaval/`, `english/`, `english_error/`, `k1k2/`, `ngram/`, `nochange/`, `nonalphabet/`, `dictionaries/`).
- **Do NOT route new dictionary text corrections here.** Active intake, `cfr_ab`, dated batches, and the canonical workflow live in `sanskrit-lexicon/csl-corrections` (`docs/correction-workflow.md` and `docs/BATCH_RUNBOOK.md`).
- **Do NOT treat `sanhw1/sanhw1.txt` here as production.** Production headwords live in `sanskrit-lexicon/hwnorm1` (see `sanhw1/TRIAGE_sanhw1_generation_reconciliation_24-12-2026.md`).
- **Do NOT run destructive history rewrites** or delete archived datasets (`cfr.tsv`, `SanDicDB.zip`, `ngram/allngramtxt.txt`, etc.) without explicit maintainer approval.

## Maintained Code & Verification

Maintained Python 3 files:
- `cfr_adj.py` (uses `KNOWN_DICTS`, stdlib only)
- `daily/*.py` (`dailydown.py`, `download_cfr_ymd.py`, `download_only_cfr_ymd.py`, `cfr_adj1.py`, `upload_github_issue1.py`)
- `english/abnormEnglish.py` (uses `english/en_trigrams.json`, stdlib only)
- `english_error/find_english_errors.py` (uses `defusedxml`, CLI `--cologne-dir` / `--output-dir`)
- `scripts/*.py` (`changelog_duplicate_bullets.py`, `changelog_released_headings.py`, `check_repo_hygiene.py`, `fetch_assets.py`, `redact_cfr_pii.py`, `transcoder.py`, `verify_assets.py`)
- `tests/*.py`

Run before opening a PR:
```sh
python3 -m unittest discover -s tests -v
python3 scripts/check_repo_hygiene.py
python3 scripts/changelog_duplicate_bullets.py
```

Legacy directories (`dictionaries/*/issue-*`, `dhaval/`, `afem/`, `abnormending/`, `ngram/`, `english/`) contain 58 Python 2 scripts and 14 duplicated `transcoder.py` copies — see `docs/ROADMAP_2027_2031.md` before refactoring them.

## GitHub Issue Conventions (Actual vs Target)

- **Actual live labels on this repo** are legacy: `Bug`, `Documentation`, `Correction submission`, `enhancement`, `pre-correction`, `On hold`, `Research`, `question`, `IAST`, `help wanted`.
- **Target org taxonomy** (enforced in `csl-corrections` and dict repos, not yet migrated here):
  - Type: `link-target`, `link-splitting`, `markup`, `text-correction`, `content-enhancement`, `encoding`, `scan-quality`, `bug`, `question`
  - Severity: `minor`, `medium`, `hard`
  - Milestone: `Dictionary to Book`, `Digitization Quality`, `Structured Data`, `Major Enhancements`

_Dr. Mārcis Gasūns_
