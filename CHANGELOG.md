_Created: 11-07-2026 · Last updated: 26-12-2026_

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `docs/ROADMAP_2027_2031.md`: 5-year strategic roadmap (2027–2031) with verified baseline metrics, KPIs, risk register, and maintainer `@DECIDE` forks.
- `docs/ISSUE_TRIAGE_AUDIT_2026-12-26.md`: Verified audit and disposition plan for all 83 open GitHub issues.
- `scripts/check_repo_hygiene.py` and `tests/test_cfr_adj.py` + `tests/test_daily.py` (stdlib `unittest`).
- `.github/workflows/repo-hygiene.yml`: Automated CI running unit tests, `py_compile`, shell syntax checks (`bash -n`), and hygiene checks.

### Changed
- Rewrote `README.md`, `CLAUDE.md`, and `CONTRIBUTING.md` to accurately reflect the 2014–2019 archive role, successor boundaries (`csl-corrections`, `hwnorm1`), real directory inventory, actual GitHub labels/milestones, and known debt.
- Ported `cfr_adj.py` to Python 3 and added `PGN` to `KNOWN_DICTS`.
- Updated `daily/dailydown.py`, `daily/download_cfr_ymd.py`, and `daily/download_only_cfr_ymd.py` with explicit HTTPS host allow-listing, HTTP timeouts, CLI argument validation, and typed exception handling (addressing Semgrep `dynamic-urllib-use-detected` warnings).
- Updated `daily/upload_github_issue1.py` to use Bearer token auth, require a CLI filename argument, and set HTTP timeouts.
- Hardened `correction_form_app/correction_form.php`, `correction_form_response.php`, and `correction_form_thankyou.php` (POST-only handler, required-field validation, `LOCK_EX` appends, HTTPS links, removed dead Google Forms JS, UTF-8 `htmlspecialchars`).
- Added `set -euo pipefail`, HTTPS, and `--force` overwrite guards to `cfr_download.sh`, `redo_cfr.sh`, and `redo_sanhw12.sh`.
- Replaced Windows-specific absolute/backslash paths in `.gitignore` with portable repo-relative POSIX paths.

### Fixed
- Fixed Python 2/3 logic bug in `cfr_adj.py` (`eparts >= 2` -> `len(eparts) >= 2`).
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
