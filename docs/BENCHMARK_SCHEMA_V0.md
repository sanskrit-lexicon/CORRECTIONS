# CDSL Correction Benchmark Schema v0 (Draft)

_Created: 26-12-2026 · Roadmap milestone: Year 3 (2029) — harmonized schema uniting `CORRECTIONS/cfr.tsv` (2014–2019) and `csl-corrections/data/derived/correction_loci.tsv` (2019–present)._

## 1. Design Principles

1. **Zero PII:** never include contributor emails or raw usernames; use a salted/hashed `reporter_id` only if inter-annotator analysis requires grouping.
2. **Traceable provenance:** every row points to its source repository, record/case ID, dictionary code, `<L>` entry ID, and snapshot commit SHA.
3. **Process separation:** distinguish human typo corrections from bulk markup migrations and LLM-assisted triage so detector evaluations are not distorted by formatting sweeps.
4. **Scan is the final arbiter:** track `verification_basis` explicitly; never conflate unverified candidates with scan-confirmed corrections.
5. **Leak-free splits:** split train/dev/test by `(dict, headword_stem)` group so duplicate cross-dictionary lemmas do not leak across splits.

## 2. Canonical Row Schema (TSV / JSONL / Parquet)

| Field | Type | Required | Description / allowed values |
|---|---|---|---|
| `record_id` | string | yes | Stable ID: `<source>:<id>` (e.g. `cfr2019:23811`, `cslc:20251126:mw:8104`) |
| `source_repo` | enum | yes | `CORRECTIONS`, `csl-corrections`, `sanskrit-spellcheck-triage` |
| `submitted_date` | string | no | ISO-8601 date (`YYYY-MM-DD`) when known |
| `dict` | string | yes | Uppercase CDSL dictionary code (`ACC`–`YAT`, `FRI`, `LRV`, `ABCH`, `NMMB`, etc.) |
| `lnum` | string | yes | Entry `<L>` identifier (string, allows decimals like `28521.02`) |
| `pc_page` | string | no | Printed page/column reference (`<pc>`) when available |
| `k1` | string | yes | SLP1 headword key |
| `old_text` | string | yes | Pre-correction snippet |
| `new_text` | string | yes | Post-correction snippet |
| `status` | enum | yes | `applied`, `rejected_not_changed`, `dnf_grammatical`, `duplicate`, `pending` |
| `process` | enum | yes | `human`, `bulk_markup`, `ocr_triage`, `llm_assisted` |
| `error_class` | enum | no | `slp1_typo`, `vowel_length`, `retroflex_dental`, `b_v_confusion`, `sibilant`, `nasal_anusvara`, `sandhi`, `markup_tag`, `hw_scoping`, `alpha_order`, `foreign_gloss`, `missing_text`, `other` |
| `verification_basis` | enum | yes | `scan_verified`, `internal_etymology`, `cross_dict`, `editorial`, `unverified` |
| `csl_orig_commit` | string | no | Short/full commit SHA of `csl-orig` checked during verification |
| `notes` | string | no | Short rationale (no PII) |
| `split` | enum | yes | `train`, `dev`, `test`, `audit_only` |

## 3. Mapping Existing Sources

| Source | Rows (verified 2026) | Key mapping |
|---|---:|---|
| `CORRECTIONS/cfr.tsv` | 24,441 | `Case N` → `cfr2019:N`; run `scripts/redact_cfr_pii.py` first; `status`: `Corrected*` → `applied`, `Not changed*`/`No change` → `rejected_not_changed` |
| `csl-corrections/data/derived/correction_loci.tsv` | 61,430 | `process ∈ {bulk, human}` preserved; `old`/`new`/`dict`/`L`/`pc_page`/`pc_col`/`k1` map 1:1 |
| `CORRECTIONS#447` (DNF/DROP appendix) | 2 seed examples | `YAT RiS→niS` seeds `status=dnf_grammatical` regression test set |

---

_Dr. Mārcis Gasūns_
