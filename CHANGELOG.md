_Created: 11-07-2026 · Last updated: 27-12-2026_

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `BUGHUNT-FINDINGS-CORRECTIONS-27.12.2026.md`: nightly bug-hunt report — 1 HIGH (silent drop of lowercase dict codes from per-dict outputs, 197 records; fixed same run), 3 MEDIUM (no sorttime sort + no header skip in `daily/cfr_adj1.py`; legacy `stripold()` char-set over-strip in `nochange/`), 3 LOW (dead downloaders code, missing past-date guard, duplicate-issue rerun), with live evidence at HEAD `e858131`.
- `scripts/transcoder.py`: single canonical Python 3 + `defusedxml` transcoder module (consolidating 14 legacy copies).
- `scripts/fetch_assets.py`: on-demand downloader + SHA-256 verifier for large assets hosted in GitHub Release `archive-assets-v0.2.0`.
- `tests/test_wave3.py`: unit tests covering canonical `transcoder.py`, legacy shims, `fetch_assets.py`, and external-asset skip/`--strict` modes in `verify_assets.py`.

### Changed
- **PII redaction in HEAD (`@DECIDE-1`):** redacted 581 email addresses in `cfr.tsv` column 8 using `scripts/redact_cfr_pii.py` (`redacted-<sha256-8>`, 0 `EMAIL_RE` remaining), rebuilt `cfr.zip` from redacted `cfr.tsv` (0 `EMAIL_RE`), and redacted 1 status-line email in `correctionform.txt`. (Git history was not rewritten.)
- **Large-asset migration (`@DECIDE-3`):** uploaded all 12 tracked assets >= 5 MB (~221 MB total) to GitHub Release `archive-assets-v0.2.0`, recorded exact URLs and SHA-256 checksums in `docs/LARGE_ASSETS_MANIFEST_2026-12-26.json`, removed them from git HEAD, and added them to `.gitignore`.
- **Transcoder consolidation (`@DECIDE-5`):** replaced all 14 duplicated `transcoder.py` copies with thin shims forwarding to `scripts/transcoder.py` (`defusedxml.ElementTree`), eliminating the final 14 Semgrep `use-defused-xml` alerts (20 -> 0).
- Closed 5 verified-fixed open issues with `csl-orig` evidence comments: `#5`, `#22`, `#353`, `#355`, `#356`.

## [0.2.0] - 2026-12-26

### Added
- `docs/ROADMAP_2027_2031.md`: 5-year strategic roadmap (2027–2031) with verified baseline metrics, KPIs, risk register, and maintainer `@DECIDE` forks.
- `docs/ISSUE_TRIAGE_AUDIT_2026-12-26.md`: Verified audit and disposition plan for all 83 open GitHub issues.
- `docs/CASE_24441_AND_BUG_ISSUES_VERIFY_2026-12-26.md`: Live verification against `csl-orig` (`6fc1ae9`) and `csl-corrections` (`a8b16f8`), confirming Case 24441 and issues `#5`, `#22`, `#353`, `#355`, `#356` are already resolved.
- `docs/BENCHMARK_SCHEMA_V0.md`: Draft Year 3 harmonized benchmark schema uniting `cfr.tsv` and `correction_loci.tsv`.
- `docs/LARGE_ASSETS_MANIFEST_2026-12-26.json` and `scripts/verify_assets.py`: SHA-256 manifest and verifier for the 12 tracked assets >= 5 MB (221.14 MB total).
- `scripts/redact_cfr_pii.py`: Non-destructive (dry-run by default) PII redaction utility for `cfr.tsv`.
- `english/en_trigrams.json`: Lossless UTF-8 JSON export of `en_trigrams.pickle` (6,610 trigrams).
- `pyproject.toml`: Package metadata, dependency declarations (`requests`, optional `defusedxml`/`pyenchant`/`indic-transliteration`), and `ruff` configuration.
- `scripts/check_repo_hygiene.py`, `tests/test_cfr_adj.py`, `tests/test_daily.py`, and `tests/test_wave2.py` (stdlib `unittest`).
- `.github/workflows/repo-hygiene.yml`: Automated CI running unit tests, `py_compile`, shell syntax checks (`bash -n`), and hygiene checks.
- `.github/ISSUE_TEMPLATE/config.yml`: Contact links redirecting new dictionary corrections to `csl-corrections` and headword issues to `hwnorm1`.

### Changed
- Aligned `CITATION.cff` version (`0.2.0`) and `date-released` (`2026-12-26`) with `CHANGELOG.md`.
- Switched `daily/dailydown.py`, `daily/download_cfr_ymd.py`, and `daily/download_only_cfr_ymd.py` from `urllib.request.urlopen` to `requests.get` with explicit HTTPS host allow-listing and timeouts (clearing Semgrep `dynamic-urllib-use-detected` warnings).
- Ported `english/abnormEnglish.py` to Python 3 and replaced `pickle` with `en_trigrams.json` (clearing Semgrep `avoid-pickle` warnings).
- Switched `english_error/find_english_errors.py` to `defusedxml.ElementTree` and added CLI `--cologne-dir` / `--output-dir` flags (clearing 1 `use-defused-xml` alert).
- Rewrote `README.md`, `CLAUDE.md`, and `CONTRIBUTING.md` to accurately reflect the 2014–2019 archive role, successor boundaries (`csl-corrections`, `hwnorm1`), real directory inventory, actual GitHub labels/milestones, and known debt.
- Ported `cfr_adj.py` to Python 3 and added `PGN` to `KNOWN_DICTS`.
- Updated `daily/upload_github_issue1.py` to use Bearer token auth, require a CLI filename argument, and set HTTP timeouts.
- Hardened `correction_form_app/correction_form.php`, `correction_form_response.php`, and `correction_form_thankyou.php` (POST-only handler, required-field validation, `LOCK_EX` appends, HTTPS links, removed dead Google Forms JS, UTF-8 `htmlspecialchars`).
- Added `set -euo pipefail`, HTTPS, and `--force` overwrite guards to `cfr_download.sh`, `redo_cfr.sh`, and `redo_sanhw12.sh`.
- Replaced Windows-specific absolute/backslash paths in `.gitignore` with portable repo-relative POSIX paths.

### Fixed
- **Bughunt HIGH-1 (27-12-2026):** `cfr_adj.py` now normalizes dictionary codes to upper-case before alias mapping — raw lowercase codes (`mw` ×196, `ap` ×1 in `cfr.tsv`) passed the `KNOWN_DICTS` check but never matched the per-dict filter, silently vanishing from the `dictionaries/<DICT>/` outputs (MW file 1201 vs 1397 expected). Regression tests added; end-to-end rerun on real `cfr.tsv` gives exact expected counts (MW 1397, AP 495). See `BUGHUNT-FINDINGS-CORRECTIONS-27.12.2026.md`.
- Fixed Python 2/3 logic bug in `cfr_adj.py` (`eparts >= 2` -> `len(eparts) >= 2`).
- Fixed per-dict output path construction in `cfr_adj.py` to use `os.path.basename(filename)`.
- Trimmed stray whitespace inside `entry_L` `value` attribute in `correction_form_app/correction_form.php`.

## [0.1.0] - 2026-06-30

### Added
- Initial release of CORRECTIONS repository
- Core correction workflow and utilities

### Changed

### Deprecated

### Removed

### Fixed

### Security

_Dr. Mārcis Gasūns_
