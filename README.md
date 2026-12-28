# CORRECTIONS

_Created: 16-05-2026 · Last updated: 27-12-2026_

Historical **2014–2019** correction-form archive and anomaly-detection workspace for the Cologne Digital Sanskrit Dictionaries (CDSL).

> **Looking to submit or apply a new dictionary correction?**
> Active intake, `cfr_ab` tracking, dated change batches, and the canonical end-to-end workflow moved to **[`sanskrit-lexicon/csl-corrections`](https://github.com/sanskrit-lexicon/csl-corrections)** (created December 2019; 26,246 records as of April 2026). Production headword lists live in **[`sanskrit-lexicon/hwnorm1`](https://github.com/sanskrit-lexicon/hwnorm1)** (470,843 rows as of 10-12-2026).

Digitizing 35+ Sanskrit dictionaries from 19th/20th-century printed scans produces errors — typos, misread diacritics, mis-split entries — at a scale no single editor can catch by re-reading. Between **March 2014 and July 2019**, this repository logged **24,441 correction-form submissions** (`cfr.tsv`, 99.25% marked corrected; 1 pending: Case 24441) and collected the early scripts that detected abnormal endings, n-gram anomalies, `k1`/`k2` clashes, and English-gloss typos.

Today this repo serves two clear purposes:

1. **Provenance archive (2014–2019)** — immutable historical record of early correction submissions (`cfr.tsv`, [`correctionform.txt`](https://github.com/sanskrit-lexicon/CORRECTIONS/releases/download/archive-assets-v0.2.0/correctionform.txt) in Release `archive-assets-v0.2.0`, `history.txt`), per-dictionary logs (`dictionaries/`), and the 2019 `sanhw1`/`sanhw2` snapshots.
2. **Anomaly-detection reference** — exploratory scripts and outputs from the first wave of automated Sanskrit/English error hunting, plus current reconciliation and planning docs (`docs/`).

## Repository map

| Path | Contents | Status |
|---|---|---|
| [docs/ROADMAP_2027_2031.md](docs/ROADMAP_2027_2031.md) | 5-year strategic roadmap (2027–2031), KPIs, risks, and maintainer decision forks | Active |
| [docs/ISSUE_TRIAGE_AUDIT_2026-12-26.md](docs/ISSUE_TRIAGE_AUDIT_2026-12-26.md) | Pre-cleanup audit of all 83 open issues (all resolved in Waves 3 & 5) | Archived |
| [docs/BATCH_ISSUE_VERIFICATION_2026-12-27.md](docs/BATCH_ISSUE_VERIFICATION_2026-12-27.md) | Verification & closure record for all 78 Wave 5 issues (`#447` → `csl-corrections#527`, 13 → `#528`, 3 fixed, 61 archived) | Active |
| [docs/CASE_24441_AND_BUG_ISSUES_VERIFY_2026-12-26.md](docs/CASE_24441_AND_BUG_ISSUES_VERIFY_2026-12-26.md) | Live `csl-orig` verification of Case 24441 and 8 open issues | Active |
| [docs/BENCHMARK_SCHEMA_V0.md](docs/BENCHMARK_SCHEMA_V0.md) | Draft harmonized benchmark schema (Year 3) | Active |
| [docs/LARGE_ASSETS_MANIFEST_2026-12-26.json](docs/LARGE_ASSETS_MANIFEST_2026-12-26.json) | SHA-256 manifest for 12 tracked assets >= 5 MB (`scripts/verify_assets.py`) | Active |
| [dictionaries/](dictionaries/) | 35 per-dictionary folders (`ACC`–`YAT`, incl. `PGN`) with `<DICT>_correctionform.txt` logs and issue-prep scripts | Historical (2014–2019) |
| [cfr.tsv](cfr.tsv) / [cfr.zip](cfr.zip) / [`correctionform.txt`](https://github.com/sanskrit-lexicon/CORRECTIONS/releases/download/archive-assets-v0.2.0/correctionform.txt) | 24,441 correction-form records (`3/18/2014`–`07/21/2019`; `correctionform.txt` hosted in Release `archive-assets-v0.2.0`) | Historical snapshot |
| [cfr_adj.py](cfr_adj.py) | Converts `cfr.tsv` into `correctionform.txt` and per-dict logs (Python 3) | Maintained |
| [history.txt](history.txt) | Chronological project-wide log of correction batches through July 18, 2019 | Historical snapshot |
| [sanhw1/](sanhw1/) / [sanhw2/](sanhw2/) | 2019 headword snapshots (431,510 rows in `sanhw1.txt`) + [reconciliation triage note](sanhw1/TRIAGE_sanhw1_generation_reconciliation_24-12-2026.md) vs `hwnorm1` | Historical snapshot |
| [daily/](daily/) | Daily `cfr-YYYYMMDD.tsv` downloaders (fetching from `csl-corrections/app/correction_response`) and GitHub issue uploader | Maintained (legacy mirror) |
| [correction_form_app/](correction_form_app/) | Archived PHP correction form (live copy maintained in `csl-corrections`) | Archived / hardened |
| [abnormending/](abnormending/), [afem/](afem/), [k1k2/](k1k2/), [nochange/](nochange/), [nonalphabet/](nonalphabet/) | Early automated anomaly detectors (word endings, `a`-stem feminines, `k1`/`k2` clashes, non-alphabetic keys) | Legacy research (mostly Py2) |
| [dhaval/](dhaval/), [english/](english/), [english_error/](english_error/), [ngram/](ngram/) | Exploratory studies (adverbs, alpha mismatch, English-gloss spellcheck, n-gram outlier lists — `ngram/allngramtxt.txt` is 72 MB) | Legacy research |
| [spreadsheets/](spreadsheets/) / [`SanDicDB.zip`](https://github.com/sanskrit-lexicon/CORRECTIONS/releases/download/archive-assets-v0.2.0/SanDicDB.zip) | Remaining small spreadsheets (1.4 MB) in HEAD; large XLSX files and `SanDicDB.zip` (38.0 MB) archived in Release `archive-assets-v0.2.0` | Externalized (manifest) |
| [scripts/](scripts/) | CI guards (`changelog_duplicate_bullets.py`, `changelog_released_headings.py`, `check_repo_hygiene.py`), canonical `transcoder.py`, asset manifest tools (`verify_assets.py`, `fetch_assets.py`), and `redact_cfr_pii.py` | Active CI |
| [tests/](tests/) | Stdlib `unittest` checks for maintained Python 3 utilities | Active CI |
| [61267-Sanskrit-Catalan-Words-List.txt](61267-Sanskrit-Catalan-Words-List.txt), [Kochergina-1987_29007.txt](Kochergina-1987_29007.txt), [`PWG-2075-fehlerhaft.xml`](https://github.com/sanskrit-lexicon/CORRECTIONS/releases/download/archive-assets-v0.2.0/PWG-2075-fehlerhaft.xml), [PWK-zu-lesen-325.txt](PWK-zu-lesen-325.txt), [`Broken link report 2020.htm`](https://github.com/sanskrit-lexicon/CORRECTIONS/releases/download/archive-assets-v0.2.0/Broken.link.report.2020.htm) | External reference word lists and one-off audit dumps (items >= 5 MB hosted in Release `archive-assets-v0.2.0`) | Historical reference |

## A real correction from the archive

From [dictionaries/ACC/ACC_correctionform.txt](dictionaries/ACC/ACC_correctionform.txt):

```text
Case 23811: 09/11/2017 dict=ACC, L=37452, hw=vESvatmyarahasya, user=dhaval
old = vESvatmyarahasya
new = vESvAtmyarahasya
comment = typo
status =  Corrected 09/11/2017
```

And from [history.txt](history.txt), showing the scale of a single logged batch:

```text
July 18, 2019 Corrections of c-cedilla to Ś/ś in STC.
  see https://github.com/sanskrit-lexicon/CORRECTIONS/issues/430.
  roughly 655 changes.
```

## Historical archive summary (verified 26-12-2026)

| Year | `cfr.tsv` submissions |
|---|---:|
| 2014 | 2,088 |
| 2015 | 9,454 |
| 2016 | 12,064 |
| 2017 | 440 |
| 2018 | 261 |
| 2019 (to Jul 21) | 134 |
| **Total** | **24,441** |

## Known technical & privacy debt

Tracked transparently in [docs/ROADMAP_2027_2031.md](docs/ROADMAP_2027_2031.md):

- **PII in HEAD:** **0 `EMAIL_RE` matches** across `cfr.tsv` (581 redacted via [scripts/redact_cfr_pii.py](scripts/redact_cfr_pii.py); sole `@` in col 8 on line 248 is CDSL markup `<P>({@X),@}`), `cfr.zip`, `correctionform.txt`, `daily/done/` (41 files / 426 redacted in Wave 5), and `dictionaries/` (4 `*_printchange.txt` / 12 redacted + regenerated `AP90_correctionform.txt`). Enforced by `scripts/check_repo_hygiene.py`. Git history was not rewritten (`@DECIDE-1b`, Option A).
- **Python 2 debt:** **57** legacy Python 2 scripts fail Python 3 AST parse (`dictionaries/`: 35, `dhaval/`: 8, `ngram/`: 8, `nochange/`: 2, `afem/`: 1, `k1k2/`: 1, `sanhw1/`: 1, `sanhw2/`: 1). Maintained Python 3 utilities: `cfr_adj.py`, `daily/*.py`, `english/abnormEnglish.py`, `english_error/find_english_errors.py`, and `scripts/*.py` (including canonical `scripts/transcoder.py`).
- **Per-dict archive outputs:** Regenerated in Wave 5 from redacted `cfr.tsv` via `cfr_adj.py` after `#468` (**MW = 1,397**, **AP = 495**, **AP90 = 415** — all 197 previously dropped lowercase-dict records restored).
- **Issue backlog:** **0 open issues** (83 → 0 across Waves 3 & 5; active & live items routed to [`csl-corrections#527`](https://github.com/sanskrit-lexicon/csl-corrections/issues/527) and [`csl-corrections#528`](https://github.com/sanskrit-lexicon/csl-corrections/issues/528)).
- **Semgrep baseline:** **0 open alerts** (all 20 cleared in Waves 1–3).
- **Repo governance:** Writable through the Year 3 benchmark (2029), then re-evaluated for read-only archive at Year 5 (`@DECIDE-2`, Option A).
- **Large assets & working tree:** All 12 assets >= 5 MB (221.30 MB total) are hosted in GitHub Release **[`archive-assets-v0.2.0`](https://github.com/sanskrit-lexicon/CORRECTIONS/releases/tag/archive-assets-v0.2.0)** and indexed with SHA-256 checksums in [LARGE_ASSETS_MANIFEST_2026-12-26.json](docs/LARGE_ASSETS_MANIFEST_2026-12-26.json). Restore locally with `python3 scripts/fetch_assets.py`. Current HEAD working tree is **130.4 MB** (`dhaval/` 36.0 MB, `dictionaries/` 29.0 MB, `abnormending/` 26.3 MB, `ngram/` 13.4 MB).
- **Mixed script licenses:** the repository is licensed CC-BY-SA-4.0, while canonical `scripts/transcoder.py` retains its original GPL / CC-BY-NC-SA-3.0 notice. Other bundled material with its own or no recorded licence is listed in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

## Data format

Standard Sanskrit lexicography markup used across correction records — see [DATA_DICTIONARY.md](DATA_DICTIONARY.md):

| Tag | Role |
|---|---|
| `<L>NNNN` | Entry begin |
| `<k1>word` | Primary headword |
| `<lex>cat` | Category |
| `<ls>src` | Source |

## Issue labels & taxonomy

This repository currently uses its legacy GitHub label set (`enhancement`, `Documentation`, `pre-correction`, `On hold`, `Correction submission`, `Bug`, `Research`, `question`, `IAST`, `help wanted`) and 2021-era milestones (`Above all`, `Tertiary`, `January 2021`–`March 2021`).

New dictionary-text issues and batches should be filed in **[`sanskrit-lexicon/csl-corrections`](https://github.com/sanskrit-lexicon/csl-corrections)** (or the target dictionary repo), which enforces the unified Sanskrit Lexicon taxonomy (9 type labels × 3 severities × 4 milestones).

## Local checks

```sh
python3 -m unittest discover -s tests -v
python3 scripts/check_repo_hygiene.py
python3 scripts/changelog_duplicate_bullets.py
```

---

_Dr. Mārcis Gasūns_
