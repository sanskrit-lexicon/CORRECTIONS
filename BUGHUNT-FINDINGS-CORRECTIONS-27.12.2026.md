_Created: 27-12-2026 · Last updated: 27-12-2026_

# Nightly bug hunt findings — CORRECTIONS — 27.12.2026

Nightly, one repo, auto-fix HIGH (MG ruling 26-09-2026). Hunted at commit [`e858131`](https://github.com/sanskrit-lexicon/CORRECTIONS/commit/e858131) (origin/main HEAD after wave 2+3), in a dedicated worktree; the shared main tree was never edited (one probe side effect — a stray `cfr_adj.py` rerun bumping 34 "As of" date lines — was caught and reverted within the same minute, `git checkout -- dictionaries/`; zero net change landed).

## Scope & method

- Read in full: [`cfr_adj.py`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/cfr_adj.py), [`daily/*.py`](https://github.com/sanskrit-lexicon/CORRECTIONS/tree/main/daily) (5 files), [`scripts/*.py`](https://github.com/sanskrit-lexicon/CORRECTIONS/tree/main/scripts) (incl. new `redact_cfr_pii.py`, `fetch_assets.py`), [`tests/*.py`](https://github.com/sanskrit-lexicon/CORRECTIONS/tree/main/tests), [`correction_form_app/*.php`](https://github.com/sanskrit-lexicon/CORRECTIONS/tree/main/correction_form_app), root shell scripts, CI workflows.
- Spot-checked legacy anomaly scripts (`nochange/`, `abnormending/link.php`, `afem/link.php`, `k1k2/clash.py`) — documented Python-2-era legacy per `CLAUDE.md`, judged only for HIGH-severity defects.
- Every finding below carries live evidence actually run on origin/main HEAD (`e858131`).

## Verified green this run

- `python3 -m unittest discover -s tests` — 17 tests (1 loader error locally = missing `defusedxml` in system Python 3.9; **environmental, not a repo bug** — HEAD CI installs `requests defusedxml` and is green, probed: `gh run list` shows `Repo hygiene & unit tests | success` on wave 3).
- `python3 scripts/check_repo_hygiene.py` — OK.
- `python3 scripts/changelog_duplicate_bullets.py` — no duplicated entries.
- `python3 scripts/changelog_released_headings.py` — no released heading removed.
- `bash -n cfr_download.sh redo_cfr.sh redo_sanhw12.sh` — OK.
- Secret sweep (regex over all code files + filename-pattern scan of git history): no committed credentials; `dictionaries/*/prep1keys*` are Sanskrit headword-key data, not keys.
- New wave-2/3 code reviewed clean: `redact_cfr_pii.py` (never in-place, SHA-pseudonyms, header-preserved), `fetch_assets.py` (HTTPS host allowlist, SHA-256 verify, atomic `.part` rename).

## Findings

### HIGH-1 · cfr_adj.py silently drops lowercase dict codes from per-dict outputs (data loss class) — FIXED THIS RUN

**Where:** parse at [`cfr_adj.py#L58-L62`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/cfr_adj.py#L58-L62); per-dict filter at [`cfr_adj.py#L122`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/cfr_adj.py#L122); known-check vs filter mismatch at [`cfr_adj.py#L172-L180`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/cfr_adj.py#L172-L180).

**What:** `adjust()` keys `dictmap` on the raw dict code, warns UNKNOWN only after `d.upper()`, but `generate_output(d_upper, …)` filters records by `rec.dict == dcode`. A lowercase code (e.g. `mw`) passes the KNOWN_DICTS check (so no warning) yet never matches the uppercase filter — its records vanish from the per-dict file **silently**.

**Live evidence (run at HEAD `e858131`):**
- `cfr.tsv` col 2 holds `mw` × 196 and `ap` × 1 rows; all 196 `mw` rows are unique records (0 dup-of-MW by `dict|lnum|hw`), e.g. `01/09/2017 … mw … kzapA … ejf: Corrected 01/25/2017`.
- Rerun of `cfr_adj.adjust(cfr.tsv, …, base_dir=<tmp>)`: `MW_correctionform.txt` = **1201** cases (expected 1201+196=1397), `AP_correctionform.txt` = **494** (expected 495). No `UNKNOWN DICTIONARY` warning printed. 197/24,441 records (0.8%) silently missing from the archive's per-dict views.

**Why HIGH:** silent data loss in published archive outputs (money-adjacent? no; crash? no; but archive integrity — the repo's whole purpose — under-reports corrected records with zero signal).

**Fix (this run):** normalize the dict code to upper-case at parse time (before the `APES`/`PWG2013` alias mapping) + regression tests asserting `mw`/`ap` records land in the uppercase per-dict files. Follow-up PR merged same run; see CHANGELOG. Regenerating the committed per-dict archive outputs is deliberately **not** auto-run (they are tracked historical artifacts; regeneration goes through the `--force` route and is filed as a residual GTD @DO row below).

### MEDIUM-1 · daily/cfr_adj1.py never sorts by sorttime (documented requirement)

**Where:** [`daily/cfr_adj1.py#L120-L132`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/cfr_adj1.py#L120-L132) (`recs = recsin`; `sorttime` computed at L37-L49 but never used) vs the sibling [`cfr_adj.py#L119-L163`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/cfr_adj.py#L119-L163), whose header comment (Jul 18 2015) documents that Google-form export rows do **not** arrive in time order and must be sorted. Daily `cfr_YYYYMMDD.txt` outputs are therefore in arbitrary file order; `npending` (L108) is always 0. Report only (maintained file, but ordering-only; no data lost).

### MEDIUM-2 · daily/cfr_adj1.py doesn't skip the TSV header row

**Where:** [`daily/cfr_adj1.py#L125-L131`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/cfr_adj1.py#L125-L131) — the sibling `cfr_adj.py` skips line 1 (`if n == 1: continue`, [`cfr_adj.py#L158-L159`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/cfr_adj.py#L158-L159)); `cfr_adj1.py` appends every line. Live repro on a headered TSV: output leads with `Case 0: BAD INPUT: Timestamp Dictionary L# Headword …` and all case numbers shift by one. Report only (cosmetic noise + numbering offset in every daily output).

### MEDIUM-3 · nochange/*.py stripold() over-strips real correction values (legacy, frozen outputs)

**Where:** [`nochange/dictdatafetcher.py#L16-L18`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/nochange/dictdatafetcher.py#L16-L18) and [`nochange/nochangegenerator.py#L16-L18`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/nochange/nochangegenerator.py#L16-L18): `text.lstrip("old = ")` strips by character *set* `{o,l,d,' ','='}`, not by prefix. Live probe against `correctionform.txt`: **600** `old =` values begin with a strippable char and would be mangled, e.g. `'or plāvayati' → 'r plāvayati'`, `'dakṣimataḥpuraḥ,' → 'akṣimataḥpuraḥ,'`. Python-2-era legacy with frozen 2019 outputs (roadmap covers refactoring) — report only.

### LOW-1 · dead code in all three daily downloaders + unused uploader path

- `read_lines()` ([`dailydown.py#L25`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/dailydown.py#L25), [`download_cfr_ymd.py#L25`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/download_cfr_ymd.py#L25), [`download_only_cfr_ymd.py#L24`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/download_only_cfr_ymd.py#L24)) and `partition()` (same files, L58/L58/L57) have **zero callers** (grep-verified at HEAD).
- [`daily/upload_github_issue1.py#L23-L58`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/upload_github_issue1.py#L23-L58) `read_pending_entries()` has no in-repo caller (tests only) and, if ever wired, would count the header row — its counter semantics don't skip line 1 (latent off-by-one against real Google exports).
- `npending` in [`daily/cfr_adj1.py#L108`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/cfr_adj1.py#L108) is dead (always 0). Report only.

### LOW-2 · dailydown.py lacks the past-date guard its siblings have

[`daily/dailydown.py#L81-L90`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/dailydown.py#L81-L90) validates the date format but not `ymd < today`, unlike [`download_cfr_ymd.py#L87-L91`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/download_cfr_ymd.py#L87-L91) and [`download_only_cfr_ymd.py#L85-L90`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/download_only_cfr_ymd.py#L85-L90). Inconsistent validation; possibly intentional (today's file) — flagged for a deliberate keep-or-align call. Report only.

### LOW-3 · re-running download_cfr_ymd.py duplicates the GitHub issue

[`daily/download_cfr_ymd.py#L109`](https://github.com/sanskrit-lexicon/CORRECTIONS/blob/main/daily/download_cfr_ymd.py#L109) posts a new issue unconditionally; a rerun (crash recovery, human double-tap) creates a duplicate issue on `sanskrit-lexicon/csl-orig`. Operational note, report only.

## Auto-fix outcome (this run)

- HIGH-1 fixed in this run per MG ruling 26-09-2026: dict-code normalization + regression tests; verified with the repo's own gates (unittest, hygiene, both changelog guards) plus an end-to-end rerun on the real `cfr.tsv` in a temp base dir (MW = 1397, AP = 495 — exact expected counts). MEDIUM/LOW findings: report only, per the same ruling.

## Residuals

- **Regenerate per-dict archive outputs** (`dictionaries/*/DICT_correctionform.txt`) so the 197 dropped records actually reappear: requires the documented `--force` route (`redo_cfr.sh`) and rewrites 34+ tracked files — product call, filed as GTD @DO for MG (not auto-run).
- No credential/infra HIGH found → no emergency credential GTD row needed.

_Elapsed: ~42 min wall (hunt 27 min, report landing ~8 min, auto-fix + verification ~7 min)._

_Dr. Mārcis Gasūns_
